---
name: codex-frontend-implementation
description: Use when implementing a web UI in React, Next.js, Tailwind, CSS, or GSAP, including landing, pricing, and checkout pages.
load_priority: on-demand
version: "19.1.1"
---

## TL;DR

Implement the selected brief. Match incumbent tokens. Keep design exploration in `codex-frontend-design`; establish a distinctive, product-fit direction first, then carry it through without a second art direction. Load one stack recipe and one pillar only when this change needs them.

## Path

- **Patch.** Contrast, focus, copy, spacing, or one state on an existing control. Read the component and its callers. Change that token or state. Do not load `starters/design-system.css`, a pillar, or `references/craft-recipes.md`. Do not restyle neighbors.
- **Surface.** A new page or component, or a restyle that has a brief. Load `references/accessibility-rules.md` and the one stack file the repo actually uses: `references/react-tailwind-shadcn.md`, `references/nextjs-app-router.md`, or `references/css-architecture.md`. Also load `references/nextjs-patterns.md` only for caching, rendering modes, or an App Router migration. Load one pillar from `../codex-frontend-design/references/` for the decision you are implementing: `golden-ratio-grids.md`, `typography-harmonic-scales.md`, `anti-slop-borders-motion.md`, `rounding-visual-balance.md`.
- **Named effect.** Load `references/craft-recipes.md` only for the one effect the brief names, such as a directional underline, state-driven shape morph, or `@container` golden split.
- **Motion scene.** Also load `references/gsap-mastery.md`. Follow the UX contract. Its API samples are not design defaults.
- **Structure move.** Read `references/frontend-rules.md` before moving or extracting files. A visual task does not justify a repository-wide rewrite.

## Rules

- Product facts, contrast, target size, and focus beat anti-slop and wow recipes.
- Preserve working routes, API and auth boundaries, and successful tasks. Inspect affected consumers before changing a shared component, and recheck them after.
- A narrow fix needs no redesign rationale. For a material existing-product change, use the audit decision KEEP / REFINE / RECOMPOSE / REBUILD and fix the evidenced cause.
- For a substantial layout change, follow the layout contract: keep the named task, content order, navigation, and control behavior. Use `minmax(0, 1fr)` and `min-width: 0` on flex and grid children. Do not set a fixed height on variable text. Keep intentional overflow inside the table or media region that needs it.
- Adapt layout cleanly across Mobile (`Compact < 600px`, thumb-zone dock with `svh`/`dvh` + `env(safe-area-inset-bottom)`, `>= 44px` hit targets) and Desktop (`>= 840px`, `1.618fr / 1fr` or list-detail). Use CSS logical properties (`padding-inline`, `margin-block`, `inset-inline`) for RTL readiness and container queries (`@container`) where component width varies independently of viewport width.
- Separate **spatial** transitions (interruptible Expo-Out or `linear()` spring on position/shape) from **effects** transitions (monotonic opacity/color/tint with zero overshoot), and honor `prefers-reduced-motion` with a content-equivalent designed still frame (`opacity: 1; transform: none;`).
- Verify platform API truth against the codebase's actual installed packages/versions before writing code; never invent symbols or port Jetpack Compose / Flutter APIs onto incompatible stacks.
- An 8% hairline is a decorative divider. An input edge and a focus ring need about 3:1 against the adjacent surface. Body text needs about 4.5:1. Example: a faint checkout total uses the existing `--fg` token, not a lower opacity.
- Implement loading, empty, error, success, and disabled when the product has those states. Do not leave a visible control inert, and do not swap a working integration for silent demo data. If a prototype must mock a service, label the mock and say end-to-end behavior is unverified.
- When an asset is part of the change, keep controls and copy semantic, implement the stated crop, and review it at the rendered size.
- Run the project's focused tests for the behavior you changed. After a substantial UI change, run `$visual-gate` and inspect the captured render. Record checks you actually ran.

## Example

Checkout total is `oklch(0.78 0.02 85)` on a white card, and Pay has `outline: none`. Patch: set the total to the existing `--fg` and add `:focus-visible { outline: 2px solid var(--focus-ring); outline-offset: 2px; }`. Leave the card radius and grid alone. Verify Tab order on the 390px view of that state. Do not add Fraunces, a phi grid, or a new `DESIGN.md`.
