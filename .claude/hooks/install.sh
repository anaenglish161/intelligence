#!/bin/sh
# Cài nhắc work-loop vào cấu hình người dùng. Cần vì phiên cloud gắn nhiều repo không chạy hook đặt trong repo.
# Gọi từ setup script của môi trường cloud "MIA WEBSITE". Chạy lại nhiều lần không bị trùng.
set -eu
src="$(cd "$(dirname "$0")" && pwd)/work-loop-reminder.sh"
dir="${CLAUDE_CONFIG_DIR:-$HOME/.claude}"
mkdir -p "$dir"
cp "$src" "$dir/work-loop-reminder.sh"
f="$dir/settings.json"
[ -s "$f" ] || echo '{}' > "$f"
jq --arg c "sh '$dir/work-loop-reminder.sh'" '
  .hooks.UserPromptSubmit = ([(.hooks.UserPromptSubmit // [])[]
    | select(any(.hooks[]?; (.command // "") | contains("work-loop-reminder")) | not)]
    + [{hooks: [{type: "command", command: $c, timeout: 10}]}])' "$f" > "$f.tmp"
mv "$f.tmp" "$f"
