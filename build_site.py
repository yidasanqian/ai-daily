#!/usr/bin/env python3
"""构建 GitHub Pages 站点：归档页 + 速查表 HTML + 日报页（统一导航）。

目录约定
  site/YYYY-MM-DD.html  日报的唯一存放位置（ASCII 文件名，可直接分享）
  免费API速查表.md       速查表源文件
  index.html / api.html  生成物，不要手改

如果根目录出现 AI日报-YYYY-MM-DD.html（每日自动化的产出），本脚本会把它
搬进 site/ 并删除根目录副本，保持仓库里只有一套 ASCII 文件名。

用法：python3 build_site.py
"""
import re, glob, os, html, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(ROOT, "site")
MD = os.path.join(ROOT, "免费API速查表.md")

BASE_CSS = """
:root{color-scheme:light}
*{box-sizing:border-box}
body{margin:0;background:#f4f1ea;color:#16212e;font:17px/1.8 -apple-system,BlinkMacSystemFont,"PingFang SC","Helvetica Neue",sans-serif;-webkit-font-smoothing:antialiased}
main{max-width:880px;margin:24px auto 80px;background:#fffdf9;padding:52px 56px 60px;border:1px solid #e6e1d7;box-shadow:0 12px 40px rgba(52,70,91,.09)}
.kicker{font-size:12px;letter-spacing:.16em;color:#7a8894;text-transform:uppercase}
h1{font-size:30px;line-height:1.45;margin:12px 0 16px;letter-spacing:-.01em;font-weight:800}
.sub{font-size:17px;color:#4d5b68;margin:0 0 26px}
h2{font-size:21px;margin:46px 0 16px;padding-bottom:10px;border-bottom:1px solid #e3e7e8;font-weight:800;scroll-margin-top:16px}
h3{font-size:18px;margin:30px 0 12px;font-weight:800}
p{margin:14px 0}
b{font-weight:700;color:#0f1a26}
a{color:#136a7a;text-decoration:none;border-bottom:1px solid #b9d3d7}
a:hover{border-bottom-color:#136a7a}
code{font-size:12.5px;background:#f2f4f3;padding:2px 5px;border-radius:3px;word-break:break-word;font-family:ui-monospace,SFMono-Regular,Menlo,monospace}
blockquote{margin:18px 0;background:#eff4f4;border-left:3px solid #1f6f7e;padding:12px 18px;font-size:15.5px;line-height:1.8;color:#243442}
blockquote p{margin:8px 0}
blockquote p:first-child{margin-top:0}
blockquote p:last-child{margin-bottom:0}
ul{padding-left:22px;margin:12px 0}
li{margin:9px 0;line-height:1.8}
.tbl{overflow-x:auto;margin:18px 0;border:1px solid #e6eaeb}
table{border-collapse:collapse;width:100%;font-size:13.5px;line-height:1.72;background:#fff}
th,td{border-bottom:1px solid #e6eaeb;padding:10px 11px;vertical-align:top;text-align:left;overflow-wrap:anywhere}
th{background:#f1f5f5;font-size:12.5px;letter-spacing:.03em;color:#35505c;white-space:nowrap;font-weight:700}
tbody tr:nth-child(even){background:#fbfcfc}
tbody tr:last-child td{border-bottom:0}
.tbl td:first-child,.tbl th:first-child{min-width:104px}
.tbl td:nth-child(2){min-width:142px}
.tbl code{white-space:normal}
.sitebar{max-width:880px;margin:18px auto 0;display:flex;gap:18px;align-items:baseline;font-size:13.5px;padding:0 2px;font-family:-apple-system,BlinkMacSystemFont,"PingFang SC",sans-serif}
.sitebar a{color:#5c6b78;text-decoration:none;border-bottom:0}
.sitebar a:hover{color:#136a7a}
.sitebar .sp{margin-left:auto;color:#9aa7b1;font-size:12.5px}
.foot{font-size:13px;color:#6a7783;margin-top:36px;border-top:1px solid #e3e7e8;padding-top:14px;line-height:1.7}
@media(max-width:760px){main{margin:0;padding:30px 20px 44px;border:0}h1{font-size:26px}.sitebar{margin:14px 16px 0;gap:14px}}
"""

NAV = ('<div class="sitebar"><a href="{p}index.html">日报归档</a>'
       '<a href="{p}api.html">免费 API 速查表</a>'
       '<a href="https://github.com/yidasanqian/ai-daily">GitHub</a>'
       '<span class="sp">{tag}</span></div>')
