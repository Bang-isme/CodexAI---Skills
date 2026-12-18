# Decision Contract

## Purpose
The decision layer prevents shallow single-path answers and overthinking. It does not ask the model to expose hidden reasoning. It asks for a compact, auditable decision surface.

## Required Fields
- Options: 2-4 credible choices.
- Evidence: repo files, commands, user constraints, or missing proof.
- Cost: implementation, operational, maintenance, and token cost.
- Risk: what breaks or becomes harder.
- Reversibility: how hard it is to undo.
- Verification: exact command or observable signal.
- Recommendation: one chosen direction with a reason.

## Tie-break
If two options still match the goal, pick the one that is easier to undo. Name the single observation that would make you pick the other. Do not add a fifth option to escape the tie.

## Anti-token-waste policy
- No unbounded idea lists. Stop at four options.
- No generic best-practice paragraphs.
- No repeated framing.
- No hidden chain-of-thought transcript.
- One table, one recommendation, one verification command, one stop condition.
