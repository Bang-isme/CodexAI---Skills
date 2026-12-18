# Output Schemas

Report CLI `status`, the written path, and up to three counts. Open this file only when a key you must report is missing. Do not paste artifact JSON into the reply.

## Output Contract

Project-memory scripts have two output surfaces:

1. **CLI payloads** are printed to stdout and describe the command result. They include `status` and, when a primary file is written, a `path` or path-specific fields such as `index_path` and `graph_path`.
2. **Artifact files** are the durable JSON files written under `.codex/`. Artifact files do **not** use `status` or `path` for command execution state. They identify themselves with `schema_version`, `artifact_type`, `generated_at`, and `project_root`; the CLI payload is the source of truth for write status and output locations.

Success JSON:

```json
{
  "status": "logged",
  "path": "<project-root>/.codex/decisions/YYYY-MM-DD-<slug>.md",
  "title": "<title>"
}
```

Error JSON:

```json
{
  "status": "error",
  "path": "",
  "title": "<title>",
  "message": "<error details>"
}
```

All scripts emit `{"status": "error", "message": "..."}` on failure unless the per-script section documents a more specific error shape.

## Artifact Metadata Contract

Every durable JSON artifact produced by `build_knowledge_index.py` and `build_knowledge_graph.py` includes these top-level fields:

```json
{
  "schema_version": "2.0",
  "artifact_type": "knowledge-index|knowledge-graph",
  "generated_at": "<iso8601>",
  "project_root": "<path>",
  "stats": {"<metric>": "<value>"},
  "warnings": ["<non-fatal warning>"],
  "redaction": {"enabled": true, "strategy": "<strategy>", "description": "<text>"}
}
```

`status` and `path` are intentionally excluded from artifact files. Tests should assert this separation for knowledge artifacts: artifact files require the metadata above, while CLI payloads require `status` plus output location fields.

### Compatibility Policy

- Schema versions use `MAJOR.MINOR`.
- Bump the **minor** version when adding optional fields or new enum values that preserve existing field meanings.
- Bump the **major** version when removing required fields, changing a field meaning, changing a field type, or moving command-state fields between CLI payloads and artifacts.
- Consumers should ignore unknown fields within the same major version.

### Knowledge Artifact Schemas

| Artifact | Schema file | Required identity | Notes |
| --- | --- | --- | --- |
| `.codex/knowledge/index.json` | `references/knowledge-index.schema.json` | `schema_version`, `artifact_type`, `generated_at`, `project_root`, `stats`, `warnings`, `redaction` | Tacit-knowledge and source-coverage artifact. |
| `.codex/knowledge/knowledge-graph.json` and `.codex/knowledge-graph.json` | `references/knowledge-graph.schema.json` | `schema_version`, `artifact_type`, `generated_at`, `project_root`, `stats`, `warnings`, `redaction` | Structural dependency graph, code index, contexts, routes, models, and risk signals. |
| `.codex/knowledge/codebase-index.json` | `references/codebase-index.schema.json` | `schema_version`, `status`, `generated_at`, `project_root`, `stats`, `files`, `chunks`, `symbols`, `references` | Rich local search/index artifact with explicit truncation metadata. |

### Per-Script Output Schemas

