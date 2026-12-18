# Claude Code

- Each turn the host lists skill names and descriptions. A slash command is optional. Read the matching `SKILL.md` before editing.
- `hooks/hooks.json` runs on `SessionStart` for `startup`, `resume`, `clear`, and `compact`, and again on `SubagentStart`, so compaction does not drop the routing rule.
- The hook prints a short prompt. It does not replace reading the skill.
- `CLAUDE.md` at the project root is always in context. User instructions there outrank skills.
- Load the smallest set: process, then the domain skill, then verification.
