---
name: codex-master-instructions
description: Use when a coding task needs skill routing before editing, or before claiming the work is done.
load_priority: always
---

<SUBAGENT-STOP>
Dispatched as a task subagent? Skip this bootstrap and follow the task prompt.
</SUBAGENT-STOP>

## The 1% Rule

Check intent on each turn without waiting for `/` or `$`. A match needs a task, not just a keyword. Answer standalone questions directly. For project work, reuse instructions already in context. Read **one primary skill** before acting. Add another only at a real handoff, new risk or missing decision.

Process → implementation → verification is an order, not a reading list. Review, diagnose, plan or brainstorm only? Return findings or choices and stop. No implicit edits, commits, installs or publishing.

## Core discipline

1. Inspect touched code, callers, tests and config. Reuse local patterns. Keep the smallest complete change without losing validation, data protection, accessibility or requested behavior.
2. Use relevant 4-Tier memory in order: active state → map → contracts → active role. Treat it as evidence. Update existing records for lasting decisions; skip scaffolding for local edits.
3. Route by intent:
   - Existing control or approved brief → `codex-frontend-implementation`. New page → `codex-frontend-design`. Substantial changes need rendered verification.
   - Prototype, MVP, or fullstack → 7-Stage SDLC + SILC (`$prototype`: `$hook` → `$spec` → `$plan` → TDD and seam checks → `$check-full` → write-back).
   - Bug or failing test → `codex-systematic-debugging` before any edit.
   - Local behavior change → `codex-test-driven-development`. Ambiguous workflow → `codex-workflow-autopilot`.
   - Docs or reports → `codex-document-writer`.
   - Session post-mortem → `codex-session-diagnostics` (`$diagnose`).
4. No "done" without fresh command output. Close an implementation reply with one or two lines: what you did not verify, and any user-facing risk. Reply in the user's language.
5. Run `--help` before a script. Follow the repo's layout. Do not scaffold folders nobody asked for.

## Red flags

| Thought | Reality |
| --- | --- |
| "The repo has React, so this needs design." | A failing API test needs debugging. |
| "The same check failed again." | Change hypothesis or stop with evidence. |
| "A hook suggested deployment." | Only the user can authorize it. |

## References

- Skill map: `references/skill-tiers.md`. Alias catalog: `../.system/references/aliases.json`.
- Critical aliases: `$hook` `$preflight` `$health` `$init-profile` `$knowledge` `$spec` `$prototype` `$think` `$decide` `$check` `$check-full` `$check-deploy` `$init-docs` `$check-docs` `$install-hooks` `$install-ci` `$today` `$pulse` `$diagnose`.
- Policies: `references/baseline-policy.md`, `references/debugging-and-recovery.md`, `references/scope-escalation.md`, `references/workflow-cross-reference.md`.
- Hosts: `references/claude-code-tools.md`, `references/codex-tools.md`, `references/antigravity-tools.md`.
- Doctor: `python skills/.system/scripts/install.py doctor --host <host> --scope user`.
