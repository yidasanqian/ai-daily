#!/usr/bin/env python3
"""构建 GitHub Pages 站点：归档页 + 速查表（分节多页）+ 日报页（统一导航）。

目录约定
  site/YYYY-MM-DD.html        日报的唯一存放位置（ASCII 文件名）
  免费API速查表.md             速查表源文件（按 ## 分节）
  index.html                  归档页（生成物）
  api.html                    速查表首页（生成物）
  api/N-slug.html             速查表分节页（生成物）
  build_site.py               本脚本

日报直接写到 site/YYYY-MM-DD.html 即可，不需要中转。若根目录仍出现
AI日报-YYYY-MM-DD.html（旧习惯或手滑），本脚本会把它搬进 site/ 并删除原件。

用法：python3 build_site.py
"""
import re, glob, os, html, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(ROOT, "site")
API = os.path.join(ROOT, "api")
MD = os.path.join(ROOT, "_source", "免费API速查表.md")

BASE_CSS = """
:root{color-scheme:light}
*{box-sizing:border-box}
body{margin:0;background:#f4f1ea;color:#16212e;font:17px/1.8 -apple-system,BlinkMacSystemFont,"PingFang SC","Helvetica Neue",sans-serif;-webkit-font-smoothing:antialiased}
main{max-width:880px;margin:24px auto 80px;background:#fffdf9;padding:52px 56px 60px;border:1px solid #e6e1d7;box-shadow:0 12px 40px rgba(52,70,91,.09)}
.kicker{font-size:12px;letter-spacing:.16em;color:#7a8894;text-transform:uppercase}
h1{font-size:30px;line-height:1.45;margin:12px 0 16px;letter-spacing:-.01em;font-weight:800}
.sub{font-size:17px;color:#4d5b68;margin:0 0 26px}
h2{font-size:20px;margin:42px 0 14px;padding-bottom:10px;border-bottom:1px solid #e3e7e8;font-weight:800;scroll-margin-top:16px}
h3{font-size:17px;margin:28px 0 10px;font-weight:800}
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
.sitebar{max-width:880px;margin:0 auto;display:flex;gap:18px;align-items:baseline;font-size:13.5px;padding:11px 2px 10px;font-family:-apple-system,BlinkMacSystemFont,"PingFang SC",sans-serif;position:sticky;top:0;z-index:30;background:#f4f1ea;border-bottom:1px solid #eae4d9}
.sitebar a{color:#5c6b78;text-decoration:none;border-bottom:0}
.sitebar a:hover{color:#136a7a}
.sitebar .sp{margin-left:auto;color:#9aa7b1;font-size:12.5px}
.foot{font-size:13px;color:#6a7783;margin-top:36px;border-top:1px solid #e3e7e8;padding-top:14px;line-height:1.7}
.secnav{display:flex;flex-wrap:wrap;gap:8px;align-items:center;font-size:14px;margin:0 0 10px;position:sticky;top:45px;z-index:20;background:#fffdf9;padding:10px 0 8px;box-shadow:0 1px 0 #eeeae2}
.secnav a{border-bottom:0;padding:3px 10px;background:#eff4f4;border-radius:3px;color:#26606d;font-weight:600}
.secnav a:hover{background:#e2eded}
.secnav .on{background:#1f6f7e;color:#fff}
.pager{display:flex;justify-content:space-between;gap:16px;margin:36px 0 0;padding-top:16px;border-top:1px solid #e3e7e8;font-size:15px}
.pager a{border-bottom:0;max-width:48%}
.pager .r{text-align:right;margin-left:auto}
.cards{display:grid;gap:12px;margin:22px 0 0}
.card{display:block;border:1px solid #e4e8e9;border-left:3px solid #1f6f7e;background:#fff;padding:16px 20px;border-radius:0 4px 4px 0}
.card:hover{background:#f8fbfb}
.card b{display:block;font-size:17px;margin-bottom:4px}
.card span{color:#4d5b68;font-size:14.5px;line-height:1.7}
.card em{display:block;margin-top:6px;font-style:normal;font-size:12.5px;color:#93a0ab}
.stats{display:grid;grid-template-columns:repeat(3,1fr);gap:1px;background:#e4e8e9;border:1px solid #e4e8e9;margin:22px 0}
.stats div{background:#fff;padding:14px 16px}
.stats b{display:block;font-size:22px;font-weight:800;color:#0f1a26;line-height:1.3}
.stats span{font-size:12.5px;color:#6a7783}
@media(max-width:760px){main{margin:0;padding:30px 20px 44px;border:0}h1{font-size:26px}.sitebar{margin:14px 16px 0;gap:14px}.stats{grid-template-columns:1fr 1fr}.pager{flex-direction:column}.pager a{max-width:100%}}
"""

