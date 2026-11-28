#!/bin/sh
# the quick regression tests (tests/test_regression.py, about a minute); these should always pass
# (the two field-equation tests need sympy, and are skipped without it)
# usage: ./run_regression.sh [-v]        (KEEP_TEST_LOGS=1 ./run_regression.sh keeps their files in tests/logs/)
#        ./run_regression.sh --published [-v]   the slower tier (tests/test_published.py, about 14 minutes): the short
#                                               studies rerun against docs/runs, Part 4's binary by algebra, two of Part 2's
#                                               results, and one each from Parts 3, 4 and 5 (the Moon's quick case among them)
cd "$(dirname "$0")" || exit 1
if [ "$1" = "--published" ]; then shift; exec python3 -m unittest tests.test_published "$@"; fi
exec python3 -m unittest tests.test_regression "$@"
