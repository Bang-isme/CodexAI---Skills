# Antigravity

- `rules/AGENTS.md` inside the plugin is always on and needs no frontmatter. Any other file in `rules/` is discarded unless its frontmatter `trigger` is `always_on`, `model_decision`, `glob`, or `manual`.
- Autonomous use matches the skill `description`. Read `SKILL.md` after it matches. A slash name is optional.
- Canonical `codex-*` skills remain discoverable. Generated `workflow-*` aliases set `disable-model-invocation: true` so hosts honoring it expose those duplicates only on explicit invocation.
- Documented tools include `view_file`, `replace_file_content`, `run_command`, `grep_search`, and `find_by_name`. Stay inside the project root.
- `SessionStart` may inject the routing rule. `PreToolUse` cannot inject context. It returns `decision`.
- Plugin skill ids may be prefixed with the plugin name. Resolve the folder name after the colon.
