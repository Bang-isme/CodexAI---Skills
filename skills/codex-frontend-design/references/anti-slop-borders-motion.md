# Pillar 3: Anti-Slop Borders, Surface Elevation & Precision Micro-Interactions

Replace heavy borders, muddy drop shadows, neon 4-side glows, and jumpy card scaling with architectural hairlines, tonal surface elevation, and tactile zero-layout-shift interactions.

---

## 1. Anti-Slop Borders & Surface Hierarchy

### Hairline Borders (`0.5px–1px`, `6%–10%` Opacity)
Use whisper-quiet structural lines tinted to the canvas hue — never harsh `#cccccc` or `#333333` boxes:
```css
:root {
  --border-hairline: oklch(0.2 0.01 250 / 0.08);   /* light mode: 8% ink opacity */
  --border-hairline-strong: oklch(0.2 0.01 250 / 0.14);
}
@media (prefers-color-scheme: dark) {
  :root {
    --border-hairline: oklch(0.98 0.005 250 / 0.08); /* dark mode: 8% white opacity */
    --border-hairline-strong: oklch(0.98 0.005 250 / 0.15);
  }
}
```
On high-DPI (`@media (min-resolution: 2dppx)`) dividers, `0.5px` (or `1px` at `6%–8%` opacity) keeps dense grids razor-sharp without visual clutter.

### Inner Bevel / Specular Highlight (Top-Edge Light Only)
Real physical surfaces catch light on their **top edge** (`border-top` highlight or `inset 0 1px 0`), never evenly glowing on all four sides. Replace glowing neon outlines with a subtle top specular highlight:
```css
.surface-bevel {
  border: 1px solid var(--border-hairline);
  border-top-color: oklch(1 0 0 / 0.14); /* subtle top-edge light catch */
  box-shadow: inset 0 1px 0 oklch(1 0 0 / 0.09); /* dark: top light catch; light: 0.7 */
}
```

### Surface Elevation (Tonal Luminance Steps Over Thick Borders)
Separate foreground layers with calibrated `2%–5%` OKLCH lightness shifts (`--surface-0` canvas → `--surface-1` raised panel → `--surface-2` interactive control → `--surface-3` popover) instead of wrapping everything in heavy drop shadows or nested bordered cards.

### Structural / Exposed Grid Lines
For editorial, portfolio, or Swiss-grid interfaces, run full-bleed `1px` hairline grid dividers (`var(--border-hairline)`) continuously across sections and columns (using `gap: 1px; background: var(--border-hairline)` on grid wrappers) to create architectural precision without floating rounded boxes.

---

## 2. Precision Micro-Interactions (Zero Layout Shift)

Every hover and transition MUST preserve surrounding geometry (`zero layout shift` — never `transform: scale(1.04)` on grid cards or font-weight bolding that widens buttons).

### Custom Easing Curve: Expo Out
Replace sluggish CSS `ease` and cartoony spring/bounce overshoots with **Expo Out**:
```css
:root {
  --ease-expo-out: cubic-bezier(0.16, 1, 0.3, 1);
  --dur-micro: 160ms;
  --dur-ui: 240ms;
}
```

### 4 Signature Precision Interactions

1. **Subtle Surface Shift (`2%–4%`):** On hover, shift background luminance by `2%–4%` or raise hairline opacity from `8%` to `15%`. Zero scale jump, zero layout shift.
2. **Micro-Nudge (`2px–4px`):** Translate a directional arrow/chevron `2px–4px` along its action vector (`transform: translateX(3px)` or `translate(2px, -2px)` for external links) using `var(--ease-expo-out)`.
3. **Directional Underline Draw (`1px`):** Animate a `1px` pseudo-element underline with `transform: scaleX(0) → scaleX(1)` (`transform-origin` tracking entry/exit direction or `left → right` cleanly) rather than abrupt `text-decoration: underline` jumps.
4. **Text Mask / Rolling Text Swap:** Inside an `overflow: hidden; display: inline-grid` clip container, slide the primary label up (`translateY(-100%)`) while bringing an identical twin label up from `translateY(100%)` on hover using `var(--ease-expo-out)` (`220ms`) — crisp editorial tactile feedback with zero geometry shift.

```css
/* Zero-layout-shift directional underline */
.link-draw {
  position: relative;
}
.link-draw::after {
  content: "";
  position: absolute;
  inset-inline: 0;
  bottom: -2px;
  height: 1px;
  background: currentColor;
  transform: scaleX(0);
  transform-origin: right;
  transition: transform var(--dur-ui) var(--ease-expo-out);
}
.link-draw:hover::after {
  transform: scaleX(1);
  transform-origin: left;
}
```

Always honor `@media (prefers-reduced-motion: reduce)` with an instant, clear state transition (no broken mid-flight frames).
