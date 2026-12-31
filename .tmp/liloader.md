<h1 align="center">他们到底在看你什么？</h1>

<p align="center"><strong>Claude Desktop · Claude Code CLI · Android APK 三端风控上报拆解</strong></p>

<p align="center"><strong>简体中文</strong> · <a href="README.en.md">English</a></p>

<p align="center">
  <img src="docs/images/hero.svg" alt="他们到底在看你什么？Claude Desktop、Claude Code CLI、Android APK 三端风控上报拆解">
</p>

> 这是一份写给普通用户的调查笔记，也是一份可以复核的技术记录。
>
> 我们没有拿到 Anthropic 的服务器代码，也没有拿到任何人的完整账号数据。我们只是把装在自己电脑和手机上的三个客户端拆开，顺着代码里的 `POST` 请求一路看过去，看看它们到底准备往服务器递什么东西。
>
> 所有涉及真实账号、组织标识和私密运行报告的内容都已经剔除。文中保留机制、数据类别、版本号、可以在官方安装包里复核的代码路径，以及我们自己对边界的说明；`umber-finch` 的原始加密载荷、32 字节解密密钥、解密后的 wasm/WAT 和包装代码作为证明材料放在 [`evidence/umber-finch/`](evidence/umber-finch/README.md)。

> [!IMPORTANT]
> **后续更新（2026-12-28）：最新稳定版 `20.3155.2` 已经移除了 `umber-finch`。**
>
> 我们分别下载官方 macOS arm64（DMG 279,048,383 字节）与 Windows x64（Squirrel 安装包 283,837,600 字节，内含 `AnthropicClaude-20.3155.2-full.nupkg`）的 `20.3155.2` 逐字节复核：两个平台的 `resources/` 下都不再有 `umber-finch.bin`；`app.asar` 里 `umber-finch`、`umberFinch`、`sendUmberFinch`、`umberFinchAsk`、`device_check_token` 和远程开关 `4002574122` 的命中次数都是 **0**，`heavy-work-worker` 里也不再包含 `umberFinchAsk` 调用。上一个稳定版 `20.3155.1` 里这些都还在。复核记录见 [`evidence/umber-finch/20.3155.2/verification.json`](evidence/umber-finch/20.3155.2/verification.json)。
>
> 其他上报通道（遥测、崩溃上报等）是否也有调整，不在这次复核范围内。下面的调查原文保留，作为 `19.39161.4` / `20.3155.1` 时期的记录。

---

## 三分钟看完

如果你现在正端着饭、或者只是在通勤路上刷到这篇东西，先把结论放在这里：

- **桌面端（Claude Desktop）最重的一环叫 `umber-finch`。** 它不是“读一下你的 CPU 型号”这么简单：服务端先给一把临时钥匙（`grant`），客户端再用它解开本地加密的 wasm 程序；外层采集几十个基础字段，内层在 Windows 上跑了 **153 次** 原生系统查询，生成一份含 **136 个字段** 的报告。除了硬件，它还看已加载模块（Frida、MinHook、Sandboxie 等）、代理、hosts 改写、TPM、安全启动、监听端口、会话和用户名。（后续更新：该模块已在最新稳定版 `20.3155.2` 中移除，见文首。）
- **桌面端不止设备检查。** 使用统计、网页性能、匿名故障、Sentry 错误/崩溃（崩溃时可能带内存快照）、设备检查，一起构成了五条上报通道；此外，输入框自动补全、Code 草稿同步等网页代码逻辑可能在按下发送前就让内容离开本机——但这一条只在随包网页代码里确认过，没有对线上页面做抓包。
- **Claude Code CLI 是另一种画风。** 它没有发现 `umber-finch`，但它本来就不需要拆主板：每一次 `/v1/messages` 都带着 `device_id`、`account_uuid`、`session_id`、工作目录、Git 状态和系统环境；自动遥测还会上报进程画像、终端/IDE、包管理器、`tengu_init`（抓包 68 个字段）和启动 flags。**把 `ANTHROPIC_BASE_URL` 指向中转，也不会自动关掉发往 `api.anthropic.com` 的遥测。**
- **Android 是另一栋楼，不是桌面端的缩小版。** 它有三扇主要的大门：第三方反欺诈 Sift（**Android ID 原值**）、Anthropic 自己的 `device_check_token`（APK 里的加密 VM + AndroidKeyStore 证明 + Play Integrity），以及事件/诊断/分析 SDK。客户端不会因为 VPN、root、模拟器或时区在本地拦你；但会把这些状态读出来、交上去，由服务器决定。
- **三个客户端看到的东西拼在一起，比任何一份单独的报告都多。** 账号 UUID、持久设备 ID、出口 IP、时间、组织策略、第三方风控数据和客户端历史会在服务器那一头被放在同一张桌子上。客户端只是证人；判决书不在我们手里。
- **别把“代码里存在”当成“此刻一定发生”。** 很多能力受远程开关、账号登录模式、组织合规状态和地区影响。我们写清楚每条结论的证据和盲区，也建议你看完以后保留一点健康的怀疑。

<p align="center">
  <img src="docs/images/three-platforms.svg" alt="桌面端、CLI 与 Android 的上报内容概览">
</p>

---

## 先认识三位主角

这次调查前后持续了几天，拆的版本并不完全一样。把它们列清楚，是为了让读者知道每个数字是哪来的，也方便后来的人复核。

