# Pillar 1: Golden Ratio, Proportional Grids & 8pt Fibonacci Spatial System

Use mathematical proportion instead of default 50/50 splits and arbitrary padding guesses.

## Skip this pillar when

Open this file only while choosing a new layout. A contrast, focus, or copy fix does not need it.

- A form, data table, settings page, or checkout summary stays on the product's existing grid or a single column. Do not convert it to `minmax(0, 1.618fr) minmax(0, 1fr)`, and do not add `--space-26` (`104px`) section padding.
- Two or three items with the same role, such as plan tiers, may be `1fr 1fr` or `1fr 1fr 1fr`. Use `7:5` or a Phi split only when one region is actually primary.
- `38%–62%` negative space is for an editorial or landing band. A workbench uses the dense band (`24–40px`).
- Long labels still need `minmax(0, 1fr)`. Proportion is not a reason to overflow, clip, or set body text below `16px`.

## 1. Golden Ratio & Proportional Composition
- **Golden Ratio / Divine Proportion (`φ ≈ 1.618`, `61.8% / 38.2%`):** Partition primary hero/content layouts asymmetrically (`minmax(0, 1.618fr) minmax(0, 1fr)`) so the eye immediately distinguishes focal content from supporting context.
- **Golden Rectangle (`1 : 1.618`) & Pixel-Even Aspect Ratio (`16 / 10`):** Frame hero media, feature cards, and editorial embeds in `aspect-ratio: 1.618 / 1` or pixel-even `aspect-ratio: 16 / 10` (avoid awkward arbitrary card heights).
- **Golden / Fibonacci Spiral Visual Flow:** Place the primary headline and primary CTA along the entry sweep, leading naturally into the focal visual proof/demo at the spiral's focal point instead of scattering competing badges.
- **Phi Grid (`1 : 0.618 : 1` → `38.2% / 23.6% / 38.2%`):** Refined alternative to rule-of-thirds for editorial split headers, showcase triads, and comparison canvases (`grid-template-columns: minmax(0, 1fr) minmax(0, 0.618fr) minmax(0, 1fr)`).
- **Asymmetrical Balance (`62/38`, `7:5`, `8:4`):** Default to intentional asymmetry over symmetric `50/50` boxes unless comparing two genuinely equal alternatives.

## 2. Structural Grid Systems
- **Modular / Compound Grid:** Combine vertical column tracks (`12-col`, `7:5`, or Phi) with explicit horizontal rhythm bands so text, imagery, and tables lock onto shared baselines.
- **Swiss Grid:** Minimalist architectural grid anchored by strict alignment, high typographic contrast, exposed hairline dividers, and generous negative space.
- **Content-Safe Intrinsic Sizing:** Always wrap fluid tracks in `minmax(0, ...)` and set `min-width: 0` on flex/grid children so long labels never cause horizontal overflow across `320px–2560px`.

## 3. 8-Point Grid + Rounded Fibonacci Spacing Scale
Combine the technical **8pt Grid** (`8, 16, 24, 32, 48...`) with **Fibonacci Sequence** progression (`1, 2, 3, 5, 8, 13, 21, 34, 55, 89...`) rounded to clean 8pt multiples:

| Token | Value | Fibonacci Origin | Primary Role |
| --- | --- | --- | --- |
| `--space-2` | `8px` (`0.5rem`) | Fib `8` | Tight inline icon/label gap |
| `--space-4` | `16px` (`1rem`) | Fib `13 → 16` | Control padding, compact list rhythm |
| `--space-6` | `24px` (`1.5rem`) | Fib `21 → 24` | Card padding, component group gap |
| `--space-10` | `40px` (`2.5rem`) | Fib `34 → 40` | Grid column gap, sub-section break |
| `--space-16` | `64px` (`4rem`) | Fib `55 → 64` | Major band separation |
| `--space-26` | `104px` (`6.5rem`) | Fib `89 → 104` | Hero / editorial section breathing room |

## 4. Negative Space & Safe Viewport Proportions
- **Negative Space / Whitespace Ratio (`38%–62%`):** Reserve `38%–62%` of editorial/landing viewports as intentional breathing room; tighten smoothly for dense operational workbenches without cramming unrelated controls.
- **Viewport Proportion (`svh` / `dvh` / `vw`):** Use `min-height: min(88svh, 860px)` rather than rigid `height: 100vh` so tall copy or 200% zoom never clips.

---

## 5. Desktop vs. Mobile Golden Ratio Proportion Matrix

Golden proportion (`φ = 1.618`, `61.8% / 38.2%`) applies across BOTH **Desktop (Horizontal X-Axis)** and **Mobile (Vertical Y-Axis & Thumb Ergonomics)**—never force desktop side-by-side splits onto a narrow screen, and never stretch a single mobile column across an ultrawide desktop.

