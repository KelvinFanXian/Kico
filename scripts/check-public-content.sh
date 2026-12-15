#!/usr/bin/env bash
set -euo pipefail

root=$(git rev-parse --show-toplevel)
cd "$root"

failed=0
private_paths=$(git ls-files -- .local/ .scratch/ tmp/)
if [[ -n "$private_paths" ]]; then
  echo "本地观察或临时目录被 Git 跟踪，请检查暂存区。" >&2
  failed=1
fi

# 只输出文件名。匹配原文和本机私有词条都不能进入检查日志。
check_matches() {
  local reason=$1 status
  shift
  if git grep -I -l --no-color "$@" -- .; then
    echo "${scope}命中${reason}，请在本机检查以上文件。" >&2
    failed=1
  else
    status=$?
    if [[ $status -ne 1 ]]; then
      echo "$scope 扫描失败。" >&2
      exit "$status"
    fi
  fi
}

private_patterns=.local/private-patterns.txt
patterns=''
if [[ -f "$private_patterns" ]]; then
  patterns=$(awk '{ sub(/\r$/, "") } !/^[[:space:]]*(#|$)/' "$private_patterns")
fi

for scope in 暂存区 工作区; do
  if [[ "$scope" == 暂存区 ]]; then
    mode=(--cached)
  else
    mode=(--untracked --exclude-standard)
  fi
  check_matches 本机绝对路径 "${mode[@]}" -E -e '(/[U]sers/[^/]+/|/[h]ome/[^/]+/|[A-Za-z]:\\[U]sers\\)'
  check_matches 疑似凭据 "${mode[@]}" -E -e '(BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY|AKIA[0-9A-Z]{16}|ghp_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{20,})'
  if [[ -n "$patterns" ]]; then
    check_matches 项目专有内容 "${mode[@]}" -F -f - <<< "$patterns"
  fi
done

if ((failed)); then
  exit 1
fi

echo "公开内容自动检查通过。仍需人工核对项目标识、业务数据和专有内容。"
