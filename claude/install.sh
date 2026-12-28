#!/bin/bash
# Install or update the Claude suite in a game project folder.
# Usage: bash claude/install.sh <project folder> [--dry-run]
#
# The files next to this script go to .claude/ of the project. CLAUDE.md and .mcp.json go to the
# project folder. The script overwrites them and removes all other files in .claude/. It keeps worktrees/, agent-memory*/, and settings.local.json.
# It saves no copy: commit the project before you run it.
# --dry-run shows what would change and writes nothing.

set -euo pipefail

usage() { echo "Usage: bash claude/install.sh <project folder> [--dry-run]" >&2; exit 1; }

target="" dry=""
for arg in "$@"; do
  case $arg in
    --dry-run) dry=1 ;;
    -*) usage ;;
    *) [[ -z $target ]] || usage; target=$arg ;;
  esac
done
[[ -n $target ]] || usage

source_dir="$(cd "$(dirname "$0")" && pwd -P)"
[[ -n $dry ]] || mkdir -p "$target"
git -C "$source_dir" rev-parse --git-dir > /dev/null 2>&1 ||
  { echo "No suite files found. Run the script from a Git clone of the suite." >&2; exit 1; }
[[ ! -d $target ]] || target="$(cd "$target" && pwd -P)"
[[ $target == /* ]] || target=$PWD/$target # a dry run does not create the folder
[[ $target != / && $target != "$(cd ~ && pwd -P)" ]] ||
  { echo "Give a project folder, not your home folder or /." >&2; exit 1; }
repo="$(dirname "$source_dir")"
[[ $target != "$repo" && ($target != "$repo"/* || $target == "$repo"/benchmark/*) ]] ||
  { echo "In the suite repository, only folders in benchmark/ are permitted." >&2; exit 1; }

# An empty list would remove every installed file, so stop.
files="$(git -C "$source_dir" ls-files --cached -- . | grep -vxF -e install.sh -e settings.local.json |
  sed -e '/^CLAUDE\.md$/b' -e '/^\.mcp\.json$/b' -e 's|^|.claude/|' | sort -u)"
[[ -n $files ]] || { echo "No suite files found. Run the script from a Git clone of the suite." >&2; exit 1; }

has_link() { # has_link <relative path>: true if a part of the path is a symlink
  local path=$target part
  local IFS=/
  for part in $1; do
    path="$path/$part"
    [[ ! -L $path ]] || return 0
  done
  return 1
}

put() { # put <relative path>
  [[ -n $dry ]] && return
  mkdir -p "$(dirname "$target/$1")"
  cp "$source_dir/${1#.claude/}" "$target/$1"
}

while IFS= read -r file; do
  source=$source_dir/${file#.claude/}
  [[ -f $source ]] || continue
  if has_link "$file"; then
    echo "Kept (symlink): $file"
  elif [[ ! -e $target/$file ]]; then
    put "$file"; echo "Added: $file"
  elif ! cmp -s "$source" "$target/$file"; then
    put "$file"; echo "Updated: $file"
  fi
done <<< "$files"

# Remove the files in .claude/ that the suite does not have.
if [[ -d $target/.claude ]]; then
  while IFS= read -r file; do
    [[ -n $file ]] || continue
    grep -qxF -- "$file" <<< "$files" && continue
    echo "Removed: $file"
    [[ -n $dry ]] && continue
    rm "$target/$file"
    (cd "$target" && rmdir -p "$(dirname "$file")" 2> /dev/null) || true
  done <<< "$(cd "$target" && find .claude \
    \( -path .claude/worktrees -o -path .claude/suite-backup -o -path '.claude/agent-memory*' -o -path .claude/.cc-writes \) -prune -o \
    -type f ! -name settings.local.json ! -name .DS_Store -print)"
fi

if [[ -n $dry ]]; then
  echo "Dry run. Nothing changed."
  exit 0
fi

# Add the ignore lines that are missing.
touch "$target/.gitignore"
[[ -z $(tail -c1 "$target/.gitignore") ]] || echo >> "$target/.gitignore"
for line in "reports/" ".godot/" "*.blend1" ".env" ".env.*" "*.pem" "*.key" "*.p12" "*.keystore" ".claude/suite-backup/" ".claude/settings.local.json" ".claude/worktrees/"; do
  grep -qxF "$line" "$target/.gitignore" || echo "$line" >> "$target/.gitignore"
done

# Godot must not import the images in these folders.
mkdir -p "$target/lore" "$target/reports"
touch "$target/lore/.gdignore" "$target/reports/.gdignore"

cd "$target"
# A project in benchmark/ gets its own repository.
if [[ $target == "$repo"/* ]]; then
  [[ -e .git ]] || git init -q -b main
else
  git rev-parse --is-inside-work-tree > /dev/null 2>&1 || git init -q -b main
fi
[[ $(git rev-parse --show-toplevel) == "$target" ]] ||
  echo "Warning: the project folder is inside another Git repository. Suite commits go there."

# Large files: see README.md, section "Git LFS".
types=("*.blend" "*.glb" "*.png" "*.jpg" "*.webp" "*.wav" "*.ogg")
if ! git lfs version > /dev/null 2>&1; then
  echo "Warning: Git LFS is missing. Install it before you commit a binary file."
else
  git lfs install --local > /dev/null || echo "Warning: Git LFS hooks not installed. Run 'git lfs update' and merge your hooks."
  first_install=""
  grep -qs "filter=lfs" .gitattributes || first_install=1
  git lfs track "${types[@]}" > /dev/null
  if [[ -n $first_install && -n $(git ls-files -- "${types[@]}") ]]; then
    echo "Warning: Git already tracks binary files. To move them to LFS, run: git add --renormalize ."
  fi
fi

for tool in jq gdformat gdlint uvx; do
  command -v "$tool" > /dev/null || echo "Warning: $tool is missing. See README.md."
done
[[ -n "${GODOT_BIN:-}" || -n "$(command -v godot || true)" || -x /Applications/Godot.app/Contents/MacOS/Godot ]] || echo "Warning: Godot is missing. Set GODOT_BIN. See README.md."

echo "Done. Next: put gdUnit4 in addons/gdUnit4/, then commit all files on main: $target"