| 主角 | 版本 | 我们做了什么 | 能得到什么结论 |
| --- | --- | --- | --- |
| Claude Desktop（macOS） | `19.39161.7` | 从 `app.asar` 提取主进程和页面代码，静态阅读 | 上报通道、请求头、账号状态、GrowthBook、托管策略等全局机制 |
| Claude Desktop（Windows） | `19.39161.4` | 解包 Windows 安装，核对设备检查的外层包装和加密文件 | `umber-finch` 的触发条件、字段分流、加密容器结构 |
| Claude Desktop（Windows） | `20.3155.1` | 在 1p 登录后抓包；获得 `grant` 后离线解开加密载荷并执行 wasm | 完整的设备检查链路、153 次原生查询、136 字段报告、8,291 字节输出 |
| Claude Desktop（macOS / Windows） | `20.3155.2` | 下载官方 macOS arm64 DMG 与 Windows x64 安装包，对 `app.asar`、`ion-dist.asar` 和 worker 做字节检索 | `umber-finch` 载荷、标识与 worker 调用均已移除（复核记录见证据目录） |
| Claude Code CLI | `2.1.308` / `2.1.354` / `2.1.358` | 静态分析 `2.1.308`（Bun standalone），比对 `2.1.354` 字符串，并在 `2.1.358` 实机抓流量 | 模型请求元数据、事件日志、开关矩阵、请求头、账号/组织机制 |
| Claude for Android | `1.261218.19` | 从手机拉取 `base.apk` 与三个 split；JADX 反编译与原生库清点 | Sift、Anthropic 设备检查、Play Integrity、事件/诊断通道；未做实时抓包 |

> 一句话版本：桌面端看得最“深”，CLI 看得最“近”，Android 看得最“广”。三者没有谁替代谁。

---

# 第一章 凌晨的 255 KB：桌面端怎样给你“体检”

> **后续更新（2026-12-28）：** 本章记录的是 `19.39161.4` 与 `20.3155.1` 的机制。最新稳定版 `20.3155.2` 已不再包含 `umber-finch`，以下内容作为历史记录保留。

故事从一张很普通的抓包记录开始。

2026 年 12 月 25 日晚上九点五十九分，Windows 版 Claude Desktop 刚刚在一个 1p 账号下重新登录。`network-inspector` 记下了一条请求：

```text
POST /api/organizations/{org}/device_check_token
HTTP 200
```

它不帅，也不性感，甚至看起来像是登录流程里一个普通的接口。但在这之前，我们已经对着 Windows 安装目录里的另一个文件琢磨了整整一天：`resources/umber-finch.bin`。

这个文件按版本固定，`19.39161.4` 里是 191,337 字节，`20.3155.1` 里长到了 255,597 字节。它不联网、不读你的聊天，单独放在那里像一块沉默的石头。可活动监视器里偶尔出现的 worker 线程、登录后大约 30 秒才出现的一次网络活动，还有代码里那个像玩笑一样的名字——**umber-finch**——都告诉我们：它才是桌面端设备检查真正的内核。

问题是，它被加密了。密钥不在本地。

### 第一封信不是问卷，而是带一次性钥匙的邀请函

那次抓包第一次响应返回了 1,136 字节的 JSON，里面最显眼的东西是：

- `c`：64 个字符的 challenge；
- `v`：一个包含 **26 个检查项** 的列表；
- `u`：`[1]`；
- `g`：894 个 base64url 字符，解码后是 **670 字节** 的 `grant`。

`v` 是服务端“这次想查什么”的点名册。外层包装代码只实现了一份白名单，没被点名的字段不会采集。`g` 则是那杯解药：`grant` 的前 32 字节，正好是解开 `umber-finch.bin` 的 AES-256-GCM 密钥。

于是这个文件的结构一下子说通了：它不是一整块密文，而是若干个**互斥的候选块**。每一块都像一个带着独立门锁的信封：

```text
u32_be(L) | nonce[12] | ciphertext[L-28] | tag[16]
```

用 `grant[0:32]` 依次试过去，只有索引 1 的块通过了认证。255,597 字节里，真正露出来的是：

- 4 字节长度前缀；
- 814 字节的 JSON descriptor（描述 host 接口、动作码和导入导出表）；
- **61,712 字节的 wasm 程序**；
- 总共 62,530 字节明文。

顺便说一个反直觉的发现：我们原以为“每个版本固定一个文件，所以每个版本一把密钥”。结果同一个 `20.3155.1` 抓到的 `grant`，也解开了旧版 `19.39161.4` 的第 1 块——明文长度不同（62,265 字节）、wasm 大小也不同（61,447 字节），descriptor 却完全一样。**文件按版本固定，但 key 不按版本走。** 它更像是按 cohort、账号或轮换批次下发的，真正规则我们不知道。

<p align="center">
  <img src="docs/images/desktop-umber-finch.svg" alt="桌面端设备检查：服务端触发、grant 解密、wasm 执行与最终提交">
</p>

### 把那台“体检机器”搬进实验室

拿到 wasm 只是第一步。它不能直接运行在浏览器里，而是跑在一个受限的 VM 中，通过 worker 的 host bridge 调用原生能力。我们按新版 worker 的接口重建了一个离线 harness，加载 `20.3155.1` 自带的 `claude-native-binding.node`，给它喂了：

- 真实的 `umberFinchAsk(grantKey, e, t)` 原生查询；
- P-256 的 ECDH；
- 随机数；
- AES-256-CTR；
- 以及当时没有实际调用的 `wrap`。

然后按程序的要求传了 6 个参数，把它跑了起来。

结果有点出乎意料：**153 次原生 `ask` 查询，没有一次抛异常；生成了一份 136 个字段的报告 JSON。**

<p align="center">
  <img src="docs/images/intro-evidence.svg" alt="一次抓包指定 26 个检查项；一次离线运行发起 153 次查询，生成 136 个字段的报告">
</p>

那份报告没有代表性——运行它的是 `node.exe`，不是 Claude；`given` 里有占位值；pid、版本、命令行、已加载模块都是测试进程的。它能告诉我们的是“这个组件**会查什么**”，而不是“真实 Claude 当时**报了哪些值**”。

输出本身也值得说一句：固定 8,291 字节。后来我们故意让所有查询返回假数据，输出还是 8,291 字节。所以长度一致只能说明格式一致，不能说明内容一致。这算是一次很好的自我提醒：逆向工程里最容易骗到自己的，往往是“看起来刚刚好”。

