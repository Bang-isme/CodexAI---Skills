# Gate Execution Flow

Run one mode of `auto_gate.py`. Do not walk the optional scripts unless the user named one.

`python "<SKILLS_ROOT>/codex-execution-quality-gate/scripts/auto_gate.py" --project-root <path> --mode <quick|full|deploy>`

| Mode | Checks, in runner order |
| --- | --- |
| `quick` | `runtime_hook`, `security`, `pre_commit` |
| `full` | `runtime_hook`, `security`, `gate`, `tech_debt`, `role_docs`, `specs`, `knowledge`, `visual_quality` |
| `deploy` | `runtime_hook`, `security`, `gate`, `tech_debt`, `role_docs`, `specs`, `knowledge`, `bundle`, `suggestions`, `visual_quality`, `safety_selftest` |

Blocking inside this runner: `security`, `pre_commit`, `gate`, `visual_quality`, `safety_selftest`.

Warnings inside this runner: `tech_debt`, `role_docs`, `specs`, `knowledge`, `bundle`, `suggestions`. Their failures do not fail `overall` by themselves.

Scripts that are not in a mode stay unused until asked: `predict_impact.py`, `output_guard.py`, `editorial_review.py`, `quality_trend.py`, `ux_audit.py`, `accessibility_check.py`, `lighthouse_audit.py`, `playwright_runner.py`, `with_server.py`. Lighthouse and Playwright need a URL. `with_server.py` starts a local server only for those two, and only when the user asked.

## Decision rules

- `overall` comes from the JSON. Do not upgrade a warning to a pass.
- Fix a blocking failure, then rerun the same mode.
- A warning can ship if the reply names it.
- Lint exit 1 and test exit 1 block. A missing tool, a timeout, or exit 2 is a warning. Timeouts default to 120 seconds for lint and 300 seconds for tests.
- Tech debt, suggestions, impact, UX, accessibility, Lighthouse, and Playwright are warnings when run on their own.
- `visual_quality` inside `full` or `deploy` is blocking when that check returns blocking issues.

## Override

If the user says `skip gate` or `force complete`, comply and warn:
"Quality gate skipped. Lint/test/security status is unknown."

## Output handling

For each script you actually ran:

1. Capture output.
2. Summarize errors, warnings, and passes.
3. Ask before fixing a blocking error that touches more than the lines you just changed.
4. Rerun after fixes.