| Script | `status` on success | Key fields |
| --- | --- | --- |
| `decision_logger.py` | `"logged"` | `path`, `title` |
| `generate_session_summary.py` | `"generated"` | `path`, `branch`, `git_root`, `head`, `checkpoint_created`, `history_range`, `commits`, `files_changed`, `working_tree_files`, `staged_files`, `unstaged_files`, `untracked_files` |
| `generate_handoff.py` | `"generated"` | `path`, `sections` |
| `generate_changelog.py` | `"generated"` | `path`, `entries` |
| `analyze_patterns.py` | `"generated"` | `path`, `patterns` |
| `build_knowledge_graph.py` | `"generated"` | `path`, artifact metadata, `stats`, `code_index`, `ai_context`, `human_context` |
| `build_knowledge_index.py` | `"built"` | artifact metadata, `index_path`, `markdown_path`, `graph_path`, `sources`, `graph_stats` |
| `build_knowledge_index.py --query` | `"queried"` | `query`, `top_k`, `codebase_index_path`, `results` |
| `generate_genome.py` | `"generated"` | `genome_path`, `sections_scanned`, `total_files`, `total_lines` |
| `memory_status.py` | `"pass"`, `"warn"`, or `"fail"` | `policy`, `artifacts`, `coherence`, `warnings`, `failures` |
| `track_feedback.py` (log) | `"logged"` | `path`, `category` |
| `track_feedback.py` (aggregate) | `"aggregated"` | `total`, `by_category` |
| `compact_context.py` | `"compacted"` | `sessions_archived`, `feedback_archived`, `bytes_freed` |

#### Detailed Examples

#### generate_session_summary.py

```json
{"status": "generated", "path": "<file>", "branch": "<branch-or-detached-HEAD>", "git_root": "<repository-root>", "head": "<short-commit-or-unborn>", "checkpoint_created": "<iso8601>", "history_range": "<commit-range-or-date-cutoff>", "commits": <int>, "files_changed": <int>, "working_tree_files": <int>, "staged_files": <int>, "unstaged_files": <int>, "untracked_files": <int>}
```

`checkpoint_created` is captured when generation starts to whole-second precision and is also written in the Markdown summary. When a prior checkpoint has a committed `head`, the CLI uses `head..HEAD` for commit history; this captures descendant commits even when their dates are older than the checkpoint. If the checkpoint HEAD is `unborn`, `history_range` covers all commits reachable from current HEAD. With no prior checkpoint or another date-based cutoff, `history_range` reports the date window. `git_root` and `branch` scope checkpoint lookup, the recorded `head` must be an ancestor of the current HEAD, and incomplete generated or legacy summaries are rejected as a boundary. Legacy summaries without a timestamp use midnight on the date in the filename for date-based fallback; they still need a matching branch, valid HEAD or `unborn`, and complete task-state fields. Rootless legacy summaries are accepted only from an output directory inside the current repository. Output filenames are reserved exclusively to avoid concurrent overwrites. `last-session` is branch-wide, not a task selector; match the in-progress summary by Goal when resuming a specific task. `files_changed` counts paths in the reported history range; `working_tree_files` counts unique currently staged, unstaged, and untracked paths. The three working-tree counts can overlap when one path has both staged and unstaged changes. `head` is `unborn` when the repository has no commit yet.

#### generate_handoff.py

```json
{"status": "generated", "path": "<file>", "sections": <int>, "size_bytes": <int>, "warnings": [<string>]}
```

#### generate_changelog.py

```json
{"status": "generated", "version": "<string>", "since": "<string>", "total_commits": <int>, "categories": {<object>}, "path": "<file-or-empty>", "changelog_markdown": "<markdown>"}
```

#### analyze_patterns.py

```json
{"status": "generated", "path": "<file>", "profile": {<object>}, "warnings": [<string>]}
```

#### track_feedback.py

```json
{"status": "logged", "path": "<file>", "file": "<string>", "category": "<string>", "severity": "<string>"}
```

Aggregate mode:

```json
{"status": "aggregated", "total_feedback": <int>, "by_category": {<object>}, "by_severity": {<object>}, "top_files": [<object>], "recent": [<object>], "patterns": "<string>"}
```

#### build_knowledge_graph.py

CLI payload:

