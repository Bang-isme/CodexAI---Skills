---
name: codex-logical-decision-layer
description: Use when work is ambiguous or has multiple viable paths; compares options, assumptions, evidence, tradeoffs, and the best next action.
load_priority: on-demand
---

## TL;DR
When more than one plausible path exists, compare 2-4 options on evidence, cost, risk, reversibility, and verification. Recommend one. Do not publish a chain-of-thought transcript. `$think`, `$decide`, and `$options` activate this skill.

## Default

If one path is obvious, reversible, and matches an existing project pattern, take it. Name the assumption and the file or command that would overturn it. Do not open a matrix for a rename, a typo, or a single-function bug whose cause is already named.

## Deep

Use the matrix for architecture, a refactor with blast radius, a debugging strategy after two failed guesses, a release go/no-go, or a UI/backend choice the user has not already made.

Hard rules:

- Do not reveal private chain-of-thought. Output the decision contract only.
- Generate 2-4 plausible options. Drop options the repo already rules out.
- Compare evidence, cost, risk, reversibility, and verification.
- Prefer the smallest change that meets the goal and can be checked.
- If evidence is weak, state the assumption and the first file or command that would test it.
- Stop adding abstractions the current code does not need.
- If two options tie, pick the more reversible one and name the single fact that would flip the choice.

## Output contract

```markdown
## Decision Surface
| Option | When it wins | Cost | Risk | Evidence needed |
| --- | --- | --- | --- | --- |

## Recommendation
Choose <option> because <repo evidence or constraint>.

## Verification
- <command or observable signal>

## Stop Conditions
- <fact that would change the decision>
```

Pair with `codex-reasoning-rigor` only when the user asked for a deeper or non-generic pass. The matrix is the deliverable either way.

## Command

```bash
python "<SKILLS_ROOT>/codex-logical-decision-layer/scripts/build_decision_matrix.py" --problem "<problem>" --options "A,B,C" --format markdown
```

Run `--help` before the first invocation. The script formats the matrix; it does not choose the winner.

## Reference

`references/decision-contract.md` — field rules, tie-break, and what to omit.
