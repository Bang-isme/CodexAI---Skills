# Layout Adaptation

Adaptation is part of the design contract, not a CSS afterthought.

## Viewports in one pass

Design and verify at least one desktop width and one mobile width in the same review batch. Independent visual review needs both screenshots together.

## Reflow rules

| Surface mode | Narrow viewport |
| --- | --- |
| `persuade` | Claim and primary CTA stay in the first screen; social proof can stack |
| `operate` | Filters and primary table/list remain reachable; secondary nav collapses |
| `read` | Measure stays readable; side nav becomes in-page or drawer |
| `experience` | Atmosphere can crop; navigation cannot disappear |

## Content-safe layout rules

Write the layout contract as behavior across content and widths, not as a screenshot's pixel coordinates. For substantial changes, specify the minimum width/ordering of the main regions, which regions may stack or collapse, and how dense content behaves.

- Use intrinsic sizing for flexible tracks, such as `minmax(0, 1fr)`, and allow grid/flex children to shrink with `min-width: 0` where needed.
- Let text and data rows grow vertically. Avoid fixed heights for variable content; use truncation only when the full value remains available through an intentional disclosure.
- Keep media in a declared aspect ratio and choose crop/fit behavior for each layout. Do not let media dimensions decide the width of neighboring content.
- Give tables a local horizontal-scroll region only when preserving column comparison is the best narrow-screen task flow; otherwise recompose rows while retaining labels and reading order.
- Use absolute positioning for decoration, not essential content or controls. Keep primary actions in normal flow and reachable at every target width.
- Derive breakpoints from the repository's existing system and observed content fit. Change a breakpoint only when a specific composition fails there and verify just below, at, and just above it.

For a risky layout change, implement the new composition on one representative route or component first. Check realistic long labels, data, empty/loading/error states, and the narrow layout before extending a shared change to other consumers. If a **must hold** item in the layout contract fails, correct or roll back that structural change before polishing it.

## Breakpoint honesty

If the source has no media query, container query, or framework responsive class on a new page, the mechanical gate records missing responsive coverage. Utility-first code counts if it encodes breakpoints.

## Touch and pointer

Hit targets on primary actions meet ~44px on the mobile plan. Hover-only instructions are duplicated for touch.

---

## Adaptive Window Size Classes & Navigation Morphing

Design for the live app window and available container width rather than device model assumptions:

| Window Class | Width Range | Layout Pattern | Navigation Strategy |
| --- | --- | --- | --- |
| **Compact** | `< 600px` | Single-Pane (`61.8%` visual + `38.2%` thumb action dock) | Bottom navigation bar or modal sheet/drawer |
| **Medium** | `600px–839px` | Centered column (`<= 68ch–720px`) or dual-card grid | Compact Navigation Rail (`72–88px`) or collapsible drawer |
| **Expanded** | `840px–1199px` | List-Detail (`38.2% / 61.8%`) or Supporting Pane | Persistent Navigation Rail or standard drawer |
| **Large** | `1200px–1599px` | Multi-Pane Workbench / Golden Split (`1.618fr / 1fr`) | Persistent drawer/sidebar + top context bar |
| **Extra-Large** | `>= 1600px` | Capped container (`1280–1440px`) + optional right inspector | Persistent sidebar + auxiliary context pane |

## Canonical Adaptive Patterns

- **Single-Pane:** Sequential flows, compact viewports, or focused tasks where a second pane adds noise.
- **List-Detail:** Split navigation list (`38.2%`) and detail canvas (`61.8%`) on `>= 840px`; on Compact (`< 600px`), drill into detail with a clear return path and preserve list selection on resize.
- **Supporting Pane:** Contextual filters, inspector, or live summary adjacent to the main canvas without crowding primary work.

## Foldables, Resizing & State Preservation

- Use `svh` / `dvh` and `env(safe-area-inset-*)` so mobile URL bars, notches, hinges, and system bars never obscure controls or drift scroll progress.
- Preserve active selection, scroll position, keyboard focus, and unsaved form input smoothly across window resize, posture/fold transitions, and orientation switches.

## 8-Scenario Adaptive Verification Matrix

| Scenario | Pass Criterion |
| --- | --- |
| **Compact (`320–599px`)** | Zero clipped controls, horizontal overflow, or unreachable primary actions |
| **Medium (`600–839px`)** | Comfortable line measure; navigation clarity preserved |
| **Expanded+ (`>= 840px`)** | Extra width improves multi-pane structure instead of stretching lines wall-to-wall |
| **Resized window** | Smooth transition across breakpoints without losing user state or input |
| **Fold / posture change** | Hinge/safe-area respected; focus and active selection survive |
| **Mobile landscape (`844×390`)** | Essential CTAs and reading content remain visible without `100vh` clipping |
| **200% zoom / large text** | Text wraps and containers expand vertically without control overlap |
| **Keyboard / pointer** | Logical Tab order, visible `:focus-visible`, and full non-hover touch parity |
