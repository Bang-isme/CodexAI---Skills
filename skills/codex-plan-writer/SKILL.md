---
name: codex-plan-writer
description: Use for complex coding requests that need a structured implementation plan with dependencies, checkpoints, and verification criteria.
load_priority: on-demand
---

## TL;DR
Write `./{task-slug}.md` only when the work has more than one independent step or the user asked for a plan. Follow `skills/codex-workflow-autopilot/references/workflow-routing-contract.json`. A plan-only request stops after the plan. An explicitly requested implementation continues within the authorized scope. `SILC-###` appears only on a seam this work crosses.

# Plan Writer

## Activation

Activate on `$plan` or `$codex-plan-writer`, and when a route is medium, large, or a prototype. A small, one-concern change does not get a plan file: name the files and the verify command, then implement.

## Default

Slug: 2-3 kebab-case words, at most 30 characters, for example `login-fix.md`. Write it at the project root as `./{task-slug}.md`.

Required content:

- Goal in one sentence, and why it matters.
- Success criteria that can be checked.
- File list: path, create or modify, and the one responsibility of that file.
- Tasks in dependency order. Each task has an id, the files it touches, what it consumes, what it produces, and a verify command with the expected result.
- Risks worth a fallback. Skip a monitoring essay on a low-risk change.

No placeholders. These are plan failures: "TBD", "TODO", "implement later", "add appropriate error handling", "write tests for the above" with no test, "similar to Task N", and a step that names a function no task defines.

If the work crosses a module boundary, add the `SILC-###` seam before the consumer task: producer, consumer, payload or schema, error behavior, and the command that proves the seam. Order the tasks Contract, then Producer, then Consumer. A single-module change does not invent a seam.

Self-check before handing the file over: every requested outcome has a task, a placeholder scan is clean, and names used by a consumer match the producer.

## Deep

Use the long form for a prototype, a multi-domain feature, a handoff to another agent, or a user who asked for step-level instructions.

Start the file with:

```markdown
# [Feature Name] Implementation Plan

> **For agentic workers:** Use `$sdd` (codex-subagent-execution) or execute inline.
> Follow `$tdd` (RED-GREEN-REFACTOR) for each behavior-changing step.
> Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** [One sentence]

**Architecture:** [2-3 sentences]

**Tech Stack:** [Only libraries this change adds or depends on]

---
```

Each behavior-changing task then includes:

- Linked `AC-###` and, when a seam exists, `SILC-###`.
- Domain (`frontend | backend | data | devops | qa | mobile | debug`) and priority (`P0 | P1 | P2 | P3`).
- The failing test, the command, and the expected failure.
- The minimal implementation. Show the full code for a contract or schema. Do not paste a trivial one-line edit twice.
- The command that must pass afterward.
- Rollback. Commit only when the user asked for commits; otherwise the checkpoint is the green command, not a git write.

Phase X checklist for this form: lint, tests, a security scan when the diff touches auth, data, or dependencies, and `$gate`.

After writing it, dispatch `references/plan-document-reviewer-prompt.md` or do that review inline. Fix spec gaps in the file. Do not block on task duration or on a missing per-step commit.

For medium or high-risk tasks, add the evidence required before a success claim, the signal to watch, what drift looks like, and the fallback.

## Confirmation and handoff

Follow the shared confirmation policy. For a plan-only request, present the plan and stop. Offer two execution choices only then: `$sdd` when tasks are independent, or inline execution in this session.

When the plan supports an explicitly requested implementation, do not ask the user to pick an execution style or to approve the same scope again. Continue inline unless the user asked for subagents. Run `$gate` after a batch of related tasks, not after every checkbox.

Several independent subsystems become several plans. Each plan must be testable on its own.

## Exit

The plan is done when the file exists, every task has a verify command, the placeholder scan is clean, producer and consumer names match, and a plan-only request has stopped before implementation.

## Related

`codex-subagent-execution` runs an independent-task plan. `codex-test-driven-development` is the behavior-change cycle inside a task. `codex-verification-discipline` applies before calling the plan finished. `codex-branch-finisher` (`$finish`) applies after the authorized work is complete, not after the plan file is saved.
