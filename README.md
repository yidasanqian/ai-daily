# AI 日报

每日 AI 领域重要动态，侧重 **AI coding 与 agent 工作流**；同时跟踪**免卡、免充值、OpenAI 兼容**的免费模型 API，支持**中文音色**的 TTS，以及**免卡、免充值**的免费图片（文生图 / 图生图 / 图像编辑）API。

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
api.html                   速查表首页 = 主表（43 家提供方），其余六节从表头胶囊跳转（生成物）
api/1-providers.html       旧链接跳转存根，指向 ../api.html
api/2-top-models.html      分节页：免费池里的高分模型
api/3-credits.html         分节页：签到 / 赠额与到期时间
api/4-pitfalls.html        分节页：坑与边界
api/5-tts.html             分节页：TTS 免费 / 低成本清单
api/6-images.html          分节页：免费图片 API 清单
api/6-changelog.html       旧链接跳转存根，指向 7-changelog.html
api/7-changelog.html       分节页：变更日志
site/YYYY-MM-DD.html       每期日报（唯一存放位置，ASCII 文件名）
api.html + api/N-*.html    速查表，HTML 即源文件，日常直接改这里
_source/免费API速查表.md    历史模板，只在整体重排版时用 --from-md 重建
build_site.py              重建归档页、注入导航；默认不动速查表
check_site.py              发布前校验速查表标签闭合
```

日报只有一套文件：`site/` 下的 ASCII 名。仓库里不再保留中文名副本。

速查表以 HTML 为源：主表在 `api.html` 首屏，其余六节各自成页，单页最大约 115KB，
改哪节读哪节，不必加载全量。`_source/免费API速查表.md` 只是当初的排版模板，
`python3 build_site.py --from-md` 会用它整体重建（会覆盖手工改动，慎用）。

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