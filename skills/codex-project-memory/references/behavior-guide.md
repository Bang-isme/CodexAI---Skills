# Behavior Guide

Read the section for the one script you are about to run.

## Decision Logger

1. Collect `title`, `decision`, `alternatives`, `reasoning`, and `context` from the choice just made.
2. Run `scripts/decision_logger.py`.
3. Return the created path. If `.codex/decisions/` already records the same choice, do not add another file.

## Handoff

1. Run `scripts/generate_handoff.py` when the user asked for a portable handoff.
2. Default output: `<project-root>/.codex/handoff.md`.
3. Finish it with `references/handoff-spec.md`. Return the path, section count, and file size from the JSON.

## Session Summary

1. Run `scripts/generate_session_summary.py` when the user asked for a checkpoint, or before a pause they requested.
2. Use an ISO `--since` for the first checkpoint of work that started earlier. Use `--since last-session` only after the newest matching checkpoint is complete.
3. Default directory: `<project-root>/.codex/sessions/`.
4. Complete the prompts using `references/session-summary-spec.md`. Do not copy a sample project into the file.
5. Return the path plus branch, HEAD, commit, committed-file, and working-tree counts from the JSON.

## Changelog

1. Run `scripts/generate_changelog.py` when the user asked for release notes.
2. Default range: latest tag, else the last 30 days.
3. Return the markdown path and the category counts. Subjects come from commit history.

## Pattern Learner

1. Run `scripts/analyze_patterns.py` when the user asked to learn project style.
2. Default output: `<project-root>/.codex/project-profile.json`.
3. Return naming, structure, and import findings the JSON actually contains.

## Feedback Tracker

1. Run `scripts/track_feedback.py` when the user asked to record a correction.
2. Entries go under `<project-root>/.codex/feedback/`.
3. `$feedback-summary` is `track_feedback.py --aggregate`. Return the trend counts.

## Knowledge Graph

1. Run `scripts/build_knowledge_graph.py` when the user asked for a dependency map.
2. Default output: `<project-root>/.codex/knowledge-graph.json`.
3. `code_index` is the structural source for modules and imports. `codebase_index` is the richer symbol and search source. Do not swap them.

## Knowledge Index

1. Run `scripts/build_knowledge_index.py --project-root <path>` for `$knowledge` or an explicit index request. Do not build it as a side effect of an edit.
2. Default directory: `<project-root>/.codex/knowledge/`.
3. Return `index_path`, `graph_path`, `codebase_index_path`, `coverage`, and `warnings`.
4. For a large tree, pass `--max-files`, `--max-total-bytes`, and `--max-file-bytes`, and report truncation.
5. `--query "<terms>" --top-k <n>` returns ranked local hits. Quote those hits.

## Memory Status

1. Run `scripts/memory_status.py --project-root <path>` when the user asks whether memory is fresh, or before a handoff or deploy they requested.
2. `--strict` is for a CI gate that must fail on warnings. `--require-standalone-graph` when `.codex/knowledge-graph.json` must exist.
3. `fail` blocks automation. `warn` is usable if you disclose it.
4. Return `policy`, artifact paths, staleness, coherence, warnings, and failures.

## Genome

1. Run `scripts/generate_genome.py` when the user asked for a project map.
2. Default output: `<project-root>/.codex/context/genome.md` and optional module files.
3. `--depth shallow|full` only when the user named a depth. `--force` does not change generation. Every run rewrites `genome.md`.

## Chaining

Do not chain these scripts. Run the one the user asked for. Write-back rows in `unified-memory-architecture.md` fire only when that row's trigger happened.
