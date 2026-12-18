# Improvement Suggester

## Purpose

Generate practical improvements for files this task changed, when the user asked for them.

## When to Run

- The user asked for suggestions, `$suggest`, or "suggest improvements".
- `auto_gate.py --mode deploy` already includes this check.

Do not run it after an ordinary feature, bugfix, or refactor.

## Presentation Protocol

1. Show top 3 suggestions first, sorted by priority.
2. Keep each suggestion short and actionable.
3. Ask: "Do you want to fix any of these now?"
4. If user opts in, convert chosen items into next-step tasks.

## Integration Behavior

- Trigger explicitly via `$suggest` or "suggest improvements".
- Do not run a proactive pass after complex tasks.
- Do not block completion based on suggestion output.

## Priority Mapping

- `high`: should do now, likely quality or regression risk
- `medium`: should consider in current change window
- `low`: nice-to-have cleanup

## Scope Boundaries

- Focus on changed files only.
- Skip `node_modules`, `.git`, `dist`, `build`, `__pycache__`, `.next`.
- Skip config-only and test-only files for suggestion generation.
