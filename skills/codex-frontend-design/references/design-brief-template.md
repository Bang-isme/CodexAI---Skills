# Frontend Design Blueprint (`/codex-frontend` Fast Path)

Complete this 7-point Blueprint before writing any `.tsx`, `.jsx`, `.vue`, or `.css` for a new surface or a restyle. For single-page or component scope, include it concisely in your response or design note without an extended interview. For multi-route prototypes, persist the full UX contract under `.codex/design/surfaces/<slug>.md`.

Skip this file for a patch: contrast, focus, copy, spacing, or one state on an existing control. Do not write a dossier.

---

## The 7-Point Frontend Design Blueprint

1. **Audience & Core Job:** Who uses this surface, in what moment, and what is the single primary task or decision that must succeed?
2. **Surface Mode & Change Mode:**
   - Surface Mode: `persuade` (landing/pricing) | `operate` (dashboard/workbench) | `read` (docs/editorial) | `experience` (interactive showcase)
   - Change Mode: `extend` | `refine` | `redesign` | `new`
3. **Composition Thesis & Layout Mathematics:**
   - One-sentence spatial thesis (e.g., *"An asymmetric 7:5 split where live cost simulation anchors the right pane while the left column sequences the pricing tiers"*).
   - Grid geometry: name the ratio (`7:5`, `8:4`, `12-col`, `single column`, or three equal columns). Equal columns are right when the items have the same role, such as three priced tiers. Do not force a phi split onto a form, a table, or a checkout summary. Reuse the product grid when one exists.
4. **Typography & Perceptual Color Strategy (OKLCH):**
   - Font hierarchy: Display/Heading + Body + Tabular Monospace (`font-variant-numeric: tabular-nums` for all metrics/prices/timestamps).
   - Surface palette: Tinted OKLCH neutrals (`--surface-canvas`, `--surface-1`, `--surface-2`, `--border-subtle`) + one deliberate primary action hue.
5. **Signature move, or none:**
   - One product-specific detail that helps the task, with its expected user benefit, or an explicit "none" when clarity is the whole job. Do not add a flourish so the brief looks designed.
6. **6-State Interactive Matrix (`SILC-###` Aligned):**
   - How this surface renders: `Default`, `Hover / Focus-Visible`, `Loading (layout-matched skeleton)`, `Empty (guided activation CTA)`, `Error (diagnostic + retry path)`, and `Success / Permission-Denied`.
7. **Anti-Slop & Anti-Gimmick Guardrails:**
   - Explicitly list 2–3 category clichés this implementation will **reject** (e.g., no purple-to-cyan neon dark mode, no identical 3-card icon-box rows, no custom cursor hijacking, no forced `100vh` section clipping, no invented metrics/logos). Rejecting three equal pricing tiers, or rejecting a visible focus ring in favor of an 8% hairline, is not a guardrail.

## Filled example (fast, one surface)

Audience: a billing admin retrying a failed invoice. Surface: `operate` / `refine`. Thesis: one column; amount, failure reason, and Retry above the fold. No phi split. Type: the product sans, 16px body, tabular figures on the amount. Color: existing text token at 4.5:1, input border at 3:1. Signature: none; the reason sits on the same row as the amount. States: default, focus-visible on Retry, loading disables Retry, empty "no failed invoices", error shows the gateway code, success returns to the list. Reject: 104px hero padding, Fraunces, hairline-only inputs.
