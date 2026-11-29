#!/usr/bin/env bash
# Run workload entries with coverage of one package recorded in every Python process they start.
#
# Usage: COVERAGE_WORK=<fresh dir> MEASURE_PKG=<import name> PACKAGE_REPO=<package checkout> \
#        measure_workload.sh 'name=shell command' ...
#
# Each command runs in bash; its coverage lands in $COVERAGE_WORK/data/<name>/ and its output in
# run.log there. Every environment that imports the package needs coverage >= 7.7, whose
# a1_coverage.pth starts measurement wherever COVERAGE_PROCESS_START is set.
# $COVERAGE_WORK/summary.txt records each run's exit code and the package fingerprint at start
# and end; if the two fingerprints differ, the measurement is void.
set -u
S=${COVERAGE_WORK:?set COVERAGE_WORK to a fresh scratch directory}
PKG=${MEASURE_PKG:?set MEASURE_PKG to the import name to measure}
REPO=${PACKAGE_REPO:?set PACKAGE_REPO to the package checkout}
if [ -n "$(ls -A "$S/data" 2>/dev/null)" ]; then
  echo "$S/data already holds coverage data; pick a fresh directory" >&2
  exit 1
fi
mkdir -p "$S/data"

fingerprint() {
  echo "$(git -C "$REPO" rev-parse --short HEAD 2>/dev/null || echo no-git)" \
    "$(find "$REPO" -name '*.py' -not -path '*/.venv/*' -not -path '*/tests/*' -exec shasum {} + \
      | sort | shasum | cut -c1-12)"
}
echo "$(date '+%F %T') start $PKG $(fingerprint)" | tee -a "$S/summary.txt"

for entry in "$@"; do
  name=${entry%%=*}
  command=${entry#*=}
  d=$S/data/$name
  mkdir -p "$d"
  cat >"$d/coveragerc" <<RC
[run]
parallel = true
source_pkgs = $PKG
data_file = $d/.coverage
sigterm = true
disable_warnings = no-data-collected, module-not-imported, module-not-measured
RC
  start=$(date +%s)
  COVERAGE_PROCESS_START="$d/coveragerc" COVERAGE_CORE=${COVERAGE_CORE:-sysmon} \
    bash -c "$command" >"$d/run.log" 2>&1
  code=$?
  files=$(find "$d" -maxdepth 1 -name '.coverage.*' | wc -l | tr -d ' ')
  echo "$(date '+%F %T') $name exit=$code seconds=$(($(date +%s) - start)) data_files=$files" \
    | tee -a "$S/summary.txt"
done
echo "$(date '+%F %T') end $PKG $(fingerprint)" | tee -a "$S/summary.txt"
