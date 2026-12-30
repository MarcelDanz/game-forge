#!/bin/bash
# Run an asset script in Blender in the background. No script changes the asset file.
# Usage:
#   bash .claude/scripts/asset.sh render <file.blend|file.glb> <out folder> [options]
#   bash .claude/scripts/asset.sh check <file.blend|file.glb> [--sheet <asset sheet>]
#   bash .claude/scripts/asset.sh compare <render.png> <reference.png> <overlay.png>
# The options of each command are at the top of asset/<command>.py.

case $1 in
  render|check|compare) ;;
  *) sed -n '2,7p' "$0" >&2; exit 1 ;;
esac
command=$1; shift
blender=${BLENDER_PATH:-}
if [[ -n $blender && ! -x $blender ]]; then
  echo "Warning: BLENDER_PATH is not a program: $blender" >&2
  blender=""
fi
blender=${blender:-$(command -v blender || echo /Applications/Blender.app/Contents/MacOS/Blender)}
exec "$blender" -b --factory-startup --python-exit-code 1 --python "$(dirname "$0")/asset/$command.py" -- "$@"
