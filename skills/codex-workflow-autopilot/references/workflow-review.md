# Workflow: Review

Use for a technical review of a diff or a risk decision. Findings follow the 4-part contract in `../../codex-domain-specialist/references/code-review.md`.

## Default

1. Read the changed lines and grep their callers.
2. Report only issues that change correctness, safety, or the ability to ship.
3. For each finding give all four parts: what it is (`file:line`), the concrete failing input, the smallest fix, and what happens if it is skipped.
4. Group into `Must-Fix`, `Should-Fix`, and `Nice-to-Have`. Omit empty groups. Number continuously from 1.
5. State `Assumed Load: <number>` and `Not Checked / Out of Scope`.
6. Do not flag a `shortcut: <ceiling>, <when to upgrade>` marker whose ceiling is above the assumed load.

Priority of attention: Correct, Safe, Holds at expected load, Tested, Fast, Lean.

## Deep

Use for a release review, a security-sensitive diff, or an explicit audit.

1. Run `tech_debt_scan.py` and `shortcut_ledger.py`.
2. Run `security_scan.py`. Add `quality_trend.py --report` when history is part of the question.
3. Validate the written review with `finding_contract.py` and `run_gate.py --deliverable-kind review --output-file <review.md>`.
4. Require 0 contract errors and 0 fabricated savings claims before calling the review done.

## Exit

- Every finding has a trigger case and a smallest fix.
- `Must-Fix` items are separated from the rest.
- The review names what was not checked.

## Escalate

A `Must-Fix` crosses auth or data loss: stop the ship path. The diff's blast radius is wider than the review request: say so and review the callers before approving.
