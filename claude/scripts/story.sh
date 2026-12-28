#!/bin/bash
# Handle the worktree and the branch of a story. Run it in the main checkout.
# Usage: bash .claude/scripts/story.sh start <story file>   print the attempt and the worktree
#        bash .claude/scripts/story.sh retry <story file>   delete the attempt and start the next one
#        bash .claude/scripts/story.sh finish <story file>  remove the worktree after the push
# Each story has three attempts. The branch name gives the attempt: <branch>, <branch>-2, <branch>-3.

set -euo pipefail
# The main checkout is the first worktree, also when the script runs from a story worktree.
cd "$(git -C "$(dirname "$0")" worktree list --porcelain | sed -n 's/^worktree //p' | head -n 1)"

action=${1:-}
story=${2:-}
[[ $action =~ ^(start|retry|finish)$ && -n $story ]] || { echo "Usage: story.sh start|retry|finish <story file>" >&2; exit 1; }
base_branch=$(git show "main:$story" 2> /dev/null | sed -n 's/^Branch: *//p' | head -n 1)
[[ -n $base_branch ]] || { echo "main has no $story with a Branch line. Commit the story on main." >&2; exit 1; }
dir="$PWD/.claude/worktrees/${base_branch##*/}"

attempt=0
for n in 3 2 1; do
  branch=$base_branch
  [[ $n == 1 ]] || branch=$base_branch-$n
  if git show-ref --verify -q "refs/heads/$branch"; then attempt=$n; break; fi
done

add() { # add <branch>
  git worktree prune
  mkdir -p .claude/worktrees
  [[ -d $dir ]] || git worktree add -q "$dir" "$1"
}

case $action in
  start)
    if [[ $attempt == 0 ]]; then
      attempt=1 branch=$base_branch
      git branch -q "$branch" main
    fi
    add "$branch"
    echo "$attempt $dir"
    ;;
  retry)
    [[ $attempt != 0 ]] || { echo "The story has no attempt." >&2; exit 1; }
    [[ $attempt -lt 3 ]] || { echo "stop: three attempts failed. Ask the user."; exit 2; }
    next=$((attempt + 1))
    # Make the new branch first, so that a stop here keeps the attempt count.
    git branch -q "$base_branch-$next" main
    [[ ! -d $dir ]] || git worktree remove --force "$dir"
    git worktree prune
    git branch -q -D "$branch"
    add "$base_branch-$next"
    echo "$next $dir"
    ;;
  finish)
    [[ ! -d $dir ]] || git worktree remove "$dir"
    ;;
esac
