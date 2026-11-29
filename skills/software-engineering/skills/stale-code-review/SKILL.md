---
name: stale-code-review
description: >-
  Find stale code in a Python package: functions its tests execute but no real run ever does,
  measured with coverage across every process of a real workload (an integration corpus, example
  pipelines, CLI runs, downstream packages), then classified by who could still call them and
  removed only when nothing outside the tests can. Use when asked to find stale, dead, unused or
  tested-but-unused code, prune a package after a refactor, measure what an integration corpus
  actually exercises, or check whether coverage reflects real use rather than tests. Python and
  coverage.py only; not for static unused-symbol linting alone.
---

# Stale Code Review

Stale code is code the test suite executes but no real run does, and that nothing outside the tests can call. Being tested does not count as being used. Test coverage cannot find it, and static tools miss it because the tests call it.

The method compares two coverage measurements of one pinned version: the real workload, and the test suite. Functions only the tests reach are candidates; each candidate is then classified by who could still call it. Only the class "no caller outside tests" is removed.

A worked example on a real package, with numbers and pitfalls, is in [references/apb2-example.md](references/apb2-example.md).

## Precondition: a workload that represents real use

- A workload is every entry point real users exercise: CLI commands over real inputs, pipelines, scheduled jobs, downstream packages that import the package
- Write the run list down before measuring; an entry point missing from it makes its code look stale
- Without such a workload, stop and ask what represents real use; test coverage alone answers a different question

## Steps

1. **Pin one version.** No edits to the package while the workload runs, by you or another session. [measure_workload.sh](scripts/measure_workload.sh) fingerprints the source at start and end; a changed fingerprint voids the run.
2. **Measure every process.** Each run gets its own coverage config through `COVERAGE_PROCESS_START` (`parallel`, `source_pkgs`, `sigterm`). Every environment that imports the package needs coverage 7.7 or newer installed, whose `a1_coverage.pth` starts measurement in subprocesses. Afterwards, [who.py](scripts/who.py) lists which executables wrote data; an expected executable that wrote nothing measured nothing.
3. **Record outcomes beside coverage.** A failed run still measures up to its failure. List failures with the coverage, so missing reach is not mistaken for staleness.
4. **Classify functions.** [finish.sh](scripts/finish.sh) combines the workload data, measures the test suite with per-test contexts, and runs [analyse.py](scripts/analyse.py). Output `functions.csv`: `reached`, `tested_only` or `neither`, which runs reached each function, which tests did.
5. **Find callers.** [callers.py](scripts/callers.py) searches every unreached function's name outside its defining module: the package source, its public API files, downstream packages, scripts and Makefiles. A hit is a lead and a miss on a common name is a guess; confirm each by hand.
6. **Assign each unreached function one class.**

   | Class | Meaning | Action |
   | --- | --- | --- |
   | Stale | No caller outside tests | Remove, with its tests |
   | Command without a run | Reachable from the CLI, no workload run uses it | Add a run, or keep and say so |
   | Public API | Exported, no workload caller | Keep; check consumers |
   | Missing input | Serves inputs, formats or vendors the workload lacks | Check a larger workload before deciding |
   | Waived | Error messages, protocol bases, defensive branches | Keep |

7. **Remove and verify.** Remove only the stale class. Run the unit gate, then the workload again (at least its routine part); outputs must not change. Record the runs table, the classification and the removal commits in a TODO or report.

## Pitfalls

- Dynamic dispatch hides callers: registries, `getattr`, entry points, `singledispatch`, plugin tables. Check how a function is registered before calling it stale.
- Shared output stores: never clean outputs other sessions use; copy the run reports you need instead
- Heavy runs one at a time; several large inputs at once can exhaust memory
- `COVERAGE_CORE=sysmon` needs Python 3.12 or newer; drop it on older interpreters
- Line coverage finds unused functions, not unreachable branches inside used ones; those need `branch = true` and reasoning about the schema or caller that rules them out

## Report

Lead with one line: the workload reaches X% of N statements; F functions are tested only; S of them are stale. Then the runs with their outcomes, the classification by class, and the removals with their commits. Report runs that failed and runs not made as separate outcomes.

## Scripts

| Script | Does |
| --- | --- |
| [measure_workload.sh](scripts/measure_workload.sh) | Runs `name=command` workload entries with per-run coverage; fingerprints the source at start and end |
| [finish.sh](scripts/finish.sh) | Combines coverage per run and overall, measures the tests with contexts, calls `analyse.py` |
| [analyse.py](scripts/analyse.py) | Writes `functions.csv` and `files.csv` from the coverage JSON |
| [callers.py](scripts/callers.py) | Lists references to each unreached function outside its module |
| [who.py](scripts/who.py) | Lists which executables wrote coverage data per run |
| [report.rc](scripts/report.rc) | Excludes protocol stubs, overloads, abstract methods and `TYPE_CHECKING` blocks |
