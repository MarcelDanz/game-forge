#!/bin/bash
# Install the Claude suite in a game project folder.
# Usage: bash install.sh <project folder> [--force]
# Existing files stay as they are. --force overwrites them.

set -euo pipefail

target="${1:-}"
force="${2:-}"
[[ -n "$target" ]] || { echo "Usage: bash install.sh <project folder> [--force]" >&2; exit 1; }

source_dir="$(cd "$(dirname "$0")" && pwd)"
mkdir -p "$target"
target="$(cd "$target" && pwd)"
[[ "$target" != "$source_dir" ]] || { echo "The project folder must not be the suite folder." >&2; exit 1; }

copy() { # copy <path relative to the repo>
  if [[ -e "$target/$1" && "$force" != "--force" ]]; then
    echo "Skipped (exists): $1"
  else
    mkdir -p "$(dirname "$target/$1")"
    cp "$source_dir/$1" "$target/$1"
    echo "Copied: $1"
  fi
}

cd "$source_dir"
while IFS= read -r file; do copy "$file"; done < <(find .claude CLAUDE.md .mcp.json -type f ! -name settings.local.json | sort)

# Add the ignore lines that are missing.
touch "$target/.gitignore"
for line in "reports/" ".godot/" "*.blend1"; do
  grep -qxF "$line" "$target/.gitignore" || echo "$line" >> "$target/.gitignore"
done

cd "$target"
[[ -d .git ]] || git init -q -b main

# Large files: see README.md, step "Install Git LFS".
if git lfs version > /dev/null 2>&1; then
  git lfs install --local > /dev/null
  git lfs track "*.blend" "*.glb" "*.png" "*.jpg" "*.wav" "*.ogg" > /dev/null
  echo "Git LFS tracks the large file types (.gitattributes)."
else
  echo "Warning: Git LFS is missing. Install it before you commit a binary file."
fi

for tool in jq gdformat gdlint uvx; do
  command -v "$tool" > /dev/null || echo "Warning: $tool is missing. See README.md."
done
[[ -n "${GODOT_BIN:-}" || -n "$(command -v godot || true)" ]] || echo "Warning: Godot is missing. Set GODOT_BIN. See README.md."

echo "Done. Install gdUnit4 in addons/gdUnit4/ of the project. Then start Claude Code in $target."
