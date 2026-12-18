# Knowledge Graph Spec

Build a structural graph so later edits can use module boundaries instead of guessing. The graph is the JSON the script writes. Do not describe modules, routes, models, or package versions that are not in that JSON.

## When To Build

The user asked for a map, or they are about to change several modules and asked for blast radius. Do not rebuild on a schedule and do not rebuild at the start of every task.

## How to read the result

1. Run `build_knowledge_graph.py` for `.codex/knowledge-graph.json`, or `build_knowledge_index.py` for `.codex/knowledge/knowledge-graph.json`. `--html` is an optional dashboard. Skip it unless the user asked.
2. Read `ai_context.recommended_read_order` before a cross-module change.
3. Use `code_index` for definitions, imports, imported-by, language, module, entrypoint, and risk tags.
4. Use `imported_by` and `ai_context.top_dependents` before editing a shared module.
5. Check existing modules in `INDEX.md` before adding a new one.

## Language registry

`build_knowledge_graph.py` maps extensions through a registry. Each entry has `language`, `parser`, `import_extractor`, `definition_extractor`, `resolver_strategy`, and `confidence`.

Supported extensions include JavaScript, TypeScript, Python, plus `.go`, `.rs`, `.java`, `.cs`, `.php`, `.rb`, `.kt`, `.kts`, `.swift`, `.vue`, `.svelte`, `.html`, `.css`, `.scss`, `.sql`, `.tf`, `.yaml`, `.yml`, and `.json`.

| Confidence | Parsers | What to trust |
| --- | --- | --- |
| `high` | JavaScript, TypeScript, Python | Imports and definitions for common local modules |
| `medium` | Go, Rust, Java, C#, PHP, Ruby, Kotlin, Swift, Vue, Svelte, Terraform, YAML, JSON | Common declarations. Macros and generated code can be missing |
| `low` | HTML, CSS, SCSS, SQL | Navigation only |

Every `code_index` entry carries that parser metadata. Prefer `high` when two facts conflict.

## Limits

- Parsing is best-effort and misses dynamic imports and runtime wiring.
- Routes and models appear only when the extractor found them. A missing route is not proof the route does not exist. Open the code.
- Re-run when the user says the map is stale.
- The graph is static structure, not runtime behavior.
- `predict_impact.py` can use dependents from this graph. It stays advisory.
