#!/bin/bash
# Run an asset script in the background. No script changes the asset file.
# load runs Godot, all other commands run Blender.
# Usage:
#   bash .claude/scripts/asset.sh render <file.blend|file.glb> <out folder> [options]
#   bash .claude/scripts/asset.sh check <file.blend|file.glb> [--sheet <asset sheet>]
#   bash .claude/scripts/asset.sh compare <render.png> <reference.png> <overlay.png>
#   bash .claude/scripts/asset.sh sheet <out.png> <view.png>... [--gray]  views on one baseline
#   bash .claude/scripts/asset.sh load <file.glb>...     import and load into a scene
# The options of each command are at the top of asset/<command>.py.

case $1 in
  render|check|compare|sheet|load) ;;
  *) sed -n '2,10p' "$0" >&2; exit 1 ;;
esac
command=$1; shift

if [[ $command == load ]]; then
  [[ $# -gt 0 && -f project.godot ]] || { echo "Run load in the Godot project, with one or more files." >&2; exit 1; }
  scripts=$(cd "$(dirname "$0")" && pwd)
  paths=()
  for file in "$@"; do
    [[ -f $file ]] || { echo "No such file: $file" >&2; exit 1; }
    paths+=("res://${file#./}")
  done
  log=$( { bash "$scripts/godot.sh" --headless --path . --import &&
           bash "$scripts/godot.sh" --headless --path . -s "$scripts/asset/load.gd" -- "${paths[@]}"; } 2>&1 )
  status=$?
  echo "$log"
  # Godot can report an error and still end with 0.
  grep -qE '^(SCRIPT )?ERROR:|LOAD FAIL' <<< "$log" && status=1
  [[ $status == 0 ]] || echo "load: FAIL" >&2
  exit $status
fi

blender=${BLENDER_PATH:-}
if [[ -n $blender && ! -x $blender ]]; then
  echo "Warning: BLENDER_PATH is not a program: $blender" >&2
  blender=""
fi
blender=${blender:-$(command -v blender || echo /Applications/Blender.app/Contents/MacOS/Blender)}
exec "$blender" -b --factory-startup --python-exit-code 1 --python "$(dirname "$0")/asset/$command.py" -- "$@"
