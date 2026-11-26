# Writing skills to review against reader-expectations

Two published skill sets build on Gopen & Swan, the method behind our private `writing/reader-expectations` (wew_skills). Read them for ideas to borrow, or to decide whether to add one as a source in `skills.toml`.

## seandavi/scriptorium

- Repo: https://github.com/seandavi/scriptorium
- 16 skill folders in `skills/` (checked 25 November 2026 with the GitHub API); 13 do writing work, three are utilities (`tour`, `explain`, `init`)
- For authors revising their own manuscripts and grants; the skills share an editorial-state file, `MANUSCRIPT_STATE.yaml`
- `argumentative-flow`: topic position, stress position, old-then-new information, according to its [skillsdirectory listing](https://www.skillsdirectory.com/skills/seandavi-argumentative-flow); confirm in its SKILL.md and `knowledge/`
- Preservation contract: citation keys, numbers, declared terms, core claims and hedging stay; changes come back as per-edit diffs for the author to accept or reject
- No overall scores and no readability formulas ("systematically misrate scientific prose")
- Licence: MIT for code, CC BY 4.0 for docs and `knowledge/`, so its notes can be quoted or adapted with attribution
- Also worth a look: `terminology-normalization`, `gap-finder`, `figure-text-alignment`, `outlier-sentence-detector`

## Amirhorikini/The-Scientist

- Repo: https://github.com/Amirhorikini/The-Scientist
- Five-agent Claude Code pipeline that reviews a manuscript before submission: 5 agents (`receptionist`, `scientific-review`, `research-design`, `semantic-reviewer`, `scientific-boss`) and 7 skills in `skills/` (checked 25 November 2026 with the GitHub API); `pipeline-orchestrator` only runs the agents, so 6 skills do review work
- `skills/narrative-architecture/SKILL.md`: context–content–conclusion at every level, Swales' CARS model for Introductions, the Results "sequence of statements", Gopen & Swan topic and stress position, lexical cohesion (from search results; read the SKILL.md)
- Licence: none (no LICENSE file), so read but do not copy or adapt; 0 stars; created and last pushed 19 August 2026
- `semantic-reviewer` and `manuscript-rewriter` edit the manuscript directly; `scientific-boss` gives a 0–100 score and an Accept/Reject verdict
- `human-natural-language` flags "formulaic connectors": the rule type that made the qg JPR text choppy

## Recommendation (25 November 2026)

- First scriptorium, read-only: `terminology-normalization`, `figure-text-alignment`, `citation-audit` on the qg JPR article as pre-send checks
- From The-Scientist only `narrative-architecture`, read as a reference, not run as the pipeline

## To do

- [ ] Read scriptorium's `argumentative-flow` SKILL.md and knowledge notes; list what reader-expectations lacks
- [ ] Read The-Scientist's `narrative-architecture`; compare with context–content–conclusion from Mensh & Kording 2017 (open access, CC BY), the candidate second reference for reader-expectations
- [ ] Decide: borrow ideas into reader-expectations, or add scriptorium as a source in `skills.toml`
