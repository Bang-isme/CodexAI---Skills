# Script Commands

Run `--help`, then the one command the user asked for. `<SKILLS_ROOT>` is the `skills/` directory. Quote paths. Do not run this list top to bottom.

## auto_gate.py

- Quick: `python "<SKILLS_ROOT>/codex-execution-quality-gate/scripts/auto_gate.py" --project-root <path> --mode quick`
- Full: add `--mode full`
- Deploy: add `--mode deploy`
- Human summary on stderr: add `--human`

## pre_commit_check.py

`python "<SKILLS_ROOT>/codex-execution-quality-gate/scripts/pre_commit_check.py" --project-root <path>`

## run_gate.py

`python "<SKILLS_ROOT>/codex-execution-quality-gate/scripts/run_gate.py" --project-root <path>`

Strict output for a file the user named: `--strict-output --output-file <deliverable.md>`. Downgrade with `--advisory-output`. `--skip-lint` and `--skip-test` only when the user asked to skip them.

## security_scan.py

`python "<SKILLS_ROOT>/codex-execution-quality-gate/scripts/security_scan.py" --project-root <path>`

## doctor.py

`python "<SKILLS_ROOT>/codex-execution-quality-gate/scripts/doctor.py" --skills-root "<SKILLS_ROOT>" --format json`

This is the environment doctor. It is not the code gate.

## check_pack_health.py

`python "<SKILLS_ROOT>/.system/scripts/check_pack_health.py" --skills-root "<SKILLS_ROOT>" --format text`

Global sync is a separate request: add `--global-root "<GLOBAL_SKILLS_ROOT>" --format json`.

## install_hooks.py

Only when the user asked to install or remove hooks.

- Install: `python "<SKILLS_ROOT>/codex-execution-quality-gate/scripts/install_hooks.py" --project-root <path>`
- Also run `run_gate.py` in the hook: `--with-lint-test`
- Preview: `--dry-run`
- Remove the managed block: `--uninstall`

## install_ci_gate.py

Only when the user asked for CI. `--ci github` or `--ci gitlab`.

## smart_test_selector.py

`python "<SKILLS_ROOT>/codex-execution-quality-gate/scripts/smart_test_selector.py" --project-root <path> --source staged`

## suggest_improvements.py

`python "<SKILLS_ROOT>/codex-execution-quality-gate/scripts/suggest_improvements.py" --project-root <path> --source last-commit`

Present at most three findings, highest severity first. Do not run this after an ordinary task.

## output_guard.py

`python "<SKILLS_ROOT>/codex-execution-quality-gate/scripts/output_guard.py" --file <deliverable.md> --repo-root <path> --format json`

`--llm-judge` only when the user asked. It can send the text to an external API.

## editorial_review.py

`python "<SKILLS_ROOT>/codex-execution-quality-gate/scripts/editorial_review.py" --file <deliverable.md> --repo-root <path> --deliverable-kind review`

`--llm-judge` only when the user asked. Do not rewrite the deliverable only to satisfy the rubric.

## predict_impact.py

`python "<SKILLS_ROOT>/codex-execution-quality-gate/scripts/predict_impact.py" --project-root <path> --files <file1,file2> --depth 2`

## quality_trend.py

- Record: `--record`
- Report: `--report --days 30`

Both take `--project-root`. Recording is periodic and only when the user asked.

## ux_audit.py

`python "<SKILLS_ROOT>/codex-execution-quality-gate/scripts/ux_audit.py" --project-root <path>`

## accessibility_check.py

`python "<SKILLS_ROOT>/codex-execution-quality-gate/scripts/accessibility_check.py" --project-root <path> --level AA`

## lighthouse_audit.py

`python "<SKILLS_ROOT>/codex-execution-quality-gate/scripts/lighthouse_audit.py" --url <url> --device mobile --runs 1`

Needs a URL that is already up, or a server the user asked you to start.

## playwright_runner.py

`--mode check`, `--mode generate --url <url>`, or `--mode run --browser chromium`. Always pass `--project-root`.

## finding_contract.py, shortcut_ledger.py, safety_selftest.py, verify_live_assets.py

- `finding_contract.py --file <review.md> --format json`
- `shortcut_ledger.py --project-root <path> --format json`
- `safety_selftest.py --format json`
- `verify_live_assets.py --project-root <path> --manifest <manifest.json> --format json`

Prefix each with `python "<SKILLS_ROOT>/codex-execution-quality-gate/scripts/"`.

## with_server.py

`python "<SKILLS_ROOT>/codex-execution-quality-gate/scripts/with_server.py" --help`

Use it only to start a server the user asked to audit, then run Lighthouse or Playwright against that port.

## tech_debt_scan.py and bundle_check.py

`tech_debt_scan.py --project-root <path>` and `bundle_check.py --project-root <path>`. Both are warnings.
