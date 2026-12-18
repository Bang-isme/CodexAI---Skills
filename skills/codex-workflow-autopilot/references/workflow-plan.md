# Workflow: Plan

Use for a plan-only request or the planning slice of authorized implementation. Follow `references/workflow-routing-contract.json`.

## Default

1. Take the goal, constraints, and non-goals from the request. Ask only about a material gap that has no safe default.
2. List the files, the dependency order, and one verify command per task.
3. Add `SILC-###` only for a seam this work crosses.
4. For a plan-only request, present the plan and stop. For an implementation request, continue within the authorized scope when no material decision or risk remains open.

## Deep

Use BMAD Phase 1-2 when the work is architectural or multi-domain.

1. Read existing decisions and the active spec before adding a conflicting task.
2. Run impact prediction on the files you expect to share across tasks.
3. Order tasks Contract, then Producer, then Consumer, and link `AC-###` / `SILC-###` on the tasks that touch those seams.

## Exit

- Every task names files and a verification command.
- A plan-only request does not start implementation.
- An implementation request continues within the authorized scope unless a new material decision or risk requires approval.

## Escalate

The blast radius is above 10 files and still one plan: split it. The plan contradicts an existing decision: show both and let the user choose. Complexity is one file: skip this workflow and use `$create`.
