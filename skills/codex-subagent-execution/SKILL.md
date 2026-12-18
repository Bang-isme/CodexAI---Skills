---
name: codex-subagent-execution
description: Use when an approved plan has independent tasks ready for delegated execution with fresh subagents and two-stage review.
load_priority: on-demand
---

## TL;DR
Dispatch a fresh subagent only for a task with its own files. Give it the task text, the owned paths, the acceptance command, and the stop conditions. You verify the diff. Two review stages are the deep path, not the toll for every task. `$sdd` and `$dispatch` activate this skill. `$review-feedback` activates the reception rules.

# Subagent-Driven Execution

## Activation

Activate on `$sdd`, `$dispatch`, or `$codex-subagent-execution` when a plan has independent tasks and execution is already authorized. Activate on `$review-feedback`, "address review feedback", or "respond to code review" for the reception path below.

If tasks share a file, migration, schema, or config, do not dispatch them. Run those tasks inline.

If there is no plan and the work is large, write one with `$plan` first. A small task does not need a subagent.

## Default

For each independent task:

1. Paste the task text, the owned files, the acceptance command, and what the subagent must not change. Do not tell it to open the plan and choose its own scope.
2. Use the least capable model that can hold the task. Mechanical one-file work uses a fast model. Cross-file integration uses a standard model.
3. Read the status it returns.

| Status | Action |
| --- | --- |
| DONE | Check the diff and run the acceptance command |
| DONE_WITH_CONCERNS | Read the concerns. Block on correctness or scope. Continue on a note |
| NEEDS_CONTEXT | Add the missing fact and re-dispatch |
| BLOCKED | If the context was thin, re-dispatch with it. If the task is too big, split it. If the plan is wrong, stop and tell the user |

4. Mark the task done only after the acceptance command matches the claim. An agent report is not that evidence.
5. Integrate in this session. Do not leave conflict resolution to the subagents.

The implementer follows `../codex-reasoning-rigor/references/precision-ladder.md` and does not cut trust-boundary checks. Prompts live in `agents/implementer-prompt.md`.

## Deep

Use two stages when the task implements a spec, crosses a trust boundary, changes a shared contract, or the user asked for review. Order is fixed:

1. Implementer (`agents/implementer-prompt.md`). Questions come back to you; answer and re-dispatch.
2. Spec reviewer (`agents/spec-reviewer-prompt.md`). It must pass before quality review starts.
3. Code-quality reviewer (`agents/code-quality-reviewer-prompt.md`).
4. The same implementer fixes that stage's findings. Review again. Do not continue with an open finding, and do not let the implementer's self-review replace either stage.

Parallel implementers are allowed only when all of these hold:

1. Write scopes are disjoint, including migrations, config, and schema.
2. Each brief names its files and its responsibility.
3. No subagent needs another subagent's unmerged output.
4. This session does the merge and the final verification.
5. Each branch still gets the review depth you selected before it is called done.

Overlapping writes run one at a time. Do not start the implementation on `main` or `master` unless the user consented to that branch.

After the last task, run the acceptance commands for the whole change. Use `$gate` when the change is large or about to ship. Use `$finish` when the user asked for a branch completion choice.

Scrum story delivery can call this skill. QA maps to the spec reviewer. Add a security review as a third stage only when the diff touches auth, secrets, or a trust boundary.

## Review feedback

Load `references/code-review-discipline.md`. Read the note, check it against the code, then change one item at a time and test it. Do not answer with praise. Push back when the note is wrong for this repository, and say which file shows that.

## Do not

- Dispatch overlapping implementers to gain speed.
- Skip a review stage you already invoked.
- Accept "close enough" on a spec criterion the deep path is checking.
- Start code-quality review while spec review still has findings.
- Move to the next task while a selected review is open.
