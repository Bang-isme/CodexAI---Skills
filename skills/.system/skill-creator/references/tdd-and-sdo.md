# TDD-for-Skills & SDO Trigger-Only Authoring Rules

## 1. RED-GREEN-REFACTOR for Skills
Treat every new or upgraded skill like production code:
- **RED (Baseline Failure):** Identify the exact recurring failure mode or rationalization an agent makes without the skill (e.g., jumping into code without grepping callers, bloated 3-card UI slop, skipping full-suite verification).
- **GREEN (Minimal Skill):** Write the leanest rule, concrete checklist, and rationalization counter-table that eliminates the failure.
- **REFACTOR (Bulletproof & Trim):** Close loopholes without bloating word count. Push deep reference tables and examples into `references/` so `SKILL.md` stays crisp.

## 2. Match the Form to the Failure
- **Discipline / anti-rationalization failure** → short Iron Law + `<HARD-GATE>` + Red-Flags table.
- **Sequencing / workflow failure** → numbered phase checklist with concrete stop conditions.
- **Craft / reference knowledge** → brief routing rules in `SKILL.md` + focused `references/*.md` files loaded on demand.

## 3. SDO (Skill Discovery Optimization) Description Rule
Frontmatter `description:` controls automatic triggering across hosts:
- MUST start with `Use ` (e.g., `Use when ...`).
- MUST stay **`<= 220` characters** (enforced by `check_pack_health.py`).
- Describe **WHEN** to trigger (symptoms, artifacts, user intent) — do **NOT** summarize the entire internal workflow inside `description`, which causes agents to shortcut and skip reading `SKILL.md`.

## 4. Compaction-Safety Ceiling (`< 20,000` Bytes)
Every `SKILL.md` MUST stay strictly **under `20,000` bytes** (and always-on `codex-master-instructions/SKILL.md` should stay **under `500` words**) so host context compaction never truncates core rules. Move detailed templates, formulas, and rubrics into `references/`.
