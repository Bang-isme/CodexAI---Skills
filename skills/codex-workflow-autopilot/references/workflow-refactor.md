# Workflow: Refactor

Use when structure changes and observable behavior does not.

## Default

1. Name the boundary: the symbols you will move and the behavior that must stay.
2. Grep every caller. Apply the Caller-Grep Rule in `../../codex-reasoning-rigor/references/precision-ladder.md` before renaming a shared symbol.
3. Keep trust-boundary validation on the moved code. Walk the precision ladder and stop at the smallest complete edit.
4. Change a few files, then run the existing tests. Do not rewrite the tests to match a new structure unless the user asked for a behavior change.

## Deep

Use when the rename crosses a package boundary or more than a handful of callers.

1. Run `reuse_map.py` so a second helper is not created by accident.
2. Run `predict_impact.py` on the shared file before the edit.
3. Run `tech_debt_scan.py` before and after only if the goal of the refactor is to reduce a measured debt signal.
4. Run `pre_commit_check.py` after the last increment, not after every renamed import.

## Exit

- Existing tests pass without being weakened.
- No broken imports or dangling references remain in the callers you grepped.
- Behavior the user can observe is unchanged.

## Escalate

More than 10 files: split the refactor. A test fails for a reason other than a missed caller: switch to `workflow-debug.md`. The "refactor" needs a new outcome: switch to `workflow-create.md`.
