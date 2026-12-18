---
name: codex-project-memory
description: Use for project memory, decisions, handoffs, genome, knowledge index, changelog, and patterns that must persist across sessions.
load_priority: on-demand
---

## TL;DR
Pick one writer. Run `--help`, then that script. Return its path and headline counts. Do not dump JSON or chain the other writers.

# Project Memory

## When to write
Write only when the user asked for that artifact, or they are pausing multi-step work and asked for a checkpoint. A read-only question writes nothing.

Follow `references/unified-memory-architecture.md` (4-Tier). On write-back, run only the row whose trigger happened.

## One action

| User intent | Script | Open next |
| --- | --- | --- |
| Log a decision | `scripts/decision_logger.py` | `references/decision-journal-spec.md` |
| Log a user correction | `scripts/track_feedback.py` | `references/feedback-tracker-spec.md` |
| Portable handoff | `scripts/generate_handoff.py` | `references/handoff-spec.md` |
| Pause or session checkpoint | `scripts/generate_session_summary.py` | `references/session-summary-spec.md` |
| Release notes | `scripts/generate_changelog.py` | `references/changelog-spec.md` |
| Learn project style | `scripts/analyze_patterns.py` | `references/pattern-learner-spec.md` |
| Dependency map | `scripts/build_knowledge_graph.py` | `references/knowledge-graph-spec.md` |
| Knowledge index or `$knowledge` | `scripts/build_knowledge_index.py` | index flags in `references/script-commands.md` |
| Genome or `$genome` | `scripts/generate_genome.py` | `../codex-context-engine/SKILL.md` |
| Compact old sessions | `scripts/compact_context.py` | `references/context-compactor-spec.md` |
| Is memory fresh? | `scripts/memory_status.py` | `references/ci-readiness.md` only for a CI gate |

Commands and flags: `references/script-commands.md` for the one script. Defaults: the matching section of `references/behavior-guide.md`. Schemas (`output-schemas.md`, `*.schema.json`, `project-memory-tools.json`) only when a payload is missing a key you must report.

## Rules
- Run `--help` before the script. Read source only to fix that script.
- Review `.codex/decisions/` before logging a choice the journal already records.
- A session summary is a Git snapshot plus prompts, not a handoff. Fill every prompt from this session. Active spec work includes the `SPEC.md` path, completed versus pending `AC-###`, and `SILC-###` seam status, or `None`.
- `--since last-session` selects Git history for this repository, branch, and reachable commits. It does not select a task. Finish the newest matching checkpoint before using it as the next boundary.
- `compact_context.py` keeps the latest five session files and archives files older than 90 days. Run `--dry-run` first. It never deletes decision records.
- `memory_status.py` `fail` blocks automation. `warn` is usable only if you tell the user. `--strict` is for CI.

## Reply
`status`, written path, and up to three counts from the JSON (`coverage`, commit count, warnings). Quote the headline, not the artifact. If prompts remain, the checkpoint is not resumable.
