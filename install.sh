#!/bin/bash
# Install or update the Claude suite in a game project folder.
# Usage: bash install.sh <project folder> [--dry-run] [--force]
#
# The manifest .claude/suite-manifest records what the script installed.
# A file that you did not change gets the new version. A file that you changed stays.
# --force overwrites your changes and saves a copy in .claude/suite-backup/.
# --dry-run shows what would change and writes nothing.

set -euo pipefail

usage() { echo "Usage: bash install.sh <project folder> [--dry-run] [--force]" >&2; exit 1; }

target="" dry="" force=""
for arg in "$@"; do
  case $arg in
    --dry-run) dry=1 ;;
    --force) force=1 ;;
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
[[ $target != / && $target != "$(cd ~ && pwd -P)" ]] ||
  { echo "Give a project folder, not your home folder or /." >&2; exit 1; }
[[ $target != "$source_dir" && $target != "$source_dir"/* ]] ||
  { echo "The project folder must not be in the suite folder." >&2; exit 1; }

# An empty list would remove every installed file, so stop.
files="$(git -C "$source_dir" ls-files --cached -- .claude CLAUDE.md .mcp.json |
  grep -vxF -e .claude/settings.local.json -e .claude/suite-manifest | sort -u)"
[[ -n $files ]] || { echo "No suite files found. Run the script from a Git clone of the suite." >&2; exit 1; }

manifest="$target/.claude/suite-manifest"
first_install=""
[[ -f $manifest ]] || first_install=1
new_manifest="$(mktemp)"
trap 'rm -f "$new_manifest"' EXIT
backup=".claude/suite-backup/$(date +%Y%m%d-%H%M%S)"
conflicts=""

hash_of() { git hash-object --no-filters "$1"; }
old_hash() { [[ ! -f $manifest ]] || awk -v f="$1" '$2 == f { print $1 }' "$manifest"; }
record() { [[ -z $1 ]] || echo "$1 $2" >> "$new_manifest"; }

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
  cp "$source_dir/$1" "$target/$1"
}

while IFS= read -r file; do
  [[ -f $source_dir/$file ]] || continue
  new=$(hash_of "$source_dir/$file")
  old=$(old_hash "$file")
  if has_link "$file"; then
    echo "Kept (symlink): $file"; record "$old" "$file"
  elif [[ ! -e $target/$file ]]; then
    if [[ -n $old && -z $force ]]; then
      echo "Kept deleted: $file"; record "$old" "$file"
    else
      put "$file"; echo "Added: $file"; record "$new" "$file"
    fi
  else
    current=$(hash_of "$target/$file")
    if [[ $current == "$new" ]]; then
      record "$new" "$file"
    elif [[ $current == "$old" ]]; then
      put "$file"; echo "Updated: $file"; record "$new" "$file"
    elif [[ -n $force ]]; then
      if [[ -z $dry ]]; then
        mkdir -p "$(dirname "$target/$backup/$file")"
        cp "$target/$file" "$target/$backup/$file"
      fi
      put "$file"; echo "Overwritten (copy in $backup/): $file"; record "$new" "$file"
    else
      echo "Conflict, kept yours: $file"; record "$old" "$file"
      conflicts="$conflicts$file"$'\n'
    fi
  fi
done <<< "$files"

# Remove files that the suite no longer has, if you did not change them.
if [[ -f $manifest ]]; then
  while read -r old file; do
    grep -qxF -- "$file" <<< "$files" && continue
    [[ $file == .claude/* && $file != *..* && -f $target/$file ]] || continue
    if ! has_link "$file" && [[ $(hash_of "$target/$file") == "$old" ]]; then
      [[ -n $dry ]] || rm "$target/$file"
      echo "Removed: $file"
    else
      echo "No longer in the suite, kept yours: $file"
    fi
  done < "$manifest"
fi

if [[ -n $conflicts ]]; then
  echo
  echo "Compare each conflict and merge it by hand:"
  while IFS= read -r file; do
    [[ -z $file ]] || echo "  diff \"$target/$file\" \"$source_dir/$file\""
  done <<< "$conflicts"
  grep -qx .claude/settings.json <<< "$conflicts" &&
    echo "Warning: the hooks and permissions of the suite are not active until you merge settings.json."
fi

if [[ -n $dry ]]; then
  echo "Dry run. Nothing changed."
  exit 0
fi

mkdir -p "$target/.claude"
cp "$new_manifest" "$manifest"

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
git rev-parse --is-inside-work-tree > /dev/null 2>&1 || git init -q -b main
[[ $(git rev-parse --show-toplevel) == "$target" ]] ||
  echo "Warning: the project folder is inside another Git repository. Suite commits go there."

# Large files: see README.md, section "Git LFS".
types=("*.blend" "*.glb" "*.png" "*.jpg" "*.webp" "*.wav" "*.ogg")
if ! git lfs version > /dev/null 2>&1; then
  echo "Warning: Git LFS is missing. Install it before you commit a binary file."
else
  git lfs install --local > /dev/null || echo "Warning: Git LFS hooks not installed. Run 'git lfs update' and merge your hooks."
  git lfs track "${types[@]}" > /dev/null
  if [[ -n $first_install && -n $(git ls-files -- "${types[@]}") ]]; then
    echo "Warning: Git already tracks binary files. To move them to LFS, run: git add --renormalize ."
  fi
fi

for tool in jq gdformat gdlint uvx; do
  command -v "$tool" > /dev/null || echo "Warning: $tool is missing. See README.md."
done
[[ -n "${GODOT_BIN:-}" || -n "$(command -v godot || true)" ]] || echo "Warning: Godot is missing. Set GODOT_BIN. See README.md."

echo "Done. Next: put gdUnit4 in addons/gdUnit4/, then commit all files on main: $target"