NAV = ('<div class="sitebar"><a href="{p}index.html">日报归档</a>'
       '<a href="{p}api.html">免费 API 速查表</a>'
       '<a href="https://github.com/yidasanqian/ai-daily">GitHub</a>'
       '<span class="sp">{tag}</span></div>')
NAV_CSS = (".sitebar{max-width:880px;margin:0 auto;display:flex;gap:18px;align-items:baseline;"
           "font-size:13.5px;padding:11px 2px 10px;font-family:-apple-system,BlinkMacSystemFont,'PingFang SC',sans-serif;"
           "position:sticky;top:0;z-index:30;background:#f4f1ea;border-bottom:1px solid #eae4d9}"
           ".sitebar a{color:#5c6b78;text-decoration:none;border-bottom:0}.sitebar a:hover{color:#136a7a}"
           ".sitebar .sp{margin-left:auto;color:#9aa7b1;font-size:12.5px}"
           "@media(max-width:760px){.sitebar{margin:14px 16px 0;gap:14px}}")


TOP_CSS = ("/*totop*/html{scroll-behavior:smooth}"
           ".totop{position:fixed;right:18px;bottom:22px;z-index:40;width:40px;height:40px;border-radius:50%;"
           "background:rgba(31,111,126,.92);color:#fff;display:flex;align-items:center;justify-content:center;"
           "font-size:17px;line-height:1;text-decoration:none;border:0;box-shadow:0 6px 18px rgba(52,70,91,.22)}"
           ".totop:hover{background:#1f6f7e;color:#fff}"
           "@media(max-width:760px){.totop{right:12px;bottom:14px;width:36px;height:36px;font-size:15px}}/*/totop*/")

TOP_HTML = ('<!--totop--><a class="totop" href="#" aria-label="返回顶部" title="返回顶部" '
            'onclick="window.scrollTo({top:0,behavior:\'smooth\'});return false;">↑</a><!--/totop-->')


RAIL_CSS = ("/*mnav*/.mnav{position:fixed;left:10px;top:64px;z-index:35;font-size:12.5px;"
            "font-family:-apple-system,BlinkMacSystemFont,'PingFang SC',sans-serif}"
            ".mnav-t{width:38px;height:38px;border:1px solid #e0dad0;background:#fffdf9;border-radius:4px;"
            "cursor:pointer;font-size:11px;line-height:1.15;color:#35505c;font-weight:700;padding:0}"
            ".mnav-t:hover{border-color:#1f6f7e;color:#1f6f7e}"
            ".mnav-b{display:none;margin-top:8px;width:152px;background:#fffdf9;border:1px solid #e6e1d7;"
            "border-radius:4px;padding:10px 11px;max-height:calc(100vh - 130px);overflow:auto;"
            "box-shadow:0 10px 28px rgba(52,70,91,.13)}"
            ".mnav.open .mnav-b{display:block}"
            ".mnav .sh{font-size:10.5px;letter-spacing:.12em;color:#9aa7b1;margin:0 0 9px}"
            ".mnav .mo{margin:0 0 12px}"
            ".mnav .mt{display:flex;justify-content:space-between;align-items:baseline;font-weight:700;"
            "font-size:12px;color:#35505c;margin-bottom:5px}"
            ".mnav .mt span{font-size:11px;color:#a8b2bb;font-weight:600}"
            ".mnav .days{display:grid;grid-template-columns:repeat(4,1fr);gap:3px}"
            ".mnav .days a{display:block;text-align:center;padding:2px 0;border-radius:3px;background:#f1f4f4;"
            "color:#5c6b78;text-decoration:none;border-bottom:0;font-variant-numeric:tabular-nums;font-size:11.5px}"
            ".mnav .days a:hover{background:#e2eded;color:#136a7a}"
            ".mnav .days a.on{background:#1f6f7e;color:#fff}"
            "@media(min-width:1280px){.mnav{width:152px}.mnav-t{display:none}.mnav-b{display:block}}"
            "@media(max-width:900px){.mnav{top:56px;left:8px}}"
            "@media(max-width:760px){.mnav{display:none}}/*/mnav*/")

