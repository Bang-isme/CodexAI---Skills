# Output Contracts

Use a contract when the answer must be checkable. A one-line factual answer does not need one.

## Minimum

Use for a technical recommendation.

```markdown
## Decision
<Chosen path, and the alternative it beat.>

## Evidence
<File, command, or count from this repo.>

## Risks
<How this fails.>

## Next Step
<One action and how to verify it.>
```

If someone cannot disagree using the evidence, the evidence is missing. If they cannot run the check, the command is missing.

## Workflow

Add these when the recommendation changes a repeated process.

```markdown
## Owner
<Role that watches the signal.>

## Monitoring
| Signal | Healthy | Drift | Action |
| --- | --- | --- | --- |

## Rollback
<What you revert, and the threshold that triggers it.>
```

## Review

One block per finding. This matches the 4-part review contract.

```markdown
## Finding
<file:line and the wrong behavior.>

## Impact
<Input that fails, and what breaks.>

## Boundary
<Functions or callers in scope.>

## Fix
<Smallest change.>
```

## Implementation

```markdown
## Files Changed
| File | Change |
| --- | --- |

## Verification Command
`<command run, and the result>`

## Behavior Change
<What a caller can observe now.>

## Deliberately Unchanged
<What you considered and left, and why.>
```

## Planning

```markdown
## Goal
<Outcome, not an activity.>

## Scope
| In scope | Out of scope |
| --- | --- |

## Success Criteria
<Testable conditions.>

## Dependencies
<What must exist first.>

## Risks
| Risk | Mitigation |
| --- | --- |
```

## Which contract

| Output | Contract |
| --- | --- |
| Quick fact | none |
| Technical recommendation | Minimum |
| Repeated process | Workflow |
| Review or audit | Review |
| Code change the user will rely on | Implementation |
| Plan or proposal | Planning |
| "Done" or "fixed" | Implementation plus Tier 3 evidence from `evidence-ladder.md` |
