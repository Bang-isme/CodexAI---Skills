# Pillar 2: Modular Typography, Harmonic Scales & Baseline Alignment

Establish effortless visual hierarchy with mathematical type ratios instead of ad-hoc pixel sizes.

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
- Where `text-box-trim` is unavailable, apply baseline flex alignment (`align-items: baseline`) for mixed-size inline pairs (e.g., `$49` + `/month`) and optically trim hero top margins so top edges align with adjacent media.
