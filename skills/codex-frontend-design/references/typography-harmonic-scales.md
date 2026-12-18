# Pillar 2: Modular Typography, Harmonic Scales & Baseline Alignment

Establish effortless visual hierarchy with mathematical type ratios instead of ad-hoc pixel sizes.

## Skip this pillar when

- The product already has a type scale. Reuse it. Do not introduce a second ratio.
- Do not set body text below `1rem` or line-height below `1.5` to land on a ratio step. A `clamp()` minimum must stay readable at 200% zoom.
- Prices, times, and table figures use `tabular-nums` even when the scale is not `1.618`.
- Skip `text-box-trim` and cap-height trimming on Vietnamese and other diacritic-heavy text. The marks sit outside the cap box and get clipped. Use baseline alignment for a mixed pair such as `$49` and `/month` only when the glyphs stay intact.

## 1. Modular Type Scale (`Base × Ratio^n`)
Choose **one** harmonic ratio matching the product's surface job (base body = `16px` / `1rem`):

| Scale Name | Ratio | Steps (`16px` Base) | Best Fit |
| --- | --- | --- | --- |
| **Major Third** | `1.250` | `16 → 20 → 25 → 31.25 → 39px` | Dense SaaS workbenches, dashboards, data apps |
| **Perfect Fourth** | `1.333` | `16 → 21.3 → 28.4 → 37.9 → 50.5px` | Balanced web apps, docs, product marketing |
| **Silver Ratio (`√2`)** | `1.414` | `16 → 22.6 → 32 → 45.2 → 64px` | Minimalist European/Japanese architectural & portfolio layouts |
| **Perfect Fifth** | `1.500` | `16 → 24 → 36 → 54px` | Pixel-even high-contrast alternative to Golden Ratio |
| **Golden Ratio (`φ`)** | `1.618` | `16 → 25.9 → 41.9 → 67.8px` | Editorial, luxury, and display hero statements |

## 2. Fluid Typography with `clamp()`
Smoothly transition from a compact mobile ratio (`1.250`) to an expressive desktop ratio (`1.500` or `1.618`) while keeping `rem` in the preferred expression so browser zoom remains accessible:
```css
:root {
  --text-base: 1rem;
  --text-lg: clamp(1.125rem, 1.05rem + 0.35vw, 1.333rem);
  --text-xl: clamp(1.375rem, 1.2rem + 0.8vw, 1.777rem);
  --text-2xl: clamp(1.75rem, 1.4rem + 1.6vw, 2.369rem);
  --text-3xl: clamp(2.25rem, 1.6rem + 2.8vw, 3.375rem);
  --text-hero: clamp(2.5rem, 1.5rem + 4.2vw, 4.25rem);
}
```
- Pair display scale (`>= 2rem`) with tight leading (`1.05–1.15`) and subtle negative tracking (`-0.02em` to `-0.035em`).
- Keep body copy readable (`1.5–1.65` line-height, `55–72ch` measure) and apply `font-variant-numeric: tabular-nums` to KPIs, prices, timestamps, and table columns.

## 3. Cap-Height & Baseline Alignment
CSS line-boxes include asymmetric half-leading that makes headlines look visually misaligned against adjacent thumbnails, badges, or grid lines. Align text optically by cap-height and baseline:
```css
.trim-cap {
  text-box-trim: trim-both;
  text-box-edge: cap alphabetic;
}
```
- Where `text-box-trim` is unavailable (and on Vietnamese or diacritic-heavy scripts), apply baseline flex alignment (`align-items: baseline`) for mixed-size inline pairs (e.g., `$49` + `/month`) and optically trim hero top margins so top edges align with adjacent media.

---

## 4. Mobile-to-Desktop Dual-Ratio Role Mapping

Compact screens collapse multi-column space, so oversized `1.618` desktop jumps push headlines off the fold. Interpolate smoothly via `clamp()` from a disciplined **Mobile Compact Ratio (`1.200–1.250`)** to an expressive **Desktop Harmonic Ratio (`1.333–1.618`)**:

| Semantic Role | Mobile (`320–599px`, Ratio `1.250`) | Desktop (`>= 1024px`, Ratio `1.414–1.618`) | Line-Height | Tracking | Measure / Discipline |
| --- | --- | --- | --- | --- | --- |
| **Display / Hero (`h1`)** | `2.25rem–2.5rem` (`36–40px`) | `3.375rem–4.25rem` (`54–68px`) | `1.08–1.12` (`>= 1.16` Vietnamese) | `-0.025em` to `-0.035em` | `text-wrap: balance`; `2.25×` mobile vs `4.25×` desktop over body |
| **Headline (`h2`)** | `1.625rem–1.75rem` (`26–28px`) | `2.369rem–2.5rem` (`38–40px`) | `1.15–1.22` | `-0.02em` | Clear visual anchor for section transitions |
| **Title (`h3` / Card Lead)** | `1.125rem–1.25rem` (`18–20px`) | `1.375rem–1.777rem` (`22–28px`) | `1.25–1.35` | `-0.01em` | Never share exact size + weight with body copy |
| **Body (`p`, `li`)** | `1rem` (`16px`) | `1rem–1.0625rem` (`16–17px`) | `1.5–1.65` | `0` | `35–48ch` mobile measure; `55–72ch` desktop measure |
| **Label (`button`, `th`, badge)** | `0.875rem` (`14px`) | `0.875rem` (`14px`) | `1.35–1.45` | `+0.01em` | `font-weight: 500–600`; `tabular-nums` on figures |

---

## 5. Variable Font Axes & Multi-Script Resilience

- **Zero-Layout-Shift Emphasis with `GRAD`:** When a variable font supports the Grade axis (`GRAD`), shift emphasis on hover, active, or selected tabs via `font-variation-settings: "GRAD" 80` instead of toggling `font-weight: 400 -> 600`, which widens text and jitters nav items.
- **Optical Sizing (`opsz`) & Weight Contrast:** Enable `font-optical-sizing: auto` so crisp UI labels (`12–14px`) retain open counters while large display headings (`>= 36px`) tighten contrast gracefully.
- **Multi-Script & 200% Zoom Safety:** Never lock fixed heights around text boxes or translated labels (`German`, `Vietnamese`, `Arabic`, `CJK`). Allow labels to wrap cleanly and test `200%` browser zoom across compact (`320–390px`) and desktop viewports.
