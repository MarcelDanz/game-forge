#!/bin/bash
# Hook: block shell commands that write to the web, force a push, or read secrets.
# This catches mistakes. It is not a complete wall.

input=$(cat)
command=$(jq -r '.tool_input.command // empty' <<< "$input" 2> /dev/null) || command=$input

block() { echo "guard: $1 is not allowed." >&2; exit 2; }
match() { grep -qE -- "$1" <<< "$command"; }

if match '(^|[^[:alnum:]_-])(curl|wget)([[:space:]]|$)' &&
  match '[[:space:]](-[a-zA-Z]*[dFT]([[:space:]]|[^[:space:]-]*=|@)|--data|--form|--json|--upload-file|--post-data|--post-file|--body-data|--body-file|(-X|--request|--method)[[:space:]=]*(POST|PUT|PATCH|DELETE))'; then
  block "A web request that sends data"
fi
match 'git[[:space:]]([^;&|]*[[:space:]])?push[[:space:]]([^;&|]*[[:space:]])?(-f|--force|--force-with-lease)([[:space:]=]|$)' && block "A force push"
match '(^|[[:space:]/="'"'"'])(\.env(\.[[:alnum:]_-]+)?|[^[:space:]]+\.(pem|p12|keystore)|id_(rsa|ed25519))($|[[:space:]"'"'"';|&])' && block "Access to a secret file"

exit 0
