#!/usr/bin/env python3
"""扫描 AI日报-YYYY-MM-DD.html，生成 site/ 下的 ASCII 文件名副本与归档页 index.html。"""
import re, glob, os, html, shutil, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(ROOT, "site")

def read_title(path):
    s = open(path, encoding="utf-8", errors="ignore").read()
    h = re.search(r"<h1[^>]*>(.*?)</h1>", s, re.S)
    if not h:
        return ""
    t = re.sub(r"<[^>]+>", "", h.group(1))
    return html.unescape(re.sub(r"\s+", " ", t)).strip()

def main():
    os.makedirs(SITE, exist_ok=True)
    items = []
    for f in glob.glob(os.path.join(ROOT, "AI日报-*.html")):
        m = re.search(r"(\d{4}-\d{2}-\d{2})", os.path.basename(f))
        if not m:
            continue
        d = m.group(1)
        shutil.copyfile(f, os.path.join(SITE, d + ".html"))
        items.append((d, read_title(f)))
    items.sort(reverse=True)
    if not items:
        sys.exit("没有找到 AI日报-*.html")

    latest_d, latest_t = items[0]
    groups = {}
    for d, t in items:
        groups.setdefault(d[:7], []).append((d, t))

    months = []
    for ym in sorted(groups, reverse=True):
        rows = "".join(
            f'<li><a href="site/{d}.html"><span class="d">{d}</span>'
            f'<span class="t">{html.escape(t) or "（无标题）"}</span></a></li>'
            for d, t in groups[ym]
        )
        y, m = ym.split("-")
        months.append(f'<section class="m"><h2>{y} 年 {int(m)} 月<span class="c">{len(groups[ym])} 期</span></h2><ol class="list">{rows}</ol></section>')

    page = f"""<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>AI 日报归档 · 每日 AI Coding 与免费 API</title>
<meta name="description" content="每日 AI 领域重要动态，侧重 AI coding 与 agent 工作流，附免卡免充值 OpenAI 兼容 API 与中文 TTS 清单。">
<style>
:root{{color-scheme:light}}
*{{box-sizing:border-box}}
body{{margin:0;background:#f4f1ea;color:#16212e;font:17px/1.8 -apple-system,BlinkMacSystemFont,"PingFang SC","Helvetica Neue",sans-serif;-webkit-font-smoothing:antialiased}}
main{{max-width:880px;margin:32px auto 80px;background:#fffdf9;padding:52px 56px 60px;border:1px solid #e6e1d7;box-shadow:0 12px 40px rgba(52,70,91,.09)}}
.kicker{{font-size:12px;letter-spacing:.16em;color:#7a8894;text-transform:uppercase}}
h1{{font-size:32px;line-height:1.4;margin:10px 0 12px;font-weight:800;letter-spacing:-.01em}}
.sub{{font-size:17px;color:#4d5b68;margin:0 0 26px}}
a{{color:#136a7a;text-decoration:none}}
.hero{{display:block;border:1px solid #dfe6e6;border-left:3px solid #1f6f7e;background:#f6f9f9;padding:18px 22px;margin:0 0 14px;border-radius:0 4px 4px 0}}
.hero .lab{{font-size:12px;letter-spacing:.12em;color:#1f6f7e;font-weight:700}}
.hero .dt{{font-size:13px;color:#6a7783;margin-top:6px}}
.hero strong{{display:block;font-size:20px;line-height:1.5;margin-top:6px;color:#0f1a26;font-weight:800}}
.hero:hover strong{{color:#136a7a}}
.meta{{font-size:14px;color:#6a7783;margin:18px 0 0;padding-top:14px;border-top:1px solid #e3e7e8}}
.meta a{{border-bottom:1px solid #b9d3d7}}
.m h2{{font-size:15px;letter-spacing:.06em;color:#35505c;margin:34px 0 0;padding-bottom:9px;border-bottom:1px solid #e3e7e8;font-weight:700;display:flex;justify-content:space-between;align-items:baseline}}
.m h2 .c{{font-size:12px;color:#93a0ab;font-weight:600;letter-spacing:0}}
.list{{list-style:none;padding:0;margin:0}}
.list li{{border-bottom:1px solid #eef1f1}}
.list a{{display:flex;gap:16px;padding:13px 2px;align-items:baseline}}
.list a:hover .t{{color:#136a7a}}
.list .d{{font-size:13px;color:#9aa7b1;font-variant-numeric:tabular-nums;flex:0 0 84px;padding-top:2px}}
.list .t{{color:#1b2836;font-size:16px;line-height:1.6}}
.foot{{font-size:13px;color:#6a7783;margin-top:40px;border-top:1px solid #e3e7e8;padding-top:14px;line-height:1.7}}
@media(max-width:760px){{main{{margin:0;padding:30px 20px 44px;border:0}}h1{{font-size:26px}}.list a{{flex-direction:column;gap:2px}}.list .d{{flex:none}}}}
</style></head><body>
<main>
<div class="kicker">Archive · {len(items)} issues</div>
<h1>AI 日报归档</h1>
<p class="sub">每日 AI 领域重要动态，侧重 AI coding 与 agent 工作流；同时跟踪免卡、免充值、OpenAI 兼容的免费模型 API 与支持中文音色的 TTS。每条都标注一手来源与口径边界，厂商自测分数不与第三方榜混排。</p>

<a class="hero" href="site/{latest_d}.html">
  <span class="lab">最新一期</span>
  <strong>{html.escape(latest_t)}</strong>
  <span class="dt">{latest_d}</span>
</a>

<p class="meta">配套速查表：<a href="免费API速查表.md">免费API速查表.md</a> · 收录 43 家免卡提供方的 base_url、额度、限流与到期时间。共 {len(items)} 期。</p>

{''.join(months)}

<div class="foot">
<p>本站为纯静态页面，由 GitHub Pages 托管；每期日报为单个自包含 HTML，无外部脚本与字体依赖。</p>
<p>内容以官方发布、官方 API 直查与一手报道为准；标注「厂商口径」「未复现」的数字不作为承诺。</p>
</div>
</main>
</body></html>"""

    with open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8") as fh:
        fh.write(page)
    open(os.path.join(ROOT, ".nojekyll"), "w").close()
    print(f"index.html 已生成：{len(items)} 期，最新 {latest_d}")
    print(f"site/ 已同步：{len(items)} 个文件")

if __name__ == "__main__":
    main()