### 它到底在问什么？

外层包装先收集大约 38 个字段，分成直接 facts 和交给内层 wasm 的 given；内层再把原生查询得到的答案写进报告。把两边合起来，画风大概是这样的：

| 类别 | 外层能看到的 | 内层实际问到的 |
| --- | --- | --- |
| 系统与硬件 | OS 版本和构建号、CPU 型号/核数/架构、内存、GPU 厂商和设备 ID、驱动版本、显示器参数、BIOS 厂商/型号、主目录磁盘容量、语言/地区/时区 | MachineGuid、SQM MachineId、Windows 产品 ID、硬件配置 GUID、CPU 拓扑、GPU 驱动、磁盘/主板/BIOS/固件、显示器/音频设备、TPM 背书公钥与存储根公钥、安装日期、启动标识 |
| 运行状态 | 开机时长、电池供电、空闲时长分档、锁屏、远程桌面会话、管理员权限、安装渠道、启动耗时、硬件加速状态 | 已加载模块、进程命令行、启动参数、环境变量、会话类型、用户名/管理员名、Node/Electron 版本 |
| 安全与许可 | `fact.d39` 硬件密钥证明、`d129` 本地随机值、TLS 根异常计数、DevTools 三态、是否非默认 userData | Secure Boot、Defender 服务/实时保护/篡改防护/签名、WSC 安全提供者、BitLocker、TPM、代码完整性策略、Windows 激活/许可、KMS、开发者模式、Insider 状态、第三方安全服务 |
| 环境与痕迹 | 系统代理结果、5 秒键鼠事件**次数**、应用启动方式 | Debugger/VM/云主机特征（VMware、VirtualBox、QEMU、Parallels、Xen、AWS、GCE、Azure）、注入/Hook 工具特征（Frida、MinHook、EasyHook、Detours、libsubstrate、Sandboxie、Proxifier、faketime 等）、hosts 文件改写、网卡 IP 表、监听 TCP 端口、DNS/RDP/SSH/域加入/时间同步 |

几个让人印象深刻的细节：

- **5 秒键鼠计数真的只数次数。** 代码不读输入的字符，也不读鼠标坐标。它数的是主窗口里 5 秒内发生了多少次键盘和鼠标事件。听上去无害，但“多久有人在动电脑”本身也是行为特征。
- **“clash”这个代理标签来自端口，不是进程名。** 内层调用 `GetExtendedTcpTable` 看本机监听端口，规则里有 `^7890$`。测试机上 7890 端口被另一款代理软件占着，报告仍然把它标成了 `clash`。也就是说，任何程序占了 7890 都可能被贴上同样的标签。
- **它真的会枚举已加载模块。** 离线运行的内存里出现了测试进程的 DLL 列表，说明这不是摆设字符串。`frida-agent`、`frida-gadget`、各种 Hook 库和沙箱 DLL 都有特征表。
- **没有在本次测试路径中看到显式的 Authenticode/应用签名校验。** 但程序确实会查注入和 Hook 特征——因此“LiteLoaderCC 会不会被识别”这个问题，诚实的回答只能是：**不知道**。我们没在本次执行路径里搜到 `liteloader` 或 `asar` 字样，但一部分字符串是混淆的，没搜到不代表它不查。
- **不能因为外层没有“读取聊天内容”就认为它什么都不知道。** 内层会读环境变量、用户名、用户目录路径、会话和网络配置；这些东西拼在一起，足以让一个人比“一台装了 Claude 的电脑”具体得多。

### 我们不知道的部分

一份诚实的披露，最值钱的往往是“不知道”三个字：

- 136 个字段和 153 次查询的逐项对应关系，没有完全还原；
- 输出尾部 16 字节校验值的算法未知；
- 服务端如何保存、使用这些报告，我们无法观察；
- key 的真实轮换周期和跨账号规则未知；
- macOS 的 App Attest/DeviceCheck 分支和 Windows 的 `umberFinchStep` 多轮挑战没有实际抓包对照；
- 离线报告是测试进程的产物，不等同于任何真实用户的报告。

---

# 第二章 桌面端不止有一个设备检查

设备检查是最像“反欺诈”的那一环，但它不是唯一在说话的人。另一个容易被忽略的事实是：**一个现代化的 Electron 应用本身就是由很多层组成的**——主进程、网页、更新器、崩溃报告、性能监控，每一层都有自己的理由往外发一点东西。

<p align="center">
  <img src="docs/images/desktop-data-flow.svg" alt="桌面端五种上报通道和各自的设置">
</p>

把 macOS `19.39161.7` 的代码翻完之后，当时找到的通道至少有这么五条：

| 通道 | 可能包含什么 | 有没有个人开关 |
| --- | --- | --- |
| 使用统计 → `/api/event_logging/v2/batch` | 账号/组织 UUID、安装 ID、CPU 型号、内存、系统版本与内部构建号、架构、应用进程占用、事件自身字段 | 有：claude.ai 的统计 cookie 选择；拒绝后停发并丢弃队列 |
| 网页性能（Datadog RUM） | 页面耗时、错误；录屏采样为 0，不自动记录点击 | 统计选择或浏览器 GPC |
| 匿名故障行 → 同一端点 | 固定几类故障，用户 ID 写死为 `anonymous`，不带 cookie，时间取整到小时 | **没有找到开关**，关闭统计后仍然发送 |
| 错误/崩溃 → Sentry/landfill | 清洗后的错误文字和堆栈、安装 ID、时区与区域设置、分辨率、开机时间、CPU/GPU；崩溃时可能附带**未脱敏的内存快照** | 没找到界面开关，也没看到它参考统计选择 |
| 设备检查 `device_check_token` | 上面那整套系统、硬件、活动、环境与硬件密钥证明 | 没找到个人开关；只在 1p 登录 + 远程 gate 打开时运行 |

