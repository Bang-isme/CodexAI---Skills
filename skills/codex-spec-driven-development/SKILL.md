---
name: codex-spec-driven-development
description: Use for prototype, MVP, fullstack feature, from-scratch feature, or multi-domain work that needs a SPEC.md with SDLC + SILC contracts before planning or implementation. Do not use for tiny one-file edits.
load_priority: on-demand
---

## TL;DR
Write `.codex/specs/<slug>/SPEC.md` before implementing a prototype, MVP, fullstack feature, or any change that crosses frontend and backend or data. Do not write one for a bugfix, a CSS tweak, a config edit, or a single-module change with a clear function. `$spec` and `$prototype` activate this skill.

## Default

1. Run `init_spec.py` with the project root and a title.
2. Replace the generated placeholders with the requirements, the seams this feature actually crosses, and the checks that prove them.
3. Plan from that file, then implement.
4. Run `check_spec.py` with the files that changed.

A spec is a Tier 3 contract. Load only the active slug. Keep it under `.codex/specs/`.

Every spec still contains: requirements and non-goals, acceptance criteria (`AC-001`, ...), security criteria (`SEC-001`, ...) where there is a real threat, implementation tickets (`TICKET-001`, ...) that name files and a validation command, and a traceability table from changed files to those ids. The machine shape is `references/spec.schema.json`.

Add a System Integration Contract (`SILC-001`, `SILC-002`, ...) only for a seam the feature crosses:

- FE to BE: method, route, request, response DTO, status codes, and the error envelope (`code`, `message`, `fieldErrors`).
- BE to data or runtime: schema, constraints, transaction or idempotency boundary, and the env vars the seam needs.
- UI state to async result: how `loading`, `empty`, `error`, `success`, and `retry` map onto that contract.

Do not invent a second seam to fill the template. Order implementation Contract, then Producer, then Consumer, and verify the seam before the next slice.

## Deep

Use the closed loop when the user asked for a prototype, MVP, fullstack app, or a from-scratch multi-domain build:

1. Preflight with `$hook`: domains, `.codex/profile.json`, genome, and role docs if they already exist. Do not scaffold a memory tree for a spec that only needs a folder.
2. Lock `AC-###`, the real `SILC-###` seams, and `SEC-###` in `SPEC.md` before feature code.
3. `$plan` in dependency order: schema or contract, backend API, frontend, end-to-end seam check.
4. Implement each slice with `$tdd`, or with `$sdd` when the tasks do not share files. Verify the producer before wiring the consumer.
5. Update traceability, then `$check-full`. Update a role doc only when that role's contract changed.

Do not start this loop for a tiny one-file edit. The description of this skill is the skip rule.

## Commands

```bash
python "<SKILLS_ROOT>/codex-spec-driven-development/scripts/init_spec.py" --project-root <path> --title "<title>"
python "<SKILLS_ROOT>/codex-spec-driven-development/scripts/check_spec.py" --project-root <path> --changed-files <csv>
```

Run `--help` before the first call. Treat both scripts as black boxes unless you are changing them.

## Output contract

- `init_spec.py` returns JSON with `status`, `spec_path`, and `slug`.
- `check_spec.py` returns JSON with `schema_version`, `overall`, `matched_specs`, `matched_acceptance_criteria`, `matched_silc_contracts`, `matched_implementation_tickets`, `unmapped_files`, and `suggested_actions`.

`overall: pass` means the changed files map to criteria. It does not mean the tests passed. Run the validation commands named in the tickets for that claim.

## Reference

`references/spec.schema.json` — required headings, `SILC-001` subfields, and ticket shape. Do not add a heading the schema does not require.
