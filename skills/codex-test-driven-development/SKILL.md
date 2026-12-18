---
name: codex-test-driven-development
description: Use before feature, bugfix, or refactor implementation when behavior can be tested; enforces Red-Green-Refactor discipline.
load_priority: on-demand
---

## TL;DR
For a behavior change, write the test, watch it fail for the missing behavior, write the smallest code that passes, watch it pass, then tidy while it stays green. `$tdd` and `$red-green` activate this skill. Config, docs, generated code, and a pure rename with existing coverage do not need a new test.

# Test-Driven Development

## The Iron Law

```
NO PRODUCTION CODE WITHOUT A FAILING TEST FIRST
```

This applies when the change alters behavior a test can express. Code written before that test is not evidence. Replace that slice: keep the test that fails for the right reason, then implement again. Do not preserve the pre-test code as the implementation.

## Default

1. RED. One test, one behavior, a name that states the outcome. Use the project's real collaborator or an in-memory one. Open `references/testing-anti-patterns.md` before adding a mock.
2. Run that test alone. It must fail because the behavior is absent, not because of a typo, an import error, or a fixture crash. If it passes immediately, it does not prove the new behavior. Rewrite it.
3. GREEN. The smallest production change that makes it pass. Do not add the next feature in the same edit.
4. Run that test, then the tests that cover the callers you touched. A failure in an older test is fixed before new work.
5. REFACTOR only while those tests stay green. Do not change behavior in the refactor step.

Bug fix: the first test reproduces the reported symptom and fails. Then apply the root-cause fix. Do not patch first and test later.

```python
def test_rejects_empty_email():
    result = submit_form({"email": ""})
    assert result["error"] == "Email required"
```

Run the project's runner against that node. Expected RED: the assertion fails because the error is missing. Expected GREEN: that test and the existing form tests pass.

## Skip

Skip the cycle, and say so, when:

- the edit does not change behavior (docs, comments, formatting)
- the file is generated or vendored
- the user pointed at config or data and said not to test it
- the user said to skip tests; also say that the confidence of the change is lower

A throwaway prototype the user labeled throwaway can skip the cycle. A prototype they intend to keep uses the cycle for each behavior.

## Deep

- Several behaviors: repeat RED-GREEN-REFACTOR per behavior. Do not stack untested behavior behind one broad test.
- A workflow plan's behavior-changing task carries the failing command and the passing command. It does not need a commit per step unless the user asked for commits.
- After the local cycle, a multi-file or release change can run `auto_gate.py --mode quick` or `smart_test_selector.py`. The one test you watched fail is still the evidence for this behavior. The gate does not replace it.
- `$create` uses this cycle per behavior. `$debug` uses it as the reproduction. `$review` checks that new behavior in the diff has a test that could fail.

## Red flags

Stop and return to RED when the production change landed first, the new test passed on its first run, the failure was an error rather than an assertion, or the justification is "just this once" or "I already tried it manually".

## When the test is hard

If the test needs three mocks, the boundary is wrong. Pass the dependency in. If the setup is larger than the behavior, simplify the interface the test is asking for. If you cannot name the assertion, ask for the expected outcome; do not invent a test that only calls the function.
