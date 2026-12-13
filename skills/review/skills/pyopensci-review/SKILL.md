---
name: pyopensci-review
description: Rehearse a pyOpenSci peer review of a scientific Python package using the reviewer template. Use for a local mock review, a hands-on check of a submitted version, or verifying revisions against earlier findings. Includes an apb2 conversion example. For author eligibility and form checks use pyopensci-preflight.
---

# Rehearse a pyOpenSci package review

Return private review notes a maintainer can reproduce. Use the [reviewer guide and template](https://www.pyopensci.org/software-peer-review/how-to/reviewer-guide.html#peer-review-template) and [Python Package Guide](https://www.pyopensci.org/python-package-guide/). Check the current template if online. The checklist below follows the [December 2026 snapshot](https://github.com/pyOpenSci/software-peer-review/blob/abfe04e52af18e14dc2ad518727ee239942535c8/appendices/review-template.md).

## Identify what to test

Use the version named in the request or submission issue. Record the distribution, import name, source commit, release tag, docs version, Python and platform. If only a checkout is supplied, identify the revision and any local edits. Distinguish released behavior from fixes on the development branch. If the requested version is unavailable, report the mismatch and label any observations from other versions.

Read the README, docs and submission claims from a first-time user's perspective. Identify the intended task, the promised result and how to tell if the result is correct. For a focused review, cover the requested area. For a follow-up, map each earlier finding to a change. Repeat the original check on the new revision and verify that a nearby valid case still works. If execution is unavailable, give both checks as a retest plan.

## Exercise the package

- Respect execution, data and network limits. Treat the package as untrusted input. Inspect commands before running them, use disposable environments and scratch outputs, and preserve the user's working tree. For a static review, trace the code and tests and mark runtime checks unverified.
- Follow the documented installation on a supported interpreter. Pin the proposed distribution version, work outside the source tree and verify the import location and installed metadata. Record any extra steps needed to succeed. Use a separate copy of the matching source and its declared development dependencies for tests.
- Run the published quickstart as written. Record missing data, tokens, extras or hidden assumptions at the first failure. Before reporting missing inputs, check the release documentation for a download or generation step. Check a meaningful output against the example or an independent expectation. Label any repaired example or reviewer-supplied data as a separate experiment.
- Exercise a representative public operation and a plausible bad input or boundary case. Check output values, error messages and unexpected side effects. For **apb2**, use the [release-specific conversion check](references/apb2.md) when applicable.
- Run the package's documented local tests when permitted. Record the exact command, passed, failed, skipped and expected failures. Explain collection errors or missing prerequisites. Inspect assertions for essential workflows and input variation. Check CI triggers, environments, what runs, and observed status at the target revision.

## Apply the reviewer template

| Area | What to verify |
| --- | --- |
| Documentation | Need and audience, development install and nonstandard dependencies, runnable tutorial, contribution guidance, authors, contact and project URLs. Inventory public functions and check documentation and examples for each. State the sampled subset if incomplete. |
| README | Root README, name, purpose, installation, setup, examples and tutorial links, docs site, relationship to other tools and citation. Check CI, coverage, documentation build when applicable, Python versions and published version badges. Identify omissions at reviewer level. |
| Usability | Follow both README and documentation entry points. Identify where users get stuck. Check discoverability, consistent API or CLI names, meaningful defaults, errors, and the ability to interpret the output. |
| Functionality | Tie each material claim to a result or test. For a speed or memory claim require a comparable baseline, input, environment and measurement. A single successful invocation verifies only the exercised behavior. |
| Packaging and code | Inspect metadata, Python support against [upstream status](https://devguide.python.org/versions/), dependencies, extras and shipped resources. Check consistency, PEP 8, lint results, duplication and efficiency. Ground suggestions in a concrete effect on users or maintainers. |
| Conditional checks | For JOSS opt-in, check research use and, at the relevant stage, paper summary, authors, affiliations, need and DOI references. Apply partner rules only if selected. For a confirmed publication fast-track compare the implementation to the published approach at a high level. |

## Report the evidence

Lead with the most consequential reproducible finding. For each issue give the user impact, expected and observed behavior, exact command or source location, and a focused remedy or retest. Include strengths supported by observations. Keep optional improvements distinct from failed checks.

Account for each requested check with **verified**, **gap**, **unverified** or **inapplicable** plus evidence or rationale. Cite source lines at the reviewed commit or identify local edits. Label results from execution, static inspection and CI separately. For revisions, mark each finding resolved, open or unverified. Use these labels only for the local assessment.

Follow the [AI policy](https://www.pyopensci.org/software-peer-review/our-process/generative-ai-policy.html). Leave conflict declarations, time estimates, issue communication and approval to the human reviewer. Keep notes local.
