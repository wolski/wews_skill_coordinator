#!/usr/bin/env bash
# Combine the workload's coverage per run and overall, measure the test suite with per-test
# contexts, and classify every function of the package.
#
# Usage: COVERAGE_WORK=<dir> MEASURE_PKG=<import name> PACKAGE_REPO=<checkout with tests> finish.sh
# The tests run as `python -m pytest` in PACKAGE_REPO with COVERAGE_PYTHON (default: the
# checkout's .venv), which needs pytest-cov. Output: $COVERAGE_WORK/out/{functions,files}.csv.
set -eu
S=${COVERAGE_WORK:?set COVERAGE_WORK}
PKG=${MEASURE_PKG:?set MEASURE_PKG}
REPO=${PACKAGE_REPO:?set PACKAGE_REPO}
PY=${COVERAGE_PYTHON:-$REPO/.venv/bin/python}
HERE=$(cd "$(dirname "$0")" && pwd)
RC=$HERE/report.rc
mkdir -p "$S/combined/all" "$S/pairs" "$S/unit"
for d in "$S"/data/*/; do
  name=$(basename "$d")
  mkdir -p "$S/combined/$name"
  (cd "$S/combined/$name" && "$PY" -m coverage combine --keep -q "$d" \
    && "$PY" -m coverage json --rcfile "$RC" -q -o "$S/pairs/$name.json")
done
(cd "$S/combined/all" && "$PY" -m coverage combine --keep -q "$S"/data/*/ \
  && "$PY" -m coverage json --rcfile "$RC" -q -o "$S/workload.json" \
  && echo "workload: $("$PY" -m coverage report --rcfile "$RC" | tail -1)")
(cd "$REPO" && COVERAGE_FILE="$S/unit/.coverage" "$PY" -m pytest -q -p no:cacheprovider \
  --cov="$PKG" --cov-context=test --cov-report= | tail -1)
(cd "$S/unit" && "$PY" -m coverage json --rcfile "$RC" --show-contexts -q -o "$S/unit.json")
"$PY" "$HERE/analyse.py" "$S/workload.json" "$S/unit.json" "$S/pairs" "$S/out"
