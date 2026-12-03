#!/bin/zsh
# 一键发布：构建 → 提交 → 推送 → 等 Pages 构建 → 验证页面可访问。
# 用法：./publish.sh
# 成功时最后一行输出 PUBLISHED <日期> pages=built http=200 与 URL。
set -euo pipefail
cd "$(dirname "$0")"

python3 build_site.py
python3 check_site.py || { echo "CHECK_FAILED"; exit 1; }

git add -A
if git diff --cached --quiet; then
  echo "无变更，跳过提交"
else
  LATEST=$(ls -1 site/*.html | sort | tail -1 | xargs basename | sed 's/\.html$//')
  git commit -q -m "日报 ${LATEST}"
fi

SHA=$(git rev-parse HEAD)

if ! out=$(git push 2>&1); then
  echo "$out"
  echo "PUSH_FAILED"
  exit 1
fi
echo "$out" | grep -q "main -> main" && echo "已推送 $(git log --oneline -1)"

LATEST=$(ls -1 site/*.html | sort | tail -1 | xargs basename | sed 's/\.html$//')
URL="https://yidasanqian.github.io/ai-daily/site/${LATEST}.html"

# 等 Pages 构建到当前提交（最多约 2 分钟）
pstate=unknown
for i in {1..24}; do
  line=$(gh api repos/yidasanqian/ai-daily/pages/builds/latest --jq '.status + " " + .commit' 2>/dev/null || echo "unknown -")
  pstate=${line%% *}
  built_sha=${line##* }
  [[ "$pstate" == "built" && "$built_sha" == "$SHA" ]] && break
  sleep 5
done

code=$(curl -s -o /dev/null -w "%{http_code}" --max-time 20 "$URL")

if [[ "$code" == "200" && "$pstate" == "built" ]]; then
  echo "PUBLISHED ${LATEST} pages=built http=200"
else
  echo "PUSHED_UNVERIFIED ${LATEST} pages=${pstate} http=${code}"
fi
echo "URL ${URL}"