还有几处细节值得单独拎出来：

**安装身份 `ant-did`。** 它是 `userData/ant-did` 里的一个随机 UUID，第一次启动生成，不是从硬件算出来的。它会作为 `install_id` 进入每条遥测，也会出现在 Sentry 的 `user.id` 里。OAuth 授权和设备检查请求头里的 `anthropic-device-id` 则是另一个来源——claude.ai 的同名 cookie，而不是这个 `ant-did`。两个 ID 同时存在，意味着服务端可以把“安装”和“登录态”分别记账。

**客户端指纹请求头。** Desktop 会向 claude.ai、api.anthropic.com 等域发送一组 `anthropic-client-*` 头：平台、应用名、版本、按内存分桶的设备级别（`le4` / `8` / `16` / `gt16`）、内存 GB、系统平台与版本。这类信息单独看都不敏感，混在一起就成了很稳定的客户端画像。

**GrowthBook 与账号状态。** 桌面端从 `/api/desktop/features` 拉远程开关，本地缓存 `fcache`；登录和请求过程中会处理 `untrusted_device`、`approval_needed`、`missing_client_attestation`、`account_on_hold`、`subscription_past_due`、`org_not_allowed`、`region_unavailable` 等状态。**客户端不决定这些状态，只负责显示和遵守。** 这一点在后面所有平台里都成立。

**浏览器里的“抢跑”。** 在随包的网页代码里，输入框自动补全在满足 3 个字符、停顿约 0.3 秒时，可能把输入框里的全文发出去；Code 频道的草稿约 1 秒同步一次；附件刚添加就可能上传。**注意：这是随包网页代码的静态证据，不等于线上 claude.ai 页面一定这么干，也没有经过抓包确认。** 把它写在这里，是想提醒一句：在“按下发送”之前，你的文字未必只属于你——但这句话需要精确的版本和证据，而不是靠猜。

**网络方面没找到的东西。** 三个平台都没找到 WebRTC 或 DNS 泄漏检测；Desktop 只用 `/cdn-cgi/trace` 取响应的 `Date` 头来校时，不读正文，也没有自己查公网 IP。代理只报“直连/走代理”及耗时；VPN 只在 Cowork 虚拟机失败/超时的诊断里出现。当然，服务端本来就能看到出口 IP，这一点不需要客户端来“检测”。

> 看这一段时请记住：**代码里存在一条上报路径，不等于每位用户每次启动都会触发它。** 统计 cookie、3p 模式、组织策略、远程开关和界面操作都可能改变结果。

---

# 第三章 Claude Code：一边写代码，一边写“工位简历”

如果说桌面端像一台放在家里的电脑，CLI 更像你带去公司的笔记本电脑：它不需要费劲去拆你的主板，因为你的工作目录、Git 仓库、终端类型和 Shell 都明明白白摆在它面前。

<p align="center">
  <img src="docs/images/cli-what-it-sends.svg" alt="Claude Code CLI 的模型请求字段与自动遥测字段">
</p>

## 每一次提问，都带着一张工牌

`2.1.308` 的代码显示，每次 `/v1/messages` 的 `metadata.user_id` 里都有：

```text
device_id / account_uuid / session_id
```

`device_id` 来自 `~/.claude.json` 的 `userID`，是本地随机生成的持久标识；`session_id` 是当前会话。请求头里还会出现：

- `X-Claude-Code-Session-Id`
- `x-claude-code-prompt-id`
- `x-claude-code-request-class`（`main` / `subagent` / `workflow` / `compaction` / `auxiliary` / `side_reply`）
- `x-claude-code-agent-type`、子代理/父代理 ID
- `User-Agent`（`claude-cli/版本 (external, entrypoint, ...)`）
- `anthropic-client-*` 系列（如果宿主是桌面端，会带 `desktop_app` 和版本）

这些请求的上下文里，还经常能看到工作目录的完整路径、附加目录、是否 Git 仓库、平台、Shell、系统版本；使用账号登录时，登录邮箱会被写进给模型的上下文。Git 分支、git 用户名、`git status` 和最近 5 条提交，也在常见的上下文里。可以通过设置 `includeGitInstructions` 或环境变量 `CLAUDE_CODE_DISABLE_GIT_INSTRUCTIONS` 关掉 Git 指令部分，但前面的工作目录和系统环境并不在同一个开关里。

**一个容易误解的点：** 这些是模型请求本身的一部分，不是“遥测”。所以即使你把 `DISABLE_TELEMETRY=1` 设上，这些字段仍然会随着 `/v1/messages` 发出去。

## 事件日志：不用问你，它自己写周报

Claude Code 的第一方遥测发到：

```text
POST https://api.anthropic.com/api/event_logging/v2/batch
```

我们后来在 `2.1.358` 的实机流量里，看到它在启动/无头阶段一次就发了 **102 条事件**。事件里反复出现的字段大概长这样（不同事件会有裁剪，下面是我们实抓里见到的结构）：

- **身份**：`device_id`（64 位 hex）、`rh`（16 位 hex）、`session_id`、`event_id`、`cc_prompt_id`、`queryChainId`、`user_message_uuid`、`tool_use_id`；
- **`process`**：base64 编码的 JSON，含 `uptime`、`rss`、`heapTotal`、`heapUsed`、`external`、`arrayBuffers`、`constrainedMemory`、`cpuUsage` 等进程级数据；
- **`env`**：平台、Node/Bun 版本、终端是否交互、包管理器、运行时、Shell、VCS、版本、构建时间、第三方 provider/custom URL 标记等；
- **`tengu_init`**：我们抓到 68 个字段，围绕仓库特征展开：是否 Git、是否有 remote、remote 主机类别、Docker/Compose/Devcontainer、env 文件、CI 配置、secrets 管理器引用、私有 registry、iOS/Android/Xcode 工程、Bazel/Nix、MCP 本地/托管/远程、worktree、权限模式等；
- **`tengu_cli_flags`**：启动参数列表；
- 其余大量 `tengu_*` 事件：静态代码里出现过的唯一 `tengu_*` 名字约 **3,164 个**（事件名和 GrowthBook 开关混用）。