RAIL = ('<!--mnav--><nav class="mnav" id="mnav">'
        '<button class="mnav-t" type="button" onclick="document.getElementById(\'mnav\').classList.toggle(\'open\')">'
        '月<br>日</button><div class="mnav-b"><div class="sh">按月浏览</div>{body}</div></nav><!--/mnav-->')


def rail_html(items, current, prefix):
    groups = {}
    for d, _ in items:
        groups.setdefault(d[:7], []).append(d)
    out = []
    for ym in sorted(groups, reverse=True):
        y, m = ym.split("-")
        chips = "".join(
            f'<a class="{"on" if d == current else ""}" href="{prefix}{d}.html">{d[8:]}</a>'
            for d in sorted(groups[ym], reverse=True))
        out.append(f'<div class="mo"><div class="mt">{y} 年 {int(m)} 月<span>{len(groups[ym])}</span></div>'
                   f'<div class="days">{chips}</div></div>')
    return RAIL.format(body="".join(out))

UPDATED = "2026-12-03"

# 分节页的副标题与 slug，顺序与 md 的 ## 顺序一致
SECTION_META = [
    ("providers", "免卡提供方主表", "43 家提供方的 base_url、免费额度、限流与门槛，一张表查完。"),
    ("top-models", "免费池里的高分模型", "当前得分最高的模型、上下文与周用量。"),
    ("credits", "签到 / 赠额与到期时间", "新客券、学生额度、科研计划与截止日期。"),
    ("pitfalls", "坑与边界", "看起来免费、实际要卡要充值，或随时会消失的条目。"),
    ("tts", "TTS 免费 / 低成本清单", "支持中文音色的免费 / 低成本方案，含可本地部署的权重。"),
    ("images", "免费图片 API 清单", "免卡、免充值的文生图 / 图生图 / 图像编辑 API，含每日赠额与可自部署权重。"),
    ("changelog", "变更日志", "每一版改了什么，按日期倒序。"),
]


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


def label_for(i, sec):
    return SECTION_META[i][1] if i < len(SECTION_META) else short_title(sec["title"])


def short_title(t):
    t = re.sub(r"<[^>]+>", "", t)
    t = t.split("、", 1)[1] if "、" in t else t
    return t.split("（")[0].strip()


def split_sections(md):
    pre, secs, cur = [], [], None
    for ln in md.split("\n"):
        if ln.startswith("## "):
            if cur:
                secs.append(cur)
            cur = {"title": ln[3:].strip(), "lines": []}
        elif cur is None:
            pre.append(ln)
        else:
            cur["lines"].append(ln)
    if cur:
        secs.append(cur)
    return "\n".join(pre), secs


