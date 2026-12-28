#!/bin/bash
# Hook: after each .gd edit, run gdformat and gdlint (gdtoolkit).
# Exit 2 sends the message on stderr to the agent.

file=$(jq -r '.tool_input.file_path // empty')

[[ "$file" == *.gd ]] || exit 0

for tool in gdformat gdlint; do
  command -v "$tool" > /dev/null || { echo "$tool is missing. Install gdtoolkit: uv tool install gdtoolkit" >&2; exit 2; }
done

gdformat "$file" || exit 2
gdlint "$file" >&2 || exit 2