```json
{"status": "generated", "path": "<file>", "schema_version": "2.0", "artifact_type": "knowledge-graph", "generated_at": "<iso8601>", "project_root": "<path>", "stats": {"total_files": <int>, "total_edges": <int>, "modules": <int>, "routes": <int>, "models": <int>, "circular_dependencies": <int>, "files_scanned": <int>, "files_skipped": <int>, "bytes_scanned": <int>}, "warnings": [<string>], "redaction": {"enabled": false, "strategy": "none", "description": "<text>"}, "coverage": {"files_scanned": <int>, "files_skipped": <int>, "candidate_files": <int>, "bytes_scanned": <int>, "skipped_reasons": {<object>}, "warnings": <int>, "limits": {<object>}}, "coherence": {"graph_files": <int>, "codebase_index_files": <int>, "graph_only": [<string>], "codebase_only": [<string>], "truncated": <bool>}, "file_dependencies": {<object>}, "code_index": {"<relative-file>": {"path": "<relative-file>", "language": "<language>", "module": "<module>", "parser": {"parser": "<parser-family>", "confidence": "<high|medium|low|none>", "resolver_strategy": "<strategy>"}, "lines": <int>, "definitions": [<string>], "imports": [<string>], "imported_by": [<string>], "external_imports": [<string>], "is_test": <bool>, "is_entrypoint": <bool>, "risk_tags": [<string>], "chunk_stats": {"total_chunks": <int>, "included_chunks": <int>, "truncated": <bool>, "cap_reason": "<string>"}}}, "codebase_index": {<object>}, "entrypoints": [<string>], "external_dependencies": {<object>}, "module_boundaries": {<object>}, "api_routes": [<object>], "data_models": {<object>}, "risk_signals": [<object>], "ai_context": {<object>}, "human_context": {<object>}, "circular_dependencies": [<object>]}
```

The written `knowledge-graph.json` artifact contains the same fields except `status` and `path`.

`code_index[*].parser` describes the registry entry used for the file. Dedicated JavaScript/TypeScript and Python extractors report `high` confidence; language-specific pattern extractors for Go, Rust, Java, C#, PHP, Ruby, Kotlin, Swift, Vue/Svelte, Terraform, YAML, and JSON generally report `medium`; asset-oriented HTML/CSS/SCSS/SQL extractors report `low`.

#### build_knowledge_index.py

CLI payload:

```json
{"status": "built", "schema_version": "2.0", "artifact_type": "knowledge-build-payload", "generated_at": "<iso8601>", "project_root": "<path>", "index_path": "<file>", "markdown_path": "<file>", "graph_path": "<file>", "codebase_index_path": "<file>", "progress_path": "<file>", "stats": {<object>}, "warnings": [<string>], "redaction": {<object>}, "sources": {<object>}, "graph_stats": {<object>}, "codebase_stats": {<object>}, "coverage": {<object>}, "risk_signals": <int>, "redaction_applied": <bool>, "redaction_patterns_version": "<semver>", "redaction_counts": {<object>}}
```

The written `index.json` artifact contains `artifact_type: "knowledge-index"`, metadata, `sources`, `architecture_seams`, `domain_vocabulary`, `decisions`, `recent_commits`, `package`, and `tacit_knowledge`. It does not contain `status`, `path`, or the path-specific CLI fields.

Query mode:

```json
{"status": "queried", "query": "<string>", "top_k": <int>, "codebase_index_path": "<file>", "results": [<object>]}
```

#### generate_genome.py

```json
{"status": "generated", "project": "<name>", "generated_at": "<iso8601>", "depth": "<auto|shallow|full>", "scan_depth": "<string>", "sections_scanned": [<string>], "total_files": <int>, "total_lines": <int>, "genome_path": "<file>", "module_maps_count": <int>}
```

#### memory_status.py

```json
{"status": "<pass|warn|fail>", "project_root": "<path>", "git_head": "<sha-or-empty>", "knowledge_dir": "<path>", "policy": {"standalone_graph": "<optional|required>", "strict_warnings_exit_nonzero": <bool>, "max_age_hours": <int>}, "artifacts": [<object>], "coherence": {<object>}, "warnings": [<string>], "failures": [<string>]}
```

Exit codes: `0` for `pass` or `warn` (default); `1` for `fail`, invalid project root, or `warn` when `--strict` is set.

#### compact_context.py

```json
{"status": "compacted", "sessions_archived": <int>, "feedback_archived": <int>, "decisions_kept": <int>, "bytes_freed": <int>}
```
