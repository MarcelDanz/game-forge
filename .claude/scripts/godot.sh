#!/bin/bash
# Run Godot. Usage: bash .claude/scripts/godot.sh <Godot arguments>
# The order: GODOT_BIN, the godot command, Godot.app on macOS.

exec "${GODOT_BIN:-$(command -v godot || echo /Applications/Godot.app/Contents/MacOS/Godot)}" "$@"