此外，代码里还会根据环境变量识别终端/IDE（VS Code、Cursor、JetBrains、Windsurf、Antigravity、Windows Terminal、tmux、screen、ssh 等）、部署环境（GitHub Actions、GitLab CI、Codespaces、Docker、Kubernetes、AWS/GCP/Azure、Vercel、Fly 等），以及常见包管理器。**仓库的 remote URL 不会原样上报，而是归一化后 SHA-256 取前 16 个十六进制字符**；但自定义模型的 `baseUrl` 域名在 GrowthBook 请求里可能是原文。

## “我都用第三方中转 / 自定义地址了，它不该发了吧？”

这是整个 CLI 部分最值得记住的一句话：

> **设 `ANTHROPIC_BASE_URL` 只是改变了模型请求的终点。遥测该发还是发。**

`2.1.308` 的停止条件只看关闭变量、第三方 provider、官方网关模式和自定义 OAuth 地址；即便你用自定义地址，事件日志仍然会发往写死的 `api.anthropic.com`。我们在本机用 3p（第三方地址）配置抓流量时，也真的看到了那条 102 事件的上报，事件里还带着 `custom_base_url` 的标记。

顺便说，CLI 还会根据响应头前缀猜测你用的是哪款网关：LiteLLM、Helicone、Portkey、Cloudflare AI Gateway、Kong、Braintrust、Bifrost，还会按域名识别 Databricks。它只报“类型”，但在自定义中转这件事上，它比你想象得更清楚。

## 开关能关掉什么，关不掉什么

把 `2.1.308` 的关闭变量拉成一张表，会干净很多：

| 数据 | `DISABLE_TELEMETRY` / `DO_NOT_TRACK` | `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` | `DISABLE_ERROR_REPORTING` | `DISABLE_GROWTHBOOK` |
| --- | --- | --- | --- | --- |
| 第一方事件、Datadog 事件、用量指标 | 关 | 关 | — | — |
| Datadog 错误 | 关 | 关 | 关 | 默认不发 |
| GrowthBook 功能开关 | 关 | 关 | — | 关 |
| 会话分享 | 关 | 关 | — | — |
| `/feedback`、bootstrap、自动更新 | — | 关 | — | — |
| 模型请求里的设备 ID、路径、邮箱 | **关不掉** | **关不掉** | **关不掉** | **关不掉** |

注意两个小坑：

1. 这些变量“非空即生效”，写成 `0` 也算打开。
2. 即使 `DISABLE_TELEMETRY` 全开，模型请求里的 `device_id`、`account_uuid`、`session_id`、工作目录、Git 上下文和登录邮箱仍然会发。遥测开关管的是“事件”，不是“请求本身”。

## CLI 没发现的东西

- 没找到 `umber-finch` 或类似的加密设备检查组件；
- 没看到上传硬件机器 ID（OpenTelemetry 库里有读 `IOPlatformUUID` / `MachineGuid` 的代码，但应用没启用那部分主机探测，使用的是本地随机 `userID`）；
- 外部版遥测里的 `email` 恒为空（但登录邮箱仍可能进入模型上下文）；
- 没找到按 IP、时区或语言判断中国大陆用户的代码（`Asia/Shanghai`、`Asia/Urumqi`、`zh-CN` 在遥测相关代码里没有命中）；
- 没找到 VPN、WebRTC、DNS 泄漏检测；
- 没在遥测里看到主机名、MAC、硬件 UUID、提示词和命令原文——当然，无法保证每个事件都逐个检查完。

---

# 第四章 Android：口袋里的三扇门

桌面端和 CLI 已经够复杂了，但 Android 是另一个世界。12 月 26 日，我们把一台 Android 16 的手机连上电脑，拉下了 `com.anthropic.claude` 的安装包：

- `base.apk`：约 74.5 MB，1,335 个条目，7 个 DEX；
- `split_config.arm64_v8a.apk`：11 个 ARM64 原生库；
- `split_config.xxhdpi.apk`、`split_config.zh.apk`：资源分包；
- 版本 `1.261218.19`（versionCode `26121819`），minSdk 32，targetSdk 37，Play 商店安装，APK v3 签名。

7 个 DEX 加起来有 **75,447 个类定义**、26 万多个方法体、226 万条调用指令。`jadx` 反编译出了六万八千多个 Java 文件，报错一千多处——这是一个 Jetpack Compose + Kotlin + Rust + 一堆 SDK 的现代应用，不是一个可以一眼看完的脚本。

但它的上报逻辑其实比桌面端更“分门别类”。大致有三扇门。

<p align="center">
  <img src="docs/images/android-flow.svg" alt="Android APK 的三条主要上报链路：Sift、Anthropic 设备检查和遥测/诊断">
</p>

## 第一扇门：Sift，还没登录就开门

第三方反欺诈服务 Sift 的地址是：

```text
https://api3.siftscience.com/v3/accounts/{account}/mobile_events
```

只要页面创建，它就可能开始采集；攒够 8 条或约 1 分钟发一批，设备信息去重后至少隔 1 小时重发。它上报的东西包括：

- `installation_id` 是 **Android ID 原值**，不是哈希；
- 登录后带账号 UUID，**没登录时 `user_id` 为空，事件仍照发**；
- 应用版本、厂商、机型、系统版本、构建标签；
- 运营商名、SIM 国家、本机所有非回环网卡 IP（开 VPN 时可能出现隧道地址，这是推断，没有单独的 VPN 字段）；
- 常见 root 痕迹、系统属性、系统分区是否可写；
- 页面类名、时间、电量、充电与电池状态；
- 已安装应用列表为空——另一个列包名的分支只在 API 30 以下运行，而这个包最低 API 32。

