#!/usr/bin/env bash
# 執行全部檢查。CI 與本機使用同一支腳本。
set -euo pipefail
cd "$(dirname "$0")/.."

# CI 缺少工具時失敗，本機缺少工具時略過並說明。
have() {
  command -v "$1" >/dev/null && return 0
  if [ -n "${CI:-}" ]; then
    echo "check：CI 缺少 $1" >&2
    exit 1
  fi
  echo "check：略過 $1（未安裝）" >&2
  return 1
}

python3 scripts/validate-package.py

# SKILL.md 以「#模式-N」連到 PATTERNS.md，與 GitHub 產生的完整錨點不同，所以略過。
python3 scripts/check_docs.py --skip SKILL.md

version="$(python3 -c 'import json; print(json.load(open(".claude-plugin/plugin.json"))["version"])')"
if ! grep -qF "v$version" docs/agent-install.md || grep -oE 'v[0-9]+\.[0-9]+\.[0-9]+' docs/agent-install.md | grep -qvxF "v$version"; then
  echo "check：docs/agent-install.md 的版本應全部為 v$version" >&2
  exit 1
fi

if have zip; then scripts/build-zip.sh "$(mktemp -d)"; fi
if have shellcheck; then shellcheck scripts/*.sh; fi
if have npx; then npx --yes skills@1.5.20 add . --list; fi
if have claude; then claude plugin validate .; fi

echo "check：全部通過"
