#!/bin/bash
# Run the gdUnit4 tests.
# Usage: bash .claude/scripts/run-tests.sh [all|integration|e2e|<path of a suite or folder>]
# The tests run headless, without a window. Set TEST_WINDOW=1 for a test that needs a window,
# such as a test with a mouse or a UI click. gdUnit4 cannot do these headless.

cd "$(dirname "$0")/../.." || exit 1

case "${1:-all}" in
  all) path=res://test ;;
  integration) path=res://test/integration ;;
  e2e) path=res://test/e2e ;;
  *) path=$1 ;;
esac

# gdUnit4 passes a run without tests. Code without tests must fail.
has_files() { [[ -n $(find "$1" -name '*.gd' -not -path 'test/fixtures/*' 2> /dev/null | head -n 1) ]]; }
if has_files scripts && ! has_files test; then
  echo "scripts/ has code, but test/ has no test." >&2
  exit 1
fi

# Godot must not import the reports.
mkdir -p reports && touch reports/.gdignore

export GODOT_BIN="${GODOT_BIN:-$(command -v godot || echo /Applications/Godot.app/Contents/MacOS/Godot)}"

[[ -x "$GODOT_BIN" ]] || { echo "Godot is missing. Set GODOT_BIN to the Godot program." >&2; exit 1; }
[[ -f addons/gdUnit4/runtest.sh ]] || { echo "gdUnit4 is missing. Install it in addons/gdUnit4/." >&2; exit 1; }

# A fresh checkout has no import cache.
"$GODOT_BIN" --headless --path . --import > /dev/null 2>&1

# A Linux server has no display. Use a virtual one if it exists.
runner=()
[[ "$(uname)" == Linux && -z "${DISPLAY:-}" ]] && command -v xvfb-run > /dev/null && runner=(xvfb-run -a)

headless=(--headless --ignoreHeadlessMode)
[[ -n "${TEST_WINDOW:-}" ]] && headless=()

# -c runs all tests after a failure.
# The limit is below the hook timeout, so that a hung test does not open the commit gate.
perl -e 'my $limit = shift; my $pid = fork; if (!$pid) { setpgrp; exec @ARGV or exit 127 }
  $SIG{ALRM} = sub { kill "KILL", -$pid; print STDERR "The tests took too long.\n"; exit 124 };
  alarm $limit; waitpid $pid, 0; exit($? & 127 ? 1 : $? >> 8)' 540 "${runner[@]}" bash addons/gdUnit4/runtest.sh -a "$path" -c ${headless[@]+"${headless[@]}"}