Sift 没有个人开关，组织级 `third_party_analytics` 可以关掉它。

## 第二扇门：Anthropic 自己的设备检查，和桌面 `umber-finch` 是亲戚

接口还是那个熟悉的路径：

```text
organizations/{organization}/device_check_token
```

入口在 `h47.b5`。注册、登录、购买时可能触发，或者由响应头临时要求；需要远程开关打开（内置默认关）且组织允许。它在静态代码里长这样：

- `h47.b0` 读取 APK 内置的 `assets/tables.bin`——**59,851 字节**；
- `h47.cl.G` 用 AES/GCM 解密它，key 来自服务端 `grant`；解出来的是 JSON descriptor + 自定义 VM；
- `h47.cl.H` 为该 VM 提供几十个 host functions（`g/k/u/d/t/e/l/p/q/h/a/w/i/j/z/f/b/n/...`）；
- `h47.l` 读 `/proc/cpuinfo` 的 CPU implementer / part / features；
- `h47.p` 执行 `getprop` 读取系统属性/服务；
- `h47.cl` 还有对 `/proc`、`/sdcard`、`/storage`、`/mnt`、`/data/...` 路径的正则检查；
- `h47.b` 创建 AndroidKeyStore 密钥别名 **`sync_3`**：先尝试 ML-DSA-65，失败回退 EC P-521 / SHA-512，并带上 attestation challenge——这是硬件密钥证明这条线；
- 另有 `h47.cg` 等代码具备不经 HTTP 代理直接访问 claude.ai 并读取回显来访 IP 的页面的能力（静态可见，实际是否使用未知）。

它上报的类别（来自 Android 调研报告）：

- Android ID 的 SHA-256（固定哈希，仍能认出同一台设备上的这个应用）；
- VPN 是否开启、系统代理是否设置——都只有“是/否”；
- root、模拟器、调试状态、SIM 状态、硬件与系统概况；
- 硬件密钥证明；
- Play Integrity 结果。

**Play Integrity 是另一条独立的线**：`h83.d.C` 调用 Google Play Core Integrity，project number 为 `90637372055`；登录、购买、验证等业务会附带证明。取令牌失败时请求仍然会发，不带令牌或带错误码，本地不拦——是否拒绝由服务器决定（比如 `missing_client_attestation`、`attestation_rejected`）。

必须坦白：Android 这边我们**没有**做实时抓包，也没有解开 `tables.bin` 的明文。以上是静态代码能确认的能力和结构；`h47` 这一套和桌面 `umber-finch` 是否共用同一批服务器规则、VM 里究竟跑了哪些字段，仍是未知数。但从命名、密钥流程和 host function 的风格看，它们显然是一家人。

## 第三扇门：其他遥测与诊断 SDK

Android 上还挤着一排熟悉的面孔：

- **第一方事件** `event_logging/v2/batch`：`d05.f.B` 和 `g08.m` 都会构造它，带 `x-service-name: claude-android`（以及 `x-organization-uuid`）；事件是 protobuf 的 `BatchEventLoggingRequest`，字段包括账号/组织 UUID、随机设备 ID、语言、机型、系统、事件属性；
- **Datadog RUM**：账号 UUID、组织 ID、页面、脱敏网址、错误、机型、时区、电量、网络类型、运营商；远程开关，默认关；
- **Sentry**：错误与堆栈、账号 UUID、机型、是否模拟器、网络类型；可能带 VPN 状态；截图、视图层级、root 检查明确关闭；
- **Statsig / Firebase**：依赖存在，具体启用情况因远程开关而异；
- **Plaid**：只在用户主动关联银行时，上报 Android ID、机型、系统、语言、国家；
- **新账号元数据**：注册后报一次组织 UUID、平台、时区、手机网络所在国家；远程开关默认关，可在 App 的「设置 → 隐私 → Location metadata」关闭。

没有发现 Segment、Firebase Analytics、广告 ID 或广告 SDK。**无痕聊天不会停掉遥测**，事件里只多一个标记。

## Android 上容易忽略的两件事

**它不会在本地拦你。** 没有看到客户端因为 VPN、代理、root、模拟器、时区或 SIM 国家直接阻止你使用；封号、地区不可用、会话失效、强制更新都是服务器响应的结果，客户端只负责显示。

**只设 HTTP 代理时，语音的 UDP 不经过代理。** WebRTC 只用于语音，没有 STUN/TURN 主机名，SDP 里写的是占位地址；媒体地址由服务器给，走 UDP 的媒体流不会被 HTTP 代理接管，媒体服务器可能看到真实出口 IP。VPN 覆盖整个应用时另说。这是“戴了帽子但鞋子没换”的典型场景。

---

# 第五章 把三个客户端放在同一张桌子上

分别看完三端之后，我把它们的上报字段摊在一张表上。那种感觉很奇妙：每一列看起来都只是“为了让你用得更好”，但拼在一起，就是一个非常具体的“你”。

<p align="center">
  <img src="docs/images/network-checks.svg" alt="桌面端、CLI 与安卓对 WebRTC、DNS、代理、VPN 和地区的检测对比">
</p>

