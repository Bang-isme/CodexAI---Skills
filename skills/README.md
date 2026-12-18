# CodexAI Skill Pack - Technical Internals

> Runtime-focused reference for the `skills/` directory. For the public overview, see [../README.md](../README.md).

## Current State

| Surface | Location or behavior |
| --- | --- |
| Version | `19.1.0` |
| Codex plugin and marketplace | `../.codex-plugin/plugin.json`, `../.agents/plugins/marketplace.json` |
| Claude Code plugin and marketplace | `../.claude-plugin/plugin.json`, `../.claude-plugin/marketplace.json`, `../hooks/hooks.json` |
| Cursor plugin and marketplace | `../.cursor-plugin/plugin.json`, `../.cursor-plugin/marketplace.json` |
| Local host installers and validators | `.system/scripts/install.py`, `.system/scripts/validate_*_plugin.py` |
| Antigravity | `../antigravity/` package candidate; verify against the installed host before relying on native behavior |
| Responsive UI evidence | `codex-visual-quality-gate` capture helper and manifest validator |

18.1.0 adds repository marketplace manifests for Claude Code and Cursor, checks Cursor packaging in local gates, and makes the default installer require a host while installing only at user scope. The role-doc initializer creates only the project brief and ADR template unless selected roles are requested. See [the install guide](../docs/INSTALL.md) for the short customer path and host-specific support limits. The host doctor checks installed wiring; it does not review rendered UI.

---

## Runtime Flow (7-Stage SDLC + SILC Closed-Loop Pipeline)

```text
User Request
  -> Pack Health (when install/sync/runtime metadata is in doubt)
  -> Stage 1: Runtime Hook + 4-Tier Project Memory Read (L0 State -> L1 Genome/Index -> L2 Specs/DESIGN.md/ADRs -> L3 Role Docs)
  -> Stage 2: Intent Context Analyzer + Logical Decision Layer (when multiple paths or hidden tradeoffs exist)
  -> Stage 3: Normative Contract Lock ($spec for AC-### + SILC-### integration seams, /codex-frontend for 7-Point Design Blueprint)
  -> Stage 4: Plan Writer (dependency-ordered slices: Schema/Contract -> Producer -> Consumer -> E2E Seam Verification)
  -> Stage 5: Workflow Autopilot + TDD + SILC Seam Implementation (with Git Worktrees / Subagent Execution / 4-Phase Debugging)
  -> Stage 6: Execution & Visual Quality Gates (auto_gate.py, visual_quality_gate.py, check_spec.py, output_guard.py, editorial_review.py)
  -> Stage 7: Deterministic Memory Write-Back (Decision Logger, Role Docs, Knowledge Index, Session Summary, Git Autopilot)
```

### Output Quality Path

```text
Reasoning Rigor
  -> Output Guard
  -> Editorial Review
  -> Run Gate (strict by default for plan/review/handoff)
  -> Quality Trend logging
```

---

## Skill Inventory

### Core Pipeline

| Skill | Role |
| --- | --- |
| `codex-master-instructions` | Global completion rules, evidence policy, failure circuit breaker |
| `codex-intent-context-analyzer` | Parse request into structured intent JSON |
| `codex-context-engine` | Generate/load `.codex/context/genome.md` |
| `codex-plan-writer` | Create verifiable task plans |
| `codex-workflow-autopilot` | Route work into build/fix/debug/review/docs/deploy/teach flows |
| `codex-runtime-hook` | Detect project domains, readiness gaps, suggested agent, and next commands before loading heavy context |
| `codex-logical-decision-layer` | Compare 2-4 options with evidence, cost, risk, reversibility, and verification without leaking hidden chain-of-thought |
| `codex-reasoning-rigor` | Force deliberate, non-generic, evidence-backed reasoning |
| `codex-document-writer` | Professional document, report, memo, guide, and Vietnamese writing structure |
| `codex-role-docs` | Initialize and maintain project-local FE/BE/DevOps/Admin/QA role docs |
| `codex-spec-driven-development` | Spec-first requirements, acceptance criteria, and traceability for prototype/fullstack work |
| `codex-scrum-subagents` | Install project Scrum kits and native `.codex/agents` |

### Knowledge Packs

