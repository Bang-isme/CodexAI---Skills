---
name: codex-scrum-subagents
description: Use when work needs Scrum roles, ceremonies, backlog refinement, sprint planning, story delivery, release readiness, or role handoffs.
load_priority: on-demand
---

## TL;DR
One ceremony, the smallest role set, one artifact. Install the kit only when the user asks. Leave unknown points, owners, and acceptance criteria as questions.

# Scrum Subagents

## When
A Scrum ceremony, role handoff, backlog, sprint plan, story delivery, or release decision. `$scrum-install`, `$scrum-diff`, `$scrum-update`, `$scrum-validate`, and the ceremony aliases in `references/command-aliases.md`.

An ordinary code edit does not need this skill.

## Install
Run `--help` first. Write files only after an install or update request.

`python "<SKILLS_ROOT>/codex-scrum-subagents/scripts/install_scrum_subagents.py" --target-root <project>`

- Defaults: `<project>/.agent` and native agents at `<project>/.codex/agents` (`--native-scope` defaults to `project`).
- Pass `--native-scope personal` or `both` only when the user asked for agents outside the project.
- If `.agent` or `.codex/agents` already exists, run `--diff` and wait. `--update` copies missing or changed files and backs up overwrites. `--force` only after the user agrees to overwrite.
- `--dry-run` previews a first install when the user asked to see the file list first.
- Then `python "<SKILLS_ROOT>/codex-scrum-subagents/scripts/validate_scrum_agent_kit.py" --target-root <project>`.
- Artifacts: `scripts/generate_scrum_artifact.py`. Complete fields are required. `--allow-placeholders` only when the user asked for a scaffold.

## Open one reference

| Need | File |
| --- | --- |
| Ceremony steps and outputs | `references/scrum-ceremonies.md` |
| Which role | `references/scrum-role-routing.md` |
| Ready, done, handoff packet | `references/delivery-contracts.md` |
| What a role must not decide | `references/subagent-boundaries.md` |
| Alias spelling | `references/command-aliases.md` |
| Markdown artifact | `references/artifact-templates.md` |

The "load these skills" column in the role table is a menu. Open the one skill that matches the file you will change.

## Reply
Ceremony name, the role that owns the decision, and fields taken from the user or the repo. Product Owner owns scope and acceptance. Scrum Master owns flow and blockers. Delivery roles do not take those decisions.

A story is not done without the verification evidence in `references/delivery-contracts.md`. Do not start the next ceremony in the same turn. Do not install the kit as a side effect of planning.
