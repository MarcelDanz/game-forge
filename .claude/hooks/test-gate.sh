#!/bin/bash
# Hook: block "git commit" when the tests fail.
# Exit 2 blocks the command and sends the message on stderr to the agent.

input=$(cat)
# Without jq, search the raw input, so that the gate does not open.
command=$(jq -r '.tool_input.command // empty' <<< "$input" 2> /dev/null) || command=$input
pattern='git[[:space:]]([^;&|]*[[:space:]])?commit($|[^-_[:alnum:]])'

[[ "$command" =~ $pattern ]] || exit 0

# Test the tree of the session, which can be a worktree.
cwd=$(jq -r '.cwd // empty' <<< "$input" 2> /dev/null)
root=$(git -C "${cwd:-.}" rev-parse --show-toplevel 2> /dev/null) || root="$(dirname "$0")/../.."
cd "$root" || exit 2

# No Godot project yet: there is nothing to test.
[[ -f project.godot ]] || exit 0

# A commit of documents only needs no test.
git status --porcelain --untracked-files=all |
  grep -qE '\.(gd|gdshader|gdshaderinc|tscn|tres|res|godot|glb|cfg|import)"?$' || exit 0

output=$(bash .claude/scripts/run-tests.sh all 2>&1) && exit 0

echo "test-gate: the tests fail. Do not commit." >&2
tail -n 40 <<< "$output" >&2
exit 2
