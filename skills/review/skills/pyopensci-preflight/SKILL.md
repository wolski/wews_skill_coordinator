---
name: pyopensci-preflight
description: Check a scientific Python package for submission to pyOpenSci from the author's perspective. Use for scope and overlap, presubmission inquiries, editor checks, disclosure, or checking a submission form for missing evidence. Includes guidance for ProteoBridge's apb2.
---

# pyOpenSci submission readiness

Answer the maintainer's question first. For a full preflight, identify the most appropriate route, what could prevent review from starting, and what the maintainer still needs to confirm. For a scope question or an inquiry, focus on fit and the requested form.

Use the [author guide](https://www.pyopensci.org/software-peer-review/how-to/author-guide.html), [editor checks](https://github.com/pyOpenSci/software-peer-review/blob/main/appendices/editor-in-chief-checks.md) and [current issue templates](https://github.com/pyOpenSci/software-submission/tree/main/.github/ISSUE_TEMPLATE). Check the live guidance for changing requirements when possible. If offline, use the checklist below and identify what needs online verification. The local guidance reflects the [guidebook](https://github.com/pyOpenSci/software-peer-review/tree/abfe04e52af18e14dc2ad518727ee239942535c8) and [forms](https://github.com/pyOpenSci/software-submission/tree/d1b63c366998fba93f63464a719324fe85e6a232/.github/ISSUE_TEMPLATE) consulted in December 2026.

## Establish the submission

- Identify the distribution, import name, repository, target version, source revision, documentation version and any supplied draft. Respect the requested release. If only a checkout is given, label it as a candidate and check which version users can install. Attribute differences between the two.
- Assess [scientific and technical scope](https://www.pyopensci.org/software-peer-review/about/package-scope.html) using the intended users, a research task, inputs, outputs and maintenance burden. Look for a stable public interface, reusable functionality, documented maintenance and meaningful development effort. Smaller packages may need stronger justification. Treat code size as context.
- Check the nearest Python alternatives and [existing submissions](https://github.com/pyOpenSci/software-submission/issues). Test the claimed difference against documentation or examples. Cite a concrete difference in functionality, openness, usability, performance or maintenance. Identify unverified comparisons.
- For **apb2**, assess the converter as the submitted distribution. Trace one supported quantification table to an analysis-ready result. Consider data processing/munging and, where supported, data extraction. Compare a shared input and output with an existing reader. Attribute functions provided by other ProteoBridge packages to their actual owners.

Consult the [route and form checklist](references/submission.md) for policy conflicts, inquiries, publication routes and author declarations. A preprint or archive DOI alone cannot establish eligibility for publication fast-track.

## Check what the editor can verify

1. Resolve the repository and published documentation as an outside reader. Check the root README for purpose, installation, development setup or links, audience and related work. Check contribution instructions, code of conduct and OSI-approved licensing, including effective organization defaults where applicable. Verify the license text against distribution metadata.
2. Check the published documentation for a usable starting example with accessible inputs, major workflows and a navigable reference. Compare the documented public functions, classes, methods and attributes with the code. Look for parameter definitions, docstrings and user-facing examples. If sampling, name the coverage and outstanding gaps.
3. When execution is allowed, install the exact release from PyPI or a community conda channel into a fresh environment using a supported Python. Import from outside the checkout. Record command, version and module location. A local build or editable install establishes only local behavior. Distinguish an unavailable release from a network failure.
4. Inspect tests for core functionality and the CI jobs that run them. Check the latest relevant run when available. Report configuration and observed outcome separately. Linting, type checks and particular build tools are recommendations in the editor checklist.
5. Reconcile the selected form with the evidence. Flag missing author fields, unsupported assertions and conflicts between the proposed version, published artifacts and source. Leave editorial fields and human commitments to their owners.

## Return a local assessment

Lead with the route and decisive evidence. Group findings under **Gaps before submission**, **Maintainer confirmations**, **Unverified checks** and **Optional improvements** as needed. For each gap, give the source requirement, package evidence and smallest specific remedy. Summarize verified checks with revision, links or command results. State any limits on a readiness judgment. Keep the review local and preserve the checkout unless the user requests changes.
