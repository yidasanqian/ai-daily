#!/bin/zsh
# 一键发布：构建站点 → 提交 → 推送。日报写完、速查表更新后运行。
set -euo pipefail
cd "$(dirname "$0")"

python3 build_site.py

git add -A
if git diff --cached --quiet; then
  echo "无变更，跳过提交"
  exit 0
fi

LATEST=$(ls -1 site/*.html | sort | tail -1 | xargs basename | sed 's/\.html$//')
git commit -m "日报 ${LATEST}"
git push

echo "已推送 ${LATEST} → https://yidasanqian.github.io/ai-daily/site/${LATEST}.html"