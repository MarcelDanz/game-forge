#!/bin/bash
# Hook: block "git commit" when the tests fail.
# It tests the worktree of the commit, and only when the commit has game files.
# Exit 2 blocks the command and sends the message on stderr to the agent.

input=$(cat)
# Without jq, search the raw input, so that the gate does not open.
command=$(jq -r '.tool_input.command // empty' <<< "$input" 2> /dev/null) || command=$input
dir=$(jq -r '.cwd // empty' <<< "$input" 2> /dev/null)
dir=${dir:-$PWD}
value="(\"[^\"]*\"|'[^']*'|[^[:space:]]+)"

path_of() { # path_of <word> <base>: the directory that the word names
  local path=${1//[\"\']/}
  [[ $path == /* ]] || path=$2/$path
  echo "$path"
}

found="" all="" repo=""
added=()
command=${command//$'\\\n'/ }
while IFS= read -r line; do
  if [[ $line =~ ^[[:space:]]*cd[[:space:]]+$value ]]; then
    dir=$(path_of "${BASH_REMATCH[1]}" "$dir")
    continue
  fi
  target=$dir
  [[ $line =~ git[[:space:]]+-C[[:space:]]+$value ]] && target=$(path_of "${BASH_REMATCH[1]}" "$dir")
  read -ra words <<< "${line//[\"\']/}"
  set -- ${words[@]+"${words[@]}"}
  # Skip words that come before git.
  while [[ $# -gt 0 && ${1##*/} != git ]]; do
    case "$1" in
      *=* | sudo | env | nohup | command | then | do | else | if | '{' | '!' | '$' | timeout | [0-9]*) shift ;;
      *) break ;;
    esac
  done
  [[ $# -gt 0 && ${1##*/} == git ]] || continue
  shift
  options=""
  while [[ $# -gt 0 ]]; do
    case "$1" in
      -C | -c) options=1; shift; [[ $# -eq 0 ]] || shift ;;
      -*) shift ;;
      *) break ;;
    esac
  done
  # A value with spaces leaves words before the subcommand.
  [[ -z $options ]] || while [[ $# -gt 0 && $1 != add && $1 != commit ]]; do shift; done
  case "${1:-}" in
    add)
      shift
      added+=("$@")
      ;;
    commit)
      shift
      found=1 repo=$target
      for word in "$@"; do
        [[ $word =~ ^(--all|-[a-zA-Z]*a[a-zA-Z]*)$ ]] && all=1
      done
      ;;
  esac
done <<< "$(tr ';&|()`' '\n\n\n\n\n\n' <<< "$command")"

[[ -n $found ]] || exit 0

root=$(git -C "$repo" rev-parse --show-toplevel 2> /dev/null) || root="$(dirname "$0")/../.."
cd "$root" || exit 2

# No Godot project yet: there is nothing to test.
[[ -f project.godot ]] || exit 0

changed() { # the files that this command can commit
  git diff --cached --name-only
  [[ -z $all ]] || git diff --name-only
  local word
  for word in ${added[@]+"${added[@]}"}; do
    case "$word" in
      -A | --all | -u | .) git status --porcelain --untracked-files=all ;;
      -*) ;;
      *) git -C "$repo" status --porcelain --untracked-files=all -- "$word" ;;
    esac
  done
}

# A commit of documents only needs no test.
changed | grep -qE '\.(gd|gdshader|gdshaderinc|tscn|tres|res|godot|glb|cfg|import)"?$' || exit 0

output=$(bash .claude/scripts/run-tests.sh all 2>&1) && exit 0

echo "test-gate: the tests fail in $root. Do not commit." >&2
tail -n 40 <<< "$output" >&2
exit 2