| Skill | Notes |
| --- | --- |
| `codex-frontend-design` | Fast path for a page/component, prototype flow for multi-screen work, studio directions, `expressive-design-system.md` (5-question governing test, 6 expressive levers, 5 creative archetypes, cross-platform matrix), and mobile+desktop golden proportions |
| `codex-frontend-implementation` | React, Next.js, Tailwind, shadcn, GSAP recipes; dual-channel spatial/effects motion, state shape morphing, `@container` golden cards, and OKLCH `design-system.css` starter |
| `codex-visual-quality-gate` | Route/state responsive capture, mechanical source checks, and `evaluate_design_review_evidence` blocker-overridden review scoring; missing browser or review remains `DEGRADED` |
| `codex-design-md` | DESIGN.md contract authoring, scaffold, lint/diff/export wrapper, and reusable design-system source-of-truth workflow |
| `codex-document-writer` | Report and document templates, sentence-quality rules, reliability tone, Vietnamese style, and formatting guidance |
| `codex-domain-specialist` | Focused references and starters across frontend, backend, data, DevOps, UX, and debugging |
| `codex-security-specialist` | Focused references and starters across network, infrastructure, AppSec, DevSecOps, and compliance |

### Quality, Memory, Delivery, and Discipline

| Skill | Notes |
| --- | --- |
| `codex-execution-quality-gate` | Gate orchestration, security scan, smart tests, output guard, editorial review, quality trends, UX/a11y, and Lighthouse tools |
| `codex-project-memory` | Genome and knowledge-index generation across architecture, API surface, data, security, test coverage, file map, and tacit project knowledge |
| `codex-docs-change-sync` | Code-to-docs impact mapper |
| `codex-role-docs` | 4 scripts for role-doc initialization, updates, indexing, and advisory changed-file coverage checks |
| `codex-git-autopilot` | Commit automation with gate awareness |
| `codex-doc-renderer` | DOCX rendering and verification helpers |
| `codex-test-driven-development` | RED-GREEN-REFACTOR enforcement, Iron Law TDD, testing anti-patterns reference. Aliases: `$tdd`, `$red-green` |
| `codex-systematic-debugging` | 4-phase root cause debugging, defense-in-depth, condition-based waiting, root cause tracing. Aliases: `$root-cause`, `$trace` |
| `codex-subagent-execution` | Fresh subagent per task + 2-stage review (spec compliance -> code quality), prompt templates. Aliases: `$sdd`, `$dispatch` |
| `codex-git-worktrees` | Isolated workspaces with safety verification, auto-setup, clean test baseline. Aliases: `$worktree`, `$isolate` |
| `codex-verification-discipline` | Iron Law "evidence before claims" behavioral constraint. No "should work" without fresh verification. Aliases: `$verify`, `$evidence` |
| `codex-branch-finisher` | Structured 4-option completion workflow (merge, PR, keep, discard) with test gate and worktree cleanup. Aliases: `$finish`, `$finish-branch` |

---

## Execution Quality Gate

### Main Entry Points

| Script | Purpose |
| --- | --- |
| `auto_gate.py` | Single entry point for quick, full, and deploy verification modes |
| `check_pack_health.py` | Pack operational integrity check for manifest, registry, aliases, dot directories, global sync, and markdown encoding |
| `build_release_zip.py` | Clean release archive builder that excludes `.git`, cache, backup, coverage, and pycache artifacts |
| `run_gate.py` | Aggregate lint, test, and deliverable quality into a single gate decision |
| `pre_commit_check.py` | Fast staged-file checks before commit |
| `smart_test_selector.py` | Run only relevant tests for the current change surface |
| `security_scan.py` | Secret, debug, HTTP, and placeholder security checks |
| `install_hooks.py` | Install managed pre-commit enforcement hooks |
| `install_ci_gate.py` | Generate GitHub Actions or GitLab CI quality gate files |
| `output_guard.py` | Detect generic filler and weak evidence |
| `editorial_review.py` | Score decision clarity, grounding, tradeoffs, structure, and tone |
| `quality_trend.py` | Track code-shape, gate pass rate, output score, and editorial score over time |

### Strict Deliverables

These deliverable types auto-enable strict output behavior unless intentionally downgraded with `--advisory-output`:

- `plan`
- `review`
- `handoff`

For those artifacts, the pack now expects both:

1. grounded, reproducible evidence
2. writing that reads like an accountable human engineering artifact

---

## Scrum Subagents

The Scrum kit is no longer just documentation. It is executable infrastructure:

