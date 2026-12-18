---
name: codex-docs-change-sync
description: Use when code changes may require documentation updates; maps git diff to candidate docs without auto-editing documentation.
load_priority: on-demand
---

## TL;DR

Map the diff to docs that can now be wrong. Report only. Do not edit docs unless the user asks. A test-only or comment-only diff is `no-doc-update`.

## Activation

Use on `$codex-docs-change-sync` or a workflow docs step after code has changed.

## Run

1. Run `python skills/codex-docs-change-sync/scripts/map_changes_to_docs.py --help` before the first real invocation. Treat the script as a black box. Read its source only to fix or extend it.
2. If the user did not name a scope, use `auto`: staged, then unstaged, then the last commit. Say which scope you used.
3. Parse the JSON. Keep a candidate when the changed behavior is stated in that doc and would now be false. Drop the rest.

## Examples

Refund window in `src/billing/refunds.ts` changed from 14 days to 30. Scope: unstaged.

```text
docs/billing.md — high — still says "14-day refund"
README.md — skip — install steps never state the window
CHANGELOG.md — skip — the user did not ask for a release note
Action: report only. No file edited.
```

Only `tests/refunds.test.ts` changed:

```text
Scope: unstaged
no-doc-update
```

The script may still list `CHANGELOG.md` or `README.md` for any code change. Downgrade those to skip unless the public command, install steps, or a documented behavior changed. Do not search the whole docs tree again after a `no-doc-update` result.

## Fallback

If the script cannot run, inspect the diff yourself. Look at `docs/`, `README.md`, and `CHANGELOG.md` only for symbols or numbers the diff changed. Same skip rules. Details: `references/docs-sync-spec.md` and `references/mapping-rules.md`.