def page_shell(title, desc, kicker, body, nav, tag, extra_css=""):
    return f"""<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<style>{BASE_CSS}{TOP_CSS}{extra_css}</style></head><body>
{NAV.format(p="{p}", tag=tag)}
<main>
<div class="kicker">{kicker}</div>
<h1>{title}</h1>
<p class="sub">{desc}</p>
{body}
<div class="foot">
<p>本页由 <code>免费API速查表.md</code> 自动生成，与每日日报同源。额度以官方页面或官方 API 直查为准；⛔ 表示已停止接入，⚠️ 表示缺少第三方交叉验证。</p>
<p>最后更新：{UPDATED} · 主表 43 条</p>
</div>
</main>
{TOP_HTML}
</body></html>"""


def build_api_pages(items):
    md = open(MD, encoding="utf-8").read()
    pre, secs = split_sections(md)
    os.makedirs(API, exist_ok=True)

    def pills(cur, root=False):
        parts = ['<div class="secnav">']
        for j, sec in enumerate(secs):
            if j == 0:
                href = "api.html" if root else "../api.html"
            else:
                href = (f"api/{j+1}-{SECTION_META[j][0]}.html" if root
                        else f"{j+1}-{SECTION_META[j][0]}.html")
            cls = ' class="on"' if j == cur else ""
            parts.append(f'<a{cls} href="{href}">{label_for(j, sec)}</a>')
        parts.append("</div>")
        return "".join(parts)

    def body_of(sec):
        h = md_to_html("## " + sec["title"] + "\n" + "\n".join(sec["lines"]))
        return re.sub(r"<h2[^>]*>.*?</h2>\s*", "", h, count=1)

    # 首页 = 主表（section 1），其余五节作为入口卡放在表后
    pre_html = re.sub(r"<h1>.*?</h1>\s*", "", md_to_html(pre), count=1)
    m = re.search(r"<blockquote>.*?</blockquote>", pre_html, re.S)
    upd = ""
    if m:
        upd = ('<details class="upd"><summary>' + UPDATED +
               ' 更新摘要（口径变更、新增与排除项）</summary>' + m.group(0) + "</details>")
        pre_html = pre_html[:m.start()] + pre_html[m.end():]
    upd_css = (".upd{margin:16px 0 20px;border:1px solid #dfe6e6;border-left:3px solid #1f6f7e;background:#f6f9f9;"
               "border-radius:0 4px 4px 0}.upd summary{cursor:pointer;padding:12px 18px;font-size:14px;"
               "font-weight:700;color:#1f6f7e;list-style:none}.upd summary::-webkit-details-marker{display:none}"
               ".upd summary::before{content:'＋ ';font-weight:700}.upd[open] summary::before{content:'－ '}"
               ".upd blockquote{margin:0;border-left:0;background:transparent;border-top:1px solid #dfe6e6}")

    cards = "".join(
        f'<a class="card" href="api/{j+1}-{SECTION_META[j][0]}.html"><b>{label_for(j, secs[j])}</b>'
        f'<span>{SECTION_META[j][2] if j < len(SECTION_META) else ""}</span>'
        f'<em>第 {j+1} / {len(secs)} 节</em></a>'
        for j in range(1, len(secs)))

    stats = (f'<div class="stats"><div><b>43</b><span>免卡提供方</span></div>'
             f'<div><b>{len(secs)}</b><span>分节</span></div>'
             f'<div><b>{UPDATED}</b><span>最后更新</span></div></div>')

    body = (stats + pills(0, root=True) + upd + body_of(secs[0])
            + '<h2>其余章节</h2><div class="cards">' + cards + "</div>")
    page = page_shell("免费 / 免卡 OpenAI 兼容 API 速查表",
                      "免信用卡、免充值、当前可调用。主表在前，其余五节按需跳转。",
                      "Cheat sheet · main sheet", body, "", f"更新于 {UPDATED}", upd_css)
    page = page.replace('href="{p}index.html"', 'href="index.html"').replace('href="{p}api.html"', 'href="api.html"')
    if items:
        page = page.replace("</style>", RAIL_CSS + "\n</style>", 1)
        page = page.replace("<main>", rail_html(items, None, "site/") + "\n<main>", 1)
    open(os.path.join(ROOT, "api.html"), "w", encoding="utf-8").write(page)

    # 1-providers.html 变成跳转存根，保住旧链接
    stub = ('<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">'
            '<title>免卡提供方主表 · 已移到首页</title><link rel="canonical" href="../api.html">'
            '<meta http-equiv="refresh" content="0;url=../api.html"></head>'
            '<body style="font:17px/1.8 -apple-system,sans-serif;padding:40px">'
            '<p>主表已移到 <a href="../api.html">速查表首页</a>，正在跳转…</p></body></html>')
    open(os.path.join(API, "1-providers.html"), "w", encoding="utf-8").write(stub)

    # 其余分节页
    for i in range(1, len(secs)):
        slug, label, desc = SECTION_META[i]
        prev_i = i - 1
        prev_l = (f'<a href="../api.html">← 免卡提供方主表</a>' if prev_i == 0 else
                  f'<a href="{prev_i+1}-{SECTION_META[prev_i][0]}.html">← {label_for(prev_i, secs[prev_i])}</a>')
        next_l = (f'<a class="r" href="{i+2}-{SECTION_META[i+1][0]}.html">{label_for(i+1, secs[i+1])} →</a>'
                  if i + 1 < len(secs) else "")
        body = pills(i) + body_of(secs[i]) + f'<div class="pager">{prev_l}{next_l}</div>'
        p = page_shell(label, desc, f"Cheat sheet · {i+1}/{len(secs)}", body, "", f"速查表 · {UPDATED}")
        p = p.replace('href="{p}index.html"', 'href="../index.html"').replace('href="{p}api.html"', 'href="../api.html"')
        if items:
            p = p.replace("</style>", RAIL_CSS + "\n</style>", 1)
            p = p.replace("<main>", rail_html(items, None, "../site/") + "\n<main>", 1)
        open(os.path.join(API, f"{i+1}-{slug}.html"), "w", encoding="utf-8").write(p)


