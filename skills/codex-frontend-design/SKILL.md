---
name: codex-frontend-design
description: Use when building, redesigning, or cleaning a web UI such as landing, pricing, checkout, phone layout, faint text, focus, or accessibility.
load_priority: on-demand
version: "19.1.1"
---

## TL;DR

Use the smallest path. A patch does not open the blueprint or a craft pillar. One new surface uses a short 7-point brief and at most two references. Several routes that must work together use `prototype`. Use `studio` only when the user asks for alternatives or a new brand. An approved design goes straight to implementation.

Aliases: `/codex-frontend`, `$codex-frontend`, `$design`, `$ux`, `$direction`, `$refine`.

## Paths

| Path | Use when | Open | Leave closed |
| --- | --- | --- | --- |
| Patch | Contrast, focus, copy, spacing, or one state on an existing control | The component and nearby consumers | Blueprint, pillars, `.codex/design/` |
| Fast | One new page or component, or a restyle of one surface | `references/design-brief-template.md` plus the one surface file that matches | Every other surface file |
| Prototype | Multiple routes, onboarding, or a checkout flow | `references/prototype-pipeline.md` | A second visual thesis |
| Studio | Options, `$direction`, or a new identity | Three directions, then the selected path | Near-duplicate palettes |
| Broad audit | A broad improvement of an existing product, or an explicit product-wide redesign | `references/existing-product-audit.md` | A repo-wide audit for a page-local request |

Do not demand a spec or a design dossier for a patch or a small edit. Ask only for a missing fact that would change a consequential decision.

## Patch example

The checkout total is faint and Pay has no focus ring. Keep the layout. Set the total to the existing text color so body text is at least 4.5:1, and add a `:focus-visible` ring of 2px at about 3:1 against the adjacent surface. Check that Tab still reaches Pay on the phone layout. Do not switch the page to a Phi grid, add 104px of hero padding, or use an 8% hairline as the input border. An 8% hairline is not a focus ring.

## Fast path

1. Fill the 7-point brief in a few lines. Name the audience, the task, one composition thesis, type and color, one signature move or "none", the states this surface actually has, and two clichés you will not copy.
2. Inspect the target, incumbent components, and product facts. Compare two layouts only when the structure is new. Load `references/landing-page-anatomy.md` for a landing page, `references/pricing-architecture.md` for pricing, or `references/motion.md` for a scroll narrative before choosing GSAP. Skip that load when the page is none of those.
3. Implement with `codex-frontend-implementation` and real content and states.
4. Run `$visual-gate` for a substantial UI change. Missing review is `DEGRADED`.

When a choice has a real tradeoff, leave one or two sentences in the handoff.

For an existing transactional page, first trace the primary action with keyboard only. Preserve form names, selectors, validation and totals. Check with long localized content at 320px and 200% zoom, errors announced next to the field, visible focus after dynamic changes, and reduced motion. Re-run the transaction after styling, including an invalid submission and a corrected one. A static screenshot cannot verify this.

## Prototype and studio

Follow `references/prototype-pipeline.md` in order for prototype scope. The main flow must work, important states need a treatment, and each required route, state, and viewport needs reviewed captures. Missing screenshots are `DEGRADED`, not approved.

Studio asks at most two questions the repo cannot answer, shows three directions with a product-fit tradeoff, then builds the selected one.

## What overrides a craft pillar

Product facts, the task, accessibility, and the incumbent system win. Load only the pillar you are deciding, and do not invent a second spacing or radius scale:

- `references/golden-ratio-grids.md` (desktop X-axis `1.618fr / 1fr` splits + mobile Y-axis `61.8%` visual / `38.2%` thumb-arc proportions & window classes)
- `references/typography-harmonic-scales.md` (mobile `1.250` to desktop `1.414–1.618` dual-ratio `clamp()` type + variable axes)
- `references/anti-slop-borders-motion.md` (OKLCH hairlines, dual-channel spatial vs effects motion, 4-level feedback escalation)
- `references/rounding-visual-balance.md` (concentric radii, optical alignment, state-driven shape morphing)

For expressive design decisions, semantic color roles, creative structural archetypes, or cross-platform support truth (Web, Jetpack Compose, Flutter, React Native, SwiftUI, Wear OS), load `references/expressive-design-system.md` on demand and run the 5-question governing test before adding treatment.

A form, table, or checkout stays on the dense grid. A golden section (`1.618`) and a 104px band are for unequal editorial regions, not for every page. Equal columns are right when the items have the same role, such as three priced tiers. On mobile (`< 600px`), collapse columns cleanly and apply proportion vertically: visual anchor in the upper `61.8%`, primary actions inside the lower `38.2%` thumb zone with `>= 44×44px` hit targets.

For a content-led page, a narrative spine is the user question, the proof, the decision, and the next action. A utility-heavy screen maps the task, the state, and the feedback. Keep that map in the existing UX contract, not a separate storyboard. When the user asks for scroll narrative, define the purpose and the reduced-motion fallback before choosing GSAP. Keep ordinary document flow when scroll adds no meaning.

One signature move needs an expected user benefit. Drop a gradient, glass panel, or custom cursor that has no job. Open `references/imagery.md` only when a new asset would materially help. For a structural change, separate what must hold from what is safe to explore, prove it on one real route, then touch shared consumers (`references/layout-decision-framework.md`, `references/layout-adaptation.md`). Open those two files only for that structural change.
