# Workflow: Handoff

Use when this session must be resumed by another person or a later session.

## Default

Write one checkpoint:

- Goal and status (`in_progress`, `completed`, or `blocked`).
- Files changed.
- Commands run and the pass or fail output you saw.
- The next step: file path and the first command to run.

That is enough for a lean change that did not touch `.codex/` contracts.

## Deep

Use when `.codex/` exists, or this session changed architecture or a `SILC-###` seam.

1. Update active `SPEC.md` traceability. Run `check_spec.py` when `.codex/specs/` exists.
2. Log a tradeoff with `decision_logger.py` only if you made an architectural choice.
3. Update a role doc only when `.codex/project-docs/` exists and that role's contract changed.
4. Run `generate_session_summary.py` and replace every bracketed placeholder. Record completed and pending AC ids and `SILC-###` seams, the commands verified, and the exact next step.
5. Run `generate_handoff.py` when the user asked for a portable handoff. Add `generate_changelog.py` only for a release note.

## Exit

- The next session can start from the next step without rediscovering the goal.
- Any `SILC-###` seam this session created or changed is named, including ones still pending.
- The checkpoint has no leftover `[Fill from the user request]` markers.

## Escalate

Several undecided architectural choices: stop and list them instead of papering over them in the summary. The same failure class keeps returning: point at the feedback aggregate instead of writing a longer handoff.
