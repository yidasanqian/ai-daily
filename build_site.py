#!/usr/bin/env python3
"""构建 GitHub Pages 站点：归档页 + 速查表 HTML + 各期日报（注入统一导航）。

用法：python3 build_site.py
产物：index.html、api.html、site/YYYY-MM-DD.html、.nojekyll
"""
import re, glob, os, html, shutil, sys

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
.sitebar{max-width:880px;margin:18px auto 0;display:flex;gap:18px;align-items:baseline;font-size:13.5px;padding:0 2px}
.sitebar a{color:#5c6b78;border-bottom:0}
.sitebar a:hover{color:#136a7a}
.sitebar .sp{margin-left:auto;color:#9aa7b1;font-size:12.5px}
.foot{font-size:13px;color:#6a7783;margin-top:36px;border-top:1px solid #e3e7e8;padding-top:14px;line-height:1.7}
@media(max-width:760px){main{margin:0;padding:30px 20px 44px;border:0}h1{font-size:26px}.sitebar{margin:14px 16px 0;gap:14px}}
"""

NAV = ('<div class="sitebar"><a href="{p}index.html">日报归档</a>'
       '<a href="{p}api.html">免费 API 速查表</a>'
       '<a href="https://github.com/yidasanqian/ai-daily">GitHub</a>'
       '<span class="sp">{tag}</span></div>')


def inline(text):
    """转义 HTML，保留 <br>/<code>，处理 code spans、粗体、链接。"""
    text = text.replace("<br>", "\x00BR\x00").replace("<code>", "\x00CO\x00").replace("</code>", "\x00CC\x00")
    text = html.escape(text, quote=False)
    text = text.replace("\x00BR\x00", "<br>").replace("\x00CO\x00", "<code>").replace("\x00CC\x00", "</code>")

    spans = []

    def keep(m):
        spans.append(m.group(1))
        return f"\x01{len(spans)-1}\x01"

    text = re.sub(r"`([^`]+)`", keep, text)

    def link(m):
        label, url = m.group(1), m.group(2)
        return f'<a href="{html.escape(url, quote=True)}">{label}</a>'

    text = re.sub(r"\[([^\]]+)\]\((https?://[^\s)]+)\)", link, text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)
    text = re.sub(r"\x01(\d+)\x01", lambda m: f"<code>{spans[int(m.group(1))]}</code>", text)
    return text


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
            lvl = len(m.group(1))
            body = inline(m.group(2))
            anchor = ""
            if lvl == 2:
                anchor = f' id="{html.escape(re.sub(r"[^\w\u4e00-\u9fff]+", "-", m.group(2))[:40])}"'
            out.append(f"<h{lvl}{anchor}>{body}</h{lvl}>")
            i += 1
            continue
        if line.startswith(">"):
            buf = []
            while i < n and lines[i].lstrip().startswith(">"):
                buf.append(lines[i].lstrip()[1:].strip())
                i += 1
            paras = [inline(x) for x in buf if x.strip()]
            out.append("<blockquote>" + "".join(f"<p>{p}</p>" for p in paras) + "</blockquote>")
            continue
        if line.startswith("|"):
            block = []
            while i < n and lines[i].strip().startswith("|"):
                block.append(lines[i].strip())
                i += 1
            rows = []
            for r in block:
                cells = [c.strip() for c in r.strip("|").split("|")]
                rows.append(cells)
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
    md = open(MD, encoding="utf-8").read()
    body = md_to_html(md)
    toc = [("一", "速查表"), ("二", "免费池高分模型"), ("三", "签到 / 赠额"),
           ("四", "坑与边界"), ("五", "TTS 清单"), ("六", "变更日志")]
    # 只保留正文，去掉 md 的 H1（页面另有标题）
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
<p style="font-size:14.5px;color:#4d5b68;border-top:1px solid #e3e7e8;padding-top:14px;margin-top:0">
目录：{' · '.join(f'<a href="#{a}">{a}、{b}</a>' if False else f'<a href="#">{a}、{b}</a>' for a, b in toc).replace('href="#"', 'href="#"')}
</p>
{body}
<div class="foot">
<p>本页由 <code>免费API速查表.md</code> 自动生成，与每日日报同源。所有额度以官方页面或官方 API 直查为准；标 ⛔ 的条目已停止接入，标 ⚠️ 的条目缺少第三方交叉验证。</p>
<p>最后更新：2026-12-03 · 主表 43 条 · 数据来源见各条目内链接</p>
</div>
</main>
</body></html>"""
    # 用已生成的 h2 id 组装目录
    heads = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', page, re.S)
    links = " · ".join(f'<a href="#{i}">{re.sub(r"<[^>]+>", "", t).split("（")[0]}</a>' for i, t in heads)
    page = re.sub(r'<p style="font-size:14\.5px.*?</p>', f'<p class="tocline">目录：{links}</p>', page, count=1, flags=re.S)
    page = page.replace("</style>", ".tocline{font-size:14px;color:#4d5b68;border-top:1px solid #e3e7e8;border-bottom:1px solid #e3e7e8;padding:12px 0;margin:0 0 8px;line-height:2}\n</style>")
    # 首屏更新摘要折叠，避免压住正文
    m = re.search(r"<blockquote>.*?</blockquote>", page, re.S)
    if m:
        page = page[:m.start()] + '<details class="upd"><summary>2026-12-03 更新摘要（口径变更、新增与排除项）</summary>' + m.group(0) + "</details>" + page[m.end():]
        page = page.replace("</style>", ".upd{margin:18px 0;border:1px solid #dfe6e6;border-left:3px solid #1f6f7e;background:#f6f9f9;border-radius:0 4px 4px 0}.upd summary{cursor:pointer;padding:12px 18px;font-size:14px;font-weight:700;color:#1f6f7e;list-style:none}.upd summary::-webkit-details-marker{display:none}.upd summary::before{content:'＋ ';font-weight:700}.upd[open] summary::before{content:'－ '}.upd blockquote{margin:0;border-left:0;background:transparent;border-top:1px solid #dfe6e6}\n</style>")
    open(os.path.join(ROOT, "api.html"), "w", encoding="utf-8").write(page)
    return len(page)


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
            for d, t in groups[ym]
        )
        y, m = ym.split("-")
        months.append(
            f'<section class="m"><h2>{y} 年 {int(m)} 月<span class="c">{len(groups[ym])} 期</span></h2>'
            f'<ol class="list">{rows}</ol></section>')
    page = f"""<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>AI 日报归档 · 每日 AI Coding 与免费 API</title>
<meta name="description" content="每日 AI 领域重要动态，侧重 AI coding 与 agent 工作流，附免卡免充值 OpenAI 兼容 API 与中文 TTS 清单。">
<style>{BASE_CSS}
.hero{{display:block;border:1px solid #dfe6e6;border-left:3px solid #1f6f7e;background:#f6f9f9;padding:18px 22px;margin:0 0 14px;border-radius:0 4px 4px 0;border-bottom:1px solid #dfe6e6}}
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
<p>纯静态站点，GitHub Pages 托管；每期日报为单个自包含 HTML，无外部脚本与字体依赖。</p>
<p>内容以官方发布、官方 API 直查与一手报道为准；标注「厂商口径」「未复现」的数字不作为承诺。</p>
</div>
</main>
</body></html>"""
    open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(page)


def copy_dailies(items):
    os.makedirs(SITE, exist_ok=True)
    for d, _ in items:
        src = os.path.join(ROOT, f"AI日报-{d}.html")
        s = open(src, encoding="utf-8").read()
        if 'class="sitebar"' not in s:
            idx = s.find(">", s.find("<body")) + 1
            m = re.search(r"第\s*(\d+)\s*期", s)
            tag = f"第 {m.group(1)} 期 · {d}" if m else d
            nav = NAV.format(p="../", tag=tag)
            s = s[:idx] + "\n" + nav + s[idx:]
            s = s.replace("</style>", ".sitebar{max-width:880px;margin:18px auto 0;display:flex;gap:18px;align-items:baseline;font-size:13.5px;padding:0 2px;font-family:-apple-system,BlinkMacSystemFont,'PingFang SC',sans-serif}.sitebar a{color:#5c6b78;text-decoration:none;border-bottom:0}.sitebar a:hover{color:#136a7a}.sitebar .sp{margin-left:auto;color:#9aa7b1;font-size:12.5px}@media(max-width:760px){.sitebar{margin:14px 16px 0;gap:14px}}\n</style>", 1)
        open(os.path.join(SITE, d + ".html"), "w", encoding="utf-8").write(s)


def main():
    items = []
    for f in glob.glob(os.path.join(ROOT, "AI日报-*.html")):
        m = re.search(r"(\d{4}-\d{2}-\d{2})", os.path.basename(f))
        if not m:
            continue
        s = open(f, encoding="utf-8", errors="ignore").read()
        h = re.search(r"<h1[^>]*>(.*?)</h1>", s, re.S)
        t = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", h.group(1)))).strip() if h else ""
        items.append((m.group(1), t))
    items.sort(reverse=True)
    if not items:
        sys.exit("没有找到 AI日报-*.html")
    build_api()
    build_index(items)
    copy_dailies(items)
    open(os.path.join(ROOT, ".nojekyll"), "w").close()
    print(f"api.html 已生成；index.html {len(items)} 期；site/ 同步 {len(items)} 个")


if __name__ == "__main__":
    main()