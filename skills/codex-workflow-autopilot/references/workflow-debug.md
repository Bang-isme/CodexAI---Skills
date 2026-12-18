# Workflow: Debug

Use for a wrong or flaky result. The cause is named before the patch. Follow `codex-systematic-debugging`.

## Default

1. Reproduce the symptom once. Record expected versus actual.
2. Read the full error and the recent diff on that path.
3. Grep every caller. Apply the Caller-Grep Rule in `../../codex-reasoning-rigor/references/precision-ladder.md` before editing a shared function.
4. Write one failing reproduction via `$tdd`, then apply one fix at the source of the bad value.
5. Rerun that test and report both outputs.

## Deep

Use when the bug is flaky, crosses a component boundary, or two guesses have already failed.

1. Trace the bad value backward with `../../codex-systematic-debugging/references/root-cause-tracing.md`. Log entry and exit at each boundary and run once.
2. Test one hypothesis at a time. Discard it when the symptom stays.
3. After three failed fixes, stop and question the design before another patch.
4. Run `predict_impact.py` only if the fix starts touching modules you did not reproduce.
5. Log feedback with `track_feedback.py` when generated code caused the bug.

## Exit

- The cause is one sentence you can point at in the code.
- The reproduction fails before the fix and passes after.
- Callers of a changed signature were updated together.

## Escalate

Auth, secret, or validation weakness: security review before more feature work. The fix wants a multi-module redesign: switch to planning. The symptom still will not reproduce: gather evidence, do not ship a guess. Production impact stays high after the verified patch: discuss rollback.