NAV_CSS = (".sitebar{max-width:880px;margin:18px auto 0;display:flex;gap:18px;align-items:baseline;"
           "font-size:13.5px;padding:0 2px;font-family:-apple-system,BlinkMacSystemFont,'PingFang SC',sans-serif}"
           ".sitebar a{color:#5c6b78;text-decoration:none;border-bottom:0}.sitebar a:hover{color:#136a7a}"
           ".sitebar .sp{margin-left:auto;color:#9aa7b1;font-size:12.5px}"
           "@media(max-width:760px){.sitebar{margin:14px 16px 0;gap:14px}}")


# ---------- Markdown → HTML ----------

def inline(text):
    text = text.replace("<br>", "\x00BR\x00").replace("<code>", "\x00CO\x00").replace("</code>", "\x00CC\x00")
    text = html.escape(text, quote=False)
    text = text.replace("\x00BR\x00", "<br>").replace("\x00CO\x00", "<code>").replace("\x00CC\x00", "</code>")
    spans = []

    def keep(m):
        spans.append(m.group(1))
        return f"\x01{len(spans)-1}\x01"

    text = re.sub(r"`([^`]+)`", keep, text)
    text = re.sub(r"\[([^\]]+)\]\((https?://[^\s)]+)\)",
                  lambda m: f'<a href="{html.escape(m.group(2), quote=True)}">{m.group(1)}</a>', text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)
    return re.sub(r"\x01(\d+)\x01", lambda m: f"<code>{spans[int(m.group(1))]}</code>", text)


def md_to_html(md):
    lines = md.split("\n")
    out, i, n = [], 0, len(lines)
    while i < n:
        line = lines[i].rstrip()
        if not line.strip():
            i += 1
            continue
        m = re.match(r"^(#{1,4})\s+(.*)$", line)
        if m:
            lvl, body = len(m.group(1)), inline(m.group(2))
            aid = ""
            if lvl == 2:
                aid = ' id="' + html.escape(re.sub(r"[^\w\u4e00-\u9fff]+", "-", m.group(2))[:40]) + '"'
            out.append(f"<h{lvl}{aid}>{body}</h{lvl}>")
            i += 1
            continue
        if line.startswith(">"):
            buf = []
            while i < n and lines[i].lstrip().startswith(">"):
                buf.append(lines[i].lstrip()[1:].strip())
                i += 1
            out.append("<blockquote>" + "".join(f"<p>{inline(x)}</p>" for x in buf if x.strip()) + "</blockquote>")
            continue
        if line.startswith("|"):
            block = []
            while i < n and lines[i].strip().startswith("|"):
                block.append(lines[i].strip())
                i += 1
            rows = [[c.strip() for c in r.strip("|").split("|")] for r in block]
            if len(rows) >= 2 and re.match(r"^[\s:\-|]+$", "|".join(rows[1])):
                head, body = rows[0], rows[2:]
            else:
                head, body = rows[0], rows[1:]
            th = "".join(f"<th>{inline(c)}</th>" for c in head)
            trs = "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in body)
            out.append(f'<div class="tbl"><table><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table></div>')
            continue
        if re.match(r"^[-*]\s+", line):
            items = []
            while i < n and re.match(r"^[-*]\s+", lines[i].rstrip()):
                items.append(re.sub(r"^[-*]\s+", "", lines[i].rstrip()))
                i += 1
            out.append("<ul>" + "".join(f"<li>{inline(x)}</li>" for x in items) + "</ul>")
            continue
        buf = []
        while i < n and lines[i].strip() and not re.match(r"^(#{1,4}\s|>|\||[-*]\s)", lines[i].rstrip()):
            buf.append(lines[i].strip())
            i += 1
        out.append("<p>" + inline(" ".join(buf)) + "</p>")
    return "\n".join(out)


