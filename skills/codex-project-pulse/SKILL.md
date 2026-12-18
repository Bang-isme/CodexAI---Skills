---
name: codex-project-pulse
description: Use when asking project status, next priority, sprint health, blockers, deadlines, risk register, or daily brief generation.
load_priority: on-demand
---

## TL;DR
Read the `.codex/pulse/` files that exist. Report only values those files or a command in this turn contain. Ask before creating or closing a sprint.

# Project Pulse

Tier 1 active state in `../codex-project-memory/references/unified-memory-architecture.md`. This skill does not load the genome or the quality gate.

## When
`$today`, `$pulse`, `$sprint-init`, `$sprint-close`, `$done`, `$wip`, `$block`, `$unblock`, `$priority`, `$risk`, `$milestone`, or a direct question about sprint status, blockers, deadlines, or what to do next.

## Read
Look for these files. A missing file is "absent". Do not invent it.

- `.codex/pulse/sprint-state.json`
- `.codex/pulse/priority-queue.json`
- `.codex/pulse/blockers.json`
- `.codex/pulse/risk-register.json`
- `.codex/pulse/milestones.json`

`$today` also reads the latest `.codex/sessions/` summary and `git log --oneline --since=yesterday` when this directory is a Git repo. It does not scan the tree for TODOs and it does not start a test run.

## Write
- `$sprint-init`: ask for name, goal, start, end, and the stories the user names. Create the five files with those values. Empty lists stay empty.
- `$done <id>`: set `done` only when the user points at a passing command, build, or demo from this work. Store that command in `verification`. Otherwise leave the status and say what is missing.
- `$block` / `$unblock`: add or resolve a blocker only with the user's reason. Clearing a blocker requires the user to confirm the condition is gone.
- `$sprint-close`: compute velocity from delivered points in the file. Archive to `.codex/pulse/archive/sprint-N/` only after the user confirms which stories carry over.
- `$priority reorder`: write the order the user gave, with their reason.
- A status question does not create files.

Field names, status values, and stale-blocker ages: `references/state-schemas.md`. Brief shape: `references/daily-brief-template.md`. Scores: `references/priority-engine.md`, and only when you are reordering or rebuilding the queue.

## Reply
Use the user's language. Include only sections that have data.

- Sprint goal, stories done / total, and days elapsed when both dates exist.
- Each active blocker with age and the next action recorded on it. Age over 2 days is stale.
- Milestones with a date inside 14 days. A date inside 3 days is urgent.
- Up to three next actions, each citing a story id from the files.
- Yesterday: commit subjects or the session summary's completed lines. If neither exists, say there is no recorded progress.

Omit quality, velocity, and "on track" when you cannot calculate them. A blocked sprint-goal story is reported as blocked. Do not recommend a person, a vendor, or a workaround the files do not name.
