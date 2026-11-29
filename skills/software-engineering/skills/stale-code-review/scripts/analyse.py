"""Classify every function of the measured package by workload reach and test reach.

Usage: analyse.py WORKLOAD_JSON UNIT_JSON PAIR_JSON_DIR OUT_DIR

WORKLOAD_JSON: ``coverage json`` of all workload runs combined.
UNIT_JSON: ``coverage json --show-contexts`` of the package's test suite.
PAIR_JSON_DIR: one ``<run name>.json`` per workload run, for attribution.

Writes OUT_DIR/functions.csv (status per function: reached, tested_only or neither) and
OUT_DIR/files.csv (statements by status per file), and prints the totals.
"""

from __future__ import annotations

import csv
import json
import os
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any

Region = dict[str, Any]


def functions(report: dict[str, Any]) -> dict[tuple[str, str], Region]:
    """Every function region of a coverage JSON report, keyed by absolute path and name."""
    found: dict[tuple[str, str], Region] = {}
    for path, entry in report["files"].items():
        for name, region in entry.get("functions", {}).items():
            if name:  # "" is the module body
                found[(os.path.abspath(path), name)] = region
    return found


def main(workload_json: Path, unit_json: Path, pair_dir: Path, out_dir: Path) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    workload = functions(json.loads(workload_json.read_text()))
    unit = functions(json.loads(unit_json.read_text()))
    pairs = {p.stem: functions(json.loads(p.read_text())) for p in sorted(pair_dir.glob("*.json"))}
    keys = sorted(set(workload) | set(unit))
    root = os.path.commonpath([os.path.dirname(path) for path, _ in keys]) if keys else ""

    rows: list[dict[str, Any]] = []
    for key in keys:
        path, name = key
        region = unit.get(key) or workload[key]
        statements = region["summary"]["num_statements"]
        if statements == 0:
            continue  # body fully excluded: protocol stubs, overloads
        workload_lines = set(workload.get(key, {}).get("executed_lines", []))
        unit_region = unit.get(key, {})
        unit_lines = set(unit_region.get("executed_lines", []))
        contexts = unit_region.get("contexts", {})
        tests = sorted(
            {c.split("::")[0] for line in unit_lines for c in contexts.get(str(line), []) if c}
        )
        reached_by = [run for run, found in pairs.items() if found.get(key, {}).get("executed_lines")]
        status = "reached" if workload_lines else "tested_only" if unit_lines else "neither"
        lines = region.get("executed_lines", []) + region.get("missing_lines", [])
        rows.append(
            {
                "status": status,
                "file": os.path.relpath(path, root),
                "function": name,
                "line": min(lines, default=0),
                "statements": statements,
                "workload_lines": len(workload_lines),
                "unit_lines": len(unit_lines),
                "tests": ";".join(tests),
                "reached_by": ";".join(reached_by),
                "path": path,
            }
        )
    if not rows:
        sys.exit("no function regions found; is coverage >= 7.7 producing 'functions' in JSON?")

    with (out_dir / "functions.csv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

    by_file: dict[str, dict[str, int]] = defaultdict(lambda: defaultdict(int))
    for row in rows:
        by_file[row["file"]][row["status"]] += row["statements"]
    with (out_dir / "files.csv").open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["file", "reached", "tested_only", "neither", "unreached_share"])
        for path, counts in sorted(by_file.items()):
            total = sum(counts.values())
            unreached = counts["tested_only"] + counts["neither"]
            writer.writerow(
                [path, counts["reached"], counts["tested_only"], counts["neither"], f"{unreached / total:.2f}"]
            )

    totals: dict[str, list[int]] = defaultdict(lambda: [0, 0])
    for row in rows:
        totals[row["status"]][0] += 1
        totals[row["status"]][1] += row["statements"]
    for status, (count, statements) in sorted(totals.items()):
        print(f"{status}: {count} functions, {statements} statements")


if __name__ == "__main__":
    main(*map(Path, sys.argv[1:5]))
