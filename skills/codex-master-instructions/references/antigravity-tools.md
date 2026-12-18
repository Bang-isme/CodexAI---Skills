# Antigravity

- `rules/AGENTS.md` inside the plugin is always on and needs no frontmatter. Any other file in `rules/` is discarded unless its frontmatter `trigger` is `always_on`, `model_decision`, `glob`, or `manual`.
- Autonomous use matches the skill `description`. Read `SKILL.md` after it matches — including in Plan Mode and on turn 1. A slash name is optional.
- Canonical `codex-*` skills remain discoverable. Generated `workflow-*` aliases set `disable-model-invocation: true` so hosts honoring it expose those duplicates only on explicit invocation.
- Documented tools include `read_file`/`view_file`, `write_file`, `edit_file`/`replace_file_content`, `run_command`, `grep_search`, and `find_by_name`. Stay inside the project root.
- `SessionStart` injects the baseline 1% Rule. `PreInvocation` runs `prompt_router.py` on `lastUserInput` (once per unique prompt) to inject the exact matched `SKILL.md` list before planning or editing. `PreToolUse` returns `decision` on UI file writes (`write_file|edit_file|write_to_file|replace_file_content|multi_replace_file_content`).
- Plugin skill ids may be prefixed with the plugin name. Resolve the folder name after the colon.
