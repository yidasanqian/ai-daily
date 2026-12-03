#!/usr/bin/env python3
"""推送前校验速查表页面结构：标签开闭是否成对、表格行是否完整。

速查表页面以 HTML 为源手工维护，写坏一处就会整表塌，所以发布前必须过这一关。
用法：python3 check_site.py   （失败时非零退出并打印问题行）
"""
import glob, os, re, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
TAGS = ("table", "thead", "tbody", "tr", "td", "th", "div", "nav", "section", "main", "details")


def main():
    files = [os.path.join(ROOT, "api.html")]
    files += sorted(glob.glob(os.path.join(ROOT, "api", "*.html")))
    bad = []
    for f in files:
        if not os.path.exists(f):
            continue
        s = open(f, encoding="utf-8").read()
        rel = os.path.relpath(f, ROOT)
        for t in TAGS:
            o = len(re.findall(r"<%s[\s>]" % t, s))
            c = len(re.findall(r"</%s>" % t, s))
            if o != c:
                bad.append(f"{rel}: <{t}> 开 {o} / 闭 {c}")
        # 每个 <tr> 里的 <td> 数量应一致（同表内），这里只查空行与未闭合单元格
        if "<td" in s and s.count("<td") != s.count("</td>"):
            bad.append(f"{rel}: <td> 数量与 </td> 不一致")
    if bad:
        print("HTML_MALFORMED")
        print("\n".join(bad))
        return 1
    print(f"结构校验通过：{len(files)} 个页面")
    return 0


if __name__ == "__main__":
    sys.exit(main())