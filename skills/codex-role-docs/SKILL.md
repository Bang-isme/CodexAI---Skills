---
name: codex-role-docs
description: Use for role-scoped FE/BE/DevOps/Admin/QA project docs under .codex/project-docs to preserve micro-context across long projects.
load_priority: on-demand
---

## TL;DR
Initialize the brief by default. Update the one role doc this change affects. Do not treat missing docs as a completion blocker unless the user said they are mandatory.

# Role Docs

Role docs are Tier 4 in `../codex-project-memory/references/unified-memory-architecture.md`. Read the active role only. Tier 3 `SPEC.md`, `DESIGN.md`, and `.codex/decisions/` win over these notes.

Use this skill for `$init-docs`, `$check-docs`, `$role-docs`, or a behavior change that must survive the session in FE, BE, DevOps, Admin, or QA docs. Prose guides belong to `codex-document-writer`.

## Commands
Run `--help` first. Paths are under this skill's `scripts/`.

- Default init (brief + ADR template): `init_role_docs.py --project-root <path>`
- Presets: `--roles fullstack` (FE, BE, DevOps, QA) or `--roles mvp` (FE, BE, QA)
- Selected: `--roles frontend,qa`
- `--roles all` only when the user asked for every role
- Update one doc: `update_role_docs.py --project-root <path> --role <role> --doc <doc-id> --summary <text> --files <csv> --decision <text> --contract <text> --verification <text> --stage "<stage>" --population populated`
- Impact: `check_role_docs.py --project-root <path> --changed-files <csv>`
- Index, only after docs changed: `build_role_docs_index.py --project-root <path>`

Pass `--decision`, `--contract`, and `--verification` only when this change has that fact. A changed `SILC-###` seam goes in `--contract`.

## Who owns what

`--role` is `frontend`, `backend`, `devops`, `admin`, or `qa`. Presets `fullstack` and `mvp` are init-only.

| `--role` | Docs | Usual owner |
| --- | --- | --- |
| `frontend` | `frontend/FE-*` | `frontend-specialist` |
| `backend` | `backend/BE-*` | `backend-specialist` |
| `devops` | `devops/DO-*` | `devops-engineer` |
| `admin` | `admin/AD-*` | `planner` |
| `qa` | `qa/QA-*` | `test-engineer` |

Auth and permission notes go on the backend or admin doc that already covers them. There is no `--role security`. `PROJECT-BRIEF.md` and the ADR template come from init, not from `--role`.

## Update
1. Check `.codex/project-docs/` before writing.
2. Run `$init-docs` only for setup or an explicit docs request. Omit `--roles` unless the user named roles.
3. After code changes, run `$check-docs` or map the changed paths to one doc.
4. Append the decision, source files, constraint, and the command that verified it. Leave untouched sections alone.
5. Do not fill an unpopulated stub with guessed architecture. List the stub and stop.
6. Missing docs do not block completion unless the user made docs mandatory.

Templates live in `templates/`. Copy a template only while initializing a doc that does not exist yet.

## Reply
The path written and one sentence of what changed, or `no role-doc change`. Include `check_role_docs.py` status when you ran it.
