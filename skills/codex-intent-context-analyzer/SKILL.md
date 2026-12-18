---
name: codex-intent-context-analyzer
description: Use when scope is ambiguous, requirements conflict, or an integration needs structured intent JSON.
load_priority: on-demand
---

## TL;DR
Resolve the decision that changes scope. A clear request authorizes its stated scope. Set `needs_confirmation` only when `skills/codex-workflow-autopilot/references/workflow-routing-contract.json` requires a decision. Use relevant 4-Tier memory if present.

# Intent and Context Analyzer

## Activation

Activate for ambiguous scope, structured routing or `$intent`. Skip clear local edits.

## Default

1. Classify `intent`, `goal`, `complexity`, and `suggested_agent` from the words the user already used.
2. Fill `constraints` and `missing_info` only with facts that would change the edit.
3. Set `needs_confirmation` to false when the shared confirmation policy does not require a decision.
4. Read the named files, their callers, and their tests. Do not tour the repository.

## Output contract

For `$intent` or a structured consumer return one fenced JSON object. Keep every field. Otherwise use the decision directly without echoing JSON. `plan` and `scrum` are routing overlays, not extra `intent` literals.

```json
{
  "intent": "build | fix | review | debug | docs | refactor | deploy | handoff | other",
  "goal": "One-sentence description",
  "pain_points": ["Problems extracted from the prompt"],
  "constraints": ["Technical or business constraints"],
  "missing_info": ["Information needed but not provided"],
  "normalized_prompt": "Clean rewrite of the user request",
  "complexity": "simple | complex",
  "needs_confirmation": false,
  "suggested_agent": "design-lead | frontend-specialist | visual-quality-reviewer | backend-specialist | security-auditor | debugger | test-engineer | devops-engineer | planner | scrum-master | null",
  "design_operation": "extend | refine | redesign | new | null",
  "surface_mode": "persuade | operate | read | experience | null",
  "supporting_agents": [],
  "ambiguity_reasons": [],
  "required_evidence": []
}
```

`design_operation` is how an existing UI changes. `surface_mode` is the job of the surface: persuade, operate, read, or experience. `required_evidence` lists the command or file that would prove the result. The sample above is a clear, authorized scope.

## Confirmation

Follow `confirmation_policy` in `skills/codex-workflow-autopilot/references/workflow-routing-contract.json`. Set `needs_confirmation` only when that policy requires a decision. A clear request authorizes its stated scope, so do not ask the user to confirm the same scope again. Ask before unrequested destructive, irreversible, high-impact, or external actions, and before expanding scope. A plan-only request ends after the plan; an implementation request may use an internal plan and continue within its authorized scope. Keep required spec or design reviews when they present a new artifact or material decision.

Say `Routing to @<agent>.` after the object. Security, debug, and deploy routing beat design routing. If no route is confident, set `suggested_agent` to `null` and ask once.

| Intent | Primary agent | Also name when it fits |
| --- | --- | --- |
| build, vague new or redesign UI | `design-lead` | `frontend-specialist`, `visual-quality-reviewer` |
| build, flow or usability | `design-lead` | `frontend-specialist` |
| build, visual execution of a chosen direction | `design-lead` | `frontend-specialist` |
| build, implementation-only frontend or CSS refine | `frontend-specialist` | `visual-quality-reviewer` |
| build, backend | `backend-specialist` | `test-engineer` |
| review, visual | `visual-quality-reviewer` | — |
| fix or debug | `debugger` | — |
| review or audit | `security-auditor` | — |
| deploy | `devops-engineer` | `security-auditor` |
| plan overlay | `planner` | — |
| scrum overlay | `scrum-master` | — |

Put a real secondary fit in `supporting_agents`. Missing accent color is not missing product truth. A named framework plus an approved mock is enough visual authority to start.

## Context budget

For a repo that already has `.codex/`, read 4-Tier order from `../codex-project-memory/references/unified-memory-architecture.md`: profile and latest session, `genome.md` and `INDEX.md`, the active spec and decisions, then the active role doc. If that memory is absent, start at `README.md` or `ARCHITECTURE.md`, then the entry point the task names.

Deep-read budget: 20 files. Ask before exceeding it. Fix scope is the module plus its tests. Build scope adds the files on the other side of a seam this change crosses.

## Questions

Ask in one round, at most three questions, and only when a material choice has no safe reversible default. Each question must change the edit. Prefer a multiple-choice question with a default.

Do not interview a one-line CSS refine, an approved-design implementation, or a backend fix. If the user says to proceed, use the safe reversible default inside the stated scope.

If `intent` is `other`, ask for one of: `build`, `fix`, `review`, `debug`, `docs`, `refactor`, `deploy`, `handoff`.

## Deep

Load a specialist instead of inventing the rest of the workflow here.

- Vague new or redesign UI with no audience, proof, or visual authority: route to `design-lead`. A single page or component uses the frontend fast path. `$spec` is not required at that size.
- Prototype, MVP, fullstack, or a FE and BE seam: `codex-spec-driven-development`.
- Several independent subsystems: split them before one plan.
- `complexity: complex` or an explicit plan request: `codex-plan-writer`.
- A bug or failing test: `codex-systematic-debugging` before a fix.
- A behavior change that can be tested: `codex-test-driven-development` during implementation, not before the intent object exists.
