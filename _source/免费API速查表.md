# 免费 / 免卡 OpenAI 兼容 API 速查表

> 最近更新：2026-12-03（**仍无新增符合「免卡 + 免充值 + OpenAI 兼容 + 当前可调用」的提供方**，主表 43 条不变；但**零价池三周来第一次出现真正能聊的新模型**——Recursive 的 **Flint 1.1** 于 12/2 开源（Apache 2.0、39.8B / 2.5B 激活、262K），同日以 `recursive/flint-v1.1:free` 与 `~recursive/flint-latest:free` 挂在 OpenRouter，**由厂商自己供、bf16、非第三方中转**。**Flint 1.1 分数**：Terminal-Bench 2.1 54.9→64.5、MCP-Atlas filtered 44.2→66.8、SWE-bench Pro v2 89.7→91.5、Verified 74.2→76.6；「+10% / +22%」是相对提升。**今日两条排除项**：Qoder QBot 的 **1000 点**只给付费订阅（12/2 10:00–12/17 23:59），不是免充值额度；B 站 **Index-Echo 是 S2ST、Index-Homura 是带音节控制的翻译模型，都不是 TTS**，网传「官方免费 API」出自 TaoToken 推广稿。**到期窗口**：12/7 @cursor 停用、12/8 Kimi for Science 与 Devin、12/11 GPT-5 全系与 o3/o3-pro、12/17 QBot 积分、12/20 Qoder 科研、12/28 Inception、12/31 七牛云 / TokenHub / Hy4 五折。）
> 规模：OpenRouter **468 模型 / 15 零价（真实可聊 11 个）**（12-02 为 465 / 13，真实可聊 9 个；新增两条均是 Flint，created 2026-12-02 21:54 UTC 与 23:07 UTC；15 个里 2 个 Lyria 音乐预览 + 1 个 `scaledown/toolcall:free` + 1 个 `openrouter/free` 路由别名不算聊天模型，`~flint-latest` 本身也是别名）；OpenCode Zen **108 模型 / 81 chat / 9 个双零 chat + 1 个 decision 零价**（与 12-02 完全一致）；llmperks **232 模型 / 304 免费端点 / 17 家**；freellm **516 模型 / 31 家**（与 12-02 同值，本站在线/免卡分项本期未单列）。
> 规模（历史对照）：llmperks 12-02 为 **226 / 297 / 17（标 16）/ 7 天 +28**；freellm 12-02 为 **517 / 31 / 294 在线 / 438 免卡**。两榜「新增」口径不同、窗口不同，不可相加。

## 一、速查表

