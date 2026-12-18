---
name: codex-context-engine
description: Use when a project has 50+ files, an unknown layout, or an explicit $genome request and needs a short map before editing.
load_priority: on-demand
---

## TL;DR
On demand. The parent manifest loads this skill only when a task needs a project map. Read the existing genome for the module you are editing, or generate one after the user agrees. Do not paste the map into the reply.

# Context Engine

## When to load
- `$genome`, `$codex-genome`, or `$generate-genome`.
- The tree has 50+ files and this task needs entry points or module boundaries you have not already opened.
- Skip a definition, a named one-file edit, and any question that already identifies the files.

## Read budget
Follow the 4-Tier order in `../codex-project-memory/references/unified-memory-architecture.md`. This skill owns Tier 2.
1. Read `.codex/context/genome.md` when it exists. Use its `Generated:` line and file counts. If the tree differs by more than 20%, call it stale and ask before regenerating.
2. Read at most one `.codex/context/modules/{name}.md`, the module this task changes.
3. Tier 3 `SPEC.md`, `DESIGN.md`, and `.codex/decisions/` outrank the genome. If they disagree, follow Tier 3 and the code.
4. Do not also load `INDEX.md` and every module file in the same turn.

## Generate
Run `--help`, then:

`python "<SKILLS_ROOT>/codex-project-memory/scripts/generate_genome.py" --project-root <path>`

- Under 50 files: generate only when the user asked.
- Otherwise ask, then use the default depth. Pass `--depth shallow` or `--depth full` only when the user named a depth.
- Every run rewrites `genome.md`. `--force` does not change that.
- `--sections` only when the user named sections. Default `all`.
- Do not read the script source unless you are fixing that script.

## Reuse map
For precision-ladder rung 2, run `../codex-runtime-hook/scripts/reuse_map.py --help`, then the script with `--project-root`. Use its stdout. Do not reimplement the scanner. An empty map means you skip shared-helper guesses.

## Reply
State the file you read, the stack and entry points it actually lists, the one module for this task, and whether the genome is missing or stale. Do not claim routes or conventions the file does not state.
