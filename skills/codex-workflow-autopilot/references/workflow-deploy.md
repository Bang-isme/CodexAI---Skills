# Workflow: Deploy

Use before a ship or release. A green unit test run is not a ship decision.

## Default

1. Run `security_scan.py`. A critical finding blocks the ship until it is fixed or the user explicitly accepts that finding.
2. Run the project's build and the tests that cover the release.
3. Read the results. Medium findings are listed with an accept or fix decision. They are not silently folded into "clean".

## Deep

Add a step only when that surface exists in the repo.

1. `bundle_check.py` when dependencies changed.
2. `playwright_runner.py --mode run` when an end-to-end suite is configured. A failure blocks the ship.
3. Lighthouse through `with_server.py` when the user asked for a performance baseline. Do not point the audit at a dead URL.
4. `generate_changelog.py` when the user asked for release notes.

## Exit

- Critical security findings are zero, or explicitly accepted by the user.
- The build and the release tests were run in this turn.
- Optional suites that exist and were in scope have a recorded result.

## Escalate

A critical finding: fix via the debug workflow before shipping. End-to-end failures: do not ship. A performance score the user set as a gate is missed: investigate the cause, do not publish the release note over it.
