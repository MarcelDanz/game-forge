#!/bin/bash
# Record the progress of one asset. Only the main session runs it, in the story worktree.
# Usage:
#   asset-status.sh set <asset sheet> <step> <"in progress"|passed>   set the status and commit it
#   asset-status.sh done <asset sheet>                                the asset is finished
#   asset-status.sh log <asset ID> <step> loop                        count a fix loop
#   asset-status.sh count <asset ID> <step>                           print the number of fix loops
# The log is in reports/ of the main checkout, so the removal of a worktree keeps it.
# The asset-pipeline skill gives the limit of fix loops.

set -euo pipefail

die() { echo "$1" >&2; exit 1; }
usage() { sed -n '3,8p' "$0" >&2; exit 1; }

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
    [[ $4 == loop ]] || die "Unknown event: $4"
    mkdir -p "$log_dir"
    echo "$(date +%Y-%m-%dT%H:%M:%S) step=$3 $4" >> "$log_dir/$2.log"
    ;;
  count)
    [[ $# -eq 3 ]] || usage
    check_step "$3"
    awk -v step="step=$3" '$2 == step && $3 == "loop" { l++ }
      END { printf "loops %d\n", l }' "$log_dir/$2.log" 2> /dev/null ||
      echo "loops 0"
    ;;
  *) usage ;;
esac