def build_api():
    body = md_to_html(open(MD, encoding="utf-8").read())
    body = re.sub(r"<h1>.*?</h1>\s*", "", body, count=1)
    page = f"""<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>免费 / 免卡 OpenAI 兼容 API 速查表 · 2026-12-03</title>
<meta name="description" content="免信用卡、免充值、OpenAI 兼容的免费模型 API 清单：base_url、免费额度、限流、门槛与到期时间，附中文 TTS 免费选项。">
<style>{BASE_CSS}</style></head><body>
{NAV.format(p="", tag="更新于 2026-12-03")}
<main>
<div class="kicker">Cheat sheet · 43 providers</div>
<h1>免费 / 免卡 OpenAI 兼容 API 速查表</h1>
<p class="sub">筛选口径：<b>免信用卡、免充值、当前可调用</b>。每条给出 base_url、额度、限流、门槛与到期时间；索引站数字只作对照，不作承诺。厂商自测分数与第三方榜不混排。</p>
<p class="tocline">目录：</p>
{body}
<div class="foot">
<p>本页由 <code>免费API速查表.md</code> 自动生成，与每日日报同源。所有额度以官方页面或官方 API 直查为准；标 ⛔ 的条目已停止接入，标 ⚠️ 的条目缺少第三方交叉验证。</p>
<p>最后更新：2026-12-03 · 主表 43 条 · 数据来源见各条目内链接</p>
</div>
</main>
</body></html>"""
    heads = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', page, re.S)
    links = " · ".join(f'<a href="#{i}">{re.sub(r"<[^>]+>", "", t).split("（")[0]}</a>' for i, t in heads)
    page = page.replace('<p class="tocline">目录：</p>', f'<p class="tocline">目录：{links}</p>')
    page = page.replace("</style>", ".tocline{font-size:14px;color:#4d5b68;border-top:1px solid #e3e7e8;"
                        "border-bottom:1px solid #e3e7e8;padding:12px 0;margin:0 0 8px;line-height:2}\n</style>", 1)
    m = re.search(r"<blockquote>.*?</blockquote>", page, re.S)
    if m:
        page = (page[:m.start()] + '<details class="upd"><summary>2026-12-03 更新摘要（口径变更、新增与排除项）</summary>'
                + m.group(0) + "</details>" + page[m.end():])
        page = page.replace("</style>", ".upd{margin:18px 0;border:1px solid #dfe6e6;border-left:3px solid #1f6f7e;"
                            "background:#f6f9f9;border-radius:0 4px 4px 0}.upd summary{cursor:pointer;padding:12px 18px;"
                            "font-size:14px;font-weight:700;color:#1f6f7e;list-style:none}"
                            ".upd summary::-webkit-details-marker{display:none}.upd summary::before{content:'＋ ';font-weight:700}"
                            ".upd[open] summary::before{content:'－ '}.upd blockquote{margin:0;border-left:0;"
                            "background:transparent;border-top:1px solid #dfe6e6}\n</style>", 1)
    open(os.path.join(ROOT, "api.html"), "w", encoding="utf-8").write(page)


# ---------- 日报：搬运 + 注入导航 ----------

def strip_nav(s):
    s = re.sub(r'<div class="sitebar">.*?</div>\s*', "", s, count=1, flags=re.S)
    return re.sub(r"\.sitebar\{[^\n]*\n?", "", s)


def daily_title(s):
    h = re.search(r"<h1[^>]*>(.*?)</h1>", s, re.S)
    return html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", h.group(1)))).strip() if h else ""


def sync_dailies():
    """根目录的中文名文件优先（每日自动化产出），搬进 site/ 后删除。"""
    os.makedirs(SITE, exist_ok=True)
    moved = 0
    for f in glob.glob(os.path.join(ROOT, "AI日报-*.html")):
        m = re.search(r"(\d{4}-\d{2}-\d{2})", os.path.basename(f))
        if not m:
            continue
        open(os.path.join(SITE, m.group(1) + ".html"), "w", encoding="utf-8").write(
            strip_nav(open(f, encoding="utf-8").read()))
        os.remove(f)
        moved += 1

    items = []
    for f in sorted(glob.glob(os.path.join(SITE, "*.html"))):
        m = re.search(r"(\d{4}-\d{2}-\d{2})", os.path.basename(f))
        if not m:
            continue
        d = m.group(1)
        s = strip_nav(open(f, encoding="utf-8").read())
        title = daily_title(s)
        num = re.search(r"第\s*(\d+)\s*期", s)
        tag = f"第 {num.group(1)} 期 · {d}" if num else d
        idx = s.find(">", s.find("<body")) + 1
        s = s[:idx] + "\n" + NAV.format(p="../", tag=tag) + s[idx:]
        if "</style>" in s:
            s = s.replace("</style>", NAV_CSS + "\n</style>", 1)
        open(f, "w", encoding="utf-8").write(s)
        items.append((d, title))
    items.sort(reverse=True)
    return items, moved


