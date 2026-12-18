# Pillar 1: Golden Ratio, Proportional Grids & 8pt Fibonacci Spatial System

Use mathematical proportion instead of default 50/50 splits and arbitrary padding guesses.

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
