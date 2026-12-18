---
name: codex-systematic-debugging
description: Use when behavior is wrong or flaky (lúc đúng lúc sai), including oversells and double charges, before any fix.
load_priority: on-demand
---

## TL;DR
Name the cause, then fix that cause once. `$root-cause` and `$trace` activate this skill. A stack trace with a reliable repro uses the short path. Flaky, multi-hop, or already-failed guesses use the four phases. No patch before the cause is a sentence you can point at.

# Systematic Debugging

## The Iron Law

```
NO FIXES WITHOUT ROOT CAUSE INVESTIGATION FIRST
```

The investigation is done when you can name the cause: the wrong value, where it is born, and the line that uses it. A symptom patch is not that sentence. Activate on `$codex-systematic-debugging`, `$root-cause`, `$trace`, a failing test, an unexpected result, or a `$debug` / `$fix` route.

## Default

Use this when the failure has a message and you can make it happen again.

1. Read the whole error, including the stack, the path, and the code.
2. Reproduce it once and write down the exact trigger.
3. Read the recent diff and config change that touches that path.
4. Say the cause in one sentence: what value is wrong, where it is born, and which line uses it.
5. Add a failing test for that symptom through `codex-test-driven-development`.
6. Fix the shared function. Grep every caller before changing a signature or guarding only one caller. Choose the fix with the [6-rung precision ladder](../codex-reasoning-rigor/references/precision-ladder.md). Do not remove trust-boundary validation, data-loss handling, security controls, accessibility, calibration, or an explanation the user asked for. A bounded fix carries `shortcut: <ceiling>, <when to upgrade>`.
7. Rerun the failing test. Report the before and after output.

`$trace` starts at step 4 and follows `references/root-cause-tracing.md` when the bad value is not born in the frame that threw.

## Deep

Open the 4-phase investigation when you cannot reproduce the bug, it is flaky, more than one component can hide it, or a guess already failed.

1. Root cause. Reconstruct the smallest failing sequence. For intermittent state bugs, compare cold/warm reads, distinct scopes, failed writes and retries. Map every writer to the same invariant: which values must change together, and what must be unchanged after failure? For races, force the interleaving with a barrier, not a sleep. Trace sanitized identifiers at boundaries; never log bodies or credentials.
2. Pattern. Find the nearest working example in this repo and list the differences. Do not stop at the first difference you hope is irrelevant.
3. Hypothesis. One sentence: "X is the cause because Y." Change one variable. If it fails, discard the hypothesis. Do not stack a second fix on the first.
4. Implementation. The failing test from the default path, then one fix, then the test and `$check` when the fix touches a shared module.

After three failed fixes, stop patching. Tell the user the fixes, what new symptom each one exposed, and whether the design is the problem. Do not start a fourth patch in the same design until that is decided.

After the source is known, add validation from `references/defense-in-depth.md` only at the trust boundary and at any other caller that can still bypass that check.

## Red flags

These mean you are still in evidence gathering: "quick fix, investigate later", several edits in one run, skipping the test, "it is probably X", or a list of fixes that arrived before the cause sentence.

## Related

`$debug` loads `.workflows/debug.md` and this skill. `codex-execution-quality-gate` (`$gate` or `$check`) is for the shared-module or release check after the reproduction test is green. It does not identify the cause.