def build_index(items):
    latest_d, latest_t = items[0]
    groups = {}
    for d, t in items:
        groups.setdefault(d[:7], []).append((d, t))
    months = []
    for ym in sorted(groups, reverse=True):
        rows = "".join(
            f'<li><a href="site/{d}.html"><span class="d">{d}</span>'
            f'<span class="t">{html.escape(t) or "（无标题）"}</span></a></li>'
            for d, t in groups[ym])
        y, m = ym.split("-")
        months.append(f'<section class="m"><h2>{y} 年 {int(m)} 月<span class="c">{len(groups[ym])} 期</span></h2>'
                      f'<ol class="list">{rows}</ol></section>')
    page = f"""<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>AI 日报归档 · 每日 AI Coding 与免费 API</title>
<meta name="description" content="每日 AI 领域重要动态，侧重 AI coding 与 agent 工作流，附免卡免充值 OpenAI 兼容 API 与中文 TTS 清单。">
<style>{BASE_CSS}
.hero{{display:block;border:1px solid #dfe6e6;border-left:3px solid #1f6f7e;background:#f6f9f9;padding:18px 22px;margin:0 0 14px;border-radius:0 4px 4px 0}}
.hero .lab{{font-size:12px;letter-spacing:.12em;color:#1f6f7e;font-weight:700}}
.hero .dt{{font-size:13px;color:#6a7783;margin-top:6px;display:block}}
.hero strong{{display:block;font-size:20px;line-height:1.5;margin-top:6px;color:#0f1a26;font-weight:800}}
.hero:hover strong{{color:#136a7a}}
.meta{{font-size:14px;color:#6a7783;margin:18px 0 0;padding-top:14px;border-top:1px solid #e3e7e8}}
.m h2{{font-size:15px;letter-spacing:.06em;color:#35505c;margin:34px 0 0;padding-bottom:9px;border-bottom:1px solid #e3e7e8;font-weight:700;display:flex;justify-content:space-between;align-items:baseline;border-top:0}}
.m h2 .c{{font-size:12px;color:#93a0ab;font-weight:600;letter-spacing:0}}
.list{{list-style:none;padding:0;margin:0}}
.list li{{border-bottom:1px solid #eef1f1;margin:0}}
.list a{{display:flex;gap:16px;padding:13px 2px;align-items:baseline;border-bottom:0}}
.list a:hover .t{{color:#136a7a}}
.list .d{{font-size:13px;color:#9aa7b1;font-variant-numeric:tabular-nums;flex:0 0 84px;padding-top:2px}}
.list .t{{color:#1b2836;font-size:16px;line-height:1.6}}
@media(max-width:760px){{.list a{{flex-direction:column;gap:2px}}.list .d{{flex:none}}}}
</style></head><body>
{NAV.format(p="", tag=f"{len(items)} 期")}
<main>
<div class="kicker">Archive · {len(items)} issues</div>
<h1>AI 日报归档</h1>
<p class="sub">每日 AI 领域重要动态，侧重 AI coding 与 agent 工作流；同时跟踪免卡、免充值、OpenAI 兼容的免费模型 API 与支持中文音色的 TTS。每条都标注一手来源与口径边界。</p>
<a class="hero" href="site/{latest_d}.html"><span class="lab">最新一期</span><strong>{html.escape(latest_t)}</strong><span class="dt">{latest_d}</span></a>
<p class="meta">配套速查表：<a href="api.html">免费 API 速查表</a> · 收录 43 家免卡提供方的 base_url、额度、限流与到期时间。</p>
{''.join(months)}
<div class="foot">
<p>纯静态站点，GitHub Pages 托管；页面均为自包含 HTML，无外部脚本与字体依赖。</p>
<p>内容以官方发布、官方 API 直查与一手报道为准；标注「厂商口径」「未复现」的数字不作为承诺。</p>
</div>
</main>
</body></html>"""
    open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(page)


def main():
    build_api()
    items, moved = sync_dailies()
    if not items:
        sys.exit("site/ 下没有日报")
    build_index(items)
    open(os.path.join(ROOT, ".nojekyll"), "w").close()
    print(f"api.html 生成 · 搬运 {moved} 个根目录文件 · index.html {len(items)} 期 · site/ 同步完成")


if __name__ == "__main__":
    main()