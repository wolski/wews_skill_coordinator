"""Per run directory: which executables wrote coverage data, and how many measured files each had.

Usage: who.py DATA_DIR ...   (the $COVERAGE_WORK/data/<run> directories)

An executable you expected in a run but that is missing here measured nothing: its environment
lacks coverage >= 7.7, or COVERAGE_PROCESS_START did not reach it.
"""

import ast
import collections
import sqlite3
import sys
from pathlib import Path

for folder in sys.argv[1:]:
    counts: collections.Counter[str] = collections.Counter()
    measured: collections.Counter[str] = collections.Counter()
    for path in sorted(Path(folder).glob(".coverage.*")):
        with sqlite3.connect(path) as db:
            meta = dict(db.execute("select key, value from meta"))
            files = db.execute("select count(*) from file").fetchone()[0]
        argv = ast.literal_eval(meta.get("sys_argv", "[]")) or ["?"]
        tool = Path(argv[0]).name
        if tool in {"python", "python3", "-c", "-m"} and len(argv) > 1:
            tool = " ".join(Path(a).name for a in argv[:3])
        counts[tool] += 1
        measured[tool] += files
    print(Path(folder).name)
    for tool, n in counts.most_common():
        print(f"  {n:4d} data files, {measured[tool]:6d} measured files: {tool}")
