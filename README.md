# AI 日报

每日 AI 领域重要动态，侧重 **AI coding 与 agent 工作流**；同时跟踪**免卡、免充值、OpenAI 兼容**的免费模型 API，以及支持**中文音色**的 TTS。

- 站点：https://yidasanqian.github.io/ai-daily/
- 速查表：https://yidasanqian.github.io/ai-daily/api.html

## 内容口径

- 每条都标一手来源；厂商自测分数不与第三方榜混排。
- 「免费」= 免信用卡、免充值、当前可调用，以官方页面或官方 API 直查为准。
- 索引站（freellm、llmperks）的数字只作对照，不作承诺。
- 标注「未复现」「厂商口径」的数字不作为采购或上线依据。

## 结构

```
index.html                 归档页（生成物）
api.html                   速查表首页 = 主表（43 家提供方），其余五节从表头胶囊跳转（生成物）
api/1-providers.html       旧链接跳转存根，指向 ../api.html
api/2-top-models.html      分节页：免费池里的高分模型
api/3-credits.html         分节页：签到 / 赠额与到期时间
api/4-pitfalls.html        分节页：坑与边界
api/5-tts.html             分节页：TTS 免费 / 低成本清单
api/6-changelog.html       分节页：变更日志
site/YYYY-MM-DD.html       每期日报（唯一存放位置，ASCII 文件名）
免费API速查表.md           速查表源文件（按 ## 分节，一节一页）
build_site.py              一键构建：md 转 HTML、切分节、生成归档、注入导航
```

日报只有一套文件：`site/` 下的 ASCII 名。仓库里不再保留中文名副本。

速查表按 `##` 分节：主表放在 `api.html` 首屏（打开就能查），其余五节各自成页，
单页最大约 55KB，不会一次把 128KB 全塞进上下文。新增或改名分节时，同步改
`build_site.py` 里的 `SECTION_META`（slug、短标题、一句话说明）。

归档页 `index.html` 左侧是 month/day 导航：按月分组、日期做成芯片，当前一期高亮；
窄屏折叠成月份胶囊。

每个日报页、速查表页也带同一套月/日悬浮导航（≥1280px 常驻左侧，1100–1280px 收成
「月/日」按钮，≤760px 隐藏）；右下角固定「返回顶部」按钮。

如果每日自动化在根目录生成了 `AI日报-YYYY-MM-DD.html`，`build_site.py` 会把它搬进
`site/` 并删除根目录那份——所以 `.gitignore` 里挡掉了这个模式，避免两套文件被一起提交。

## 发布

```bash
./publish.sh
```

`publish.sh` 一条命令干完全部：重建站点 → 提交（消息用当期日期）→ 推送 →
轮询 Pages 直到构建到当前 commit → 校验目标页返回 200。没有变更时自动跳过提交。

输出只有两种结果：

```
PUBLISHED 2026-12-03 pages=built http=200
URL https://yidasanqian.github.io/ai-daily/site/2026-12-03.html
```

`PUSHED_UNVERIFIED` 表示推送成功但 Pages 两分钟内没就绪，需要人工看一眼。

手动分步（调试用）：

```bash
python3 build_site.py && git add -A && git commit -m "日报 YYYY-MM-DD" && git push
```

GitHub Pages 从 `main` 分支根目录发布，`.nojekyll` 已就位。推送后约 30 秒生效。