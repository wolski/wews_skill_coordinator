"""List references to every function the workload never reached, outside its defining module.

Usage: callers.py FUNCTIONS_CSV OUT_CSV --src DIR [--api FILE ...] [--callers DIR ...]
                  [--scripts PATH ...]

--src: the package source; references in other modules count, its API files are reported apart
--api: public API modules; a hit on the function or its class marks it exported
--callers: downstream packages or front ends that import the package
--scripts: scripts, Makefiles or READMEs that run commands

Matching is by name, so a hit is a lead and a miss on a common name such as ``write`` proves
nothing; dynamic dispatch (registries, getattr, entry points) is invisible here. Confirm by hand.
"""

from __future__ import annotations

import argparse
import csv
import re
from pathlib import Path


def sources(roots: list[Path]) -> dict[Path, str]:
    """Text of every Python file under the roots, or of the root file itself."""
    found: dict[Path, str] = {}
    for root in roots:
        paths = [root] if root.is_file() else root.rglob("*.py")
        for path in paths:
            if ".venv" not in path.parts and "__pycache__" not in path.parts:
                found[path.resolve()] = path.read_text(errors="replace")
    return found


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("functions_csv", type=Path)
    parser.add_argument("out_csv", type=Path)
    parser.add_argument("--src", type=Path, required=True)
    parser.add_argument("--api", type=Path, nargs="*", default=[])
    parser.add_argument("--callers", type=Path, nargs="*", default=[])
    parser.add_argument("--scripts", type=Path, nargs="*", default=[])
    args = parser.parse_args()

    api_files = {path.resolve() for path in args.api}
    package = {p: t for p, t in sources([args.src]).items() if p not in api_files}
    api = sources(args.api)
    callers = sources(args.callers)
    scripts = sources(args.scripts)

    with args.functions_csv.open() as handle:
        rows = [row for row in csv.DictReader(handle) if row["status"] != "reached"]
    out = []
    for row in rows:
        name = row["function"].split(".")[-1]
        owner = row["function"].split(".")[0] if "." in row["function"] else None
        pattern = re.compile(rf"\b{re.escape(name)}\b")
        defining = Path(row["path"]).resolve()
        hits = lambda texts: ";".join(  # noqa: E731
            str(path) for path, text in texts.items() if path != defining and pattern.search(text)
        )
        exported = any(
            pattern.search(text) or (owner and re.search(rf"\b{re.escape(owner)}\b", text))
            for text in api.values()
        )
        out.append(
            {
                **row,
                "in_own_module": max(len(pattern.findall(package.get(defining, ""))) - 1, 0),
                "package_refs": hits(package),
                "api": exported,
                "caller_refs": hits(callers),
                "script_refs": hits(scripts),
            }
        )
    if not out:
        print("every function was reached by the workload")
        return
    with args.out_csv.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(out[0]))
        writer.writeheader()
        writer.writerows(out)
    for row in out:
        print(
            f'{row["file"]}:{row["line"]} {row["function"]} ({row["statements"]}) '
            f'api={int(row["api"])} own={row["in_own_module"]} '
            f'package={len(row["package_refs"].split(";")) if row["package_refs"] else 0} '
            f'callers={len(row["caller_refs"].split(";")) if row["caller_refs"] else 0} '
            f'scripts={len(row["script_refs"].split(";")) if row["script_refs"] else 0}'
        )


if __name__ == "__main__":
    main()
