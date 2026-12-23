#!/bin/bash
# Record frames of a scene to reports/frames/.
# Usage: bash .claude/scripts/record.sh <res:// path of the scene>

cd "$(dirname "$0")/../.." || exit 1
[[ -n "$1" ]] || { echo "Usage: record.sh <scene>" >&2; exit 1; }

mkdir -p reports/frames
touch reports/.gdignore

runner=()
[[ "$(uname)" == Linux && -z "${DISPLAY:-}" ]] && command -v xvfb-run > /dev/null && runner=(xvfb-run -a)

"${runner[@]}" "${GODOT_BIN:-godot}" --path . --write-movie reports/frames/frame.png --fixed-fps 10 --quit-after 100 "$1"
