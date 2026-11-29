# Worked example: apb2, October 2026

apb2 converts proteomics vendor tables into AnnData through rule documents. Its tests passed (1,947), yet a third of the package had never run on a real file. Two reviews found and removed its stale code; the original scripts and results are in `/Users/wolski/projects/anndata_bridge/TODO/apb2/reference/stale_code_coverage/`.

## The workload

- APB Studio's corpus workflows: Snakemake runs that call the `apb2` CLI on real ProteoBench and Zenodo submissions, one subprocess per dataset
- Downstream packages in the same runs: apb-export, apb-aggregate and apb-proteobench import apb2, so their calls count as real use
- The run list on 6 Oct: 18 corpus and workflow pairs, e.g. `all:convert`, `all:aggregate`, `all:export_msmu`, `proteobench:proteobench_run`, `plasma:plasma_run`, `directlfq:convert_no_param`, and `routine:convert` in DuckDB and Parquet; about 6 hours

One entry, in this skill's form:

```bash
COVERAGE_WORK=/tmp/apb2_coverage MEASURE_PKG=apb2 \
PACKAGE_REPO=/Users/wolski/projects/anndata_bridge/apb2 \
  measure_workload.sh \
  'routine__convert=cd /Users/wolski/projects/anndata_bridge/apb_studio && uv run corpus run routine --workflow convert --force'
```

## What made it work

- Coverage in every environment: Studio's, apb-export's and apb-aggregate's dev environments all carried coverage, so its `.pth` started measurement in every subprocess
- Tools through PATH: `corpus run` takes no executable options, so apb-aggregate and apb-export were symlinked from their dev environments into a `bin/` folder put first on PATH
- `--force` on every run, so each dataset ran and was measured instead of being skipped as up to date
- Reports copied out of the shared output store as runs finished; other sessions used the same store, so it was never cleaned
- `directlfq` with one job at a time: several of its datasets peaked at 15 to 34 GB
- Fingerprint at start and end: commit `585adc1` plus uncommitted edits, checksum `088dcdb1f271` both times

## Findings, 6 Oct

- The workload reached 83% of apb2's 7,473 statements
- 104 functions (595 statements) were tested but never run; about 30 statements were stale
- Stale, removed in apb2 `688e2e9`: a single-document detector superseded by its plural form, a registry query nobody called, `Parser.convert` and its writer slot, a single-level Parquet writer replaced by a multi-level one, two AnnData writer methods, an input source never constructed
- Kept, with the class from the skill:
  - command without a run: `apb2 annotate`, `apb2 reformat`, `--rule-config`, `convert` without `--software`
  - public API: rule catalog queries, used by apb-catalog
  - missing input: parameter parsers for vendors without a conversion rule
  - waived: `write_artifact`, the schema regeneration command a README documents

## Follow-up, 24 Oct

- A smaller workload: the routine corpus (about 14 files) through 14 workflows reached 82%
- 158 functions unused by it; 2 had no caller outside tests and 3 branches could not be reached, all removed in apb2 `1a223b9` (`parse_quant` 25 lines shorter)
- The 3 branches were invisible to line coverage of functions: the rule schema already ruled out an axis without keys, and source resolution already refused a file without its ranking layer
- The other 156 served vendors, commands or callers the routine corpus lacks; 251 of their statements had run on some file in the full 6 Oct workload, which is why a small workload alone never justifies removal

## Lessons

- Tests that call internal entry points keep dead code alive; after removal, tests were moved to the runtime's real entry points
- A small routine workload is good for re-checking, but removal decisions need the widest workload available
- Name-based caller search gave false hits on common method names (`write`, `parse`); every candidate was checked by hand before removal
