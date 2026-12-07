#!/usr/bin/env bash
# Find the test that creates unwanted files/state.
# Usage: ./find-polluter.sh <file_or_dir_to_check> <test_pattern>
# Example: ./find-polluter.sh './.test-pollution' 'src/**/*.test.ts'
# Exit: 0 clean, 1 polluter found, 2 inconclusive.

set -e

if [ $# -ne 2 ]; then
  echo "Usage: $0 <file_to_check> <test_pattern>"
  echo "Example: $0 './.test-pollution' 'src/**/*.test.ts'"
  exit 2
fi

POLLUTION_CHECK="$1"
TEST_PATTERN="${2#./}"

if [ -e "$POLLUTION_CHECK" ]; then
  echo "❌ $POLLUTION_CHECK already exists."
  echo "   Clean it first. Every test would otherwise be skipped."
  exit 2
fi

# find -path cannot match '**/' against zero directory levels, so also try
# the pattern with '**/' collapsed for files directly under the base directory.
TEST_FILES=$(find . \( -path "./$TEST_PATTERN" -o -path "./${TEST_PATTERN//\*\*\//}" \) | sort -u)
if [ -z "$TEST_FILES" ]; then
  TOTAL=0
else
  TOTAL=$(printf '%s\n' "$TEST_FILES" | wc -l | tr -d ' ')
fi

if [ "$TOTAL" -eq 0 ]; then
  echo "❌ No tests match: $TEST_PATTERN"
  echo "   Inconclusive. Nothing was tested."
  exit 2
fi

echo "🔍 Searching for test that creates: $POLLUTION_CHECK"
echo "Test pattern: $TEST_PATTERN"
echo "Found $TOTAL test files"
echo ""

COUNT=0
FAILED=0
while IFS= read -r TEST_FILE; do
  [ -n "$TEST_FILE" ] || continue
  COUNT=$((COUNT + 1))
  echo "[$COUNT/$TOTAL] Testing: $TEST_FILE"

  if npm test "$TEST_FILE" > /dev/null 2>&1; then
    :
  else
    FAILED=$((FAILED + 1))
    echo "   ⚠️  Test runner failed"
  fi

  if [ -e "$POLLUTION_CHECK" ]; then
    echo ""
    echo "🎯 FOUND POLLUTER!"
    echo "   Test: $TEST_FILE"
    echo "   Created: $POLLUTION_CHECK"
    echo ""
    ls -la "$POLLUTION_CHECK"
    echo ""
    echo "To investigate:"
    echo "  npm test $TEST_FILE    # Run just this test"
    echo "  cat $TEST_FILE         # Review test code"
    exit 1
  fi
done <<< "$TEST_FILES"

echo ""
if [ "$FAILED" -gt 0 ]; then
  echo "⚠️  Inconclusive: $FAILED/$COUNT test runs failed."
  echo "   Fix the runner, then rerun for a clean bisect."
  exit 2
fi

echo "✅ No polluter found - $COUNT tests ran clean."
exit 0
