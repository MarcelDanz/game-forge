#!/bin/bash
# Record the progress of one asset. Only the main session runs it, in the story worktree.
# Usage:
#   asset-status.sh set <asset sheet> <step> <"in progress"|passed>   set the status and commit it
#   asset-status.sh done <asset sheet>                                the asset is finished
#   asset-status.sh log <asset ID> <step> <attempt|loop>              count an attempt or a fix loop
#   asset-status.sh count <asset ID> <step>                           print the two counts
#   asset-status.sh reset <asset sheet> <step>                        go back to before the step
# The log is in reports/ of the main checkout, so a reset and the removal of a worktree keep it.

set -euo pipefail

die() { echo "$1" >&2; exit 1; }
usage() { sed -n '3,9p' "$0" >&2; exit 1; }

top=$(git rev-parse --show-toplevel)
common=$(cd "$(git rev-parse --git-common-dir)" && pwd -P)
log_dir=$(dirname "$common")/reports/asset-pipeline

asset_id() { sed -n 's/^id:[[:space:]]*\([A-Za-z0-9-]*\).*/\1/p' "$1" | head -1; }

set_status() { # set_status <sheet> <status>
  [[ -f $1 ]] || die "No such asset sheet: $1"
  local id
  id=$(asset_id "$1")
  [[ -n $id ]] || die "No id in $1"
  grep -q '^status:' "$1" || die "No status line in $1"
  sed "s/^status:.*/status: $2/" "$1" > "$1.tmp" && mv "$1.tmp" "$1"
  git add -- "$1"
  git commit -q --allow-empty -m "chore(asset): set $id to $2" \
    -m "Agent: asset-status-script
Agent-Model: none
Triggered-by: $id" -- "$1"
}

check_step() { [[ $1 =~ ^([1-9]|1[01])$ ]] || die "Unknown step: $1"; }

case ${1:-} in
  set)
    [[ $# -eq 4 ]] || usage
    check_step "$3"
    [[ $4 == "in progress" || $4 == passed ]] || die "Unknown state: $4"
    set_status "$2" "$3 $4"
    ;;
  done)
    [[ $# -eq 2 ]] || usage
    set_status "$2" done
    ;;
  log)
    [[ $# -eq 4 ]] || usage
    check_step "$3"
    [[ $4 == attempt || $4 == loop ]] || die "Unknown event: $4"
    mkdir -p "$log_dir"
    echo "$(date +%Y-%m-%dT%H:%M:%S) step=$3 $4" >> "$log_dir/$2.log"
    ;;
  count)
    [[ $# -eq 3 ]] || usage
    check_step "$3"
    # Fix loops count from the last attempt of the step.
    awk -v step="step=$3" '$2 != step { next }
      $3 == "attempt" { a++; l = 0 } $3 == "loop" { l++ }
      END { printf "attempts %d, loops %d\n", a, l }' "$log_dir/$2.log" 2> /dev/null ||
      echo "attempts 0, loops 0"
    ;;
  reset)
    [[ $# -eq 3 ]] || usage
    check_step "$3"
    [[ $(cd "$(git rev-parse --git-dir)" && pwd -P) != "$common" ]] || die "A reset runs only in a story worktree."
    [[ -f $2 ]] || die "No such asset sheet: $2"
    id=$(asset_id "$2")
    target=""
    while read -r hash subject; do
      number=$(sed -n "s/^chore(asset): set $id to \([0-9]*\) passed$/\1/p" <<< "$subject")
      if [[ -n $number && $number -lt $3 ]]; then target=$hash; break; fi
    done < <(git log --format='%h %s')
    [[ -n $target ]] || die "No passed step before step $3 of $id."
    # Keep the uncommitted work of the failed attempt in the stash, then go back.
    git -C "$top" stash push -q --include-untracked -m "asset reset: $id step $3" || die "Stash failed. Nothing was reset."
    git -C "$top" reset -q --hard "$target"
    echo "Reset to $target: $(git log -1 --format=%s "$target")"
    ;;
  *) usage ;;
esac
