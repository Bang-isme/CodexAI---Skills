# Pillar 4: Concentric Rounding, Optical Alignment & Vertical Rhythm

Eliminate mismatched nested corners, optically off-center icons, and monotonous vertical pacing.

## Skip this pillar when

- Tables, code, and dense toolbars may use radius `0`. Do not put a squircle on data.
- Concentric radius (`outer = inner + padding`) applies when a rounded child sits inside a rounded padded shell. A full-bleed image or a square control in a square toolbar does not need it.
- An optical nudge of `1–4px` must not push a label into the padding, shrink the focus ring, or cut a target below `24px` (`44px` on the smaller side for a coarse pointer).
- Do not alternate airy `64–104px` bands inside one form. Group with proximity: about `8px` inside a field group and `24px` between groups.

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

---

## 5. Expressive Shape Vocabulary & State-Driven Shape Morphing

Corner geometry is a structural signal, not random decoration. Use shape intentionally across role, viewport scale, and interaction state:

- **Role-Based Shape Hierarchy:** Keep interactive controls (`8px` or `9999px` pill), grouping cards (`12–16px` mobile / `16–24px` desktop), and dense data surfaces (`0–4px` table/code) visually distinct so users recognize affordances by silhouette before reading labels.
- **State-Driven Shape Morphing (Zero Layout Shift):** On expressive toggle buttons, segmented selectors, or filter chips, morph `border-radius` cleanly between rest and pressed/selected states (`9999px` pill → `12px` square-rounded chip, or `16px` → `10px`) using the spatial motion channel. Because `border-radius` never alters outer bounding dimensions, state transitions read crisply with zero layout shift.
- **Mobile vs. Desktop Corner Scaling:** Step outer card radii conservatively on compact mobile (`12–16px`) with `16px` padding so inner media (`max(0px, Outer - Padding)`) never looks pinched, scaling up to `16–24px` shells with `24px` padding on expanded desktop viewports.
- **Clipping & Focus Guard:** Whenever shape changes on press or selection, preserve text padding and keep `:focus-visible` outline offset clear so corners never clip text or focus rings.
