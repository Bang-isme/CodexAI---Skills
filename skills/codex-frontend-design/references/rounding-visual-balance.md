# Pillar 4: Concentric Rounding, Optical Alignment & Vertical Rhythm

Eliminate mismatched nested corners, optically off-center icons, and monotonous vertical pacing.

## 1. Concentric Border Radius (`Outer = Inner + Padding`)
When a rounded element sits inside a padded rounded container, identical radii pinch visually at the corners. Always compute outer radius mathematically:
```text
Outer Radius = Inner Radius + Padding   (or Inner = max(0px, Outer - Padding))
```
```css
.concentric-shell {
  --shell-pad: 8px;
  --inner-radius: 8px;
  padding: var(--shell-pad);
  border-radius: calc(var(--inner-radius) + var(--shell-pad)); /* 16px */
}
.concentric-shell > .concentric-child {
  border-radius: var(--inner-radius); /* 8px */
}
```

## 2. Consistent 4pt/8pt Radius Scale & Squircle Smoothing
Restrict the entire UI to one disciplined radius ramp:
- `0px` (architectural/Swiss hairline grids)
- `4px` (micro inputs, inline tags, code chips)
- `8px` (standard buttons, controls, inner media)
- `16px` (panels, cards, dialogs)
- `24px` (outer hero frames, large modal shells)
- `9999px` (true avatars, status indicators, toggle tracks — avoid slapping pills on every label)
- **Corner Smoothing / Squircle:** Where supported (`corner-shape: squircle`) or via smooth SVG masks on hero media frames, soften curvature continuity so rounded surfaces feel machined rather than abruptly circular.

## 3. Optical Alignment & Visual Weight Balancing
Geometric centering frequently looks crooked to the human eye:
- **Optical Center (`1–4px` shift):** Nudge triangular Play icons `1–2px` right inside circular buttons; nudge icon+text button padding `2–4px` tighter on the icon side so negative space feels symmetrical.
- **Visual Weight Balancing:** Balance dense elements (dark filled CTA, heavy bold headline, saturated image) against lighter elements (outline button, caption metadata, open canvas) using proportional whitespace rather than equal pixel bounding boxes.

## 4. Vertical Rhythm, Proximity & Density Control
Prevent scroll fatigue ("wall of identical cards") by deliberately alternating band density and grouping related controls via **Gestalt Proximity** and the **Law of Common Region**:
- **Proximity over Boxes:** Keep spacing *within* a group (`4–8px`) strictly tighter than spacing *between* groups (`16–32px`) so relationships read immediately without wrapping every item in extra borders.
- **Law of Common Region:** Reserve subtle tinted surfaces or hairline enclosures only for genuinely distinct functional clusters (e.g., an action toolbar vs. a data readout).
- **Airy / Editorial Band (`64–104px` padding, `45%–62%` whitespace):** Hero statement, narrative proof, or single focal showcase.
- **Structured / Dense Band (`24–40px` padding, crisp hairline grid):** Specs, comparison tables, telemetry/KPIs, or workflow matrix.
- **Transition / Breathing Band:** Single high-contrast callout or focal action with zero clutter.
Never stack more than two identically structured card grids back-to-back.
