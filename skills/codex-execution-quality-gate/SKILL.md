---
name: codex-execution-quality-gate
description: Use before completion, PR, deploy, handoff, or when verifying code changes. Runs advisory or blocking checks and reports evidence.
load_priority: on-demand
---

## TL;DR
Run one `auto_gate.py` mode. Quote `overall` from that JSON. Blocking failures are fixed and rerun. Warnings stay visible. A check you did not run is unknown.

# Execution Quality Gate

## When
Before you call code work complete, and on `$check`, `$check-full`, `$check-deploy`, `$gate`, or `$pre-commit`. Other script names are one-shot checks, not a reason to run the whole catalog.

`$doctor`, `$health`, `$install-hooks`, `$install-ci`, and `$skill-audit` run that one script after `--help`. They do not also run the code gate. Hook and CI install write files only when the user asked. Preview with `--dry-run` when the installer has it.

## Modes
`python "<SKILLS_ROOT>/codex-execution-quality-gate/scripts/auto_gate.py" --project-root <path> --mode <mode>`

| Mode | When | Checks |
| --- | --- | --- |
| `quick` | `$check`, pre-commit, ordinary completion | `runtime_hook`, `security`, `pre_commit` |
| `full` | `$check-full` | `runtime_hook`, `security`, `gate`, `tech_debt`, `role_docs`, `specs`, `knowledge`, `visual_quality` |
| `deploy` | `$check-deploy` or a ship decision | `runtime_hook`, `security`, `gate`, `tech_debt`, `role_docs`, `specs`, `knowledge`, `bundle`, `suggestions`, `visual_quality`, `safety_selftest` |

Inside `auto_gate.py`, blocking issues from `security`, `pre_commit`, `gate`, `visual_quality`, and `safety_selftest` fail the run. Issues from `tech_debt`, `role_docs`, `specs`, `knowledge`, `bundle`, and `suggestions` are warnings.

Order, detector fallbacks, and timeouts: `references/gate-execution-flow.md` and `references/gate-policy.md`. Open one other spec only when you are running that script by itself.

## Single checks
Run `--help`, then the script, only when the user named it or the mode does not cover it.

- Lint and tests outside auto-gate: `run_gate.py`. Exit 1 blocks. Exit 2 or a missing tool is a warning.
- Security findings block when severity is critical.
- `ux_audit.py` and `accessibility_check.py` are warnings unless they arrived as `visual_quality` inside `full` or `deploy`.
- `lighthouse_audit.py` and `playwright_runner.py` need a URL the user gave. Do not start a server for them unless they asked. `with_server.py` is only that startup helper.
- `smart_test_selector.py` chooses tests for the files you name. If it finds none, say so and ask before the full suite.
- `predict_impact.py` is a pre-edit warning for a shared interface. It does not block.
- `output_guard.py` and `editorial_review.py` apply to a written plan, review, or handoff. Do not enable `--llm-judge` unless the user asked.

## Contracts that change the report
- `finding_contract.py`: a review needs a concrete case, continuous numbering, shortcut ceilings, and no fabricated savings.
- `shortcut_ledger.py`: reads `shortcut: <ceiling>, <when to upgrade>`. A missing trigger is `no-trigger`. Markdown prose and string literals are ignored.
- `safety_selftest.py`: 12 paired fixtures. `--format json` exits 0 with `status: pass` only when every good fixture passes and every bad fixture is caught.
- `verify_live_assets.py`: a `200` page fails when a required asset returns `404` or `5xx`. A `301` or `302` that lands on `200` passes. Auth `404` is `auth_gate_missing`. Auth `400`, `401`, and `403` are `auth_gate_present`. A private file returning `200` is `private_asset_exposed`. Uploads over 50 MB return `ask_user` with `upload_exceeds_50mb`. `non_fast_forward_refused` and `dirty_worktree_capture_archive_refused` stop the operation.
- `output_guard.py` fails a deliverable that invents per-repo line or token savings.

## Rules
- If the user says `skip gate` or `force complete`, stop checking and warn: "Quality gate skipped. Lint/test/security status is unknown."
- Ask before a wide fix. After a fix, rerun the same mode.
- Do not claim pass from memory.

## Reply
One row per check you ran: name, status, blocking or warning, and the evidence line. Then `overall`. List warnings in one sentence each. Name checks you did not run as unknown.