| 维度 | Desktop | CLI | Android |
| --- | --- | --- | --- |
| 持久身份 | `ant-did` UUID；cookie 派生的 `anthropic-device-id`；设备检查里的机器 GUID 等 | `~/.claude.json` 的随机 `device_id`、`account_uuid`、`organization_uuid` | 安装级随机 UUID；Sift 用 **Android ID 原值**；设备检查用 Android ID SHA-256 |
| 硬件/系统 | 最深入：CPU/GPU/内存/BIOS/主板/磁盘/显示器/TPM/固件/模块/安全状态 | 不查硬件；上报平台、Shell、系统版本、进程 CPU/内存、工作目录、Git | 厂商、机型、系统、构建标签、运营商、SIM 国家、网络接口、root 迹象、硬件证明 |
| 网络相关 | 系统代理结果、hosts 改写、网卡/IP 表、监听端口、代理标签、DNS/RDP/SSH | 是否设代理（有/没有）、自定义 baseUrl 域名分类、网关类型 | VPN/代理是/否、本机网卡 IP、语音 UDP 可能绕过 HTTP 代理 |
| 证明/完整性 | 硬件密钥签名（`d39`）、TPM 公钥等 | 没发现设备证明；有自动更新签名校验等 | AndroidKeyStore 硬件密钥（`sync_3`）、Play Integrity、登录/购买等业务证明 |
| 个人开关 | 统计 cookie；设备检查没找到个人开关 | 事件/GrowthBook 可关；模型请求身份与上下文关不掉 | 组织级分析开关；Location metadata 可关；Sift/设备检查没找到个人开关 |
| 主要边界 | 仅 1p 触发设备检查，受远程 gate 与组织合规限制 | 不随自定义中转自动关闭；不采集提示词原文进遥测 | 平台合规要求多；通知/遥测受远程开关影响；静态分析未抓包 |

几条横向观察：

1. **三个平台的身份体系不一样，但都能回到账号。** Desktop 用 cookie 和安装 UUID；CLI 用本地随机 `device_id`；Android 用 Android ID 和自建 UUID。登录后它们都与 `account_uuid` / `organization_uuid` 放在一起，服务端有条件把它们归到同一个账号下。
2. **桌面端负责“这台电脑是什么”，CLI 负责“你在哪写代码”，Android 负责“你随身带的是哪台手机”。** 三者对“设备”的定义不同，所以你以为“不同平台各报各的”其实只是不同的侧面。
3. **“关掉遥测”在三个平台上都不是隐身衣。** Desktop 的统计拒绝对匿名故障行无效，设备检查没有个人开关；CLI 的模型请求无法关掉身份和上下文；Android 无痕聊天不停遥测。
4. **客户端不负责判刑。** 所有平台的分析权限、封禁、地区限制、验证要求都在服务端；客户端只是把材料交上去。我们看不到服务器的模型，也不打算假装看得到。

---

# 第六章 风控视角：这些碎片是怎么被拼起来的？

这一章是推测成分最多、也最需要克制的部分。我们没有 Anthropic 的风控文档，也没有做过“封号原因”的因果实验。下面说的不是“触发规则”，而是从数据类别能看出的**风险维度**。

### 1. 设备与账号的关联

一个账号如果同时出现很多不同设备 ID，或者在短时间内从不同硬件环境出现；又或者设备的硬件指纹与过去相比突然换了一整套，这些都可能成为异常信号。反过来，一个设备上出现很多账号，也会形成另一张图。通过 cookie、安装 ID、Android ID、Play Integrity、设备检查里的硬件标识，服务端有条件建立这种关联——**但是否、如何建立，不知道。**

### 2. 环境真实性与完整性

虚拟机/沙箱特征、调试器、Frida/MinHook 等 Hook 工具、代理/VPN 标记、模拟器、root、hosts 改写、非公共 TLS 根、DevTools 开启、修改过的客户端，都是“这个环境可能被改造过”的证据。客户端本身很少因此阻止你，但它们会被报告上去。对于风控来说，这些因素与“自动化批量操作”“设备农场”“绕过限制”等欺诈模式相关——同样是概率，不是判决。

### 3. 行为与节奏

5 秒键鼠次数、启动耗时、空闲时长、事件批量上报的节奏、请求间隔、会话并发、使用的模型/功能，都会让一个账号看起来像“真人”或“脚本”。单个字段都不说明什么，时间序列才有意义。

### 4. 地区、网络与支付

出口 IP、时区、语言、SIM 国家、运营商、支付渠道、订阅类型、组织合规状态……这些信息有些来自客户端，有些直接来自网络层。比如 Android 的新账号会报手机网络所在国家；CLI 会用响应头识别中转类型；Desktop 会处理 `region_unavailable` 等服务器状态。具体如何影响账号可用性，在服务端，我们不做猜测。

### 5. 第三方数据与组织策略

Sift、Datadog、Sentry、Firebase/Statsig、Plaid、Google Play Integrity……每个 SDK 的用途不同，但在服务端可以拼在一起。企业/组织还有自己的托管配置、合规 taint（HIPAA、ZDR、customerKey 等）和策略限制。同一个客户端，在不同组织下看到的能力可能完全不同。

> **一个技术披露的边界：** 我们只证明“客户端有能力读取并发送这些类别”，不能证明某一次限制用了哪条数据。凡是要说“因为用了 VPN 所以被封”的，都需要服务器侧证据——我们拿不到。

---

# 第七章 我们是怎么查的，以及为什么有些话不能说得太满

### 证据与复现

这次调查的所有细节、证据偏移和复现记录都整理在 LiteLoaderCC 的公开文档里：