# ---------- 日报：搬运 + 注入导航 ----------

def strip_nav(s):
    s = re.sub(r'<div class="sitebar">.*?</div>\s*', "", s, count=1, flags=re.S)
    s = re.sub(r'<!--mnav-->.*?<!--/mnav-->\s*', "", s, flags=re.S)
    s = re.sub(r"/\*mnav\*/.*?/\*/mnav\*/", "", s, flags=re.S)
    s = re.sub(r'<!--totop-->.*?<!--/totop-->\s*', "", s, flags=re.S)
    s = re.sub(r"/\*totop\*/.*?/\*/totop\*/", "", s, flags=re.S)
    s = re.sub(r"\.sitebar\{[^\n]*\n?", "", s)
    return re.sub(r"\n{3,}", "\n\n", s)


def daily_title(s):
    h = re.search(r"<h1[^>]*>(.*?)</h1>", s, re.S)
    return html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", h.group(1)))).strip() if h else ""


def sync_dailies():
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

    # 第一遍：收集日期与标题（侧栏需要完整列表）
    docs = []
    for f in sorted(glob.glob(os.path.join(SITE, "*.html"))):
        m = re.search(r"(\d{4}-\d{2}-\d{2})", os.path.basename(f))
        if not m:
            continue
        s = strip_nav(open(f, encoding="utf-8").read())
        docs.append((m.group(1), f, s, daily_title(s)))
    items = sorted([(d, t) for d, _, _, t in docs], reverse=True)

    # 第二遍：写入导航
    for d, f, s, title in docs:
        num = re.search(r"第\s*(\d+)\s*期", s)
        tag = f"第 {num.group(1)} 期 · {d}" if num else d
        idx = s.find(">", s.find("<body")) + 1
        block = ("\n" + NAV.format(p="../", tag=tag) + "\n" + rail_html(items, d, "")
                 + "\n" + TOP_HTML)
        s = s[:idx] + block + s[idx:]
        if "</style>" in s:
            s = s.replace("</style>", NAV_CSS + "\n" + RAIL_CSS + "\n" + TOP_CSS + "\n</style>", 1)
        open(f, "w", encoding="utf-8").write(s)
    return items, moved