- 10 role briefs in the `.agent` bundle
- 10 native Codex custom agents rendered into `.codex/agents`
- 7 workflows
- 12 shorthand aliases
- 6 artifact templates
- installer, validator, diff, and update flows

Supported native-agent scopes:

- `project`
- `personal`
- `both`

---

## Agent Personas

The agent layer adds scoped personas on top of the normal skill pipeline. Current personas:

- `design-lead` (brief, UX contract, visual direction via `codex-frontend-design`)
- `frontend-specialist`
- `visual-quality-reviewer`
- `backend-specialist`
- `security-auditor`
- `debugger`
- `test-engineer`
- `devops-engineer`
- `planner`
- `scrum-master`

These files live under `skills/.agents/` and are loaded when intent analysis suggests a matching persona.

---

## Role Documentation System

`codex-role-docs` creates `.codex/project-docs/` inside the target project so specialists can keep durable context without loading the whole repository history.

- Frontend docs cover UI/UX, design system, tokens, reusable components, routing, accessibility, and frontend tests.
- Backend docs cover architecture, API contracts, database design, domain model, auth/security, integrations, logging, and backend tests.
- DevOps docs cover environments, CI/CD, deployment, observability, incidents, secrets/config, and rollback.
- Admin docs are documentation-only and split across planner, backend, frontend, and security ownership.
- QA docs cover test strategy, regression map, and end-to-end flows.

`auto_gate.py` runs role-doc checks in full/deploy mode as advisory warnings only.

For exact operating steps, use `.system/OPERATION_RUNBOOK.md`.

---

## Workflow Aliases

Workflow aliases are shorthand entry points that load `skills/.workflows/*.md` before running the richer underlying flow.

| Alias | Workflow File | Equivalent |
| --- | --- | --- |
| `$plan` | `.workflows/plan.md` | `$codex-plan-writer` + BMAD Phase 1-2 |
| `$debug` | `.workflows/debug.md` | `$codex-systematic-debugging` + 4-phase root cause |
| `$create` | `.workflows/create.md` | `workflow-create.md` + TDD |
| `$review` | `.workflows/review.md` | `workflow-review.md` + output-guard + editorial |
| `$deploy` | `.workflows/deploy.md` | `workflow-deploy.md` + full gate |
| `$handoff` | `.workflows/handoff.md` | `workflow-handoff.md` + session summary |

---

## Testing Strategy

### Test runners

The checked-in tests use Python's standard-library `unittest` discovery and Node's built-in test runner. The browser capture fixture is skipped when Playwright and Chromium are unavailable; that skip does not count as browser verification.

```bash
python -m unittest discover -s skills/tests -p "test_*.py"
node --test skills/tests/responsive_capture_stitch.test.mjs skills/tests/responsive_capture_core.test.mjs skills/tests/responsive_capture_browser.test.mjs
```

---

## Maintenance Notes

### When updating docs

Refresh these together:

- `README.md`
- `skills/README.md`
- `docs/huong-dan-vi.md`
- `skills/CHANGELOG.md`
- `skills/VERSION`

### When updating deliverable quality logic

Review these together:

- `codex-reasoning-rigor/SKILL.md`
- `codex-execution-quality-gate/SKILL.md`
- `scripts/output_guard.py`
- `scripts/editorial_review.py`
- `scripts/run_gate.py`
- `scripts/quality_trend.py`
- `skills/tests/test_prompt_router_design_scope.py`
- `skills/tests/test_visual_quality_gate_evidence.py`

---

## Commands Worth Remembering

```bash
python -m unittest discover -s skills/tests -p "test_*.py"
node --test skills/tests/responsive_capture_stitch.test.mjs skills/tests/responsive_capture_core.test.mjs skills/tests/responsive_capture_browser.test.mjs
python skills/codex-execution-quality-gate/scripts/run_gate.py --project-root <repo>
python skills/codex-execution-quality-gate/scripts/output_guard.py --file <deliverable.md>
python skills/codex-execution-quality-gate/scripts/editorial_review.py --file <deliverable.md>
python skills/codex-execution-quality-gate/scripts/quality_trend.py --project-root <repo> --report
python skills/codex-design-md/scripts/design_contract.py scaffold --name <brand-or-product>
python skills/codex-design-md/scripts/design_contract.py lint DESIGN.md
```
