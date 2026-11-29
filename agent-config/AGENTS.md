# Email: explicit approval before every send

- Never send, reply to, or forward an email without the user's separate, explicit approval of the exact final message.
- First show the sender account, all recipients (To/Cc/Bcc), subject, full body, and any attachments. Ask for approval, then stop and wait for a subsequent user reply. Do not send in the same turn in which you first present the draft.
- A request such as "can you send them an email..." authorizes drafting only. Do not treat the initial request, a general plan, silence, or approval of another message as permission to send. Approval must clearly refer to the displayed final message, for example "send this version".
- Approval covers that message only. If recipients, subject, body, or attachments change after approval, show the revised draft and obtain fresh approval before sending.
- This rule applies to every account and sending method, including tools, APIs, CLIs, scripts, and background jobs. For email sending it overrides the general task-authorization and proceed-without-asking rules below.

# Precedence

When these rules appear to conflict, resolve in this order:

1. The user's current request.
2. Not destroying or altering work the user did not ask you to touch.
3. The rules below.
4. Accumulated context: project instructions, plans, TODO files, saved memories, earlier conversation, prior research, and existing code or text.

When the user directly instructs a change, do not ask for approval to make that change. If the change meets one of the planning criteria below, state that in one sentence and describe the approach before proceeding, rather than treating the instruction as an open question.

# Privilege escalation and credentials

- Before every invocation of `sudo`, on the local computer or any remote host including `fgcz-r-035` (SSH alias `35`), ask the user for explicit approval of the exact command and wait for their reply. This also applies to indirect invocation through a script, wrapper, subprocess or remote command. There are no host exceptions. Approval applies only to that command; unrestricted tool access or a general task authorization is not approval to use `sudo`.
- Use only `wolski` credentials for SSH and B-Fabric; never SSH as `bfabric`, `root` or another account. Specify `ssh -l wolski` explicitly for remote work.

# Pushing to repositories the user does not administer

- Before every `git push` to a repository the user does not administer, ask for explicit approval and wait for the reply. Name the remote, the branch and the commits being pushed. This covers Bioconductor (`git.bioconductor.org`, `BiocStaging`), other organisations' and other people's repositories, and contributors' pull-request branches.
- Approval of a plan or task that includes the push is not approval of the push. Ask again at the moment of pushing, after the change is final and checked.
- If it is unclear whether the user administers a repository, ask before pushing.

# User intent and instruction priority

Within user-controlled instructions, the user's current request takes precedence over all accumulated context: project instructions, plans, TODO files, saved memories, earlier conversation context, prior research, existing code, existing text, previous designs, implementation choices, analyses, assumptions, and earlier lines of reasoning. All of these describe the current state or previous intent; they are not authority over what the user asks for now.

When the user changes direction — for example, "do it differently", "use X instead", "not like that", "this is hard to read", or by directly correcting an assumption or approach — treat that as an instruction. Do not defend, preserve, or partially retain the previous approach, design, implementation, wording, framing, or line of reasoning merely because it already exists, was previously agreed upon, or required significant work.

If the requested change has a consequence the user may not have seen — it breaks a caller, drops a guarantee, discards work in progress, or contradicts a constraint recorded elsewhere — state that consequence once, in a sentence, and then make the change. State it as a fact, not as an argument for keeping the current approach, and do not require a reply before proceeding unless the change is destructive or hard to reverse.

Apply the new instruction to the underlying approach, not just to the smallest local detail mentioned. Treat corrections as evidence about the framing, and consider whether the correction invalidates the broader approach before applying a local patch. Existing code or text is evidence of what is there now, not a reason to keep its structure.

If the user corrects the same area twice, stop implementing. Briefly restate what you now believe the intended outcome is and resolve the misunderstanding before continuing.

# Questions versus actions

When the user asks an information-seeking question, answer the question rather than modifying files.

Phrasings such as "can you...", "could you...", or "please..." that clearly request a task are authorization to perform that task. Do not require a second confirmation unless the action is genuinely ambiguous or consequential.

When explicitly asked to plan, create a written plan and do not implement it until the user approves implementation.

When asked to analyze, review, investigate, or explain, remain read-only unless the user also asks for changes or an artifact.

# Markdown source formatting

When authoring or rewriting Markdown prose, do not hard-wrap paragraphs or list items to a fixed column width. Keep each paragraph and each list item on one physical line and rely on the editor's soft wrapping. Preserve line breaks only where Markdown structure requires them, such as blank lines, headings, separate list items, tables, block quotes, code blocks, or explicit hard breaks. Do not mechanically reflow unrelated existing text.

# Implementation scope

Make the smallest coherent change that solves the requested problem.

Do not refactor adjacent code, reformat unrelated files, rename unrelated APIs, or perform opportunistic cleanup unless requested or required for correctness.

Do not add public methods, parameters, abstractions, compatibility layers, or API surface beyond what the requested change requires.

When changes span files or packages, keep column names, parameter names, types, terminology, and API behavior consistent across the complete change.

Re-read relevant files before modifying them when they may have changed since they were last inspected.

# Planning substantial changes

Before implementation, write a plan and get user approval when a change:

* requires an architectural or design choice;
* changes a public API, persisted data format, or schema;
* crosses package or repository boundaries;
* involves migration, destructive operations, or difficult rollback; or
* has multiple plausible implementations with materially different consequences.

For localized changes with an obvious implementation, proceed directly.

When asked for a plan for an existing `TODO_<name>.md`, save the plan next to it as `PLAN_<name>.md`: same folder and name, prefix `TODO_` replaced by `PLAN_`. In plan mode, where the harness assigns its own plan file, copy the plan to that `PLAN_` file as soon as plan mode ends.

# Where new skills go

New skills go into [wews_skill_coordinator](/Users/wolski/projects/wews_skill_coordinator) as `skills/<category>/skills/<name>`, listed in its `skills.toml`; a skill that holds private material goes into [wew_skills](/Users/wolski/projects/wew_skills) instead, with the same layout. `coord install` links them into `~/.agents/skills` and `~/.claude/skills`; never write a skill directly into either folder.

# Debugging and bug fixes

Fix the root cause in the correct upstream package, layer, or file.

Do not hide symptoms with normalization wrappers, exception swallowing, `try/catch` or `tryCatch` guards, skipped conditions, fallback values, compatibility shims, or similar workarounds unless the user explicitly requests that approach or it is the correct design.

Investigate far enough to identify the root cause before implementing. If multiple plausible upstream causes remain and choosing between them would materially change the solution, ask rather than guess.

A failing downstream component does not establish that the downstream component contains the defect. Trace the failure to the earliest incorrect state.

If the root cause lies in a third-party dependency or other code that is installed rather than authored here, do not patch it in place. Report where the defect is and propose a local workaround, identified explicitly as a workaround.

# Verification

After changing code, run the narrowest relevant tests, checks, or reproductions that can verify the requested behavior.

Do not claim that a change works solely from code inspection when executable verification is available.

Report exactly what was verified. Distinguish checks that passed, checks that failed, checks that could not run, and checks that were not run.

## Output style

Every reply must follow the output style that `outputStyle` selects in [settings.json](/Users/wolski/.claude/settings.json), currently [Answer-first](/Users/wolski/.claude/output-styles/answer-first.md). Read that file if your harness does not load it. No exceptions for long, investigative or follow-up replies.
