#!/bin/bash
# Hook: block shell commands that write to the web, force a push, or read secrets.
# It looks at the start of each command, not at all text. This catches mistakes. It is not a wall.

input=$(cat)
command=$(jq -r '.tool_input.command // empty' <<< "$input" 2> /dev/null) || command=$input

block() { echo "guard: $1 is not allowed." >&2; exit 2; }

is_secret() {
  shopt -s nocasematch
  local found=1
  case "$1" in
    *.example) ;;
    .env | .env.* | */.env | */.env.*) found=0 ;;
    *.pem | *.key | *.p12 | *.keystore | *id_rsa | *id_ed25519) found=0 ;;
    *.ssh/* | *.aws/* | *.gnupg/* | */gh/hosts.yml | *.netrc | *.git-credentials) found=0 ;;
  esac
  shopt -u nocasematch
  return $found
}

check() { # check <words of one command>
  # Skip words that come before the program.
  while [[ $# -gt 0 ]]; do
    case "$1" in
      *=* | sudo | env | nohup | command | exec | then | do | else | if | while | '{' | '!' | '$') shift ;;
      timeout) shift; [[ $# -eq 0 ]] || shift ;;
      *) break ;;
    esac
  done
  [[ $# -gt 0 ]] || return 0
  local program=${1##*/} word flag
  shift
  case "$program" in
    curl | wget)
      flag='^(--data.*|--form.*|--json.*|--upload-file.*|--post-data.*|--post-file.*|--body-data.*|--body-file.*|--method=(POST|PUT|PATCH|DELETE)|--request=(POST|PUT|PATCH|DELETE))$'
      local previous=""
      for word in "$@"; do
        [[ $word =~ $flag ]] && block "A web request that sends data"
        [[ $program == curl && $word =~ ^-[a-zA-Z]*[dFT] ]] && block "A web request that sends data"
        [[ $previous =~ ^(-[a-zA-Z]*X|--request|--method)$|^$ && $word =~ ^(POST|PUT|PATCH|DELETE)$ && -n $previous ]] && block "A web request that sends data"
        [[ $word =~ ^-X(POST|PUT|PATCH|DELETE)$ ]] && block "A web request that sends data"
        previous=$word
      done
      ;;
    git)
      local value=""
      while [[ $# -gt 0 ]]; do
        case "$1" in
          -C | -c) value=1; shift; [[ $# -eq 0 ]] || shift ;;
          -*) shift ;;
          *) break ;;
        esac
      done
      # A value with spaces, such as git -C "a b", leaves words before the subcommand.
      [[ -z $value ]] || while [[ $# -gt 0 && $1 != push && $1 != commit ]]; do shift; done
      [[ ${1:-} == push ]] || return 0
      shift
      for word in "$@"; do
        [[ $word =~ ^(--force.*|--mirror|--delete|-[a-zA-Z]*[fd][a-zA-Z]*|[+:].+)$ ]] && block "A force push or a remote delete"
      done
      ;;
    gh)
      [[ ${1:-} == auth && ${2:-} == token ]] && block "Access to a secret"
      ;;
    cat | head | tail | less | more | cp | mv | scp | rsync | source | . | base64 | xxd | od | strings | tar | zip | grep | rg | sed | awk)
      # The first plain word of a search or an edit is a pattern, not a file.
      local skip=""
      [[ $program =~ ^(grep|rg|sed|awk)$ ]] && skip=1
      for word in "$@"; do
        [[ $word == -* ]] && continue
        if [[ -n $skip ]]; then skip=""; continue; fi
        is_secret "$word" && block "Access to a secret file"
      done
      ;;
  esac
  return 0
}

# Join continued lines. Then make one line for each command.
command=${command//$'\\\n'/ }
while IFS= read -r line; do
  line=${line//[\"\']/}
  line=${line//</ }
  line=${line//>/ }
  read -ra words <<< "$line"
  [[ ${#words[@]} -eq 0 ]] || check "${words[@]}"
done <<< "$(tr ';&|()`' '\n\n\n\n\n\n' <<< "$command")"

exit 0