- 桌面端全局分析：[Claude Desktop 客户端风控/检测逻辑静态分析](https://github.com/LiteLoaderCC/LiteloaderCC/blob/main/docs/claude-desktop-risk-control.md)
- 桌面端设备检查全过程：[Claude 桌面端设备检查 `umber-finch` 全流程分析报告](https://github.com/LiteLoaderCC/LiteloaderCC/blob/main/docs/device-check-umber-finch-conclusions.md)
- 桌面端图解：[Claude 桌面端隐私图解](https://github.com/LiteLoaderCC/LiteloaderCC/blob/main/docs/desktop-privacy-guide.md)
- CLI 分析：[Claude Code 客户端风控/检测逻辑静态分析](https://github.com/LiteLoaderCC/LiteloaderCC/blob/main/docs/claude-code-risk-control.md)
- 三端字段速查：[Claude 采集了什么](https://github.com/LiteLoaderCC/LiteloaderCC/blob/main/docs/field-reference.zh-CN.md)
- Android 调研：[1.261218.19 调研报告](https://github.com/LiteLoaderCC/LiteloaderCC/blob/main/android/REPORT-1.261218.19.md)、[Android 隐私图解](https://github.com/LiteLoaderCC/LiteloaderCC/blob/main/android/PRIVACY-GUIDE.md)

### 证明材料：`evidence/umber-finch/`

已经放进这个仓库的：

- `20.3155.1/umber-finch.bin` 和 `19.39161.4/umber-finch.bin`：两个版本的原始加密载荷；
- `key.hex`：解密 `umber-finch` 的 32 字节 AES-256-GCM 密钥（抓包 `grant` 的前 32 字节）；
- `20.3155.1/program.wasm`、`program.wat`、`descriptor.json`：解密后的 wasm 与 WebAssembly 文本反汇编；
- `20.3155.1/wrapper.js`、`worker-extract.txt`、`asks.txt`：官方包装/worker 提取代码和 153 条离线查询清单；
- `decrypt.mjs`：不联网、仅用 Node.js 内置模块就能复核解密的脚本；
- `19.39161.4/`：旧版解密结果，用来验证同一把密钥确实能解开两个版本；
- `20.3155.2/verification.json`：最新稳定版（macOS arm64 与 Windows x64）已移除 `umber-finch` 的逐字节复核记录（该版本没有加密载荷可收录）。

对应说明与哈希见 [`evidence/umber-finch/README.md`](evidence/umber-finch/README.md)。

依然没有放进这个仓库的：

- 真实账号 UUID、组织 UUID、机器 GUID、Android ID、网卡 IP；
- 完整抓包响应、完整 `grant/challenge` 和原始会话日志；
- 离线 harness 生成的 `report.json`、`memory.bin`（含测试机真实机器标识）；
- 面向绕过检查的操作配方。

### 方法

桌面端和 CLI 主要是**静态逆向**：解包 Electron 的 `app.asar` / Bun standalone，提取 JS、查看字符串和调用位置，再结合**有限抓包**与**离线 harness** 验证关键链路。Android 主要是**静态分析**：拉取 APK 与 split、核对签名、反编译 DEX、扫描权限和系统 API、检查 11 个 ARM64 库的动态导入与分支。

静态分析能回答“这段代码有没有能力读取/发送”，但回答不了“远程开关此刻是否打开”“服务端是否保存/使用”。实机抓包能回答“这一次确实发了什么”，但一次抓包又不等于全部用户、全部版本。两者必须一起看，而且要时刻分清“代码存在”“测试运行”“实际发送”三件事。

### 我们仍然不知道的

- 这些数据在服务端保存多久、和哪些模型/风控系统共享；
- 具体哪些信号会影响账号状态，权重如何；
- Android `assets/tables.bin` 解出来的 VM 究竟执行了哪些 host functions、和桌面 wasm 有多少同源逻辑；
- 桌面端 key 的轮换周期、跨账号/cohort 的分发规则；
- macOS 与 Windows 分支在真实抓包中的全部差异；
- 第三方 SDK 的线上开关状态；
- 线上网页（不是随包代码）当前的真实行为；
- `20.3155.2` 移除 `umber-finch` 之后，服务端是否改用其他设备检查方式，以及其他上报通道有没有同步变化。

---

# 尾声：书记员、法官和文件夹

凌晨的时候，我盯着那份 8,291 字节的输出看了很久。它不算大，甚至有点朴素：一段 descriptor、六千多个页面里的一小块逻辑、一个被加密的 wasm、一份固定长度的密文。可就是这些东西，把一台电脑的硬件、安全状态、已加载的 DLL、代理端口、用户目录、会话和一个五秒钟的键鼠计数，装进了一个文件夹，递到了服务端。

桌面端、CLI、Android，三个客户端做的事情本质上很像：**它们不是法官，甚至不是警察。它们更像坐在桌前认真做笔录的书记员**——问你叫什么、住哪里、电脑什么配置、刚才是不是有人在动鼠标、有没有装过什么奇怪的钩子工具。然后把这些材料整整齐齐地放进文件夹，递上去。

真正决定接下来发生什么的，是桌子另一头的人。那个人手里有账号历史、出口 IP、支付记录、组织合规状态和我们看不见的规则。我们未必能看见那头，但至少可以知道：**递上去的文件夹里，究竟装了哪些纸。**

这份披露不是要制造恐慌，也不是劝你“什么都别用”。它只是把灯打开一会儿。知道了文件夹里有什么，你才可以决定哪些功能值得用、哪些设置应该关、哪些平台值得信任、哪些问题该去问做产品的人。技术本身不解决信任问题，但透明至少让讨论有一个真实的起点。

如果你也想亲手看看这些检查项长什么样，可以顺着下面的入口继续：

- [LiteLoaderCC](https://github.com/LiteLoaderCC/LiteloaderCC) — 给 Claude Desktop 用的插件框架
- [Anti Check](https://github.com/LiteLoaderCC/LiteloaderCC-AntiCheck) — 查看设备检查项，研究 anti-block 配置
- [Network Inspector](https://github.com/LiteLoaderCC/LiteloaderCC-NetworkInspector) — 抓 Claude Desktop / Claude Code 的请求
- [Plugin Directory](https://github.com/LiteLoaderCC/plugin-list) — 插件列表

> 这是一个非官方研究项目，与 Anthropic 无关。文中所有分析基于公开可得的客户端安装包和有限测试；服务端规则、实际处罚和未来版本可能变化。请把这份文档当作一张地图，而不是判决书。
>
> 许可证：[AGPL-3.0 + No-Claude Addendum](LICENSE)

---

<p align="center"><strong>友情链接</strong> · <a href="https://linux.do/">LINUX DO</a></p>
