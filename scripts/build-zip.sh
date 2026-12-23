#!/usr/bin/env bash
# 打包 Claude.ai 與 Claude Desktop 可上傳的 ZIP。用法：build-zip.sh 輸出資料夾
# ZIP 內的資料夾名稱要等於 SKILL.md 的 name，所以不能使用 GitHub 的 Download ZIP。
set -euo pipefail

readonly NAME=humanizer-zh-tw
[ "$#" -eq 1 ] || { echo "用法：build-zip.sh 輸出資料夾" >&2; exit 2; }
mkdir -p "$1"
out="$(cd "$1" && pwd)"
cd "$(dirname "$0")/.."

# 在新的暫存資料夾打包，避免把舊檔案留在 ZIP 內。
work="$(mktemp -d)"
mkdir "$work/$NAME"
cp -r SKILL.md PATTERNS.md references LICENSE NOTICE "$work/$NAME/"
(cd "$work" && zip -qr "$NAME.zip" "$NAME")
cp "$work/$NAME.zip" "$out/$NAME.zip"
unzip -l "$out/$NAME.zip"
