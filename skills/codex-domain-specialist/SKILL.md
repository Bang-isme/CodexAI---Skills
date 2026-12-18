---
name: codex-domain-specialist
description: Use when frontend, backend, mobile, data, DevOps, or security work needs domain routing and at most four focused references.
load_priority: on-demand
version: "19.1.0"
---

## TL;DR
Detect the primary domain, load at most 4 references, and stay inside that domain. Do not open `references/INDEX.md` when the compact table already names the domain. Frontend UI goes to `codex-frontend-implementation`. Do not announce this skill at start. Quality gates are loaded by the gate skills, not here.

# Domain Specialist

## Activation
- Domain-specific file edits or explicit `$codex-domain-specialist`.
- Check `.codex/profile.json` first. Open `references/project-profile-spec.md` only when creating or validating a profile. If the profile is missing, use the compact table below. Open `references/INDEX.md` only for an ambiguous domain, a combo, or a starter.

## Load budget
1. Max 4 references on the first pass. Declare `Loading:` and `Skipping:`. Four is the ceiling, not the goal. A one-file change usually needs one.
2. Frontend/UI/React/Next/CSS/GSAP: load `codex-frontend-implementation`, not local frontend catalogs.
3. `references/output-quality-gates.md` is owned by `codex-execution-quality-gate` / `codex-visual-quality-gate`. Do not bulk-load it here.
4. If the compact table names one domain, use the examples below and do not open `references/INDEX.md`. Open the index when the domain is ambiguous, two domains combine, or you need a starter.

## Routing
Use the compact table for one obvious domain. Open `references/INDEX.md` for signal maps, combos, and starters only when this table is not enough. Compact detection:

| Signal | Domain |
| --- | --- |
| `.tsx` / components / styling | Frontend → implementation skill |
| `routes/`, `services/`, `api/` | Backend API |
| schema, migration, query | Database |
| auth, secrets, attack surface | Security |
| Docker, CI/CD, deploy | DevOps |
| prompt, RAG, embeddings | AI/LLM |

## Examples

- Checkout Pay has no focus ring. This skill does not style it. `Loading:` `codex-frontend-design`. `Skipping:` `security-rules.md`, `backend-rules.md`, `INDEX.md`.
- Add idempotency to `POST /refunds` with no schema change. `Loading:` `references/backend-rules.md`, `references/api-design-rules.md`. `Skipping:` `database-rules.md`, `monorepo-patterns.md`, `ai-llm-patterns.md`.
- A migration adds a partial index. `Loading:` `references/database-rules.md`, `references/data-migration.md`. `Skipping:` `architecture-rules.md`.
- An upload route accepts a user file. `Loading:` `references/file-upload.md`, `references/security-rules.md`. Name the trust boundary. `Skipping:` `web-security-deep.md` unless the issue is XSS, CSRF, or SSRF.

## Scope-fit enforcement
Prefer the smallest change that satisfies the task, tests, and existing project patterns.
Do not add a new dependency, service, worker, cache, queue, design system, or abstraction unless repo evidence shows the simpler path fails.
If adding complexity, state: `Why simpler option fails`, `What this complexity buys`, and `How we will verify it`.

## Tool-Aware Routing Overlay
Use this overlay after domain detection. It does not replace the compact table. Open `references/INDEX.md` only when that table is not enough.

### Tool selection matrix
| Task Signal | Tool Action | Evidence To Record |
| --- | --- | --- |
| Unknown repo structure | Targeted `rg` and focused reads | Files inspected and why they matter |
| Helper script involved | Run `--help` first | CLI contract and limits |
| Auth, secrets, upload, deploy | Apply the Security overlay | Attacker-controlled input and closest control |

Rules:
1. Record explicit tool evidence when it affects the decision.
2. Pick the smallest tool that proves the routing decision.
3. Tool usage does not require full compliance unless the task or repo evidence calls for it.

### Security overlay
Apply when attacker-controlled input, secrets, auth, public APIs, uploads, or trust boundaries change. Name the closest existing control and choose proportional defenses.

### Implementation ticket trigger
Create tickets when more than one AC, domain, or phase is involved. Include `TICKET-###`, owner, linked AC, likely files, dependencies, security notes, and a validation check.

## Operating rules
Never bulk-load all references. Keep solutions project-specific. Frontend craft patterns live in `codex-frontend-implementation/references/craft-recipes.md`.