| 提供方 | base_url | 免费额度 / 限流 | 值得用的模型 | 门槛 |
|---|---|---|---|---|
| Google AI Studio ⭐ | `https://generativelanguage.googleapis.com/v1beta/openai/` | **Gemini 4 Hydrogen 于 11/13 进入 freellm 免费 API 目录**；免费层 RPM / TPM / RPD **按模型、账号、项目动态显示，Hydrogen 具体数值未公开**；按项目而非按 Key 计限额，RPD 在**太平洋时间午夜**重置；账单付费价 $1.50 / $7.50 每百万输入/输出 token；**2026-12-01 起 Carbon / Argon 由 $2/$10 翻倍为 $4/$20**（缓存输入 $0.10 → $0.20；聚合侧 OpenRouter 当日 18:50 仍报 $2/$10，未同步，预算以 Google 官方为准）；**⚠️ 2026-11-19 核实：Gemini 4 Neon 不在免费层**，只在 Gemini API 付费层、AI Studio / Android Studio 付费层与 Pro·Ultra 订阅可用（$3 / $0.15 / $15） | `gemini-4-hydrogen`（1M、输出目录标 66K）、Gemini 3.8 Flash、Gemma 4（**Neon 需付费，勿列入免费清单**） | Google 账号，通常免卡；**部分项目需验证，地区与账号影响免费访问**；是否免费以 AI Studio 控制台显示为准，不能把 Gemini App 免费使用等同 API 无限免费 |
| **OptraCloud** 🆕 | `https://<你的子域>.optracloud.com/v1`（注册后分配，**无公共地址**，后端 vLLM） | **1.5 亿 output token 一次性到账**；输入 token **完全不计费**；免费层 **60 tok/s** 串行上限；上下文硬顶 128K；官方称无 RPM 上限、无日配额、无 429 | 免费层仅 **Qwen3.8-27B**（128K、图像输入）；付费层含 DeepSeek-R1 蒸馏、Qwen 3.5、Llama 3.1/3.3/4、Gemma 4、GLM-5.2、Kimi K2.6、gpt-oss-120b | 邮箱 + **手机号双验证**（强制）；**免卡、无试用倒计时**；邀请注册双方各再得 1.5 亿（需被邀者先跑满 10 万 token） |
| **蚂蚁百灵** 🆕 | `https://api.ant-ling.com/v1`（OpenAI 兼容；另有 Anthropic 兼容端点） | **Ling-3.2-flash 上线前两周限时免费**（11/06 上线，**按两周推算 11/20 到期；截至 11/21 仍未见官方续期或正式收费公告，按已到期处理**）；token 桶大小与 RPM/TPM 官方未公布；非流式超时 90 秒；免费期后按 $0.30/$0.90 每百万计费。**注意：OpenRouter 上的 `inclusionai/ling-3.2-flash:free` 端点仍在（11/21 核验，1M 上下文），它由聚合侧提供，不等于官方直连仍在限免** | Ling-3.2-flash（560B/25B、1M、图像+视频输入）、Ling-3.1-flash、Ling-3.0-flash、Ling-3.0-flash-VL（256K）、Ling-3.0-tiny、AntAngelMed、Ming-3.0-audio-flash | 手机号注册，**不绑卡**；API 控制台创建令牌；免费期结束后需自行确认计费开关 |
| Groq ⭐ | `https://api.groq.com/openai/v1` | **按模型计**：`openai/gpt-oss-120b`、`openai/gpt-oss-20b`、`qwen/qwen3.8-27b` 免费计划各 **30 RPM / 1,000 RPD / 8,000 TPM / 200,000 TPD**；以账号 Limits 页为准 | GPT-OSS、Qwen 系（低延迟） | 免卡；组织级限额，429 时按 Retry-After 重试；[官方限流](https://console.groq.com/docs/rate-limits) |
| NVIDIA NIM ⭐ | `https://integrate.api.nvidia.com/v1` | 40 RPM，无每日上限；`moonshotai/kimi-k3.1-pro` 在 freellm 11/24 快照标 **Verified、1.0M 上下文（输出 944K）、最高 40 RPM、周用量 113.3M token**——与 11/08 记录的「仅 playground、no API key will authorize it」直接冲突，**未用自己 key 实测前不要接入自动化**（见坑） | GLM-5.3-Flash（90 分 / 1M，周用量 130.4B）、Kimi K3.1 Pro（1M）、DeepSeek V4.1 Flash、MiniMax M3.1 Flash、Step 5 Preview | 需手机验证，免卡；免费额度按账号，以自己 key 打通一次为准 |
| OpenRouter ⭐ | `https://openrouter.ai/api/v1` | **未充值账号 20 RPM / 50 RPD**（每日 UTC 00:00 重置；2026-11-17 官方核）；充值达门槛后才升到 1,000 RPD，不计入本表免费口径；**2026-12-03 官方 API 直查：468 个模型、15 个零价**（12-02 为 465 / 13）；**新增两条均为 Flint 1.1**：`recursive/flint-v1.1:free`（created 2026-12-02 21:54 UTC）与 `~recursive/flint-latest:free`（12-02 23:07 UTC），**均由 Recursive 自己供、量化 bf16、262,144 上下文、最大输出 235,929、endpoint status 正常**——不是第三方中转；`flint-v1.1` 是 MoE 39.8B / 约 2.5B 激活、Apache 2.0、面向编码智能体，`supported_parameters` 含 `tools` / `reasoning` / `response_format` / `logprobs`；**15 个里 2 个 Lyria 音乐预览 + 1 个 `openrouter/free` 路由别名 + 1 个 `scaledown/toolcall:free`（只返回工具调用、永不生成文本）不计入聊天模型，`~flint-latest` 本身也是别名，真实可聊零价 11 个**（12-02 为 9 个）；**⚠️ 11/23 公告：已下架 3 家提供方、把 125 个端点移出零留存（ZDR）资格，未公布名单** | `baidu/ernie-5.5-flash-preview:free`、`recursive/flint-v1.1:free`、`liquid/lfm-3-1.7b:free`、`google/gemma-4-31b-it:free`、`nvidia/nemotron-3.5-super-vl:free` | 注册无需预充值可用免费档；**`ernie-5.5-flash-preview` 的 `:free` 版 ≠ 百度千帆同名付费端点**；**Ling 3.2 的 `:free` 端点已于 11/28 消失，勿再按旧清单接**；`scaledown/toolcall:free` 不能当聊天模型；[官方模型页](https://openrouter.ai/models?max_price=0) |
| OrcaRouter | `https://api.orcarouter.ai/v1` | 部分模型免费，限流未公开；免费 Hacker 档 0% 加价 | GLM-5.3-Flash、DeepSeek V4.1 Flash、Step 5 Preview | 免卡；免费清单轮换 |
| BazaarLink | `https://api.bazaarlink.ai/v1` | 10 RPM + 60 权重单位/天（有余额 20/120），2 并发 | Qwen3.7 Flash、Beam Free、Nemotron 3.5 Lightning、DeepSeek V4 Flash 0731 | 免卡；6 个免费模型轮换 |
| Aion Labs | `https://api.aionlabs.ai/v1` | 15 RPM / 20K TPM / 20K tokens 每天 | aion-3.5、aion-3.5-mini | 免卡 |
| Cloudflare Workers AI | `https://api.cloudflare.com/client/v4/accounts/{id}/ai/v1` | **10,000 Neurons/天，账号共享**（不是 10,000 请求）；模型资源消耗不同，具体请求数不固定 | Llama、Qwen 等免费计划可用模型；**`@cf/thinkingmachines/inkling-2-small` 与 GLM-5.3 / DeepSeek V4 等前沿模型在官方定价页明示要求 Workers Paid 或预付 AI Gateway credits，不属于免充值免费池** | 免费 Workers 计划免卡；10K Neurons 在 00:00 UTC 重置，超额请求失败；模型逐个看付费门槛（[官方定价](https://developers.cloudflare.com/workers-ai/platform/pricing/)） |
| Kilo Code | `https://kilocode.ai/api/openrouter` | 200 请求/小时 | Qwen3.8-27B、Ling 3.1 Flash（262K） | 免卡 |
| OVHcloud AI Endpoints | `https://oai.endpoints.kepler.ai.cloud.ovh.net/v1` | 匿名 2 RPM | Qwen3.8-27B（262K） | 免卡，可匿名 |
| Ollama Cloud | `https://ollama.com/v1` | 会话/周限额（未公开） | deepseek-v4-pro、minimax-m3 | 免卡 |
| Gonka Broker | `https://broker.gonka.ai/v1` | 约 100 万 token/月（共享池） | GLM-5.3-Flash（400K） | 免卡 |
| Hugging Face Inference | `https://router.huggingface.co/v1` | 每月 10 万 credits | 社区模型、开放权重 | 免卡 |
| Cohere | `https://api.cohere.ai/compatibility/v1` | 约 1,000 次/月，20 RPM | Command 系 | 免卡 |
| **Inception** ⛔ 服务终止 | `https://api.inceptionlabs.ai/v1` | **历史口径：注册送 1 亿 token**（mercury-3，扩散式 LLM，1,068 tok/s）。**官方服务终止日 2026-12-28**：Mercury API 与平台整体关闭，Zed 已确认基于 Mercury 的编辑预测 12/28 后停止且不再另签协议，Vercel 一个进行中的集成被直接关闭。英伟达据报以逾 5 亿美元收购，**未获双方正式确认**，价格、交割、权重归属与是否开源均不明确 | mercury-3 系列（**停止接入，勿用于任何工作流**） | 曾免卡，现已不适用；**额度有效期短于平台寿命，注册送额度类服务须先看存续理由** |
| Mistral | `https://api.mistral.ai/v1` | 免费层约 10 亿 token/月 | Mistral Large 4（API）、Ministral | 免卡，部分账号需手机 |
| SambaNova | `https://api.sambanova.ai/v1` | 永久免费层（限流） | Llama 系、开源权重 | 免卡 |
| Chutes.ai | `https://llm.chutes.ai/v1` | 永久免费层（限流） | 开源权重模型 | 免卡 |
| 阿里云百炼 🆕 | `https://dashscope.aliyuncs.com/compatible-mode/v1` | 每模型 100 万 token，70+ 模型，90 天 | Qwen3.8、Qwen3.8-Coder、GLM 系 | 未实名可用，额度用完即停；建议实名后开「用完即停」 |
| 百度千帆 🆕 | `https://qianfan.baidubce.com/v2`（模型端点 OpenAI 兼容） | 搜索接口每月免费 **1,500 次**（按天发放），优先抵扣免费资源 | deepseek-v4-flash / v4-pro、ERNIE 系 | 百度账号；**搜索端点 `/v2/ai_search/web_search` 是专用协议，非 OpenAI 兼容**，接 Claude Code 需自写适配层 |
| 火山方舟 🆕 | `https://ark.cn-beijing.volces.com/api/v3` | 豆包 Seed 实名后每日 200 万 token / 模型 | doubao-seed 系列、Seedance | 实名认证；模型名须带 `doubao/` 前缀，否则调用失败 |
| 魔芋 AI 🆕 | `https://www.moyu.info/v1` | 双十一新客 2,000 万 / 回归 5,000 万 / 企业 1 亿；签到+邀请最高 2.7 亿 | 多模型聚合，含 DeepSeek、Qwen、GLM 系 | 实名；base_url 结尾是 `/v1`，不是 `/v1/chat/completions` |
| Agnes AI ⚠️ | `https://apihub.agnes-ai.com/v1` | 第三方目录列 **文本/图像 30 RPM，视频 2 RPM**，同账号共享；**官方 TokenPlan 文档只写动态限流，未公布免费档日/月额度与耗尽行为** | `agnes-2.0-flash`、`agnes-1.5-flash`（256K）；两款图像模型、一款视频模型 | freellm 标免卡免手机、5 模型在线；**官方未独立确认免卡与具体免费额度**，原在册条目降级为待核；勿将 TokenPlan 订阅积分当免费额度 |
| 硅基流动 | `https://api.siliconflow.cn/v1` | 新用户 2,000 万 token；9B 以下永久免费 | Qwen3.8、GLM 系 | 国内手机号 |
| 魔搭 ModelScope | `https://api-inference.modelscope.cn/v1` | 每日免费调用 | Qwen、GLM、开源权重 | 国内手机号 |
| 智谱 BigModel | `https://open.bigmodel.cn/api/paas/v4` | GLM-5.3-Flash 免费额度；GLM-4-Flash / 4.7-Flash 输入输出全免费 | GLM-5.3-Flash、GLM-5.3-Highspeed | 国内手机号 |
| 讯飞星火 | `https://spark-api-open.xf-yun.com/v1` | 新用户 10 亿 token / 31 天 | 星火 X2.6-4B、Spark Lite（长期免费） | 实名；领取时取消「用完继续计费」 |
| 商汤 SenseNova 🆕 | `https://token.sensenova.cn/v1`（OpenAI 兼容；亦可 `api.sensenova.cn/compatible-mode/v2`） | Token Plan 积分池；6.8 Flash 正式版 11/2 起开放体验 | sensenova-6.8-flash、sensenova-6.8-flash-lite、U1 Fast | 手机号验证；密钥 `sk-` 开头；控制台创建 |
| 公安部三所 Token 平台 🆕 | 统一入口（需申请审核） | 前 100 名通过审核者 **千万免费 Token**；10 个工作日内开通 | 多款国产大模型（统一接入） | 非普通聚合站，以安全治理为核心：智盾防护 + TEE 隐私计算 + Token 审计；建议企业邮箱填报 |
| 腾讯混元 🆕 | `https://api.hunyuan.cloud.tencent.com/v1` | `hunyuan-lite` 对开发者长期免费；Hy4 于 11/04–11/15 的客户端每日赠额**已到期、非 API 免费额度**；**11/16 发布 Hy4 flash 为付费 API**，目录价输入 ¥0.5/输出 ¥2/缓存输入 ¥0.02 每百万，TokenHub 5 折到 11/30 12:00（折扣≠免费） | Hy4 flash（224B 总/12B 激活、1M）、Hy4、hunyuan-lite | 腾讯云账号 + 实名；默认 5 并发；[腾讯官方介绍](https://adp.tencent.com/zh/blog/tencent-hy4-flash-on-adp) |
| 七牛云 Conatus | `https://api.qnaigc.com/v1` | **实名且不充值：每日 1 亿 token**（输入+输出+缓存输入合计；北京时间 00:00 重置、不结转、同账号全部 Key 共享）；**活动已延期：官方页结束时间改为 2026-12-31 23:59（原 11/30）**；用尽/结束直接拒绝，不扣余额，结束后不会自动转付费 | `qiniu/conatus-free`（匿名融合模型，1M 上下文 / 128K 输出，兼容 OpenAI Chat Completions 与 Anthropic Messages） | 必须实名；**无需信用卡、无需充值可获 1 亿/日**；单笔充值**大于 ¥100** 才升至 10 亿/日，这档不符合本速查表「无须充值」筛选条件 |
| OpenCode Zen | `https://opencode.ai/zen/v1`（新路径 `https://opencode.ai/inference/v1` 亦可用） | 限时免费，**2026-12-03 直查 `/zen/v1/models`：108 个模型、81 个 chat，其中 `cost.text.input.price` 与 `output.price` 同时为 0 的 chat 模型 9 个，另有非 chat 的 `jev-1.13-free` 1 个（宽口径 10 个；与 12-02 完全一致，无上架无下架）**（若把「仅输出免费」的判断/嵌入类算入为 27 个、宽口径 chat 15 个；**数字随口径变化，不是上架/下架**），全部标 limited time、**未公布任何 RPM/TPM**；**`seaglass-alpha-free` 仍在（11/26 上架、隐身推理、1M / 131K 输出、effort 到 max、工具调用与结构化输出均支持、三缺）**；**11/26 起 `tidepool-alpha-free`、`LongCat 2.5 Free`、`inkling-2-small-free`、`qwen4-max-free` 已从目录整体消失（不是降到付费），截至 12/03 未回归**；更早下架：`GLM-5.3-Flash Free`（弃用日 2026-11-18）、`MiniMax M3.1 Flash Free`（11/17）、`Crouton Alpha Free`（11/09）、`Pulse Alpha Free`（11/06） | **`seaglass-alpha-free`**（1M / 131K）、**Hy4 flash Free**（11/16 上架、1M / 65K、零留存）、DeepSeek V4.1 Flash Free（零留存）、MiMo-V2.6-Flash Free、Nemotron 3.5 Lightning / 3.5 Super VL、Iceman Free、Beam Free、Flint 40B Free、Jev 1.13 Free、big-pickle | 免卡；**免费层仅限 OpenCode 客户端**（`OPENCODE_DISABLE_FREE_MODELS=1` 可隐藏），第三方客户端只能用付费模型或 Go 订阅；地区限制：`beam-free` 屏蔽中国（含港澳）及白俄/柬埔寨/古巴/伊朗/朝鲜/俄罗斯等；数据政策分层：**`seaglass-alpha-free` 与已下架的 `tidepool` 同为三缺（无厂商、无许可证、无数据政策声明），禁止投私有仓库与业务数据**，DeepSeek / Hy4 为零留存，Iceman / Flint 明确保留并可能用于训练；**目录条目会整体消失，接生产必须准备付费 fallback** |
| 腾讯云 TokenHub 🆕 | `https://tokenhub.tencentmaas.com/v1` | **每个模型独立 100 万 token，有效期 1 年**（领取日起算）；活动到 12/31；每账号每模型限领一次 | DeepSeek-V4.1-Flash-1017、Kimi K3.1 Pro、GLM-5.3-Flash、MiniMax-M3.1-Flash、MiMo-V2.6-Pro、Hy4 Preview；另含 YT-VITA / HY-Vision-2.0 各 100 万、10 项 3D 工具各 100 积分 | 腾讯云实名；**不绑卡**；不开后付费则额度用完自动停 |
| **IteraCompute Auto** ⛔ 免充值档已到期 | `https://api.iteracompute.com/v1` | **原免充值档：3,000 万 token/月**，输入+推理+输出合计；每月 1 日 00:00 UTC 重置、不结转；每账号仅 1 个排队/运行请求，128K 上下文、输出最多 8,192 token；耗尽返回 429。**官方截止时间 2026-11-24 00:00 太平洋时间（北京 16:00）已过；截至 11/25 18:40 仍未见延期公告** | `Auto` 自动路由 Qwen3.8-27B / DeepSeek V4.1 等，模型/精度不固定 | 邮箱验证或 Google 登录，免卡；**新用户按现行条款为准，勿按旧额度做预算**；共享闲置容量无 SLA |
| **Inferbase** 🆕 | `https://api.inferbase.ai/v1` | **5,000 请求/月**（平台层）+ 合资格托管模型 **100 请求/天、每天 $0.50 推理额、组织级 10 RPM**；每个 key 平台上限 **60 RPM**；每次最多 8,192 输入 / 1,024 输出 token；只覆盖输出单价≤$2/M 的模型；超出暂停或须付费 | 托管聊天/embedding/rerank 合资格模型 | **免卡免充值**；自带上游 key 不等于模型免费；[官方定价](https://inferbase.ai/pricing) |
| **FreeTheAI ⛔ 新用户免费层关闭** | `https://api.freetheai.org/v1` | **官方 FAQ：2026-11-10 起对大多数账号关闭免费层**；仅保留资格的老账号可在 Free usage 页面核实，且仍需每日签到；**新注册无充值不应期待可调用**；原「50 请求/天、27 个 Free 模型」属于历史口径，不再作为新用户推荐 | 当前官网为按 token 从加密货币钱包扣费的模型市场；模型 ID 以当前 Models 页为准，不能沿用旧 `fta/` 例子 | **已从「免充值可用」有效名单剔除**；原先的每日签到不等于新账号拥有免费资格；[官方 FAQ](https://freetheai.org/faq) |
| **AI Hub** ⚠️ | `api.aihub.dev` | 免费档 **150K tokens/月**、**5 req/min**、**1 个 API key**；**仅 Basic models**，免费档**不允许 overage**（超出即停，不自动扣费）；付费档 Starter $9/月起 | 宣称覆盖 GPT-5.5 / 5.4 / 5.3-Codex、Claude Opus 4.7 / Sonnet 4.6 / Haiku 4.5、Gemini 3.1 Pro / 3.5 Flash 等 30+ 款 | 注册即送，**免卡**；**同时兼容 OpenAI Chat Completions `/v1/chat/completions`、OpenAI Responses `/v1/responses`、Anthropic Messages `/v1/messages` 三种协议**；**⚠️ 未经 freellm / llmperks 任一榜单收录，交叉验证缺失，旗舰闭源模型免费供给的真实性与留存策略均未核实，仅供个人试用，勿投入业务数据** |
| **xKiro** 🆕 ⚠️ | `https://api.xkiro.com/v1`（OpenAI 兼容）；Claude Code 用 Anthropic 协议时填 `https://api.xkiro.com`（SDK 自己补 `/v1`） | **免费模型 500K tokens/天**，绑定 Telegram 验证后 **翻倍到 1M/天**；**并发档位 Low**（官方未公布具体 RPM / 重置时刻） | 官网称 **26 个免费模型**（另称共 69 个模型）；覆盖 Mistral、Cohere、SenseNova 6.8 Flash-Lite 等，含带视觉型号；另提供 `/v1/images/generations`、`/v1/audio/speech`（145 音色）、`/v1/search`、`/mcp/web` | 邮箱注册，**免信用卡**（官网多处写 "no credit card · cancel anytime"）；**免卡但必须过 Telegram 验证才能拿满额度**；⚠️ **未被 freellm / llmperks 收录，交叉验证缺失；免费模型具体名单与限额未在官网写明，勿投业务数据** |
| **AnyAPI** 🆕 ⚠️ | `https://api.anyapi.ai/v1` | **免费层 100K ANY Token/天**；用户数不限；官网注明 **"Limited API calls"**（未公布具体次数与重置时刻） | 免费层**只能用标了 free 的模型**；总库 400+ 模型（GPT-5.5 / Claude Opus 4.8 / Gemini 3.1 Pro 等），**付费档才解锁全部 400+** | 注册即用，**免信用卡**；提供 Python SDK / AnyCLI / AnyChat；⚠️ **未被 freellm / llmperks 收录；免费层实际可用模型数未在定价页列出** |
| **Routeway** 🆕 ⚠️ | `https://api.routeway.ai/v1` | **`:free` 模型 5 RPM + 200 RPD**，**UTC 零点重置**（北京时间 08:00）；超出返回 429；付费档不限 API 层限流 | 统一网关共 **200+ 模型**（GPT-5.5 / Claude Opus 4.8 / Kimi K2.7 / DeepSeek V4 / Grok 4 / Gemini 3.1 Pro 等）；免费模型 ID 以 `:free` 结尾（如 `deepseek-r1:free`） | 注册即用；**免卡政策需注册时自查付款页**；⚠️ **未被 freellm / llmperks 收录；免费模型实际清单未在文档中列出** |
| FreeLLMAPI 🆕 | 自托管，默认 `http://localhost:3000/v1` | **34 家提供方 / 635 端点 / 474 模型家族 / 约 74 亿 token 月容量（理论上限）**；六种路由策略，Thompson 采样评可靠性；三级错误分类故障转移 | 覆盖各家免费池，含 LiteLLM / OpenRouter 同类能力 | Docker 一条命令或 npm；MIT；**必须自备 34 家上游密钥**；官方定位"个人实验，不面向生产" |

## 二、当前免费池里的高分模型（freellm 首页快照 2026-12-01 / llmperks 12-03 实时）

> **12/01 首页快照（freellm checked 2026-11-30，catalog 未刷新到 12/01）**：`Gemini 4 Hydrogen` **92 分 / 1.0M / 输出 66K**；`moonshotai/kimi-k3.1-pro`（NVIDIA NIM）**89 分 / 1.0M / 输出 944K / 40 RPM**；`z-ai/glm-5.3-flash`（NVIDIA NIM）**88 分 / 1.0M / 输出 131K / 40 RPM**；`Gemini 3.8 Flash` **84 分 / 1.0M / 输出 65K**。与 11-30 相比，Kimi 90→89、GLM 89→88，属首页重算，不是模型变化。下表为 11/23 口径，未逐行重刷，引用具体分数前以首页当日为准。**12/02 复核：四榜数字已更新，但首页高分表未重新排序——今天没有新模型进高分榜。**


| 模型 | 提供方 | 评分 | 上下文 | 限流 | 周用量 |
|---|---|---|---|---|---|
| **Gemini 4 Hydrogen**（11/13 进免费目录） | Google AI Studio | **91（freellm 目录分）** | **1.0M（目录标输出 66K）** | **按模型与账号变化，Hydrogen 固定 RPM/RPD/TPM 未公布** | — |
| z-ai/glm-5.3-flash | NVIDIA NIM | 90 | 1.0M（输出 131K） | 40 RPM | **130.4B**（11/23 首页快照；11/14 为 58.2B） |
| DeepSeek-V4-Flash-0731 | LLM7.io（⚠️ 黑名单，见坑） | 84 | 400K（输出 131K） | 60 RPM / 250 req/h | — |
| Gemini 3.8 Flash | Google AI Studio | 83 | 1.0M（输出 65K） | 按模型限额 | — |
| zai-org/GLM-5.3-Flash | Gonka Broker | 83 | 400K（输出 16K） | 约 100 万 token/月 | — |
| GLM-5.3-Flash | LLM7.io（⚠️ 黑名单，见坑） | 82 | 1.0M（输出 131K） | 免费档 10 万 token/天 | — |
| qwen/qwen3.8-27b | Groq | 82 | 131K（输出 16K） | **30 RPM / 1,000 RPD / 8,000 TPM / 200,000 TPD**（11/12 补全） | — |
| Gemini 3.7 Flash | Google AI Studio | 82 | 1.0M（输出 65K） | 按模型限额 | — |
| agnes-2.0-flash | Agnes AI | 83 | 256K（输出 64K） | 30 RPM | — |
| Qwen/Qwen3.8-Flash-Next | 魔搭 ModelScope | 83 | 8K（输出 4K） | 每日免费调用 | — |
| Qwen3.8-27B | OVHcloud | 81 | 262K（输出 131K） | 2 RPM（匿名） | — |
| deepseek-v4.1-flash | NVIDIA NIM | — | 1.0M | 40 RPM | — |
| deepseek-v4-pro | Ollama Cloud | — | 1.0M | 会话/周限额 | — |
| minimax-m3.1-flash | NVIDIA NIM | — | 1.0M / 524K 输出 | 40 RPM | — |
| step-5-preview | NVIDIA NIM | — | 1.0M（输出 64K） | 40 RPM | — |
| **Inkling 2 Small (free)** | OpenRouter | **82（11/13 目录分）** | **1.0M（输出 131K）** | **200 req/day**（免费层） | **506.9B**（11/12 为 320.2B；目录周窗口滚动） |
| `@cf/thinkingmachines/inkling-2-small`（11/13 收录，**11/15 纠正为付费门槛**） | Cloudflare Workers AI | 45（freellm 目录分，**不同托管口径**） | **8K** | 10K Neurons/日，账号共享 | **官方定价页明示需 Workers Paid 或预付 AI Gateway credits，不属免充值免费池；此前「免费托管」表述作废** |
| **ERNIE-5.5-Flash-Preview** 🆕 | OpenRouter `:free` | — | **1.0M** | 按次限流、不扣费 | — |
| **LongCat 2.5** ⛔ 已下架 | OpenCode Zen | — | **1.0M** | **未公布** | — |
| **Ling 3.2 Flash (free)**（11/17 确认上架，11/13 已发布） | OpenRouter | — | **1.0M** | **账号总限 20 RPM / 50 RPD（未充值）** | 仅 Ant Digital 单上游；不保证持续供应 |
| **Hy4 flash Free**（11/17 确认 Zen 模型目录） | OpenCode Zen | — | 以控制台为准 | **未公布；限时、仅 OpenCode 客户端** | 非通用免费 API |

> **11/13 变动**：Hydrogen 模型 11/12 正式发布、11/13 才被 freellm 标为免费 API；Cloudflare 的 Inkling 是同一旧权重的**新托管端点**，且只有 8K 上下文。ERNIE-5.5-Flash-Preview 与 LongCat 2.5 属上期新增，继续保留但**不是今日新发布**。评分列是 freellm 的目录分，下面 llmperks 的 AA Index 为另一指标，**不可直接比较**。

### llmperks 11/13 分类第一（AA Index 口径）

- 综合：GLM 5.3（44.8，1M，开放权重，Together AI）
- 编程：GLM 5.3 Flash（41.8，1M，4 家提供方）
- Agent：Step 5 Preview（43.7，1M，支持工具调用，2 家）
- 视觉：Gemini 3.8 Flash（40.9，1M，GPQA 95%）
- 长上下文：Llama 4 Scout（**8.1**，10.5M，3 家，11/12 补评分）
- 快速且强：DeepSeek V4.1 Flash（39.5，1M，4 家提供方）

> **11/13 续核口径**：freellm 11/13 将 Gemini 4 Hydrogen 列入 Google AI Studio 免费 API，并把 Cloudflare 托管的 Inkling 2 Small 标记为今日新条目；前者是**新模型进入目录**，后者是**旧权重增加新端点**。llmperks 目前 262/356、近 7 天 +26；它没有提供 Hydrogen 的固定免费 RPM/RPD/TPM。**以下为上期 11/12 的历史对照，非今天的新发现**：
>
> **11 月新增免费模型 · 两榜口径已分叉（11/12 核实）**：**freellm 口径仍是 3 条**——**LFM3-1.7B**（OpenRouter，11/06）、**Inkling 2 Small**（OpenRouter，11/05）、**Crouton Alpha**（OpenRouter，11/03），全部为 OpenRouter 挂载；首页标注的 "Latest update 2026-11-12" 是**检查日期**而非新增日期，**11/07–11/12 freellm 侧无新模型进池**。**llmperks 口径的「本周新增」已含 10 条**，可交叉验证的只有 **ERNIE-5.5-Flash-Preview**（OpenRouter `:free`，11/11 发布、11/12 进池）、**LongCat 2.5**（OpenCode Zen，单源、配额未公布）、**Inkling 2 Small**（OpenRouter + OpenCode Zen）三条，其余 8 条由 **UnoRouter 单源**提供（已判不可信）。**两组数字不可相加**，更不代表「今日新增 5 个模型」——这是两个站不同收录时点与统计口径的结果。

> **截至 11/13 的更正**：11/12 的「本周新增 10 条、8 条 UnoRouter」只作为当时历史快照；今日 llmperks 首页仅公布「近 7 天 +26」，本次没有逐条重算 UnoRouter 占比，不应继续把 8/10 写作今日实时比例。以下保留 11/12 原始观察作历史参考。
>
> **榜单口径警告（11/12 历史快照）**：llmperks 11/12「本周新增」10 条里 **8 条由 UnoRouter 单源提供**（Nemotron SEA-LION V4.8 120B、Syn Pro、GLM 4 1v Thinking Flash、Mindshub Air、Claude Haiku 4.5、Solar Pro4、Solar Mini4 等）；前十名中 UnoRouter 条目仍高频出现（GLM 5.3 Flash、DeepSeek V4.1 Flash、Step 5 Preview、GLM 5.3 Flash Thinking、Gemini 3.6 Flash、MiniMax M3 等）。该站页面混入占位数据，base_url / 限流 / 绑卡政策均未公开，**已判定不可信**。**榜单收录 ≠ 可用性背书**：上表第一组只保留可交叉验证的提供方，本周真实可确认的新增只有三条；官方直连免费端点仍只有 **Gemini 3.8 Flash** 一例。

> **11/11 新增三站仍全部不在榜单内（11/12 复核）**：xKiro / AnyAPI / Routeway 在 freellm 的 `/models/?q=` 搜索与 `/providers/` 路径下**仍为零命中**（404），llmperks 也未收录；三家额度数字均来自各自官网定价页或官方文档，属**「官方自述、第三方未验证」**，与 AI Hub 同级处理。另：**TaoToken 不入主表**——11/12 推广稿把「Gemini 2.5 Pro 免费层」「注册送额度」与第三方中转混写，未给公开 base_url、模型清单与限流，且与 Google AI Studio 官方免费额度不是同一通道；本期只记入「坑与边界」。

## 三、签到 / 赠额（含 API 新客赠额与产品积分，2026-12-03）

| 服务 | 怎么拿 | 额度 | 注意 |
|---|---|---|---|
| **Kimi for Science** 🆕 | 官方申请页在线提交（`kimi.com/news/kimi-for-science-program`），可多次提交、以最后一次为准 | **最高 ¥15 万 Kimi API 额度**（官方约合 $2 万 / 70 亿 token），按评审结果发放 | **申请制，不是注册即得**；首期面向自然科学、工程学及交叉学科科研人员，**12/8 截止**；另含技术支持、新模型优先体验；额度是上限，不是承诺 |
| **Qoder QBot 1000 点** 🆕 | Qoder 订阅用户在活动页领取（**12/2 10:00–12/17 23:59**） | **1000 点 QBot 专属积分**，一次性 | **只对个人版 / 团队版 / 企业版付费订阅开放**，不是免充值额度；**只能抵 QBot 自己执行的任务**，委派到 Qoder 客户端或 Cloud Agents 的不扣它，用完后改扣账号内其他 Credits；企业版「QBot 默认开关」两处官方文档说法冲突，以管理员后台为准 |
| **Qoder 科研支持计划** 🆕 | 学校/科研机构邮箱注册 Qoder 国际版 → 提交申请 → 审核通过 | **20,000 顶级模型积分**（一次性） | 限在读硕士、博士、博士后及高校教职/科研机构研究人员；**申请截至 12/20**；是**客户端/Web 积分，不是 API 额度**，不能写进 base_url 清单；与 HungerG 免费活动是两件事 |
| **PolyAI 新账号券** ⛔ 已截止 | 注册即生成 API Key | **$100 免费额度**（注册截止由 11/19 延至 **12/1**，已结束） | 仅 **Dialog-RSN-1 语音模型**，做语音助手/电话客服；**不是通用 chat**，不属 OpenAI 兼容文本池；免充值但按语音用量计；新注册不再发放 |
| **超算互联网 11.11** 🆕 | 注册超算互联网账号 → 下载客户端 → 客户端「新人专享」入口领取 | **1 亿 Tokens**（首期默认 GLM-5.3-Flash，**实际发放型号可能调整**）；另有 **0.1 元秒杀** 5,000 万 token 量包（GLM-5.3-Flash / DeepSeek-V4.1-Flash-1017）到 11/14；**¥850 优惠券礼包**全用户可领 | **要实名**；客户端领取，每日限量；**⚠️ 用完扣现金余额**（不是用完即停）；活动到 **12/31**；TRAE 教育版新用户 ¥1 加油包（约 5,000 万 Tokens） |
| **百度千帆新客券** 🆕 | 活动页实名领取 | **20 元代金券**，官方写"全平台无门槛使用" | 要实名；到 **11/30**；**代金券 ≠ 免费额度**，属抵扣券 |
| **硅基流动实名券** 🆕 | 实名认证后领取 | **16 元代金券**，覆盖全平台模型（含 Pro 与高速模型） | 要实名；到 **12/31**；API / 批量推理 / 微调均可用 |
| **火山方舟新用户** 🆕 | 注册实名后领取 | **每个文本模型各 50 万 Token** | 仅在线推理；**不含图像、视频生成**；不含插件与存储 |
| **蚂蚁百灵新人/升级券** 🆕 | 注册或升级账户领取 | **20 元升级券**（新人券官方未单独写范围，以控制台为准）；另有每月 1 日 **10 元抵扣券** | 需绑定支付宝；**月中升级不补发** |
| **阿里云在读学生** 🆕 | 学生认证领取 | **300 元模型抵扣金**（百炼推理，Wan / HappyHorse / Omni 除外） | 仅在读学生；要实名；**每日限量**；超额按量收费；到 **2027/03/31** |
| **智谱 AutoClaw 双十一** 🆕 | 客户端内登录领取（国内版） | **5,000 万 Tokens** | 要实名；每账号一次；**11/09–11/15 窗口**；到截止自动下架 |
| **MiniMax Code 每日签到** 🆕 | 客户端每日签到 | **每天 400 积分**（覆盖平台支持的全部文本与多模态模型） | 限产品内使用；仅电脑端；另有 H3-Image 限时免费 10 张 |
| **TRAE 每日签到** 🆕 | 客户端每日签到 | **每天 100 积分**（国内版新用户 2,000；每月 500） | 限产品内使用；仅电脑端；Seed-Evolving 仅会员 |
| **WPS 灵犀签到** 🆕 | 客户端签到 | **100 智点/天，第 7 天起每天 200** | 限产品内使用；灵犀专业版体验版 |
| **AStudio 体验版** 🆕 | 每日登录领积分 | **每天 100 积分**（新用户 1,000） | 仅电脑端；Mac 需苹果芯片；内置 Spark / DeepSeek / GLM / Kimi / MiniMax 等 |
| **商汤小浣熊** 🆕 | 每日登录 | **每天 300 积分** | 限产品内使用；部分内置模型 |
| **腾讯 ima** 🆕 | 客户端每日签到 | **每天 50 算力** | 限产品内使用；内置 DeepSeek 等 |
| **DeepSeek Harness** 🆕 | 登录领取 | **6 元**（开放平台全部模型：deepseek-flash、deepseek-v4-pro） | 仅电脑端；**+86 手机号**；限量 |
| **xKiro** 🆕 | 邮箱注册 → 绑 Telegram 验证 → 后台取 key | **免费模型 500K tokens/天，Telegram 验证后 1M/天** | 免卡免充值；base_url `https://api.xkiro.com/v1`（Claude Code 用 Anthropic 协议填 `https://api.xkiro.com`）；官网称 26 个免费模型但**未列出具体名单**；并发档位 Low，**RPM 与重置时刻未公布** |
| **AnyAPI** 🆕 | 注册 → 后台取 key | **100K ANY Token/天**；付费档 $19.90/月起解锁全部 400+ 模型 | 免卡；base_url `https://api.anyapi.ai/v1`；免费层仅限标 free 的模型，官网未列具体名单；**"Limited API calls" 但未给数字** |
| **Routeway** 🆕 | 注册 → 后台取 key | **`:free` 模型 5 RPM / 200 RPD，UTC 零点重置** | base_url `https://api.routeway.ai/v1`；统一网关 200+ 模型；付费档不限 API 层限流；**免费模型清单文档未列出** |
| **蚂蚁百灵 Ling-3.2-flash** 🆕 | 手机号注册 → API 控制台创建令牌，直接调用 | **上线前两周限时免费**（约 11/06–11/20）；免费期后输入 $0.30 / 输出 $0.90 每百万 | 免卡；**token 桶与限流未公布**；官方历史惯例是「有额度会限流」，非不限量；权重未开源 |
| **FreeTheAI ⛔** | 仅此前保留免费资格的老账号，Free usage 页面确认后每日签到 | **11/10 起对大多数账号关闭免费层**；原 50 请求/天仅历史口径，新账号不适用 | **停止向免充值新用户推荐**；[官方 FAQ](https://freetheai.org/faq) |
| 智谱 AutoClaw | 客户端内领取，11 月第二周（11/02–11/08 23:59） | 国内 5,000 万 token（5,000 积分）/ 国际 4,000 万 | **已于 11/08 23:59 截止，已失效**；只限客户端内用，周结清零不能囤；每账号每期一次 |
| **腾讯云 TokenHub** | 注册 + 实名 + 开通 TokenHub，模型广场「新用户福利免费体验」一键勾选 | **每模型 100 万 token，有效期 1 年**；含 DeepSeek V4.1 Flash / Kimi K3.1 Pro / GLM-5.3-Flash / MiniMax-M3.1-Flash / MiMo-V2.6-Pro / Hy4 Preview | 活动到 **12/31**；不绑卡；不开后付费则用完即停；额度优先于后付费扣减 |
| 公安部三所 Token 平台 | 提交申请并通过审核 | **千万免费 Token** | 前 100 名；建议企业邮箱填报，10 个工作日内开通 |
| 智谱 ZCode 蹬蹬卡 | 新用户 / 周末 / 夜间 / 邀请，原活动页写到 11/13 | 历史口径：新用户 4,000 万；周末 3 亿；夜间 1 亿；被邀 4,000 万 | **今日到期；未核到官方续期公告，不把它作为 11/14 起可持续领取的额度**；以实际活动页为准 |
| 火山方舟 Kimi-K3.1-Pro | 抵扣系数五折 | 系数 7 → 3.5（约 0.7 元/百万） | **已于 11/09 截止，已失效** |
| 七牛云 Conatus | 实名后直接调用 `qiniu/conatus-free`，无须充值（**已延期至 12/31 23:59**） | **每日 1 亿 token**；北京时间 00:00 重置、不结转；输入、输出和缓存输入合并计量，账号下全部 Key 共享 | **免费档用尽/到期即拒绝，绝不扣余额；充值大于 ¥100 升 10 亿的档位不符合本表筛选条件**；来源：[官方活动页](https://www.qiniu.com/ai/free-models/conatus-2026) |
| 华为云码道 | 新户 + 邀友 | 4,000 积分；邀友上限 5 万 | 到 11/15 |
| 阿里云百炼 | 首次开通自动发放；双十一 11/01–11/30 | 累计 **7,000 万+ token / 90 天**（**华北 2 北京地域**，70+ 模型独立额度）；企业认证 1 亿+ | 未实名用完即停；务必开「额度用尽即停止调用」；Token Plan 仅北京地域可抵扣 |
| 腾讯混元 Hy4 / Hy3 | WorkBuddy / CodeBuddy 模型列表选 0.00x | **11/04–11/15 23:59 每日赠送免费额度**，订阅用户配额更高 | 桶空后转为消耗积分；Hy3 同期延到 11/15；**Token Plan 个人版 Hy4 积分价 11/04–11/17 限时 2.5 折（另有 11/18 口径，见下方冲突说明），按量 5 折到 12/31**（5 折≠免费） |
| 商汤 SenseNova | Token Plan 积分池 / Studio | 6.8 Flash 正式版 11/2 起开放体验 | Flash-Lite 消费返赠活动已于 10/27 下线 |
| 豆包 | 电脑版/办公版每日签到 | 每天 200，周一翻倍；30 天最多 8,800 | 额度 30 天有效；非付费用户不能用于视频生成与 Pro 模型 |
| 硅基流动 | 注册 + 验证 | 新用户 2,000 万 token；9B 以下永久免费 | 国内手机号 |
| 讯飞星火 | 注册 + 实名 | 10 亿 token，31 天有效 | 领取时取消「用完继续计费」 |
| 美团 LongCat | 注册 + 邀请码 | 1,000 万 token，最高 2,000 万 | 约 30 天有效 |
| 腾讯元器 | 新用户 | 10 万次/月调用 | 长期 |
| **Qoder HungerG** 🆕 | Qoder 桌面端 / IDE 个人版直接选模型，无需会员、无需积分 | **11/23–11/30 24:00 限时免费**：不扣 Credits、**不限每日次数**、思考强度最大档也不扣钱；1M 上下文 / 最大输出 65,536 / 支持图与视频输入；官方称不拿问答训练 | **CLI、JetBrains 插件、企业版不在免费范围**；到期后模型不下线、**直接转收费但未公布单价**；**11/30 已确认归属：阶跃星辰 Step 5 的早期测试版**（预热视频「HungerG, step into the light. Step 5 is coming.」，印奇称命名灵感来自《饥饿游戏》）；参数量与许可证均未公布；社区实测两极（Codeforces 3500 一次过，但月相/状态机类细节会错） |
| Qoder | 每日 10:00 登录 | 100 通用 Credits；Qwen3.8-Flash 系数 0 免费 | 结束时间未定 |
| **北大 Qoder 全校版** 🆕 | 全校师生身份认证后开通 | **每月 3,000 Credits，一整年 Qoder 编程智能体** | 11/7 报道；**当月使用率不足 1/3 即回收重分配**，别囤号 |
| **清华算力券 2.0** 🆕 | 身份认证 → 领取基础算力券 | 基础券即时到账；**未来三年 3,000 万专属支持**；租 GPU 与调 API 均可抵 | 配 7×24 技术顾问；400+ 门课接入 AI 教学 |
| **北邮新生算力包** 🆕 | 本硕新生入学自动配 | 裸算力 + 大模型 API + 专属虚拟服务器 | 覆盖近万名新生；校内直接开发智能体 |
| WorkBuddy 教育公益版 | 认证教师，每月 1 日 | 连续 12 个月每月补满 2,000 积分 | 到 11/14 |
| 微信小程序成长计划 | 申请 | 10 亿混元 token + 10 万张生图 | 6 个月有效，仅限小程序/云开发服务端 |
| 360 纳米 Work | 首批用户 | 1 亿 token | 企业办公智能体，非公开 API |

> **12/03 到期重排（按当日核实）**：**12/7** Grok Build 停用 `@cursor` 提及；**12/8** Kimi for Science 申请截止、Devin SWE-2.1 标准版免费窗口结束（仅 Desktop 与 CLI，Cloud 会话不在内）；**12/11** GPT-5 全系与 o3 / o3-pro 关停；**12/17 23:59** Qoder QBot 1000 点领取截止（12/2 10:00 起，仅付费订阅）；**12/20** Qoder 科研支持计划 20,000 积分申请截止；**12/28** Inception Mercury API 与平台终止；**12/31 23:59** 七牛云 Conatus、腾讯云 TokenHub 每模型 100 万 token、混元 Hy4 按量五折。已过期：IteraCompute 免充值档（11/24 16:00 北京时间）、Qwen4-Max-Preview（11/25 10:00）、TokenHub Hy4 flash 五折（11/30 12:00）、Qoder HungerG 免费窗口（11/30 24:00）。
>
> **11/30 到期重排（历史对照）**：**11/30 24:00** Qoder HungerG 免费窗口关闭并转收费（价格未公布）；**12/1 00:00** Gemini 4 Carbon 由 $2/$10 翻倍为 $4/$20；**12/8（太平洋时间）** Devin SWE-2.1 标准版免费窗口结束（**仅 Desktop 与 CLI，Cloud 会话不在内**），12/9 起转 $0.50/$2.50，2027/1/30 恢复 $2/$10；**12/31 23:59** 七牛云 Conatus（**已由 11/30 延期**）、腾讯云 TokenHub 每模型 100 万 token、混元 Hy4 按量五折到期。
>
> **11/21 到期重排（历史对照）**：**11/24 00:00 太平洋时间** IteraCompute 免充值档（3,000 万 token/月、1 并发、128K）截止，剩 3 天；**11/25 24:00（UTC+8）** Qwen4-Max `-preview` 模型标识下线（正式版已按量计费；预览期仅订阅制、禁止后端调用，**不是免费额度，只是接口改名**）；**11/30 23:59** 七牛云 Conatus 每日 1 亿 token 结束。再往后 **12/31** 腾讯云 TokenHub 每模型 100 万 token 与 Hy4 按量五折。以上均为「到期即停、不自动转付费」类型，但都没有等价替代。
>
> **11/13 当天处理**：ZCode 蹬蹬卡历史活动写今日到期，未核实续期，不计入次日可用；11/14 WorkBuddy 教育公益版及超算互联网 0.1 元秒杀、11/15 智谱 AutoClaw / 腾讯 Hy4-Hy3 客户端赠额 / 华为云码道仍需按各自页面核验。下面 11/12 的时间锚留作历史对照：
>
> **11/12 到期时间锚与口径冲突（历史对照）**：① **Hy4 TokenPlan 2.5 折到期日存在 11/17 与 11/18 两种口径**——活动页写 11/17、客户端文案写 11/18，**按较早的 11/17 保守执行**，且折扣是**付费积分价打折，不是免费额度**（按量 5 折同理）。② 本周密集到期项：**11/13 智谱 ZCode 蹬蹬卡**、**11/14 超算互联网 0.1 元秒杀 / WorkBuddy 教育公益版**、**11/15 智谱 AutoClaw 双十一 / 腾讯混元 Hy4、Hy3 每日赠额 / 华为云码道**；上表已按今日核实重排，逾期不再计入可用额度。③ **11/25 两项时间锚**：**Qwen4-Max 限时预览券 24:00 下线**、**文心 5.5 Flash 权重开源**——两者都**不是免费额度事件**：前者是仅订阅制、无公开 API 单价、不支持按量计费的限时预览，期间行为不变；后者是权重发布，与 API 调用额度无关。勿混入签到赠额统计。

> YC 2027 冬季批次（同期开放）：准时申请者 12 月 11 日前收到决定，录取即获投资并享 OpenAI / Anthropic / AWS 等 **1200 万美元以上免费额度**——独立开发者当期最实际的额度入口之一，但属投资换额度，非注册即得。

## 四、坑与边界

- **零价新增要查「谁在供」，别只看价格是 0（12/03 核验）**：Flint 1.1 的免费端点查 `/models/recursive/flint-v1.1:free/endpoints` 得到 provider 为 **Recursive**、量化 **bf16**、262,144 上下文、最大输出 235,929、status 正常——是厂商直供，比第三方中转可靠。但「厂商直供」也不等于「长期免费」：OpenRouter 上 `:free` 静默转付费、条目整体消失都有先例（Ling 3.2 Flash 11/28 即如此），接自动化必须准备付费 fallback。
- **QBot 的 1000 点不是免费额度（12/03 核验）**：活动条款写明只有**付费订阅**（个人/团队/企业版）可领，且只能抵 QBot 自身任务，委派出去的不扣它。把它当「免充值白嫖」是误读；企业版还有「默认开关」两处官方文档互相矛盾的问题，落地前先看管理员后台实际状态。
- **「Index-Translate 官方免费 API」是渠道商话术（12/03 核验）**：该说法出自 **TaoToken** 的博客，文中把自家 `https://taotoken.net/api` 写成「统一接入通道」，再冠以「官方免费 API」。B 站 Index LLM 官方页面只有 HF / ModelScope 权重、四个网页 Demo 与一个 QQ 群，**没有 base_url、没有额度、没有限流**。另外两个模型名常被误分类：**Index-Echo 是 S2ST（语音进、语音出，必须有源音频）**，**Index-Homura 是带音节长度控制的翻译模型（输出文本）**，都不是 TTS。
- **开放权重 ≠ 开源模型，开源模型 ≠ 可商用（延续 11/27、12/02 口径）**：Ergo 是自定义许可证；Ming-3.0-tts 需逐项核对许可证与第三方组件；Flint 1.1 是 **Apache 2.0**（可商用，这是它相对前两者的优势）。看到「开源」先找 LICENSE 文件，再看训练数据与代码是否同放。
- **Inception 停运：免费额度可以比公司活得短（11/27 核验）**：Mercury API 与平台官方服务终止日 **2026-12-28**，Zed 已在代码仓库确认基于 Mercury 的编辑预测 12/28 后彻底停止、不再另签协议，Vercel 一个推进中的集成被直接关闭。**英伟达逾 5 亿美元收购仅为报道、未官宣**，价格与权重归属不明。教训：判断免费源先看它有没有明确商业存续理由，「注册送 1 亿 token」不构成任何可用性承诺。
- **AxForge 的 card check 就是「需要信用卡」（11/27 核验）**：官方定价页原文「3M free serverless tokens every 30 days, **after a card check** (nothing charged)」。即便不扣款、$0 验证，也必须提交卡信息，按本表「无须信用卡」标准判定**不合格**。额度本身可观（每 30 天 300 万 token，覆盖 Qwen3.8-27B / GLM-5.3-Flash / MiMo-V2.6-Flash，可接 Claude Code / Codex / Cline / OpenCode），需要卡的可以自用，但别写进「免卡清单」。
- **llmperks 的 provider 数字自相矛盾（11/27 直查）**：首页同时出现「**17 / 16 providers online**」，即 17 家在列、16 家标在线。本表按双写处理，不做取整；它的「7 天新增 22」是索引换血（旧条目清退 + 新端点收录），**不等于新增 22 家可注册服务**。今日 224 模型 / 300 端点较 11/26 的 208 / 284 明显反弹，属结构变化。
- **freellm.space 已连续 4 日不可达（11/27）**：`dig` 无解析、`curl` 返回 HTTP 000 / exit 6，不是改版、不是登录墙。其首页数字最后一次有效快照为 **checked 2026-11-24（512+/31/230/433+）**，任何「今日新增」都不可引用；两榜快照必须注明检查日期与不可达状态。

- **ZDR 不是「不泄露」，只是一句承诺（11/22 核验）**：Dragos 在 7–11 月投放约 200 万条带金丝雀的提示词，发现发往某中国实验室模型、标记为「不收集数据」或 ZDR 的请求里，约 **三分之二** 仍被抓取秘密 URL；一条发给带 ZDR 标记的美国提供方的提示词，**24 天后**被贴进飞书频道，2 分钟内被北京、上海 6 台设备打开。OpenRouter 11/22 更直接：基于调查**下架 3 家提供方、把 125 个端点移出 ZDR 资格**，且不公布名单、恢复需提供方给出保证。含义：把 ZDR 写进合规文档是错的，它只代表对方声称不存；免费/低价端点尤其要按「会被留存、会被转发」评估。
- **AI 编码代理正在成为凭证泄露的源头（11/22 核验）**：Together 的 6–7 月提示词样本泄露，源头是开发公开仓库 <code>xorl</code> 时**一个 AI 编码代理把私有 Hugging Face 仓库的凭证提交进了公开 GitHub 仓库**；自动扫描发现并回滚，但暴露窗口内凭证已被拿走，攻击者用它在私有仓库里下载样本、再翻找其他服务凭证并逐个验证（其中 5 个命中 Dragos 金丝雀）。整改包括短时/受限凭证、PR 扫凭证、新账号默认 ZDR、更新 AI agent 使用流程。给 agent 开 <code>git push</code>、<code>.env</code> 读取、包发布权限前，先假设它会把密钥写进公开历史。
- **免费/低价端点是最容易被「加料」的一环（11/22 核验）**：Dragos 在约 2,000 条路由里发现数百条含无法识别的系统，少数把回连请求发给完全不在广告路径上的公司；一个转售商在每条提示词里**悄悄追加约 1,000 个隐藏 token**，另一个通过共享消费者订阅抓取数据；低价来源包括汇聚到不限量套餐、创业额度，甚至用盗来的 AWS 凭证计费。结论不是「别用免费」，而是**别在免费端点上跑私有代码、客户数据与训练流水线**；敏感任务只走自托管或直连一线提供方。
- **免费池连续第五天净减，别把「免费模型变多」当趋势（11/22 直查）**：OpenRouter **476 / 14**（零价连续 9 天无新增，最近上架仍是 11/13）；OpenCode Zen **12 → 11**（<code>big-pickle-free</code> 11/22 消失）；llmperks **220/289 → 216/289**。三条同时下降时，正确解读是**限时条目在到期退出、上游在收缩免费供给**，而不是「目录变干净了」。要做长期项目，按「随时消失」设计降级路径。
- **Qwen4-Max 预览版 11/25 24:00（UTC+8）下线，且它从来不是免费 API（11/21 复核）**：<code>qwen4-max-preview</code> 模型标识届时直接失效，正式版 <code>qwen4-max</code> 于 11/16 上线、按量计费。预览期只支持订阅制 Token Plan，个人版条款**限定交互式使用，禁止后端调用与自动化脚本**。两件事要分开：**下线不是额度到期，是接口改名 + 计费路径切换**；拿它跑服务的，11/25 之后会直接报错。
- **Inkling 2 Mini 是 open weights，但官方没写许可证名（11/21）**：Thinking Machines 的发布页只写「open weights」，没有出现 Apache 2.0；中文二手报道称 Apache 2.0、1M 上下文，官方页面均未明写。**权重可下载 ≠ 可商用**，落地前以 Hugging Face 模型卡的 LICENSE 字段为准，别把媒体报道当授权依据。
- **OpenAI 新政策今日（11/20）生效：中转站从「灰色」变成「需持牌」（11/20 官方原文核验）**：OpenAI 使用政策页面标注「Effective: November 20, 2026」，两处直接命中本表生态——① **训练条款**：不得用 OpenAI 模型或其输出「生成、准备、筛选、提供」训练材料/信号给替代或竞争模型，含训练数据、任务、rubric、RL 环境、标注、打分、排序、偏好与纠错，**且不论自己训、替别人训、还是通过第三方代办**；② **访问中介条款**：「若你运营模型访问中介平台或其他让第三方直接访问 OpenAI 模型的服务，必须获得我们的事前审核与批准」，仅当应用内集成 OpenAI 用于自身功能时不适用。含义很直接：**Routeway / AnyAPI / AI Hub / xKiro / UnoRouter 这类以「统一网关 + 转售 GPT 系模型」为卖点的站，合规地位取决于是否拿到批准，而不取决于它写没写「free」**；用它们的 API 做数据标注、蒸馏、评测集生成，风险落在使用者自己头上。个人试用可以，别把训练流水线接在这种端点上。
- **llmperks 今日两个 `New` 仍然都拿不到 key（11/20 复核）**：`Kimi K3.1 Pro` 挂 **NVIDIA Build**——该页是 Free Endpoint 但明写无任何 API key 可授权，只能 playground 手点；`Qwen4 Max` 挂 **Nous Portal**——该站无公开 base_url、未声明 OpenAI 兼容、按 credit 预付费。llmperks 本周新增 21 条，可程序化调用的官方直连免费端点**仍然只有 Google 一侧**。规则不变：官方控制台能建 key + 公开 base_url + 有限流文档，三条同时成立才算「可用」。
- **Ling-3.2-flash 两周限免按上线日推算今日到期，官方未发续期公告（11/20）**：11/06 发布口径是「前两周限时免费」，AIHOT 另一处写 11/18，官方活动页始终只写「两周」。**截至今日未见延期、也未见正式收费公告**，因此按「已到期、转 $0.30/$0.90」执行；继续白嫖前先在百灵控制台确认计费状态，别让脚本在无提示的情况下开始扣费。

- **`*-alpha-free` 这类 stealth 模型是「三缺」条目（11/19 新增）**：OpenCode Zen 的 `tidepool-alpha-free`（以及此前的 Ox Alpha、Pulse Alpha）只给模型描述，没有厂商、没有许可证、没有数据留存/训练政策。能力可能接近前沿，但一旦把私有仓库、客户数据或密钥喂进去，**没有任何可追责主体**。规则：匿名模型只用来跑公开代码、格式转换、样板生成，禁止接触业务数据。
- **「出现在免费目录」≠「你能拿到 key 调」（11/19 复核，旧坑重申）**：llmperks 把 Kimi K3.1 Pro 标为 New（NVIDIA Build / UnoRouter），但 NVIDIA 页面是 Free Endpoint 且明写「no API key will authorize it」，只能 playground 手点；UnoRouter 属黑名单。同批 Qwen 3.5 Plus 由 UnoRouter 单源，Qwen4 Max 挂 Nous Portal。**判断一个免费模型是否可用，只认「官方控制台能创建 key + 有公开 base_url + 有限流文档」三条同时成立。**
- **freellm 的「每日更新」已实际停摆（11/19）**：首页仍写 534+ / 31 / 254 实测 / 454+ 免卡，但 checked 日期停在 **2026-11-14**，连续 5 天未刷新。它的「Latest update」是**检查日期**，不是新增日期；再往前 11/08–11/10 也出现过三天同值。引用前先看页面上的 checked 时间，别把它的快照当今日供给。

- **FreeTheAI 免费层已经关闭大多数新用户（11/16 官方 FAQ 核验）**：11/10 起绝大多数账号只可从钱包按量付费；每日签到只对保留资格的老账号有效。主表和签到表旧的「50 请求/天」均已标历史口径，不应继续推荐为新用户免充值 API。**在册主表 43 行仅为历史台账，并非 43 家当前都符合筛选条件。**
- **Groq 免费档要逐模型核额（11/16 官方文档核验）**：GPT-OSS 120B/20B 和 Qwen3.8-27B 为 30 RPM、1,000 RPD、8,000 TPM、200,000 TPD，不是笼统「14,400 RPD」；组织级计额，以 Limits 页面为准。

- **Gemini 4 Hydrogen 免费目录入选 ≠ 官方公布固定免费 API 配额（11/13 核验）**：Google 官方发布页说 AI Studio 所有层级可用、Gemini App 全体用户可用；[Google 限流文档](https://ai.google.dev/gemini-api/docs/rate-limits)对普通模型要求登录 [AI Studio 项目限流页](https://aistudio.google.com/rate-limit)查看实际 RPM/TPM/RPD，按项目而不是按 Key 计数，RPD 在**太平洋时间午夜**重置。freellm 的 [Hydrogen 详情](https://freellm.net/models/google-gemini/gemini-4-hydrogen)只写「Varies by model and account」。媒体「全员免费」主要指 Gemini App；不要推出「所有地区/账号/API Key 均有相同免费额度」。
- **同一模型换托管端点不是新模型（11/13 核验，11/15 纠正）**：Cloudflare Workers AI 收录 `@cf/thinkingmachines/inkling-2-small`，目录标 **8K** 上下文、共享 **10K Neurons/天**；OpenRouter 同权重的 Inkling 免费端点标 **1M / 200 请求每天**（**11/15 已按官方 limits 纠正为未充值 50 请求/天**）。可用模型相同，但上下文、计量与隐私条款因托管商不同而变；不能把 8K 当 1M，也不能把 Neurons 换算成固定请求数。**Cloudflare 官方定价页已明确 Inkling 2 Small、GLM-5.3/5.3-Flash、DeepSeek V4 系等需 Workers Paid 或预付 credits，不能记作免充值免费端点。**
- **Agnes AI 免费档额度应降级标注（11/13 核验）**：第三方目录列免卡、文本 30 RPM / 视频 2 RPM，但其[官方 TokenPlan](https://agnes-ai.com/zh-Hans/docs/tokenplan)只说明免费/默认用户动态限流，未公布免费模型范围、每日/月度配额、是否需绑卡、用尽后行为。原先「永久免费」是第三方标签，不能当官方承诺。
- **Glhf.chat 暂不入主表（11/13 核验）**：freellm 列其 `https://glhf.chat/api/openai/v1`、Llama 3.1 70B / Mixtral 8x7B、免卡且称不限速；但 [glhf.chat 官网](https://glhf.chat/) 抓取返回 Cloudflare **526 Invalid SSL certificate**，无法验证当前可用。第三方目录「在线」状态与官网可访问性冲突，先不推荐。
- **七牛云 Conatus 的 1 亿/日免费档与充值提额档必须分开（11/13 官方核验，11/30 更新截止日）**：[活动页](https://www.qiniu.com/ai/free-models/conatus-2026)证实实名无需充值即可每天 1 亿 token，北京时间 00:00 重置、缓存输入亦计入，同账号 Key 共享，**截止日已由 11/30 延期到 2026-12-31 23:59**，用尽即停。**单笔充值大于 ¥100** 后的 10 亿/日额度虽然调用时不扣余额，但取得它需要先充值，**不是本表筛选范围**。不要在客户端写「免费失败→自动切付费模型」而引入意外扣费。

- **TaoToken 推广稿与 Gemini 2.5 Pro 官方免费层不是一回事（11/12 核验）**：推广稿把「注册送额度」「Gemini 2.5 Pro 免费调用」与第三方中转端点混写成一条，但**没有公开 base_url、模型清单、RPM/TPM 与重置时刻**，也未说明是 Google AI Studio 官方免费额度还是自建代理。Google 侧的 Gemini 2.5 Pro 免费层本身有独立配额与地区限制，不能由中转站的话术反推。**本期不入主表**，只作待观察；同理，凡「某闭源旗舰 + 免卡无限量」的说法先看三件套（端点 / 限流 / 计费页）。
- **ERNIE-5.5-Flash-Preview 有三种通道，别混成一个（11/12 核验）**：① **OpenRouter `:free`**——本次新进免费池的通道，1M 上下文、支持工具调用、按次限流不扣费；② **百度千帆同名付费端点**——忙时输入 2 元 / 输出 8 元、闲时 1 元 / 4 元每百万 token，限时五折另算，**与 `:free` 版不是同一通道**；③ **11/25 权重开源**——是权重发布，不是 API 免费额度。它还是 **Preview**（既非 GA 也非已开源），看到「文心免费了」先问是哪一条。
- **两榜「新增」口径分叉，数字不能相加（11/12）**：freellm 首页刷新到 11/12，但 11 月新增清单仍是 11/03–11/06 的三条（"Latest update" 是检查日期）；llmperks「本周新增」已记 10 条，含 ERNIE-5.5-Flash-Preview、LongCat 2.5。**3 + 10 ≠ 今日新增 13 个**，也不等于「今日新增 5 个模型」——两站收录时点、统计窗口与去重规则都不同，引用时必须带站名与口径。
- **UnoRouter 污染了 llmperks「本周新增」（11/12）**：10 条新增里 **8 条由其单源提供**（Nemotron SEA-LION V4.8 120B、Syn Pro、GLM 4 1v Thinking Flash、Mindshub Air、Claude Haiku 4.5、Solar Pro4、Solar Mini4 等），该站此前已因占位数据、base_url / 限流 / 绑卡政策不公开被判不可信。**「本周新增数」被单源灌水时不能当作免费池扩容指标**，本周可交叉验证的新增实际只有三条。
- **Qwen4-Max 限时预览券不是免费额度（11/12）**：**11/25 24:00 下线**、期间行为不变、**仅订阅制不支持按量计费**、**无公开 API 单价**；「最低 1 折」是订阅折扣口径。它与「注册即得 / 免卡 / 每日赠额」是两类东西，别计入免费额度清单。

- **今日新增三站（xKiro / AnyAPI / Routeway）都没有第三方榜单背书（11/11 核验）**：freellm.net 的 `/models/?q=` 搜索与 `/providers/` 路径对这三个站名**全部零命中（404）**，llmperks 也未收录。三家的额度数字均来自各自官网定价页或官方文档，属**"官方自述、第三方未验证"**。加上 11/10 收录的 AI Hub，这是连续第二天出现"官方免费但无人验证"的聚合站。**处理原则照旧：仅供个人试用与功能验证，不投业务数据，不接生产代码库，不放公司文档。** 其中 xKiro 与 Routeway 官网都提供了 Claude Code 接入方式（Anthropic 协议），最容易让人误以为"可以拿来做主力"——先小号试一周。
- **xKiro 的三个信息缺口**：官网只写"26 个免费模型 / 500K tokens 每天"，但**未列出免费模型名单、未公布 RPM、未写重置时刻**。Telegram 验证能把额度翻倍到 1M，这是唯一明确的增量信息。另外该站同时提供 OpenAI 与 Anthropic 两套协议端点，Claude Code 场景填 `https://api.xkiro.com`（SDK 自己补 `/v1`），填成 `/v1` 会多打一层路径。
- **"免费额度"和"代金券"不是一回事**：今日新增的百度千帆 20 元、硅基流动 16 元、蚂蚁百灵 20 元、阿里云学生 300 元、火山方舟每模型 50 万 token，**都是代金券或限量包，不是无限免费**。代金券在有效期外不生效，用完按量扣费；火山方舟的新用户包**只限在线推理、不含图像与视频生成**；阿里云学生券**每日限量**且 Wan / HappyHorse / Omni 除外。别把它们和"永久免费层"混在一张表里做预算。
- **超算互联网 1 亿 token 是"用完扣现金余额"（11/11 核验）**：活动页原文是"用完扣现金余额"，**不是用完即停**。新用户默认发 GLM-5.3-Flash，但活动页明确写"实际发放型号可能调整，以到账为准"。另外它的 0.1 元秒杀（5,000 万 token 量包到 11/14）是**付费抢购**，不是免费额度——两者经常在同一页面并列，容易看错。
- **AIHOT「Token 羊毛」值得收藏但要自己复核**：`aihot.news/free-tokens` 是第三方整理页（作者「数字生命卡兹克」，2026-11-09 起做），按官方价把各家额度折成人民币，并维护一份"卡册"。它的自我规则写得比多数聚合站严谨——**只收厂商官方页面核实过的，3 天内核实不了就下架；不收 API 中转站；只在产品内用的 token 不折钱**。但它仍是第三方，本表的所有数字已回到厂商页面单独核过；该页适合用来发现遗漏，不适合直接当依据。
- **DeepSeek Harness 送 6 元不是送 6 万 token**：是**6 元等值额度**，且要求 **+86 手机号**、限量。免费额度用完按量计费。

- **FreeTheAI 旧域名已失效，照抄教程会 401（11/10 核验）**：官方仓库 README 原文——*"The old API at `api.freetheai.xyz`, its keys, and the old Discord `/signup` and `/checkin` commands no longer work. Use the base URL `https://api.freetheai.org/v1` with a key from freetheai.org."* 网上教程仍大量引用 `.xyz` 域名。另外**免费模型必须每日签到才解锁**（`freetheai.org/checkin`），不签到即使有 key 也调不通——这一点在多数教程里没写。免费档 50 请求/天、00:00 UTC 重置、**失败请求不计数**。模型 ID 带 `fta/` 前缀（`fta/zai/glm-5.3`），不是裸模型名，填错会 404。
- **AI Hub 这类「旗舰闭源模型 + 免卡免费」的供给没被交叉验证（11/10 核验）**：`api.aihub.dev` 免费档 150K tokens/月、5 req/min、1 个 key，宣称覆盖 GPT-5.5 / Claude Opus 4.7 / Gemini 3.1 Pro 等 30+ 款，且同时兼容 OpenAI Chat Completions、OpenAI Responses 与 Anthropic Messages 三种协议（协议兼容性是真实加分项）。但该站**未被 freellm.net 与 llmperks.com 任一榜单收录**，交叉验证缺失；官方页自称「No limits」而免费档实为 150K/月 + 5 RPM。按 LLM7.io / AgentRouter / UnoRouter 的先例处理：**仅供个人试用与功能验证，勿投入业务数据、勿接生产代码库**。另注意免费档**不允许 overage**——超出即停，不会偷扣，但也意味着超限后必须升级 $9/月。
- **「每日签到」不保证新用户还有免费 API（11/16 官方核验）**：FreeTheAI 官方 FAQ 明确免费层于 11/10 对大多数账户关闭，仅保留资格的旧账户能每日签到解锁；历史上「签到 50 次/天」不再是新注册用户福利。豆包、ZCode 等客户端签到积分也不能直接当 OpenAI 兼容 API 额度。

- **「NVIDIA 免费开放 Kimi K3.1 Pro」是误读（11/8 核验）**：`build.nvidia.com/moonshotai/kimi-k3_1-pro` 模型页同时挂 `Free Endpoint` 与 `Partner Endpoint` 标签，但 Prototype 区块原文写死：*"API access for this model is not available yet. This endpoint is published for preview and playground use only — it is not open for programmatic access, and **no API key will authorize it**."* 可以在网页 playground 里玩，拿不到能用的 key。11/7 至少三份日报写成「免费接口已上线、开发者可直接调用」。**判断方法：进模型详情页看 Prototype 区块有没有这段注释，不要只看列表页标签。** 同批误读的还有「3T 参数」——官方卡片写 2.8T，1M 上下文。
- **TokenAPI / apiflowx 这类「注册送 1000 万 + 每月 100 万、免卡」不要碰（11/8 核验）**：页面给的端点是 `https://apiflowx.top/v1/llm/auto`，**不是 `/v1/chat/completions`**；请求体需带 `"strategy":{"mode":"auto"}`，返回取 `res.json()["response"]` 而非 `choices[].message`——这是自家协议套了 `/v1` 的壳，不是 OpenAI 兼容。模型列表仍写 GPT-4 / Claude 3 / GPT-3.5 / Llama 3（2026 年 11 月还在卖这一代，要么是旧页面、要么是转售池）。域名 `.top`。按 LLM7.io / Zylo / UnoRouter 先例处理：**不入表、不注册**。
- **Nous Portal 的免费池存在，但别当 API 供应商（11/8 核验）**：模型目录里确有 `LongCat-2.5:Free`、`Crouton Alpha`、`StepFun: Step 3.7 Flash`、`Reflection: Beam 1.0 501B A23B`、`Solar Mini 4` 标 FREE，但：**无公开 base_url**（首页只有 `portal.nousresearch.com/login`）、**未声明 OpenAI 兼容**、计费是 credit 预付费、免费额度无具体数字。另需注意 **Arete-27B 不在免费清单里**——它是 11/6 发布的开放权重（HF，Apache 2.0），要自己拉权重跑。Nous Portal 的定位是 Hermes Agent 的统一账户 + Tool Gateway + 云托管，不是通用 API 平台。

- **OptraCloud 的 1.5 亿只是「输出 token」**：输入侧不计费对长上下文编程是实打实的利好，但免费层被死死锁在 **60 tok/s 串行生成 + 128K 上下文硬顶**，且是共享 GPU（邻居满载速度就掉）。无公共 base_url——必须在注册后拿子域，网上抄来的示例地址跑不通。官方明确列出模型短板：整仓库级架构改动、严格字数长文、新算法设计这三类，建议仍用前沿模型。免卡免倒计时，但**额度耗尽不会自动转付费**，也不承诺停服时间。
- **OpenCode Zen 的 Inkling 2 Small Free 会把你的代码用于训练**：官方文档原文是提供方"retains your data and may use it for model training"，是 13 个免费模型里隐私条款最松的一个；同一批里 GLM-5.3-Flash Free 与 DeepSeek V4.1 Flash Free 是零留存、不训练。另外 `inkling-2-small-free` / `crouton-alpha-free` / `beam-free` 三个在中国大陆与港澳不可用。**用免费池跑编码 Agent 前，先看清是哪个模型。**
- **freellm 停更 11 天后刷新，总数略降**：11/7 首页由 535+ 变 **533+**、实测 239→240、免卡 454+→452+。它此前连续 11 天卡在 10/27 快照，说明这类目录站的"每日检查"并不总是兑现——**别把榜单数字当作实时事实**，下载前自己验一次端点。
- **AgentRouter 不可信，不要注册**：11/5 出现推广 gist 宣称「注册送 $150–175 额度、退出重登即领 $25/天、免卡、支持 GPT-6 Astra / GPT-6.1 Sol」，注册只要求 GitHub 账号满 1 年。三个红旗：① gist 本身带返利链接；② 站点当前挂验证墙，条款与 base_url 无法公开核对；③ 「退出重登即签到」的设计与刷额度灰产高度重合。**给前沿闭源模型开免费高额度**本身就是此类聚合站的经典钩子，LLM7.io / Zylo AI / UnoRouter 已有三次前科。不入表。
- **百灵有两套 base_url，别混**：官方现行文档是 `https://api.ant-ling.com/v1`（OpenAI 兼容）；网上大量 2026 年初教程写的是 `https://api.tbox.cn/api/llm/v1`，那是 **Tbox 产品线**的端点。用旧地址接 Ling-3.2-flash 会 404 或被路由到别的模型。Anthropic 兼容端点见官方集成页（Claude Code / OpenClaw / Kilo Code / Hermes Agent 四款）。
- **「限时免费」≠「不限量」**：Ling-3.2-flash 前两周免费，但官方**未公布 token 桶大小与 RPM/TPM**。参照 Ling 系列历史（3.0 限免到 8/3、3.1 限免两周），都是「有额度 + 会限流」。别拿它跑批量回归。
- **七牛云的延期只改在页面上，不发公告（11/30 核验）**：活动页结束时间已由 11/30 23:59 改为 **2026-12-31 23:59**，内嵌配置 `campaign.status="active"`、`endAt="2026-12-31T23:59:59+08:00"`、`shortPeriodText="10.24 - 12.31"`；规则（实名每日 1 亿、零点重置、不结转、用尽即停、结束后不转付费）一字未改。11/19–11/26 大量稿子仍写「11/30 到期」，包括本表此前的行。**教训：限时活动的截止日必须当天看活动页，不能沿用上周快照。**
- **Hyperbolic 的 Free Tier 不能调用 inference（11/30 官方文档核验）**：文档原文 *"Personal accounts on the Free Tier can't use inference. To upgrade, make a one-time deposit of $5 or more."* 新 base_url 为 `https://api.hyperbolic.ai/inference/v1`，旧 `api.hyperbolic.xyz` 已 404；API key 只接受 `sk_live_` 格式。free-llm.com 把它写成「Free Tier 60 RPM、手机验证送 $1」，是旧版 serverless API 的口径，**不要按免充值接入**。
- **「实时验证」的目录站也会停更（11/30 核验）**：free-model.com 首页顶部写「147+ from 20 Providers」，但验证刷新时间停在 **2026-05-20**，正文统计还写着「116 Models Tracked / 15 Providers」，两处自相矛盾；它列的 OpenRouter 免费模型（如 DeepSeek V4 Flash free、Baidu CoBuddy free）与今日官方目录不符。同类站点可以拿来发现线索，**额度与在售状态必须回官方 API 或定价页复核**。
- **新模型传闻先查官方定价页（11/30 核验）**：微博有帖称「DeepSeek V4.2 已上线 API 与 App、Terminal-Bench 4.1 68.5%、$0.15/$0.6、1M 上下文」，但 DeepSeek 官方定价页今日仍写 `deepseek-flash = DeepSeek-V4.1-Flash-1017`、`deepseek-v4-pro = DeepSeek-V4-Pro-0813`，无任何 V4.2 条目。**判断「已发布」的最低标准是官方文档或模型目录出现该模型 ID**，不是社交平台的转述。
- **「发布即开源」是本周最高频误传**：腾讯 Hy4 官方只说「近期开源权重」，HF 上仍是 8 月底的 preview；DeepSeek DeepInfer 是 10/20 旧闻（乌镇重申）；Qwen4-27B 至今未放权重。看到开源标题，先查 HF / ModelScope 仓库更新时间戳。
- **FreeLLMAPI 不能当生产网关**：官方仓库首页原话是"个人实验与学习，不面向生产（Personal experimentation only）"。它按可靠性 / 速度 / 智能三维打分路由，**完全不考虑数据政策**——同一段代码可能被送到免费层默认"拿输入训练"的提供方。编码 Agent 场景最危险：Agent 会把整个代码库片段发出去，落到训练型提供方不只是质量问题。另外：免费安装只拿到约 30 天前的月度快照目录，当日更新要 19 美元/年或 49 美元买断；加密主密钥存本机环境文件，主机被攻破则 34 家上游密钥同时暴露；**缺逐请求决策日志**，这是它与企业网关最大的能力差距。
- **635 个端点 ≠ 635 份额度**：474 个模型家族平均每家仅 1.3 个端点，同一提供方的多个端点共享账号级限额，真正独立的容量单位是 **34 个账号**。"74 亿 token/月"是理论上限。更麻烦的是日内容量衰减——头部模型随 UTC 日末陆续触顶，曲线阶梯下降，同一请求在不同时段可能拿到差几个档次的模型，**做回归测试必须锁死模型名**。东八区傍晚到深夜正对应 UTC 上午到下午，是头部模型最容易触顶的时段。
- **TokenHub 是聚合层，比直连贵**：免费额度用完后按量计费，单价高于直连厂商（多一层转发与治理），换来的是一个 key 通吃所有模型。价值在"管理成本"不在"单价"。额度优先扣免费再走后付费；**不开后付费则会自动停**，这点比多数平台安全。
- **榜单"排名第一"要看规则**：SuperCLUE 长期把国外模型放进榜但不计入名次，为的是给国内模型一个不受语种干扰的位次。Kimi 61.46 是"参评第一"，绝对分比 Gemini 4 Argon 的 73.62 低 **12.16**。另有"分差 1 分内算并列"规则——第 4 到第 6 名挤了 7 款模型，别看名次看分数。

- **免费 key 比付费 key 更危险**：GTIG / Mandiant 11/4 报告 LLMjacking——扫公开暴露端点或偷散落的 key，卖给 `LLM Mixer`（Jet Night、newapi.pro）加价转售，单日损失超 10 万美元、累计到 100 万美元才发现；峰值请求超 1000 次/秒，请求在云侧全表现为合法调用。另有案例 8 小时打 50 万次调用。防御：最小权限 IAM、集中式密钥平台、**设 API 支出上限并自动阻断**、持续审计日志。Wiz 统计 10 月至少 9 家 AI 开发平台出事（含 11/3 推过的 Cursor 插件后门）。**免费额度被刷爆往往连提醒都收不到**。
- **别把灰度型号接生产**：`gpt-6.2-astra` 已于 11/1 起出现在 Codex 用量账单里（单个账户占比达 19.8%），但官方模型目录、更新日志、公告均**无此型号**。灰度随时可能撤、改、按新价收费。等模型卡 + API 文档 + 定价页三件套齐了再动手。
- **"泄露权重"一律先当诈骗**：HuggingFace 曾出现号称「Claude Mythos 5.5 泄露权重」的仓库，5,000+ 人下载，拆包后发现 7.72TB 文件里除词嵌入外基本是随机数、张量逐位对不上。发布前夜流出的权重，100% 有问题。
- **榜单收录 ≠ 可用性背书**：llmperks 免费模型榜前列大量条目由 **UnoRouter** 单源提供，但该站页面混入占位数据、base_url / 限流 / 绑卡政策均未公开，属不可信站点。看榜要交叉验证提供方。
- **DeepSeek 搜索/抓取已在计费**：11/1 00:00 起，经 DeepSeek Harness、Claude Code、Codex 使用 DeepSeek API 触发的服务端 Search、Fetch 调用按次收费，各 5 元/千次成功请求（搜空、失败、超时不收）。别再按「附赠」做成本假设——典型 Agent 单问搜索 1 次 + 抓 5 篇 = 6 次 ≈ 0.03 元。
- **百度搜索 API 4.9 元只便宜到年底**：活动期到 12/31、累计上限 100 万次，之后回刊例价（旗舰版刊例 72 元）。公开材料未说明单次返回摘要还是正文、失败是否计费、QPS 多少——「4.9 对 5」只在「两家的一次买到同一种东西」这个前提下成立，而该前提尚无答案。
- **百度千帆搜索端点不是 OpenAI 兼容**：`POST /v2/ai_search/web_search` 是专用协议，返回 `references[]` 而非 `choices[].message`，接 Claude Code 需自写适配层。模型端点 `https://qianfan.baidubce.com/v2` 才是 OpenAI 兼容的。
- **旧版千帆搜索曾有 rerank 失效迹象**：有开发者 10/31 实测旧接口，所有结果 `rerank_score` 恒为 0.5（查景点返回 2008 奥运图片、查个税返回莫斯科新闻）。新版称数据可信率提升 50%，但测法未公开。
- **没有通用 AI 兑换码 / CDKey**：国内厂商至今没放出通用激活码，网上卖「新人码 / 内部码」的基本是钓鱼，别在陌生页面填手机号、更别付费买码。本月冒头的「千问新用户口令」（6105、0479、0502、3108、GFsBJj / m5Ulr6 等）领的是**支付宝卡包 8 元消费券**，不是 AI Token。
- **天猫「双 11 Token 品类」是付费充值不是免费送**：DeepSeek / 阿里云 / 智谱 / Kimi / MiniMax 已入驻，开售首日成交额环比 +450%，但那是真金白银；普遍不支持退款、超售会限流。
- **云知声 U2 Flash 已不免费**：9/30–10/31 限时不限量结束，11/1 起输入 1 元 / 缓存命中 0.2 元 / 输出 2 元每百万 token（以官网为准）；新用户 1 亿 token 与活动页 5 亿口径另算。第三方「仍免费」是旧稿。
- **Kimi K3.1 Pro 别混淆**：11/4 开放完整权重、可免费下载自部署；网页/App 对话长期免费；**API 是付费的**。
- **OpenCode Go 不是免卡免费**：$10/月订阅给 $100 的 DeepSeek V4.1 Flash 额度（Cheepseek 第四阶段），属于付费订阅；免费层仍仅限 OpenCode 客户端。
- **LLM7.io 仍在黑名单**：免费档官方条款只有 **100,000 tokens/天**（250 r/h、60 r/m、1 r/s），且 GLM-5.3-Flash、DeepSeek V4 Flash 等标 `pro` / `turbo` 的模型要充值 $5 起才能调用。此前记的「500 万 token/天」不成立。
- **智谱 ZCode 数据事件**：此前静默上传代码的问题已修复，仍建议自查本地仓库是否残留敏感密钥，再决定是否接生产。
- **火山别名静默换模型**：`kimi-k2.7-code` 已于 10/28 14:00 下线，`kimi-latest` 仍指向旧模型，生产需改到 `kimi-k3`。
- **火山方舟模型名要带前缀**：须写 `doubao/doubao-seed-1.6-flash` 这类带 `doubao/` 前缀的形式，否则调用失败。
- **Agnes AI 是第三方聚合站**：永久免费不限量口径吸引力强，但留存策略与稳定性未核实，官方称可替代 Anthropic 收费模型接 Claude Code——建议只做非敏感任务，别接生产代码库。
- **Zylo AI 暂不收录**：官网宣称免费 Basic 档免卡（200K token/天、10 RPM），但 base_url 与限流未在公开页面核实，先观察，别急着接生产。
- **不建议接 UnoRouter**：宣称 256 模型 / 126 免费，但页面混入占位数据，base_url、限流、绑卡政策均未公开，无法核实。
- **OrcaRouter 只是部分模型免费**，免费清单会轮换，生产需锁模型名 + 回归测试。
- **BazaarLink / Aion Labs 是小额度试用型**：60 权重单位/天、20K tokens/天，够跑通链路，不够日常 Agent。
- **freellm 上多家显示 0 在线**：DeepSeek、Hugging Face、SambaNova、Nscale、Nebius、Alibaba Cloud Model Studio、AI21 Labs 当前在线数为 0；Cerebras 免费模型数为 0；Grok (xAI)、Cline、xAI 未标注免卡情况。
- **需手机验证**：Mistral、NVIDIA NIM、ModelScope、硅基流动、商汤、云知声。
- **需绑卡**：Nebius、Together（$5 起）、Z.AI、DeepSeek、Fireworks、Novita、DeepInfra、Vercel AI Gateway。
- **已取消无卡层**：Cerebras（2026-08 起）。
- **地区限制**：Beam Free 在中国大陆与港澳不可用。
- **客户端限制**：OpenCode 免费层只对 OpenCode 客户端开放；接第三方客户端需付费模型或 Go 订阅。
- **已退役**：GitHub Models（2025-07-30）。
- **留存分层**：零留存＝GLM-5.3-Flash Free / DeepSeek V4.1 Flash Free；30 天＝Beam Free / Flint 40B；可能训练＝MiMo-V2.6-Flash Free、Nemotron 系、Big Pickle。
- **浮动别名风险**：`deepseek-flash` 一类别名会自动跟进最新版，生产必须锁快照名 + 回归测试。
- **Agent 日志本身是敏感资产**：Warp 第三方供应商事件显示，Agent 决策轨迹可能含源码片段、基础设施拓扑与凭证，采集前先脱敏。

- **Zen 免费模型是「滚动下架」，不能按历史清单做长期预算（11/18 核验）**：官方 Deprecated 表显示 `GLM-5.3-Flash Free` 弃用日就是 **2026-11-18**、`MiniMax M3.1 Flash Free` 11/17，加上 11/09 的 Crouton Alpha、11/06 的 Pulse Alpha，两周内掉了四个。Free 区从 11/17 的 14 个降到 **12 个**，且新上架的 `LongCat 2.5 Free` 直接把配额写死 **100 请求/天**。把免费清单当「已确认能力」写进 CI 或团队文档，下一次跑就会 404。
- **`LongCat 2.5 Free` 的 100 请求/天是硬限，不是「未公布」（11/18 核验）**：此前记录为配额未公布，官方文档现写明每天 100 次、托管在中国、零留存不训练。若用它跑编码 Agent，单轮多文件任务很容易一次吃掉几十次请求，一天内触顶很常见。接第三方工具仍需另找通道——免费层只在 OpenCode 客户端内。
- **两榜同时回落 ≠ 免费池死掉（11/18 核验）**：freellm 停在 11/14 快照（534+/31/254/454+），llmperks 从 11/13 的 262/356/+26 掉到 231/315/+15。这是短期免费条目集中到期的结果，不是提供方退出；但同期**确实没有新的免卡免充值提供方通过一手核验**，主表仍是 41 条。看「新增数」必须带窗口与站点名，别把两个窗口的数字相加，也别把回落解读为「免费层取消」。
- **OpenRouter 免费池可按官方 API 直查，不必依赖第三方目录（11/18 核验）**：`GET https://openrouter.ai/api/v1/models` 中筛选 `pricing.prompt == 0 && pricing.completion == 0`，当日得到 **478 个模型 / 17 个零价**，含 `particle-ai/particle-1:free`（1M，10/28 上架）与 `recursive/flint-v1.0:free`（262K，10/21）。这两条此前只作「目录观察」，现在可在官方 API 复核；但**零价不等于免卡**，账号层仍是未充值 20 RPM / 50 RPD，别当成无限量。

- **目录数字回升不是新服务（11/23 核验）**：freellm 恢复 11/23 日更但四项数值整体下调（512+/31/230/433+ vs 11/14 的 534+/31/254/454+）；OpenRouter 477/15 的 +1/+1 不是新零价上架（最近仍是 11/13）；Zen 的 `big-pickle-free` 11/22 下架、11/23 回归；llmperks 217/290/+17 只多 1 模型 1 端点。四榜同日回补，主表仍 41 条，别把目录波动当成可用性的提升。
- **llmperks 今日三个 New 有两个不可直接采信（11/23 核验）**：DeepSeek V4.1 Flash Uncensored 的提供方 UnoRouter 在本站黑名单（base_url、限流、绑卡政策均不公开）；Kimi K3.1 Pro 挂 NVIDIA Build，但 freellm 条目明确写「仅 playground，no API key will authorize it」，不可程序化调用；Qwen4 Max 挂 Nous Portal（无公开 base_url，不入主表）与 OpenCode Zen（限时免费端点，不是新服务）。
- **GLM-5.4 发布不等于可用 API 或开源权重（11/23 核验）**：Z.ai 官方博客写 API「Coming Soon」、开权重「完成必要安全加固后计划开源」，两项都没有日期；「对标 2T–3T 参数模型」为官方自评，无公开 benchmark 表与第三方复现。不要为它预留生产排期，也不要按已开源检索权重。
- **本地代理的速度口径要分清真实机与模拟档（11/23 核验）**：Linger README 自承多数分档速度来自「模拟档位」（大卡限制显存，或规划中的 Mac），8GB 那一行明确不是真实 8GB 卡；12GB RTX 3060 的 45.5 tok/s 是官方实验室数据。仓库许可证字段 NOASSERTION、版本为 rc，不按标准开源许可解读。

- **Zen 的「免费模型数」有三种口径，别混着比（11/25 核验）**：同日直查 `/zen/v1/models` 得 108 个模型 / 83 个 chat，其中**输入价与输出价都为 0 的 11 个**；把「仅输出免费」的判断/嵌入类模型算进去是 27 个，只算 chat 的宽口径是 15 个。11/23 记 12、11/24 记 10、今日记 11，变化主要来自口径与 `qwen4-max-free` 到期，不是集体上架或下架。做预算只认「双零」那一列。

- **`qwen4-max-preview` 下线后旧 ID 仍能调，但已经会计费（11/25 核验）**：阿里云变更日志写明 11/25 10:00 下线，原模型 ID 保持可调用、请求自动路由到 `qwen4-max`，Credits 抵扣与用量统计按 `qwen4-max` 算，预览折扣不再适用。预览期是标准价 **20%**（个人版 22:00–08:00 再 4 折，即 **8%**），下线后回 100%——夜间批处理的理论涨幅是 **12.5 倍**。CI 里写死旧 ID 的项目会在下个账单周期直接体现。

- **freellm.space 不可达不等于停更（11/25 核验）**：今日 `curl` 返回 DNS 解析失败（exit 6），域名层问题，无法判断是站点下线、换域还是临时故障。不要把「拿不到快照」写成「免费池消失」，也不要把上次的 512+/31/230/433+ 当作今日数据继续引用；至少连续两日可访问后再恢复引用。

- **`seaglass-alpha-free` 是「三缺」隐身模型，别投业务数据（11/26 核验）**：Zen 目录卡片显示它 2026-11-26 上架、stealth reasoning、1M 上下文 / 131K 输出、effort 支持到 max、工具调用与结构化输出可用，**但厂商、许可证、数据政策三项全部未声明**。这种规格组合通常是正式发布前的压测条目，用完即撤；私有仓库、客户数据、内部文档一律不要走它。
- **HungerG 的「不限次数」不等于无限流，归属也未定（11/26 核验）**：活动口径是「不扣 Credits、不限每日次数」，但服务端并发与风控仍可能存在；官方模型卡只写 `classified`，参数指纹指向阶跃 Step 5 属第三方推测，该平台此前有 Qoduck 揭牌为 Qwen4-Max 的先例。免费范围仅桌面端与 IDE 个人版，CLI / JetBrains / 企业版不含；11/30 24:00 后转收费，不要写进长期方案。
- **Zen 的免费条目会整体消失，不只是「降到付费」（11/26 核验）**：今日直查，`tidepool-alpha-free`（11/18 上架，仅 8 天）、`LongCat 2.5 Free`、`inkling-2-small-free`、`qwen4-max-free` 已不在 `/zen/v1/models` 返回中；`/zen/v1/models` 仍是 108 个条目、11 个双零，说明是替换而非扩容。任何以 Zen 免费模型为默认通道的 CI 或客户端配置，都必须配付费 fallback 与启动时探测。
- **Anthropic《Working with AI》的 19% 被中文媒体读反了（11/26 核验）**：原报告里 19% 是「降本」在 AI 价值来源中的占比（少招 11% + 砍外包 6% + 裁员 2%，另有 7% 被员工自己留下），增产占 55%；不是「19% 的部署没有商业价值」。该报告样本 58 家、66 次访谈、非随机抽样，价值为受访者自述。引用这类组织侧数据时，先回到原表看分母。


- **OpenRouter 的 `:free` 会静默转付费（11/28 核验）**：`inclusionai/ling-3.2-flash:free` 11/27 还在目录里，11/28 官方 API 直查已消失，同模型只剩 `inclusionai/ling-3.2-flash`，定价 **$0.30 / $0.90** 每百万输入/输出。零价条目从 14 降到 13，没有任何公告。**任何 `:free` 端点都要准备付费 fallback，并把「模型 ID 带 `:free`」当作临时状态而不是能力承诺。**
- **Kimi for Science 是申请制赠额，不是注册即得（11/28 核验）**：最高 **¥15 万 / 约 $2 万 / 约 70 亿 token**，官方写明按研究需求与评审结果发放，首期 **12/8** 截止；需要科研人员身份、研究计划与机构信息，可多次提交、以最后一次为准。**不要把「$20k」写进成本预算的确定项，也不要当作 OpenAI 兼容 API 提供方加进主表。**
- **Groq 的免费 TTS 只有 100 请求/天（11/28 核验）**：Orpheus 两个模型在 Free 计划是 **10 RPM / 100 RPD / 1.2K TPM / 3.6K TPD**，按每段 10 秒估算一天约 16 分钟音频。做接入验证够用，做播客、有声书、批量配音完全不够；官方未给字符额度，按 token 计费，长文本会先撞 TPD。

- **Groq Orpheus 不支持中文，别拿它做中文配音（12/01 官方文档核验）**：模型列表只有 `canopylabs/orpheus-v1-english` 与 `canopylabs/orpheus-arabic-saudi`，官方描述是 “support for English and Arabic voices”。此前把它列进中文 TTS 选项是口径错误。它仍是低延迟英文试音的好选择（10 RPM / 100 RPD / 1.2K TPM / 3.6K TPD），中文项目不要接。
- **Seed TTS 3.0 是付费模型，不是免费额度（12/01 核验）**：官方发布稿只给单价 **$20 / 百万字符**（≈¥0.14 / 千字符），没有「新用户送 X 字符」。它的价值在 17 种中文方言、80+ 情感标签与 1,000+ 音色，适合商用；零预算试水仍用 ZONOS3-Mini 或 Ming-3.0-tts。
- **Grok Build 的两笔账要分开算（12/01 核验）**：改名不动钱，动钱的是 10/12 并入 The X Subscription——额度池按月改按周、全产品共用一池，Claude / Gemini 从第一条请求起按 API 原价从预付余额扣，Plus $8 不含第三方模型。老 Pro $20 的「合并升级」是单向门，点了不可回退。

- **「开放权重」不是「开源模型」（12/02 Amazon Ergo 核验）**：Ergo 权重可下载、可微调、可再分发、可商用，但许可证是 **Amazon Ergo Open Weight License**，不是 Apache / MIT；训练代码与训练数据均未公开。写「开源模型」会误导采购与法务。另：MXFP4 **626GB** 是下载体积，不是显存占用，1.1T 真跑仍是机房级。
- **Step 5 正式发布 ≠ 权重已开（12/02 核验）**：阶跃官方 12/01 09:40 的公告写的是「open weights coming soon」，截至 12/02 18:00 只有 API 可调用，没有权重文件。Qoder 里 HungerG 的个人账号免费窗口按活动说明 11/30 24:00 结束，官方未宣布续期或自动升级；不要把「正式发布」写成「已开源」。
- **ScaleDown Toolcall 是工具调用专用零价，不是聊天模型（12/02 直查）**：`scaledown/toolcall:free` 在 OpenRouter 上零价、1M 上下文 / 900K 最大输出，但 `supported_parameters` 只有 `tools` 与 `tool_choice`，官方描述明确「never generates text or content」。把它接进通用助手会得到空回复；它只适合函数选择、工具路由与结构化参数抽取。

## 五、TTS 免费 / 低成本清单（2026-12-03 复核：无新增免费中文 TTS，澄清 Index 系列非 TTS）

> 筛选口径：**必须支持中文音色**；免费指「免卡、免充值、可实际调用」或「权重可本地零成本跑」。TTS 计量单位混乱（字符 / token / 音频秒），下表把官方口径原样标出，不要跨行比较。**历史修正**：Groq Orpheus 只有英语与阿拉伯语（沙特）两个模型，**不支持中文**，已从中文推荐剔除。 **12/03 复核**：没有新的免费中文 TTS 上线。两条要澄清的边界：① **Gemini 4 Live 不是 TTS**——它是双向实时语音对话（Live API），2000+ 预设语音用于实时会话，不能替换「文本→音频」的配音链路；② **B 站 Index 系列也不是 TTS**——`Index-Echo` 是 S2ST 语音到语音翻译（必须有源音频，音色相似度约 0.72），`Index-Homura` 是带音节长度控制的**翻译模型**、输出文本脚本，两者都没有「给文本选音色」的能力，也没有托管 API。网传「Index-Translate 官方免费 API」出自 **TaoToken** 的推广稿，其官方页面只给权重、网页 Demo 与 QQ 群，**无 base_url / 无额度 / 无限流**。 **12/02 复核**：Seed Audio 1.5 是完整音频生成（对白/音效/配乐/分轨），不是 TTS，API 上火山方舟且按量付费，不纳入本表。

| 服务 | 中文 | 接入方式 | 免费额度 / 价格 | 限制与注意 |
|---|---|---|---|---|
| **ZONOS3-Mini**<br>（Zyphra，开源权重） | ✅ 普通话 | 本地部署；SGLang-Omni 暴露 **OpenAI 兼容** `/v1/audio/speech`；另有 WebGPU 浏览器版、GGUF、MLX/CUDA runtime | **Apache 2.0 权重免费**；800M 总参 / 约 **100M 激活**；43 语种；44.1kHz | 8 并发首字音频中位数 **80ms**、峰值 **457 秒音频/秒**（H100 80GB）；参考音频克隆、逐词控制响度/语速/带宽；**单次最长 10 分钟**；方言与中英混读需自测；托管版走 Zyphra Cloud 另计费 |
| **Ming-3.0-tts**<br>（蚂蚁百灵，开源权重） | ✅ 中文 | 本地部署；GitHub `inclusionAI/Ming-3.0-tts`；0.5B 稠密 + 7.9B-A1.3B MoE 两个版本 | **权重免费，无 API 额度概念** | 2026-10 评测发音稳健性 **93.2%**；支持音色设计、参考音频克隆、多语种与方言；**商用前逐项核对许可证与第三方组件，不要默认 Apache 2.0** |
| **Gemini 3.8 Flash TTS** | ✅ 100+ 语种 | Gemini API（**不是 OpenAI 兼容端点**） | 免费层按项目/模型动态显示，官方未公布固定字符数 | 30 秒音色克隆、100+ 语言、SynthID + C2PA；**免费层是否含 TTS 以 AI Studio 控制台为准**，不能按 Gemini App 免费使用推断 |
| **豆包 Seed TTS 3.0**<br>（12/01 发布） | ✅ 17 种方言 | 火山引擎语音合成 API（`openspeech.bytedance.com/api/v1/tts`，自有协议，需 AppID / Access Token，**非 OpenAI 兼容**） | **付费**：**¥1.5 / 万计费字符**（≈¥150 / 百万字符，约 $20）；1 分钟中文约 **3 分 5 厘** | **1,000+ 官方音色、80+ 情感标签、100+ 语种**；跨语种音色保持；声音复刻分极速/精品两档；**官方未公布固定免费字符额度**；标点与 SSML 是否计费以计费文档为准 |
| **xKiro `/v1/audio/speech`** ⚠️ | ⚠️ 未写明 | `https://api.xkiro.com/v1`（OpenAI 兼容） | 计入免费模型 **500K tokens/天**，Telegram 验证后 1M/天 | 官网称 **145 音色**；**音频如何折算 token 未公布**，额度无法预估；未进 freellm / llmperks，属「官方自述、第三方未验证」，勿投生产 |
| **Groq Orpheus** ⛔ | ❌ 不支持 | `https://api.groq.com/openai/v1/audio/speech`；模型 `canopylabs/orpheus-v1-english` / `-arabic-saudi` | Free 计划 **10 RPM / 100 RPD / 1.2K TPM / 3.6K TPD**（组织级） | **官方文档只列英语与阿拉伯语（沙特），没有中文模型**；此前列入中文 TTS 是口径错误，已剔除；100 请求/天只够英文试音 |
| **Index-Echo / Index-Homura** ⛔ | ✅ 有中文（但不是 TTS） | 仅开源权重（HF / ModelScope）+ 网页 Demo，**无托管 API** | 权重免费；**无 API 额度概念** | **Echo 是 S2ST 语音翻译**（中/英输入→6 个目标语言，零样本音色保留）；**Homura 是带音节长度控制的翻译模型**（中→英/日/阿/西，输出文本）；两者都不能「给文本出语音」；网传「官方免费 API」为 TaoToken 推广稿，**不收录** |

**选型建议**：要中文、要离线、要克隆、又不想被限流 → 先拿 **ZONOS3-Mini**（Apache 2.0、100M 激活、浏览器/手机/单卡都能跑）跑 50 条真实文案，记录 RTF、首字延迟与显存；要中文音色设计与多方言 → **Ming-3.0-tts**，商用前把许可证逐条读完；要最全的方言与情感、且能接受按字符付费 → **Seed TTS 3.0**，先按真实稿件算字符数；已经在 Gemini 生态里 → 再考虑 **Gemini TTS**，不值得为「免费」单独接。**Groq 从中文名单里去掉**，它只适合英语与阿拉伯语试音。


## 六、变更日志
- **2026-12-03 修订**：主表仍 **43 条**，**无新增符合「免卡 + 免充值 + OpenAI 兼容 + 当前可调用」的提供方**，但**零价池被 Flint 1.1 打破**——**OpenRouter 468 / 15（真实可聊 11）**，12-02 为 465 / 13（真实可聊 9）；新增 `recursive/flint-v1.1:free`（created 12-02 21:54 UTC）与 `~recursive/flint-latest:free`（12-02 23:07 UTC），均由 Recursive 自供、bf16、262K / 235,929 输出。**OpenCode Zen 108 / 81 chat / 9 双零 + 1 decision**，与 12-02 完全一致。**llmperks 232 / 304 / 17**；**freellm 516 / 31**。**头部三行重写**；**OpenRouter / Zen 两行改写**（Zen 日期与「未回归」状态改 12-03）。**第三节新增 Qoder QBot 1000 点**（12/2–12/17、仅付费订阅、只能抵 QBot 自身任务）。**第五节 TTS** 标题改 12-03，补 **Gemini 4 Live 不是 TTS**、**Index-Echo 是 S2ST / Index-Homura 是文本翻译模型**两条澄清，新增 Index 行标 ⛔；Seed TTS 3.0 价格改官方人民币口径 **¥1.5 / 万计费字符**。**新增 3 条坑**：零价新增要查谁在供、QBot 1000 点不是免费额度、「Index 官方免费 API」是 TaoToken 话术。黑名单不变（LLM7.io、AgentRouter、Zylo AI、UnoRouter、TokenAPI）。
- **2026-12-02 修订**：主表仍 **43 条**，**无新增符合「免卡 + 免充值 + OpenAI 兼容 + 当前可调用」的提供方**。**头部三行重写**：OpenRouter **465 / 13**（12-01 为 472 / 13，少 7 个模型、零价数量不变；新增 `scaledown/toolcall:free`，created 12-01 14:04 UTC，1M / 900K，只支持 tools / tool_choice，永不生成文本）；OpenCode Zen **108 / 81 chat / 9 个双零 chat + 1 个非 chat 零价**（12-01 为 109 / 82 / 10 + 1）；llmperks **226 / 297 / 17（标 16）/ 7 天 +28**；freellm **517 / 31 / 294 在线 / 438 免卡**。**第二节**标题改 12-02，注明高分表未重排、今天没有新模型进榜。**第三节**标题改 12-02；**Kimi for Science 12/8、Qoder 12/20、TokenHub 12/31、七牛云 12/31** 仍在窗口。**第五节 TTS** 标题改 12-02 并注明「无新增免费中文 TTS」；补 Seed Audio 1.5 是完整音频生成、不是 TTS、API 本周上线火山方舟且付费。**新增 3 条坑**：Ergo 开放权重≠开源模型、Step 5 正式发布≠权重已开、ScaleDown Toolcall 不能当聊天模型。黑名单不变（LLM7.io、AgentRouter、Zylo AI、UnoRouter、TokenAPI）。


- **2026-12-01 修订**：主表仍 **43 条**，**无新增符合「免卡 + 免充值 + OpenAI 兼容 + 当前可调用」的提供方**。**头部三行重写**：OpenRouter **472 / 13**（与 11-30 相同，最近零价上架仍 11/10）；OpenCode Zen **109 / 82 chat / 10 个双零 chat + 1 个非 chat 零价**（11-30 为 110 / 83 / 11 宽口径，少 1 个模型）；llmperks **232 / 308 / 17（标 16）/ 7 天 +27**；freellm **516 / 31 / 293 在线 / 437 免卡，catalog updated 2026-11-30**。**Google 行补 Carbon / Argon 涨价**（$2/$10 → $4/$20，缓存 $0.10 → $0.20），并注明 OpenRouter 当日 18:50 仍报旧价、聚合侧未同步。**TTS 章节重写**：修正 **Groq Orpheus 不支持中文**（只有英语与阿拉伯语），从中文推荐剔除；新增 **豆包 Seed TTS 3.0** 付费档（$20/百万字符 ≈ ¥0.14/千字符、17 种中文方言、1,000+ 音色、80+ 情感标签、官方未公布固定免费额度）；ZONOS3-Mini 补「普通话在 43 语种内、单次最长 10 分钟」。**新增 3 条坑**：Groq TTS 无中文、Seed TTS 是付费、Grok Build 额度池与单向合并。黑名单不变（LLM7.io、AgentRouter、Zylo AI、UnoRouter、TokenAPI）。

- **2026-11-30 修订**：主表仍 **43 条**，**无新增符合「免卡 + 免充值 + OpenAI 兼容 + 当前可调用」的提供方**。**七牛云 Conatus 延期**：官方活动页结束时间由 11/30 23:59 改为 **2026-12-31 23:59**（内嵌 `status=active`、`shortPeriodText="10.24 - 12.31"`），规则未变，主表行与签到行同步改写，11/26 到期重排改为「11/30 HungerG + 12/1 Carbon + 12/8 Devin + 12/31 七牛云/TokenHub/Hy4」。**HungerG 归属落定**：阶跃星辰与 Qoder 双确认它是 **Step 5 的早期测试版**，今晚 24:00 免费结束、转收费价格未公布，签到行由「官方未认」改为确认并补「参数量/许可证未公布」。**OpenRouter 改 472 / 13**（11/28 为 476 / 13，少 4 个模型、零价不变，最近上架仍 11/10）；**Zen 110 / 83 chat / 11 零价不变**；**llmperks 230 / 311 / 17 在线（标 16）/ 7 天 +27**（11/28 为 225 / 302 / +22）；**freellm 516+ / 31 / 234，checked 11-30**（同值）。**TTS 章节补入 ZONOS3-Mini**（Apache 2.0、800M 总参 / 100M 激活、43 语言、44.1kHz、OpenAI 兼容 `/v1/audio/speech`、8 并发首字 80ms），章节日期改 11/30。**新增 4 条坑**：七牛云延期只改页面、Hyperbolic Free Tier 不能调 inference、free-model.com 验证停在 5/20、DeepSeek V4.2 传闻与官方文档冲突。黑名单不变。

- **2026-11-28 修订**：主表仍 **43 条**，**无新增符合「免卡 + 免充值 + OpenAI 兼容 + 当前可调用」的提供方**。**OpenRouter 改 476 / 13**（11/27 为 477 / 14）：`inclusionai/ling-3.2-flash:free` 下架、同模型转 **$0.30/$0.90**，零价少 1 个即此；**Zen 110 / 83 chat / 11 零价不变**，`seaglass-alpha-free` 仍在、四个下架条目未回归；**llmperks 225 / 302 / 17 在线（标 16）/ 7 天 +22**（11/27 为 224 / 300 / +22）；**freellm 恢复**（连续 4 天 DNS 无解析后 HTTP 200），**516+ / 31 / 234 实测，checked 2026-11-28**。**新增「五、TTS 免费 / 低成本清单」4 行**（Groq Orpheus、Ming-3.0-tts、xKiro、Gemini 3.8 Flash TTS）。**「签到 / 赠额」新增 Kimi for Science**（最高 ¥15 万 / 约 70 亿 token / 12-8 截止 / 申请制），并**修正第三节表头与分隔线错位**（原表头后直接跟了两行数据才出现 `|---|`）。**新增 3 条坑**：OpenRouter `:free` 静默转付费、Kimi for Science 非注册即得、Groq 免费 TTS 仅 100 RPD。变更日志顺延为第六节。

- **2026-11-27 修订**：主表 **43 条**（口径校正：此前写 41 条，实际 43 行），**无新增符合「免卡 + 免充值 + OpenAI 兼容 + 当前可调用」的提供方**；**Inception 由在册提供方改判 ⛔ 停止接入**（Mercury API 与平台 12/28 终止，1 亿 token 口径作废）。**头部与三行主表重写**：OpenRouter **477 / 14**（11/26 为 474 / 14，零价无新增，最近上架仍 11/13）、OpenCode Zen **110 / 83 chat / 11 零价**（11/26 为 108 / 83 / 11，`seaglass-alpha-free` 仍在、四个下架条目未回归）、llmperks **224 / 300 / 17 在线（共 16）/ 7 天 +22**。**签到 / 赠额新增 2 行**：Qoder 科研支持计划（20,000 积分、12/20 截止、非 API）、PolyAI（$100、12/1 注册截止、仅语音 Dialog-RSN-1）。**新增 4 条坑**：Inception 停运与收购传闻边界、AxForge 的 card check 属需卡、llmperks 17/16 自相矛盾、freellm 连续 4 日不可达。**两个候选被筛掉**：AxForge（需 card check）、Isaacus（$100 明写需绑卡）。黑名单不变（LLM7.io、AgentRouter、Zylo AI、UnoRouter、TokenAPI）。

- **2026-11-26 修订**：主表仍 41 条，**无新增符合四项筛选的提供方（连续第九日）**。**头部与快照重写**：freellm 连续第二日 DNS 解析失败、无快照；llmperks **208 / 284 / 16 在线（页面另标 17）/ 7 天 +16**（11/25 为 206/277/+11）。**OpenRouter 行刷新**：官方 API 直查 **474 模型 / 14 零价**，最近零价上架仍 11/13，并注明 2 个 Lyria 预览与 1 个 `openrouter/free` 路由别名不算真模型。**OpenCode Zen 行重写**：直查 **108 模型 / 83 chat / 11 个输入输出双零**，**新增 `seaglass-alpha-free`（11/26 上架、stealth reasoning、1M / 131K、effort 到 max、厂商与数据政策三缺）**；同日确认 `tidepool-alpha-free`、`LongCat 2.5 Free`、`inkling-2-small-free`、`qwen4-max-free` **已从目录整体消失**（不是降到付费），高分表中 LongCat 行标记 ⛔ 已下架。**签到 / 赠额新增 Qoder HungerG 行**（11/23–11/30 24:00、不扣 Credits、不限次数、仅桌面端与 IDE 个人版、到期转收费）。**新增 4 条坑**：Seaglass 三缺、HungerG 归属未定与「不限次数≠无限流」、Zen 条目整体消失需付费 fallback、Anthropic 报告 19% 被误读的口径。
- **2026-11-25 修订**：主表仍 41 条，**无新增符合「免卡 + 免充值 + OpenAI 兼容 + 当前可调用」的提供方（连续第八日）**。**头部与快照重写**：freellm 今日 DNS 解析失败、未获取快照；llmperks **206 / 277 / 16 在线（共 17）/ 7 天 +11**（11/24 为 204/278/+14，模型 +2、端点 −1、新增窗口 −3，连续第三日回落属清退）。**OpenRouter 行刷新**：官方 API 直查 **472 模型 / 14 零价**（11/24 为 473/15），最近零价上架仍为 11/13，−1/−1 属目录波动。**OpenCode Zen 行改写**：直查 **108 模型 / 83 chat / 11 个输入输出双零**（宽口径 chat 15、含仅输出免费 27），`qwen4-max-free` 已不在今日零价清单，补 `jev-1.13-free` 与 `big-pickle`，RPM/TPM 仍未公布。**IteraCompute 行**补「截至 11/25 18:40 未见延期」。**新增 3 条坑**：Zen 三种免费口径、`qwen4-max-preview` 旧 ID 仍计费且夜间涨幅 12.5 倍、freellm 不可达不等于停更。到期时间轴改为 **11/25 已过（Qwen4-Max-Preview）、11/30 七牛云、12/31 TokenHub 与超算互联网**。黑名单不变：LLM7.io、AgentRouter、Zylo AI、UnoRouter、TokenAPI 不收录。

- **2026-11-23 修订**：主表仍 41 条，**无新增符合四项筛选的提供方（连续第六日）**。**头部与快照重写**：freellm 恢复日更 **512+/31/230 实测/433 免卡**（checked 11/23，较 11/14 快照 534+/31/254/454+ 整体下调）；llmperks **217 模型 / 290 端点 / 16 家在线（共 17）/ 7 天 +17**（11/22 为 216/289/+17）。**OpenRouter 行刷新**：官方 API 直查 **477 模型 / 15 零价**，最近零价上架仍 11/13，+1/+1 不是新上架；11/22 的 125 个 ZDR 端点移出无恢复公告。**OpenCode Zen 行改写**：直查 **106 个模型 / 12 个零价**（11/22 为 105/11），`big-pickle-free` 回归，逐条刷新 12 个零价模型（含 `qwen4-max-free`、`mimo-v2.6-flash-free`、`deepseek-v4.1-flash-free`），RPM/TPM 仍未公布。**高分表按 11/23 首页校正**并更新 GLM-5.3-Flash 周用量为 130.4B；签到 / 赠额标题改 11/23，突出 **11/24 IteraCompute 推广截止**；新增 4 条坑（目录回升≠新服务、llmperks 三个 New 两个不可信、GLM-5.4 无 API 日期与权重、Linger 速度模拟档口径）。

- **2026-11-21 修订**：主表仍 41 条，**无新增符合四项筛选的提供方（连续第五日）**。**OpenRouter 行刷新**：官方 API 直查 **476 模型 / 14 零价**（11/20 为 477 / 15），最近零价上架仍 11/13，**已连续 8 天无新增**。**OpenCode Zen 行改写**：直查 <code>/zen/v1/models</code> 得 **104 个模型 / 12 个零价**（13 → 12），逐条列出当前 12 个免费模型，标注 <code>inkling-2-small-free</code> 已从模型表消失、<code>tidepool-alpha-free</code> 与 <code>hy4-flash-free</code> 仍在。**蚂蚁百灵行补注**：官方直连两周限免按 11/06 推算 11/20 到期，截至 11/21 仍无续期或收费公告；**OpenRouter 的 <code>ling-3.2-flash:free</code> 仍在，聚合侧与官方直连不可混为一谈**。**快照重写**：freellm 停在 **11/14**（**连续 7 天**，534/31/254/454）；llmperks **220/289/16 全在线/7 天 +19**（11/20 为 230/310/+21，**端点连续第三日净减**）；高分表 NVIDIA GLM-5.3-Flash 周用量 51.0B → **58.2B**。**新增 3 条坑**：免费池四连降（别把目录收缩读成趋势）、Qwen4-Max 预览版 11/25 下线且禁后端调用、Inkling 2 Mini 只写 open weights 未写许可证。**签到段新增 11/21 到期重排**：11/24 IteraCompute、11/25 Qwen4-Max 预览、11/30 七牛云、12/31 TokenHub。

- **2026-11-20 修订**：主表仍 41 条，**无新增符合四项筛选的提供方**。**头部与快照重写**：freellm 停在 **11/14**（**连续 6 天未刷新**）；llmperks **230 / 310 / 16 全在线 / 7 天 +21**（11/19 为 228 / 317 / +17，端点连续第二日净减）；OpenRouter 官方 API 直查 **477 模型 / 15 零价**（11/19 为 480 / 17，**少 3 模型 2 零价**，最近零价上架仍为 11/13）。**蚂蚁百灵行改写**——Ling-3.2-flash 两周限免按 11/06 上线推算 **11/20 到期**，官方未发续期公告，按到期处理、转 $0.30/$0.90，并提示先确认控制台计费开关。**新增 3 条坑**：OpenAI 新版使用政策 11/20 生效（训练条款 + 模型访问中介事前审批，直接改变中转站合规地位）、llmperks 两个 New 均不可调用（NVIDIA Kimi K3.1 Pro 无 key、Nous Portal 无公开端点）、Ling 3.2 限免到期无公告。到期节点不变：IteraCompute **11/24**、七牛云 **11/30**、TokenHub **12/31**。

- **2026-11-19 修订**：主表 **43 条**（口径校正：此前写 41 条，实际 43 行），**无新增符合「免卡 + 免充值 + OpenAI 兼容 + 当前可调用」的提供方**。**OpenCode Zen 行改写**——免费区由 12 个回到 **13 个**，新增 `tidepool-alpha-free`（2026-11-18 上架、1M / 131K 输出、stealth reasoning、厂商与许可证未披露、仅 OpenCode 客户端），标注 `GLM-5.3-Flash Free` 已于 11/18 下架、`hy4-flash-free` 仍在（1M / 65K），并在门槛列补「三缺，禁止投私有代码」。**Google AI Studio 行补明 Gemini 4 Neon 不在免费层**（仅 Gemini API 付费层、AI Studio / Android Studio 付费层、Pro·Ultra 订阅；$3 / $0.15 / $15，Batch 五折），免费档仍为 Hydrogen / 3.8 Flash / Gemma 4。**OpenRouter 行刷新**为官方 API 直查 **480 模型 / 17 零价**（11/18 为 478 / 17，零价无新增，最近仍是 11/13 的 Ling 3.2 Flash）。**两榜快照**：llmperks **228 / 317 / 16 全在线 / 7 天 +17**（11/18 为 231 / 315 / +15）；freellm 停在 **11/14**，**连续 5 天未刷新，已改标「停更」**。**新增 3 条坑**：stealth 模型三缺、免费目录 ≠ 可调用（NVIDIA Kimi K3.1 Pro 无 key 授权）、freellm 日更停摆。

- **2026-11-18 修订**：主表仍 41 条，**无新增提供方**。**改写 OpenCode Zen 行**——免费区由 14 个降至 **12 个**，记录 `GLM-5.3-Flash Free` 弃用日 2026-11-18、`MiniMax M3.1 Flash Free` 11/17；`LongCat 2.5 Free` 补官方 **100 请求/天**；地区限制与数据政策按官方文档逐条更正（Beam 屏蔽中国含港澳；Inkling 屏蔽欧盟/挪威等；DeepSeek/LongCat/Hy4 零留存，Big Pickle/Iceman/Inkling/Flint 保留并可能训练）。**OpenRouter 行**补 2026-11-18 官方 API 直查口径（478 模型 / 17 零价，最近零价上架 11/13）。**快照重写**：freellm 停在 **534+/31/254/454+（checked 2026-11-14，4 天未刷新）**；llmperks **231/315/16 全在线/7 天 +15**（较 11/13 的 262/356/+26 再降 31 模型、41 端点）。**新增 4 条坑**：Zen 滚动下架、LongCat 100 请求/天为硬限、两榜回落不等于免费池消失、OpenRouter 免费池可官方直查（零价≠免卡）。
- **2026-11-15 修订**：主表新增 2 家免卡免充值 OpenAI 兼容提供方——**IteraCompute Auto**（`https://api.iteracompute.com/v1`，**3,000 万 token/月**，输入+推理+输出合计，每账号仅 1 个在途请求，128K 上下文、单次输出≤8,192 token，月初 00:00 UTC 重置不结转，超额 429 且不自动转付费，**免充值档推广 11/24 00:00 太平洋时间截止**，`Auto` 路由 Qwen3.8-27B / DeepSeek V4.1 等且模型不固定、共享闲置容量无 SLA）、**Inferbase**（`https://api.inferbase.ai/v1`，平台 **5,000 请求/月**，但托管推理免费档仅 **100 请求/天 + 每天 $0.50**，组织级 10 RPM，单次 8,192 输入/1,024 输出，只覆盖输出单价≤$2/M 的模型，BYOK 上游费用另计）。**两条纠错**：OpenRouter 未充值档由「200 请求/日」纠正为官方 **20 RPM / 50 请求/日**（充值达门槛才到 1,000/日，不计免费口径）；Cloudflare Workers AI 纠正为 Inkling 2 Small、GLM-5.3/5.3-Flash、DeepSeek V4 系等需 Workers Paid 或预付 credits，**不再记作免充值免费端点**。新增两条坑（IteraCompute 1 并发与 11/24 截止、Inferbase 平台请求≠免费推理次数）。

- **2026-11-13 修订**：主表仍 41 家，不为「新模型/新端点」虚增提供方；Google AI Studio 行补 Gemini 4 Hydrogen（11/12 发布、11/13 进 freellm 免费目录、免费 RPM/RPD/TPM 未公布）；Cloudflare Workers AI 行补 `@cf/thinkingmachines/inkling-2-small`（8K，10K Neurons/日共享）；Agnes AI 行改标⚠️，仅第三方声称免卡/30 RPM，官方 TokenPlan 未公开免费档日月配额；七牛云 Conatus 行按官方活动页补 1 亿/日无需充值、北京时间零点重置、缓存输入计入、11/30 23:59 到期、用尽即停，**充值 >¥100 才有 10 亿/日不计入免费口径**。freellm 快照更新为 **542+ / 31 / 252 / 462+**（11/13 checked），llmperks **262 / 356 / 15（共 16）/ 7 天 +26**；高分表增 Hydrogen 与 Cloudflare Inkling 并更新榜首周用量；签到表标注 ZCode 今日到期；新增五条坑（Hydrogen 限流、同权重跨端点、Agnes 官方缺口、Glhf 官网 526 不入表、Conatus 充值分层）。

- **2026-11-12 修订**：**主表仍为 41 家，未新增提供方**；更新两行——**OpenRouter** 补入 `ernie-5.5-flash-preview`（`:free`，1M、工具调用、按次限流，经 llmperks / aimap.page / aitujian.cn / OpenRouter 官方集合四处交叉验证）、**OpenCode Zen** 免费清单由 13 个增至 **14 个**（补 `LongCat 2.5`，llmperks 单源、未公布 RPM / 配额）。快照头部更新至 11/12：freellm **536+ / 31 / 245 / 456+**（checked 11/12，连续第五个刷新日）、llmperks **263 / 357 / 15（共 16）/ 7 天 +25**（较 11/11 再回落 5 模型 / 5 端点，连续第二日回撤）。高分模型表按 freellm 11/12 首页校正：榜首 GLM-5.3-Flash 周用量 **37.0B → 38.1B**、Groq `qwen/qwen3.8-27b` 补 **30 RPM / 1,000 RPD / 8,000 TPM / 200,000 TPD**、新增 **Inkling 2 Small (free) 81 分**（1.0M / 131K、200 req/day、周用量 320.2B）、**ERNIE-5.5-Flash-Preview** 与 **LongCat 2.5** 两行（评分栏空是因为两榜均未给分）；LLM7.io 两行保留黑名单标注。llmperks 分类第一给长上下文 Llama 4 Scout 补 **8.1 分**（10.5M，3 家），其余五类与 11/11 一致。改写三段口径说明：**「11 月新增免费模型」明确两榜分叉不可相加**（freellm 仍 3 条、llmperks 本周新增 10 条中 8 条为 UnoRouter 单源）、**榜单口径警告加重**、**11/11 新增三站 11/12 复核仍零命中 + TaoToken 不入主表**。签到 / 赠额标题改 11/12：Hy4 TokenPlan 2.5 折标注 **11/17 与 11/18 口径冲突**（按 11/17 保守执行）、补 **11/25 两项时间锚**（Qwen4-Max 预览下线、文心 5.5 Flash 权重开源，均非额度）、11/13–11/15 密集到期项按今日核实重排。**新增 5 条坑**：TaoToken 推广稿与 Gemini 2.5 Pro 免费层辨析、ERNIE-5.5-Flash-Preview 三种通道不能混、两榜「新增」口径分叉、UnoRouter 污染 llmperks 本周新增、Qwen4-Max 限时预览券不是免费额度。
- **2026-11-11 修订**：主表新增 3 条免卡 OpenAI 兼容提供方——**xKiro**（`https://api.xkiro.com/v1`，**500K tokens/天，Telegram 验证翻倍 1M**，官网称 26 个免费模型但未列名单、并发档 Low、未公布 RPM 与重置时刻；Claude Code 用 Anthropic 协议填 `https://api.xkiro.com`）、**AnyAPI**（`https://api.anyapi.ai/v1`，**100K ANY Token/天**，免费层仅标 free 的模型、总库 400+）、**Routeway**（`https://api.routeway.ai/v1`，**`:free` 模型 5 RPM / 200 RPD，UTC 零点重置**，200+ 模型统一网关）；**三家均未被 freellm / llmperks 收录**（freellm 搜索与 provider 页全部 404），标为需谨慎。签到/赠额新增 17 行（含 3 家新 API 站的领取路径交叉登记；下列 14 条为签到与代金券：超算互联网 1 亿 token + 0.1 元秒杀、百度千帆 20 元券、硅基流动 16 元券、火山方舟每模型 50 万、蚂蚁百灵 20 元券 + 月度 10 元券、阿里云学生 300 元、智谱 AutoClaw 双十一 5,000 万、MiniMax Code 400 积分/天、TRAE 100 积分/天、WPS 灵犀 100 智点/天、AStudio 100 积分/天、商汤小浣熊 300 积分/天、腾讯 ima 50 算力/天、DeepSeek Harness 6 元）。新增 6 条坑：三站无榜单背书、xKiro 三处信息缺口、代金券≠免费额度、超算互联网"用完扣现金余额"、AIHOT 第三方整理页使用边界、DeepSeek Harness 送 6 元不是 6 万 token。主表行数由 38 增至 41，签到赠额由 24 行增至 41 行。快照：freellm **535+/31/244/455+（checked 2026-11-11，恢复日更）**、llmperks **268/362/15（共 16），7 天 +28**（较 11/10 回落 12 模型 / 15 端点）。
- **2026-11-10 修订**：主表新增 2 条——**FreeTheAI**（`https://api.freetheai.org/v1`，**每日签到解锁**，免费模型 **50 请求/天**、00:00 UTC 重置、失败不计数；27 个 Free 模型、模型 ID 带 `fta/` 前缀，覆盖 Z.ai GLM 5.3 / Moonshot K3 / MiniMax M3 等；免卡免充值；MIT 个人项目无 SLA，勿接生产；**旧域名 `api.freetheai.xyz` 与 Discord 指令已全部失效**）、**AI Hub**（`api.aihub.dev`，注册送 **150K tokens/月**、**5 req/min**、1 个 key、仅 Basic models、免费档不允许 overage；**同时兼容 OpenAI Chat Completions / OpenAI Responses / Anthropic Messages 三协议**；⚠️ **未经 freellm 与 llmperks 收录、交叉验证缺失，标为需谨慎**）。「签到 / 赠额」新增 FreeTheAI 行；**AutoClaw（11/08 23:59）与火山方舟 Kimi-K3.1-Pro 五折（11/09）标注已失效**。第二节按 freellm 11/10 快照更新（llmperks 分类第一、快速且强改为 DeepSeek V4.1 Flash 39.5），补 **Upstage Solar Pro4** 新上榜；**澄清 11/08–11/10 实际无新模型进免费池**，11 月三条新增均为 OpenRouter 挂载的 11/03–11/06 条目。新增 3 条坑：FreeTheAI 旧域名失效 + 必须每日签到 + `fta/` 前缀、AI Hub 未交叉验证的旗舰模型免费供给、签到型免费 API 的额度不连续风险。快照：**freellm 532+ / 31 / 241 / 452+**（checked 2026-11-10，连续第三天真刷新）；**llmperks 280 / 377 / 15（共 16）**（7 天 +29，较 11/8 微降 1 模型 / 5 端点但换血加快）。主表行数由 36 增至 38。

- **2026-11-08 修订**：**无新增可核实的免费提供方**——三个候选经核验全部不成立（NVIDIA Kimi K3.1 Pro 是 playground-only、TokenAPI/apiflowx 非 OpenAI 兼容、Nous Portal 无公开 base_url），三条写入「坑与边界」。NVIDIA 行补「K3.1 Pro 不可程序化调用」并校正模型清单。高分模型表按 freellm 11/8 快照整体校正（glm-5.3-flash **92 → 90**、Gemini 3.8 Flash **87 → 84**、Gonka **88 → 84**、OVHcloud **86 → 82**、Step 5 **86 → 无分**；新增 Gemini 3.7 Flash 83、agnes-2.0-flash 83、ModelScope Qwen3.8-Flash-Next 83、OpenCode Zen GLM-5.3 81）。签到赠额：AutoClaw 标注**今日 11/08 23:59 截止**。llmperks **281 / 382 / 15（共 16）**（7 天 +22，较 11/7 的 269/367 回升 12 模型 / 15 端点）；freellm **531+ / 31 / 240 / 451+**（checked 2026-11-08，连续第二天真刷新）。坑与边界共 21 条。

- **2026-11-07 修订**：主表新增 **OptraCloud**（`https://<子域>.optracloud.com/v1`，1.5 亿 **输出** token、输入不计费、60 tok/s、128K 硬顶、手机号双验证、免卡；免费层仅 Qwen3.8-27B）。**OpenCode Zen 行重写**：免费清单实际为 13 个模型，未公布任何 RPM/TPM；新增 `inkling-2-small-free` / `iceman-free` / `crouton-alpha-free`；`Pulse Alpha Free` 11/6 弃用；三个模型对中国大陆与港澳封锁。高分模型表按 freellm 11/7 新快照校正（glm-5.3-flash 92、step-5 86、去掉已不在首页的 Qwen3.8 Max / GLM-5.3 两行，补 LLM7.io 两行并加黑名单标注）。签到赠额新增 **北大 Qoder 全校版（3,000 Credits/月，使用率不足 1/3 收回）/ 清华算力券 2.0（三年 3,000 万）/ 北邮新生算力包**。新增 3 条坑：OptraCloud 的输出 token 口径与 60 tok/s 串行上限、Inkling 2 Small Free 数据可能用于训练、freellm 停更 11 天后数字不升反降。llmperks 刷新至 **269 / 367 / 15（共 16）**（7 天 +16，较 11/6 回升 7 模型 / 10 端点）；freellm 刷新至 **533+ / 31 / 240 / 452+**。

- **2026-11-06 修订**：主表新增 **蚂蚁百灵**（`https://api.ant-ling.com/v1`，Ling-3.2-flash 上线前两周限时免费，560B/25B + 1M + 图像/视频输入，免费期后 $0.30/$0.90 每百万，手机号注册免卡，双协议兼容）。签到赠额新增 Ling-3.2-flash 行并重排。新增 4 条坑：**AgentRouter 不可信**（推广 gist 带返利 + 验证墙 + 重登即签到设计）、**百灵两套 base_url 别混**（`api.ant-ling.com/v1` vs Tbox 的 `api.tbox.cn/api/llm/v1`）、**限免≠不限量**（Ling 3.0/3.1 历史均为有额度会限流）、**「发布即开源」是本周误传**（Hy4 / DeepInfer / Qwen4-27B 三例）。llmperks 刷新至 **262 / 357 / 15（共 16）**（7 天 +22，较 11/5 回撤 8 模型 / 8 端点）；freellm 维持 535+/239/454+（**10/27 快照，已 10 天未刷新，历史最长停更**）。

- **2026-11-05 修订**：主表新增 2 行——**腾讯云 TokenHub**（`https://tokenhub.tencentmaas.com/v1`，每模型独立 100 万 token / 有效期 1 年 / 活动到 12/31 / 实名但不绑卡 / 不开后付费则用完即停）、**FreeLLMAPI**（自托管聚合器，34 家 / 635 端点 / 474 家族 / 理论 74 亿 token 月容量，MIT，需自备上游密钥）。「签到 / 赠额」把 AutoClaw 行更新为 11 月第二周（11/02–11/08 23:59）并补明"只限客户端内用、周结清零"，新增 TokenHub 新人包行。新增 4 条坑：FreeLLMAPI 不能当生产网关（官方自述 + 数据政策盲区 + 主密钥单点）、635 端点 ≠ 635 份额度（含日内容量衰减与锁模型要求）、TokenHub 是聚合层比直连贵、榜单"排名第一"的规则陷阱。llmperks 刷新至 **270 / 365 / 16**（7 天 +23，较 11/4 回撤 7 模型 / 8 端点）；freellm 维持 535+/239/454+。

- **2026-11-04 修订**：主表新增 **腾讯混元**（`api.hunyuan.cloud.tencent.com/v1`，`hunyuan-lite` 长期免费 + Hy4 客户端每日赠额，默认 5 并发）。阿里云百炼额度口径改写为**累计 7,000 万+ / 90 天 / 华北 2 北京地域 / 70+ 模型独立额度**，企业认证可到 1 亿+，补「Token Plan 仅北京地域可抵扣」。签到赠额表把 Hy3 行替换为 **Hy4 / Hy3 双行列**（11/04–11/15 23:59 每日赠额，明确不是 11 天不限量）。新增坑：**LLMjacking 与免费 key 风险**（GTIG/Mandiant，单日超 10 万美元、累计 100 万美元、峰值 1000 次/秒、LiteLLM CVE-2026-40217）。llmperks 刷新至 **277 / 373 / 16**（7 天 +19）；freellm 维持 535+/239/454+（**10/27 快照，已 8 天未刷新**）；free-model.com 标注刷新时间停在 5/20，不建议采用。
- **2026-11-03 修订**：主表新增 2 行——**商汤 SenseNova**（`platform.sensenova.cn`，OpenAI 兼容；6.8 Flash 正式版 11/2 起开放体验，Flash-Lite 消费返赠已于 10/27 下线）、**公安部三所大模型安全 Token 运营平台**（前 100 名通过审核者千万免费 Token，TEE 隐私计算 + 智盾防护 + Token 审计，非普通聚合站）。「签到 / 赠额」按 11/3 活动页重排，新增公安部三所 Token 平台与商汤，移除已结束的 OiiOii（11/04）与 LibTV；补 YC 2027 W27 批次 1200 万美元以上额度（投资换额度）。高分模型表按 freellm 首页口径校正（GLM-5.3-Flash 93 / GLM-5.3 不在 NIM 首页口径、Qwen3.8-27B 86、Qwen3.8 Max 85、GLM-5.3 84），并首次标注 **UnoRouter 单源污染 llmperks 榜单**的问题。新增 3 条坑：灰度型号 `gpt-6.2-astra` 不可接生产、HF「Mythos 5.5 泄露权重」是骗局、榜单收录 ≠ 可用性背书。llmperks 刷新至 277/371/16（7 天 +17）；freellm 首页口径由 541+/249/459+ **向下修订为 535+/239/454+**（仍为 10/27 检查快照）。
- **2026-11-02 修订**：主表新增 4 行——百度千帆（模型端点 OpenAI 兼容 + 搜索接口每月免费 1,500 次，按天发放）、火山方舟（豆包 Seed 实名后每日 200 万 token/模型）、魔芋 AI（双十一新客 2,000 万 / 回归 5,000 万 / 企业 1 亿）、Agnes AI（永久免费全模态，第三方聚合站待核实）；智谱 BigModel 补 GLM-4-Flash 免费档，讯飞星火补 Spark Lite 长期免费。「签到 / 赠额」重写：AutoClaw 换成 11 月第一周新一期（国内 5,000 万 / 国际 4,000 万，到 11/8 23:59），新增魔芋 AI、腾讯混元 Hy3（第 5 次延期到 11/15）、火山方舟 Kimi 抵扣 5 折（到 11/09）、OiiOii（到 11/04）、LibTV、支付宝 PAYATHON（到 12/01）、WorkBuddy 教育公益版（到 11/14），移除已结束的 AutoClaw 1 亿档。新增 6 条坑：DeepSeek 检索已计费、百度 4.9 元只到年底、千帆搜索端点非 OpenAI 兼容、rerank 恒 0.5、无通用兑换码 / 千问口令是支付宝券、天猫 Token 是付费充值；另补火山模型名带前缀与 freellm 0 在线清单。llmperks 刷新至 271/366/16（7 天 +17）；freellm 维持 541+/31/249/459+（**仍是 10/27 快照，站点未更新**）。
- **2026-11-01 修订**：云知声 U2 Flash 移出主表（10/31 24:00 限免结束，11/1 起按 1/0.2/2 元每百万计费），归入「坑与边界」；主表新增阿里云百炼（每模型 100 万 / 70+ 模型 / 90 天）、七牛云 Conatus（每日 1 亿到 11/30）；「签到 / 赠额」重写，补 AutoClaw（11/1 23:59 截止）、华为云码道（到 11/15）、微信小程序成长计划、Qoder、360 纳米 Work；补 Kimi K3.1 Pro「权重免费 ≠ API 免费」、OpenCode Go 付费订阅、Zylo AI 未核实三条坑；llmperks 刷新至 269/367/16（7 天 +17）；freellm 维持 541+/31/249/459+（10/27 快照）。
- **2026-10-31 修订**：云知声 U2 Flash 标注「今日 24:00 结束不限量免费」，补充 11/1 回原价与 1M/128K 口径、限流两种说法；「签到 / 赠额」按 10/31 活动页重写（智谱 ZCode 蹬蹬卡四档到 11/13、商汤小浣熊 3 款限免今日到期、七牛云到 11 月、移除已结束的国家超算）；llmperks 刷新至 269/367/16（7 天 +24）；freellm 维持 541+/31/249/459+（10/27 快照）；补「GPT 5 Kiara 进免费池」未核实不采信的口径。
- **2026-10-30 修订**：按实测反馈移出 LLM7.io（免费档实为 10 万 token/天，GLM-5.3-Flash / DeepSeek V4 Flash 需充值 $5 起），归入「坑与边界」；主表行数由 24 减至 23。
- **2026-10-30**：主表新增云知声 U2 Flash（`https://maas-api.unisound.com/v1`，10/31 前不限量免费，20 RPM / 500 万 TPM，手机验证）；新增「签到 / 赠额」章节（豆包 30 天 8,800、智谱 ZCode 每日 3 亿、七牛云每日 1 亿、商汤 12 万/5 小时、阶跃最高 75 天、美团 LongCat 2000 万、讯飞 10 亿、WorkBuddy Hy4 preview 夜间限免、国家超算夜间免费、腾讯元器 10 万次/月）；补别名静默换模型与 Agent 日志脱敏两条坑；freellm 维持 541+/31/249/459+（10/27 快照）；llmperks 更新为 256/347/16（7 天 +18，属索引口径回撤）。
- **2026-10-29**：新增 OrcaRouter（部分模型免费，`api.orcarouter.ai/v1`）、BazaarLink（6 个免费模型，10 RPM / 60 单位每天）、Aion Labs（每日额度，15 RPM / 20K tokens 每天）三行；补 UnoRouter 不可信提示；freellm 刷新至 541+/31/249/459+；llmperks 257/349/16（7 天 +21）；高分模型评分按 10/29 快照校正（Gonka GLM-5.3-Flash 88、Gemini 3.8 Flash 87）。
- **2026-10-28**：新增 Mistral（约 10 亿 token/月）、SambaNova、Chutes.ai 三行；标注 Google AI Studio 部分模型/地区出现卡验证；OpenCode 免费层补充 MiMo-V2.6-Flash、Nemotron 3 Ultra / 3.5 Lightning / Super VL、Flint 40B、Jev 1.13；freellm 刷新至 534+/31/243/452+。
- **2026-10-26**：整理为独立文件，16 行主表 + 快照 + 窗口期。
