# Scrum Artifact Templates

Generate one artifact. Every `--field` value comes from the user or the repo. Do not invent a persona, points, or acceptance criteria. `--allow-placeholders` only when the user asked for a scaffold.

## Template Mapping

- `user-story`: backlog refinement, story-ready check
- `sprint-goal`: sprint planning, sprint review recap
- `daily-scrum`: daily progress + blocker capture
- `retrospective`: wins, pain points, actions, owners
- `release-readiness`: ship decision, risks, rollback, signoff
- `story-delivery`: implementation notes, verification, handoff

## Generator

Use `scripts/generate_scrum_artifact.py` when you need a concrete markdown artifact.

Example:

```bash
python scripts/generate_scrum_artifact.py --template user-story --field title="<user title>" --field persona="<user persona>" --field need="<user need>" --field outcome="<user outcome>" --field acceptance_criteria="<criteria the user stated>" --output <path the user named>
```

If you only want a scaffold, add `--allow-placeholders` explicitly.

## Dispatcher

Use `scripts/run_scrum_alias.py` when the user prefers shorthand commands like `$story-ready-check` or `$release-readiness`.
When `--artifact-output` is provided, the alias runner also enforces complete fields unless `--allow-placeholders` is set.
