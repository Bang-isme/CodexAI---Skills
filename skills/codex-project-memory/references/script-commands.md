# Script Commands

Run `--help`, then the one command below. Canonical names also live in `skills/.system/REGISTRY.md`. Quote the script path. Do not run the list.

`<SKILLS_ROOT>` is the `skills/` directory.

## decision_logger.py

`python "<SKILLS_ROOT>/codex-project-memory/scripts/decision_logger.py" --project-root <path> --title <slug> --decision <text> --alternatives <text> --reasoning <text> --context <text>`

## generate_handoff.py

`python "<SKILLS_ROOT>/codex-project-memory/scripts/generate_handoff.py" --project-root <path>`

## generate_session_summary.py

`python "<SKILLS_ROOT>/codex-project-memory/scripts/generate_session_summary.py" --project-root <path> --since last-session`

Use an ISO `--since` when `last-session` does not cover the task. Fill the Markdown prompts before the checkpoint is resumable. See `session-summary-spec.md`.

## generate_changelog.py

`python "<SKILLS_ROOT>/codex-project-memory/scripts/generate_changelog.py" --project-root <path> --since "30 days ago"`

## analyze_patterns.py

`python "<SKILLS_ROOT>/codex-project-memory/scripts/analyze_patterns.py" --project-root <path>`

## track_feedback.py

`python "<SKILLS_ROOT>/codex-project-memory/scripts/track_feedback.py" --project-root <path> --file <file> --ai-version <text> --user-fix <text> --category <category>`

Aggregate: add `--aggregate`.

## build_knowledge_graph.py

`python "<SKILLS_ROOT>/codex-project-memory/scripts/build_knowledge_graph.py" --project-root <path>`

Default file: `.codex/knowledge-graph.json`, including `code_index`, `entrypoints`, `external_dependencies`, `module_boundaries`, `api_routes`, `data_models`, `risk_signals`, `ai_context`, and `human_context`.

## build_knowledge_index.py

`python "<SKILLS_ROOT>/codex-project-memory/scripts/build_knowledge_index.py" --project-root <path>`

Writes `.codex/knowledge/index.json`, `INDEX.md`, `knowledge-graph.json`, and `codebase-index.json` atomically. `index.json` stores `source.git_head` and `source.tree_fingerprint`.

- Query: `--query "<terms>" --top-k 10`
- Incremental is the default. `--no-incremental` disables reuse. `--rebuild` discards the previous codebase index.
- Other flags: `--output-dir`, `--progress-file`, `--no-redaction`, `--format json|text`
- Scale: `--max-files` (1000), `--max-file-bytes` (256 KiB), `--max-total-bytes` (20 MiB), `--include`, `--exclude`, `--follow-symlinks true|false`
- Hard-skipped directories include `.git`, `node_modules`, `dist`, `build`, `target`, `.venv`, `.codex`, `.codexai-backups`

## memory_status.py

`python "<SKILLS_ROOT>/codex-project-memory/scripts/memory_status.py" --project-root <path>`

- `--strict` fails on warnings (CI).
- `--require-standalone-graph` requires `.codex/knowledge-graph.json` schema v2.
- `--verify-tree` re-lists files and is slower.
- JSON `status` is `pass`, `warn`, or `fail`. Coherence compares `code_index` to the language-registry subset. Extra `.md` and config files are `expected_extras`.

## generate_genome.py

`python "<SKILLS_ROOT>/codex-project-memory/scripts/generate_genome.py" --project-root <path>`

`--depth auto|shallow|full` (default `auto`). `--sections all|architecture,api,data,security,tests,file_map`. `--format md|json`. Every run rewrites `genome.md`. `--force` has no extra effect. Human notes belong in role docs or decisions.

## compact_context.py

`python "<SKILLS_ROOT>/codex-project-memory/scripts/compact_context.py" --project-root <path> --max-age-days 90 --keep-latest 5`

Run `--dry-run` first. Decisions are never deleted.

## auto_commit.py

Owned by `codex-git-autopilot`. Pass explicit `--files` and `--no-push` unless the user asked to push. See that skill. Do not use `--skip-tests` or `--setup-gpg` from here.
