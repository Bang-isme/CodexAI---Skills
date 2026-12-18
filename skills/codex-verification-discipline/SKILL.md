---
name: codex-verification-discipline
description: Use when about to claim work is complete, fixed, or passing; run verification and read the output before any success claim.
load_priority: on-demand
---

## TL;DR
Run the command that proves the claim, read the exit code and the failure count, then say what the output showed. `$verify` and `$evidence` mean this skill. A previous run, a green linter, or an agent saying "success" does not prove this claim.

# Verification Before Completion

## Activation

Activate before saying work is complete, fixed, passing, or ready to commit, open a PR, or hand to the next task. Also activate on `$verify`, `$evidence`, or `$codex-verification-discipline`.

Parent routing loads this skill when a claim is about to be made. It is not a permanent preface on every turn.

## The Iron Law

```
NO COMPLETION CLAIMS WITHOUT FRESH VERIFICATION EVIDENCE
```

The command must have run in this turn. If the output does not say the thing you were about to say, report the output.

## Default

1. Name the command that would falsify the claim.
2. Run that full command. Do not reuse an earlier exit code.
3. Read the exit code, the failure count, and the first real error.
4. State the claim in the same sentence as that evidence, or state the actual status.

| Claim | Evidence that supports it | Does not support it |
| --- | --- | --- |
| Tests pass | This run: 0 failures | An older run, "should pass" |
| Lint clean | This linter run: 0 errors | A partial path, or a guess from the diff |
| Build succeeds | This build: exit 0 | Lint output |
| Bug fixed | The original symptom's test passes now | The code changed |
| Regression test works | Fail before the fix, pass after | A test that passed on the first run |
| Delegated work landed | The diff contains the requested change | The agent report |
| Requirements met | Each acceptance item checked against the diff or a command | "Tests passed, so the phase is done" |

Words such as "should", "probably", and "seems" are not a claim. They are permission to run the command.

## Deep

- A plan or spec is in scope: walk each acceptance item and name the file or command that covers it. List the gaps.
- A subagent did the edit: verify with the diff and the acceptance command, then report that.
- Red-green work: keep both outputs. "I wrote a regression test" without a failure output is unfinished.
- `$gate` and `codex-execution-quality-gate` may produce the evidence. This skill still requires reading it. Use the gate for a release or a multi-file change, not as a substitute for the one test that proves a one-file fix.

## Boundaries

Lint is not the compiler and not the test suite. A partial check proves the part that ran. Trivial edits still get the command that matches the claim: a docs typo needs a link or path check, not a full deploy gate.
