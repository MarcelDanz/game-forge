#!/bin/bash
# Hook: block "git commit" when the tests fail.
# Exit 2 blocks the command and sends the message on stderr to the agent.

command=$(jq -r '.tool_input.command // empty')
pattern='(^|[;&|[:space:]])git([[:space:]]+-[Cc][[:space:]]+[^[:space:]]+)*[[:space:]]+commit($|[[:space:]])'

[[ "$command" =~ $pattern ]] || exit 0

cd "$(dirname "$0")/../.." || exit 2

# No Godot project yet: there is nothing to test.
[[ -f project.godot ]] || exit 0

output=$(bash .claude/scripts/run-tests.sh all 2>&1) && exit 0

echo "test-gate: the tests fail. Do not commit." >&2
tail -n 40 <<< "$output" >&2
exit 2