def build_index(items):
    latest_d, latest_t = items[0]
    groups = {}
    for d, t in items:
        groups.setdefault(d[:7], []).append((d, t))

    # 左侧导航：按月分组 + 日期芯片
    side_months = []
    for ym in sorted(groups, reverse=True):
        y, m = ym.split("-")
        days = "".join(
            f'<a class="{"now" if d == latest_d else ""}" href="site/{d}.html" title="{html.escape(t)}">{d[8:]}</a>'
            for d, t in groups[ym])
        side_months.append(
            f'<div class="mo"><a class="mt" href="#m-{ym}">{y} 年 {int(m)} 月'
            f'<span>{len(groups[ym])}</span></a><div class="days">{days}</div></div>')
    side = ('<aside class="side"><div class="side-inner"><div class="sh">按月浏览</div>'
            + "".join(side_months) + "</div></aside>")

    months = []
    for ym in sorted(groups, reverse=True):
        rows = "".join(
            f'<li><a href="site/{d}.html"><span class="d">{d}</span>'
            f'<span class="t">{html.escape(t) or "（无标题）"}</span></a></li>'
            for d, t in groups[ym])
        y, m = ym.split("-")
        months.append(f'<section class="m" id="m-{ym}"><h2>{y} 年 {int(m)} 月'
                      f'<span class="c">{len(groups[ym])} 期</span></h2><ol class="list">{rows}</ol></section>')

    page = f"""<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>AI 日报归档 · 每日 AI Coding 与免费 API</title>
<meta name="description" content="每日 AI 领域重要动态，侧重 AI coding 与 agent 工作流，附免卡免充值 OpenAI 兼容 API、中文 TTS 与免费图片 API 清单。">
<style>{BASE_CSS}{TOP_CSS}
main{{max-width:1120px}}
.sitebar{{max-width:1120px}}
.wrap{{display:grid;grid-template-columns:184px minmax(0,1fr);gap:44px;align-items:stretch}}
.side{{font-size:13px}}
.side-inner{{position:sticky;top:52px;max-height:calc(100vh - 72px);overflow:auto;padding-right:4px;scrollbar-width:thin}}
.side .sh{{font-size:11px;letter-spacing:.14em;color:#9aa7b1;margin:0 0 12px}}
.side .mo{{margin:0 0 15px}}
.side .mt{{display:flex;justify-content:space-between;align-items:baseline;font-weight:700;font-size:13px;color:#35505c;border-bottom:0;padding:3px 0}}
.side .mt span{{font-size:11.5px;color:#a8b2bb;font-weight:600}}
.side .mt:hover{{color:#136a7a}}
.side .days{{display:grid;grid-template-columns:repeat(4,1fr);gap:3px;margin-top:6px}}
.side .days a{{display:block;text-align:center;padding:3px 0;border-radius:3px;background:#f1f4f4;color:#5c6b78;border-bottom:0;font-variant-numeric:tabular-nums;font-size:12.5px}}
.side .days a:hover{{background:#e2eded;color:#136a7a}}
.side .days a.now{{background:#1f6f7e;color:#fff}}
.hero{{display:block;border:1px solid #dfe6e6;border-left:3px solid #1f6f7e;background:#f6f9f9;padding:18px 22px;margin:0 0 14px;border-radius:0 4px 4px 0}}
.hero .lab{{font-size:12px;letter-spacing:.12em;color:#1f6f7e;font-weight:700}}
.hero .dt{{font-size:13px;color:#6a7783;margin-top:6px;display:block}}
.hero strong{{display:block;font-size:20px;line-height:1.5;margin-top:6px;color:#0f1a26;font-weight:800}}
.hero:hover strong{{color:#136a7a}}
.meta{{font-size:14px;color:#6a7783;margin:18px 0 0;padding-top:14px;border-top:1px solid #e3e7e8}}
.m h2{{font-size:15px;letter-spacing:.06em;color:#35505c;margin:34px 0 0;padding-bottom:9px;border-bottom:1px solid #e3e7e8;font-weight:700;display:flex;justify-content:space-between;align-items:baseline;border-top:0;scroll-margin-top:16px}}
.m h2 .c{{font-size:12px;color:#93a0ab;font-weight:600;letter-spacing:0}}
.list{{list-style:none;padding:0;margin:0}}
.list li{{border-bottom:1px solid #eef1f1;margin:0}}
.list a{{display:flex;gap:16px;padding:13px 2px;align-items:baseline;border-bottom:0}}
.list a:hover .t{{color:#136a7a}}
.list .d{{font-size:13px;color:#9aa7b1;font-variant-numeric:tabular-nums;flex:0 0 84px;padding-top:2px}}
.list .t{{color:#1b2836;font-size:16px;line-height:1.6}}
@media(max-width:900px){{main{{max-width:880px}}.wrap{{grid-template-columns:1fr;gap:0}}.side{{margin:0 0 22px;padding-bottom:16px;border-bottom:1px solid #e3e7e8}}
.side-inner{{position:static;max-height:none;display:flex;flex-wrap:wrap;gap:10px 18px}}.side .sh{{width:100%;margin:0}}.side .mo{{margin:0}}.side .mt{{display:inline-flex;gap:5px}}.side .mt span::before{{content:'· '}}.side .days{{display:none}}}}
@media(max-width:760px){{.list a{{flex-direction:column;gap:2px}}.list .d{{flex:none}}}}
</style></head><body>
{NAV.format(p="", tag=f"{len(items)} 期")}
<main>
<div class="kicker">Archive · {len(items)} issues</div>
<h1>AI 日报归档</h1>
<p class="sub">每日 AI 领域重要动态，侧重 AI coding 与 agent 工作流；同时跟踪免卡、免充值、OpenAI 兼容的免费模型 API、支持中文音色的 TTS 与免费图片 API。每条都标注一手来源与口径边界。</p>
<div class="wrap">
{side}
<div class="col">
<a class="hero" href="site/{latest_d}.html"><span class="lab">最新一期</span><strong>{html.escape(latest_t)}</strong><span class="dt">{latest_d}</span></a>
<p class="meta">配套速查表：<a href="api.html">免费 API 速查表</a> · 43 家免卡提供方，分七节，按需查看。</p>
{''.join(months)}
<div class="foot">
<p>纯静态站点，GitHub Pages 托管；页面均为自包含 HTML，无外部脚本与字体依赖。</p>
<p>内容以官方发布、官方 API 直查与一手报道为准；标注「厂商口径」「未复现」的数字不作为承诺。</p>
</div>
</div>
</div>
</main>
{TOP_HTML}
</body></html>"""
    open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(page)


def main():
    items, moved = sync_dailies()
    # 速查表以 api/*.html 为源，日常不再从 md 重建；--from-md 用于整体重排版
    if "--from-md" in sys.argv or not os.path.exists(os.path.join(ROOT, "api.html")):
        if "--from-md" in sys.argv:
            print("警告：--from-md 会用模板覆盖 api*.html 的手工改动")
        build_api_pages(items)
        print("已从 _source/免费API速查表.md 重建速查表页面")
    if not items:
        sys.exit("site/ 下没有日报")
    build_index(items)
    open(os.path.join(ROOT, ".nojekyll"), "w").close()
    print(f"搬运 {moved} 个 · index.html {len(items)} 期 · 速查表页面保持不变")


if __name__ == "__main__":
    main()