### 5.1 Window Size Classes & Spatial Allocation

| Window Class | Width Range | Primary Axis | Golden Partitioning & Navigation |
| --- | --- | --- | --- |
| **Compact (Mobile Portrait)** | `< 600px` (`320px–430px`) | **Vertical Y-Axis** | Upper `61.8%` visual & reading zone + Lower `38.2%` thumb-arc primary CTA / bottom nav dock |
| **Medium (Tablet / Foldable)** | `600px–839px` | **Balanced / Centered** | Nav rail (`72–88px`) + `minmax(0, 1fr)` comfortable column (`max-width: 68ch–720px`) or 2 equal/supporting panes |
| **Expanded (Desktop Laptop)** | `840px–1199px` | **Horizontal X-Axis** | `minmax(0, 1.618fr) minmax(0, 1fr)` (`61.8% / 38.2%`), `7:5`, or List-Detail (`38.2%` list + `61.8%` detail) |
| **Large (Standard Desktop)** | `1200px–1599px` | **Horizontal X-Axis** | `61.8% / 38.2%`, Phi Triad (`38.2% / 23.6% / 38.2%`), or persistent rail + main + supporting `38.2%` inspector |
| **Extra-Large (Wide Display)** | `>= 1600px` (`1920–2560px`) | **Capped Multi-Pane** | Lock primary reading measure (`<= 70ch`) and container `max-width` (`1280px–1440px`); expand side proof/context panes instead of stretching lines |

### 5.2 Mobile Vertical Golden Ratio (`61.8%` Comprehension / `38.2%` Thumb Arc)

On mobile (`390×844` `svh`), horizontal columns collapse cleanly to `minmax(0, 1fr)`, so proportion shifts to vertical rhythm and one-handed reachability:

- **Upper `61.8%` (~520px of an 844px screen) — Visual & Decision Anchor:** Headline, core claim/status, and focal media. Place the highest-priority optical anchor at ~`38.2%` down from the top safe edge.
- **Lower `38.2%` (~320px) — Natural Thumb Arc & Primary Action Zone:** Keep primary CTAs, bottom navigation bars, action sheets, and primary filter toggles inside the natural thumb sweep, always padded by `env(safe-area-inset-bottom)`.
- **Mobile Media & Peek Ratios:** Use portrait Golden Rectangle (`aspect-ratio: 1 / 1.618`) or `aspect-ratio: 4 / 5` / `3 / 4` on mobile feature cards so the next section peeks cleanly into the fold (avoid rigid `100vh` traps). On horizontal list cards, pair a `38.2%` media thumb (`1 / 1` or `16 / 10`) with `61.8%` copy (`minmax(0, 1fr) minmax(0, 1.618fr)`).
- **Mobile Ergonomics Override:** Touch targets MUST stay `>= 44×44px` (`48×48dp` Material baseline) with `>= 8px` separation between interactive targets, and body copy stays `>= 16px` (`1rem`), overriding any mathematical reduction.

### 5.3 Mobile-to-Desktop Fibonacci Spacing Step-Down

Scale spatial gaps by one rounded Fibonacci step between Compact mobile and Expanded+ desktop (`~1 : 1.5–1.618`):

| Spatial Role | Mobile (`< 600px`) | Medium (`600–839px`) | Desktop (`>= 840px`) | Ratio Shift |
| --- | --- | --- | --- | --- |
| **Page Inline Safe Margin** | `16px` (`--space-4`) | `24px` (`--space-6`) | `32px–40px` (`--space-8`/`10`) | `16 → 24` (`1 : 1.5`) |
| **Card / Panel Padding** | `16px` (`--space-4`) | `20px–24px` (`--space-6`) | `24px` (`--space-6`) | `16 → 24` (`1 : 1.5`) |
| **Grid Track Gap** | `16px` (`--space-4`) | `24px` (`--space-6`) | `24px–40px` (`--space-6`/`10`) | `16 → 24/40` |
| **Major Section Band** | `40px–64px` (`--space-10`/`16`) | `64px` (`--space-16`) | `64px–104px` (`--space-16`/`26`) | `64 → 104` (`~1.625×`) |

### 5.4 Component-Intrinsic Golden Adaptation (`@container`)

Prefer container queries so reusable cards and split panels switch smoothly between compact vertical stacks and `61.8% / 38.2%` golden splits regardless of sidebar width:

```css
.golden-card-host {
  container-type: inline-size;
}
.golden-card {
  display: grid;
  grid-template-columns: minmax(0, 1fr);
  gap: var(--space-4);
}
@container (min-width: 420px) {
  .golden-card {
    grid-template-columns: minmax(0, 1.618fr) minmax(0, 1fr);
    gap: var(--space-6);
    align-items: center;
  }
}
```
