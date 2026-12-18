---
name: codex-workflow-autopilot
description: Use after intent is known to route build, fix, review, debug, docs, or Scrum requests into ordered workflow steps with exit criteria.
load_priority: on-demand
---

## TL;DR
Pick lean or deep from `references/workflow-routing-contract.json`, then run that path. Lean reads the named files, greps callers, makes the smallest complete change, and verifies the claim. Deep runs only the chain the trigger names, including `SILC-###` when a seam is crossed. A clear request is already authorized.

# Workflow Autopilot

## Activation

Activate on `$route` or `$codex-workflow-autopilot`, and on `$plan`, `$debug`, `$create`, `$prototype`, `$review`, `$deploy`, `$handoff`, `$refactor`, `$brainstorm`, `$teach`, `$review-feedback`, `$today`, `$pulse`, `$daily`, `$status`, and `$brief`.

Wait only when `needs_confirmation` is true under `references/workflow-routing-contract.json`. For a workflow alias use the matching outline in `../.workflows/` or the host's `workflow-*` entry. Open the extended reference only if needed. `depth_policy` wins over a long outline. A review or diagnosis alone never authorizes a change.

Scrum aliases `$scrum-install`, `$scrum-update`, `$sprint-plan`, `$story-ready-check`, `$story-delivery`, `$retro`, and `$release-readiness`, and the ceremony signals in `overlays.scrum.signals`, load `references/workflow-scrum.md` on top of the engineering path. They do not replace it. The words "acceptance criteria" or "MVP" alone do not start the overlay.

`$today`, `$pulse`, `$daily`, `$status`, `$brief`, "what's next?", and "project status" route to `codex-project-pulse`.

## Default

Use lean when the scope is one concern, the files are named or obvious, and no deep trigger below is present.

| Intent | Lean steps | Exit |
| --- | --- | --- |
| build / `$create` | Read the files and their callers. Implement. Verify the behavior. | The proving command passed |
| fix / `$debug` | `$root-cause`, one failing test, one fix at the shared function | The original symptom fails before the fix and passes after |
| review / `$review` | Read the diff, grep callers, report findings by severity | Each finding has a file and a failing case |
| docs | Update the docs this change made stale and check those links | The changed pages match the code |
| plan / `$plan` | Write the plan with `codex-plan-writer` | A plan-only request stops here |
| refactor | Keep behavior, update every caller, rerun the existing tests | Tests still pass without asserting the new structure |

`$brainstorm` and "explore approaches" stop at options. No code. `$teach` and "walk me through" load `references/teaching-mode-spec.md` and may call `scripts/explain_code.py`. `$review-feedback` loads `codex-subagent-execution` reception rules before editing.

Scope: small is 1-3 files, medium is 4-10, large is architectural or more than 10. Small work does not open a worktree, a spec, or a memory write-back.

## Deep

Switch to deep for a prototype, MVP, fullstack app, from-scratch app, architecture change, more than 10 files, flaky or unreproduced bug, third failed fix, Scrum ceremony, or an explicit `$prototype`, `$spec`, `$sdd`, `$worktree`, or `$check-full`. A mechanical rename alone does not require a spec.

| Trigger | Chain | Exit |
| --- | --- | --- |
| prototype / MVP / fullstack / from scratch | `$hook`, then `$spec` with `AC-###` and `SILC-###`, then `$plan`, TDD plus seam checks, `$check-full`, memory write-back | Spec exists, seams verified, full gate result recorded |
| architecture or more than 10 files | BMAD: analysis, plan, solutioning, implementation. `$worktree` when isolation is needed. `$sdd` only when tasks do not share files | Gate result, or a listed blocker |
| cross-module seam | Lock `SILC-###` (route, DTO, error envelope, schema, or UI state) and implement Contract, then Producer, then Consumer | The consumer agrees with the producer |
| bug, flaky, or three failed fixes | Four-phase `$root-cause` in `references/workflow-debug.md` | Cause named before the next patch |
| Scrum ceremony | `references/workflow-scrum.md` plus the base workflow | Ceremony output exists; an unready story is not coded |
| release / `$deploy` | `references/workflow-deploy.md` | Critical findings are clear or the ship is blocked |
| reasoning demand (`$rigor`, "don't be generic", "use the repo") | `codex-reasoning-rigor` | The answer names an artifact and a rejected alternative |

For an implementation request, a plan is internal: continue within the authorized scope. Pause only for a new material decision or a risk the confirmation policy names. Do not walk Phase 3 as a permission step.

Thinking-partner signals ("think with me", "help me decide") load `references/thinking-partner-mode.md`. Devil's-advocate signals ("red team", "poke holes") load `references/devils-advocate-mode.md`. Both return to the chosen workflow after the decision.

## Modes

| Signals | Mode |
| --- | --- |
| what if, options, no code yet | brainstorm |
| think with me, help me decide | thinking-partner |
| build, create, implement | implement |
| test first, red-green | tdd |
| error, bug, broken | debug |
| review, audit | review |
| challenge this, red team | devils-advocate |
| explain, teach | teach |
| deploy, release, ship | ship |

## Overrides

- "skip test": drop the test step and say that confidence is lower.
- "no docs": drop the docs step and say maintainability evidence is missing.
- "just do it": lean build, inside the stated scope, with a reversible default.
- "skip plan": allowed for small and medium scope. For large scope, name the planning risk, then follow the explicit request unless a material decision is still open.

## Output contract

Return this object only for a requested route report or structured integration. Otherwise use the route without printing it:

```json
{
  "mode": "brainstorm | thinking-partner | implement | tdd | debug | review | devils-advocate | teach | ship",
  "workflow_type": "build | fix | review | debug | docs | refactor | deploy | handoff",
  "steps": ["step1", "step2"],
  "exit_criteria": ["criterion1"],
  "estimated_scope": "small | medium | large",
  "phase": "analysis | planning | solutioning | implementation | verification",
  "coordination_overlay": "none | scrum",
  "ceremony": "none | backlog-refinement | sprint-planning | daily-scrum | story-delivery | sprint-review | retrospective | release-readiness"
}
```

`steps` lists the path you will actually run, not the unused deep chain. Default execution is sequential. A native subagent runs only when it is installed and the `$sdd` rules allow it.

## References

- `references/workflow-routing-contract.json` — modes, confirmation policy, depth policy, required output fields.
- `references/workflow-create.md`, `workflow-plan.md`, `workflow-debug.md`, `workflow-review.md`, `workflow-refactor.md`, `workflow-deploy.md`, `workflow-handoff.md`, `workflow-scrum.md` — load the one that matches the route.
- `references/thinking-partner-mode.md`, `devils-advocate-mode.md`, `teaching-mode-spec.md` — load only for that mode.
- `scripts/explain_code.py` — optional map of functions and imports during teaching. Run `--help` before the first call.
