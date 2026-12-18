---
name: codex-reasoning-rigor
description: Use when work needs deeper thinking, less generic output, repo evidence, tradeoffs, monitoring signals, or stronger quality discipline.
load_priority: on-demand
---

## TL;DR
Replace a generic answer with a goal, one rejected alternative, one repo artifact or command, and one risk. `$rigor` and `$codex-reasoning-rigor` open the deep pass. The 6-rung change rule lives in [references/precision-ladder.md](references/precision-ladder.md).

# Codex Reasoning Rigor

## Activation

Activate on `$rigor`, `$codex-reasoning-rigor`, "don't be generic", "think harder", "go deeper", "make it specific", "show evidence", or "use the repo, not generic training data".

Also activate for an architecture or refactor choice with hidden risk, a review that must produce findings, a release plan, or output that has gone bland. Skip it for a definition, a conversion, or a one-line command.

## Default

Before answering or editing, write four lines:

- `goal` — the outcome that must change
- `rejected` — the nearest alternative you will not do, and why
- `evidence` — a real path, command, count, or diff
- `risk` — what fails if the choice is wrong

Stop there when the task is a single change. Do not generate a brief, a monitoring program, or an editorial pass.

## Deep

Use this when the default lines are not enough to choose, or the user asked for the full pass.

1. Lock `constraints`, `non_goals`, `evidence_required`, and `quality_bar` beside the goal.
2. Compare at least two options that could both work here: why it fits, blast radius, failure mode, and the evidence that would reject it.
3. Ground every recommendation in a file, command, or measured value. Rank proof with [references/evidence-ladder.md](references/evidence-ladder.md). Tier 1 ("best practice") cannot support a completion claim.
4. If the change repeats or ships, add a monitoring loop from [references/monitoring-loops.md](references/monitoring-loops.md): signal, healthy, drift, action.
5. Shape the deliverable with [references/output-contracts.md](references/output-contracts.md). A plan, review, or handoff also gets `$output-guard` and `$editorial-review` before it is called done.
6. For a written brief, run `scripts/build_reasoning_brief.py`. The default mode requires the reasoning fields. Pass `--allow-placeholders` only when a scaffold was explicitly requested.

Before adding code, walk [references/precision-ladder.md](references/precision-ladder.md): does it need to exist, can this repository already do it, is there a standard-library or native feature, is the dependency already installed, will one readable line do, or is the minimum complete edge-case handling required? Grep every caller before changing a signature. Do not cut trust-boundary validation, data-loss handling, security, accessibility, calibration, or an explanation the user asked for. A deliberate ceiling is a comment: `shortcut: <ceiling>, <when to upgrade>`.

Session intensity (`off`, `lite`, `full`, `ultra`) is resolved by `precision_mode.py`. Do not restate or reinvent that state machine here.

## Anti-generic rule

Do not end on "best practices", "ensure", "optimize", or "improve quality" unless the same sentence names an artifact, a command, a boundary, or a measured condition. Repair moves are in [references/anti-generic-patterns.md](references/anti-generic-patterns.md).

Clearer writing, Vietnamese labels, and lower token overhead use [references/document-clarity.md](references/document-clarity.md). A report, memo, guide, or formal document also loads `codex-document-writer`.

## Resources

- `scripts/build_reasoning_brief.py` — structured brief for the deep pass.
- `references/precision-ladder.md` — smallest complete change, caller-grep, shortcut marker, never-cut list, session mode.
- `references/evidence-ladder.md`, `output-contracts.md`, `monitoring-loops.md`, `anti-generic-patterns.md`, `document-clarity.md`.
- `assets/reasoning-brief-template.md`, `output-review-template.md`, `monitoring-checklist-template.md` — templates the generator and the review pass already use.
