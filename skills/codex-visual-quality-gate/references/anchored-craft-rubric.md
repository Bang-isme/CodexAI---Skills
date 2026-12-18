# Anchored Craft Rubric

This 1–10 scale is an optional secondary note. It never replaces capture evidence, and it never overrides a blocking defect.

## How to score

Scores are integers. Write the concrete gap next to any score below 8.

- `8` means only minor nits remain: a spacing rhythm, a secondary label, or a non-blocking alignment. The primary task, type, and contrast already hold.
- `7` means the surface is below an `8` bar. Name the gap. Do not describe a 7 as almost an 8.
- Never round `7.5` up. A reviewer who is between 7 and 8 records `7`.

## What the score cannot do

A rubric score never overrides blocking clipping, overflow, contrast, or missing-capture defects. Those fail the gate even when a reviewer would have scored the page high. Missing browser evidence stays `DEGRADED`. Do not average blocking defects into a passing score.

Use the score only after the route, state, viewport, and capture key are recorded. A number without that anchor is not a review.

---

## Deterministic Evidence-Weighted Design Review (`evaluate_design_review_evidence`)

When structured evidence across all 8 product-design dimensions is supplied via JSON (`--review-evidence <file.json>` or `evaluate_design_review_evidence()`), `visual_quality_gate.py` calculates a normalized `0–100` summary excluding `na` categories:

| Category | Weight | What Must Be Proven |
| --- | --- | --- |
| `foundations_and_tokens` | `20` | Semantic color/type/shape/spacing tokens in light & dark modes |
| `visual_hierarchy_and_proportion` | `15` | Focal anchor, desktop X-axis & mobile Y-axis golden/task ratios |
| `expressive_and_creative_intent` | `15` | Expressive choices pass the 5-question governing test without noise |
| `interaction_states_and_motion` | `10` | All interactive/loading/empty/error/success states + reduced motion |
| `adaptive_mobile_desktop_layout` | `10` | Reflow across Compact/Medium/Expanded+, landscape, & 200% zoom |
| `accessibility_and_i18n` | `10` | Keyboard focus, WCAG 2.2 AA contrast, ARIA semantics, RTL & diacritics |
| `platform_and_code_correctness` | `10` | Verified library/API versions, CSS logical properties, zero invented APIs |
| `verification_evidence` | `10` | Real test/build commands and inspected capture keys |

- Each entry uses `status` (`pass` = 100%, `partial` = 50%, `fail` = 0%, `na` = excluded) and a concrete `evidence` citation (capture key, `file:line`, contrast measurement, or test command output).
- **Blocker Override Rule:** Any `blocker: true` entry, non-empty `blockers` list, or `fail` in `accessibility_and_i18n` or `adaptive_mobile_desktop_layout` forces `status = "fail"` (`blocker_override: true`) regardless of numeric score.
