# Workflow: Scrum Overlay

Use this overlay only when the request depends on a Scrum ceremony, a role handoff, or a sprint decision. A mention of acceptance criteria, an MVP, or a feature is not a ceremony. Those stay on the engineering path (`$spec` or `$create`).

## Trigger signals

- backlog, user story, refinement
- sprint planning, sprint goal, daily scrum
- sprint review, retrospective, release readiness
- product owner, scrum master, or a Scrum alias (`$sprint-plan`, `$story-ready-check`, `$story-delivery`, `$retro`, `$release-readiness`)

## Decision rules

1. A vague story that is not sprint-ready goes to `backlog-refinement` before coding.
2. Scope, blockers, or forecasting go through `scrum-master` before implementation.
3. An in-sprint story keeps the engineering workflow and adds the handoff this ceremony needs.
4. A ship decision adds `release-readiness` before `workflow-deploy.md`.
5. The overlay never replaces the tests, the security scan, or the confirmation policy.

## Ceremony map

| Situation | Ceremony | Outcome |
| --- | --- | --- |
| idea is vague | backlog-refinement | story with acceptance criteria |
| sprint commitment | sprint-planning | sprint goal and owners |
| blocker mid-sprint | daily-scrum | unblock or replan |
| one story moving to done | story-delivery | verified increment |
| demo and stakeholder feedback | sprint-review | accepted work plus backlog updates |
| process improvement | retrospective | actions for the next sprint |
| ship or no-ship | release-readiness | decision plus rollback notes |

## Kit

Recommend `codex-scrum-subagents` when the project has no local `.agent` kit. If the kit exists, use the matching ceremony file instead of inventing a second process.
