# Expressive Design System & Creative Art Direction

Design interfaces that work like coherent products, not decorative showcase shots. Expressive treatment expands hierarchy, state clarity, and brand memorability only when it directly serves the user's task.

---

## 1. Eight Product-First Expressive Principles

1. **Task before treatment.** Lock user goal, information hierarchy, and primary action before choosing style or flourishes.
2. **Semantics before spectacle.** Choose controls by behavior and meaning; keep navigation, selection, and destructive semantics unmistakable.
3. **Expression with a reason.** Every expressive choice must sharpen hierarchy, recognition, feedback, or comprehension.
4. **Platform truth.** Never invent APIs, dependencies, version availability, or cross-platform parity. Separate stable, experimental/preview, community, and adapted implementations.
5. **Complete behavior.** Specify and build loading, empty, error, success, disabled, focus, hover, pressed, selected, expanded, and recovery states wherever relevant.
6. **Accessible by default.** Honor screen-reader semantics, WCAG 2.2 AA contrast (`4.5:1` text, `3:1` UI edges/large type), `200%` text scaling, keyboard/pointer/touch targets, reduced motion, localization, and RTL.
7. **Preserve the codebase.** Respect existing architecture, design tokens, and conventions; never migrate frameworks or swap libraries as incidental styling.
8. **Evidence over confidence.** Never claim visual quality, accessibility, build health, or API fit without checking the actual source, tests, or rendered captures.

---

## 2. The 5-Question Expressive Governing Test

Before keeping any expressive size, shape, color, containment, or motion treatment, answer all five questions:

1. **Task impact:** What specific user task or decision does this help?
2. **Scanning gain:** Which piece of information or action becomes faster to notice or understand?
3. **Baseline comparison:** Why is this expressive treatment better here than a calmer structural baseline?
4. **Semantic safety:** Does it preserve familiar control silhouettes, accessibility, and product identity?
5. **Degraded resilience:** Does the screen still work clearly when animation, accent color, or dynamic styling is reduced or turned off?

If any answer is vague ("to look modern / premium"), strip the treatment out.

---

## 3. The 6 Expressive Design Levers

| Lever | Expressive Goal | Guardrail |
| --- | --- | --- |
| **1. Size & Component Flexibility** | Contrast the primary action, key metric, or active state against peer controls | Never oversize every button or widget; check compact viewports and long translated strings |
| **2. Shape Vocabulary & Morphing** | Use a coherent corner ramp (`0 / 4 / 8 / 12 / 16 / 24 / full`) plus subtle resting-to-pressed/selected shape shifts | Keep control silhouettes recognizable; never shift layout geometry or mix random radii |
| **3. Semantic Color Roles** | Pair `primary / on-primary / primary-container / on-primary-container`, `secondary`, `tertiary`, `surface` tiers, `outline / outline-variant`, `error`, and `inverse` roles | Verify rendered contrast *after* theme polarity, state layers, opacity, or dynamic color resolve; keep a static brand-safe fallback |
| **4. Expressive Typography Contrast** | Pair high-contrast Display/Headline voices with crisp Body/Label roles and variable axes (`opsz`, `wght`, `GRAD`) | Never shrink body copy below `1rem` to force a layout; adapt layout and measure instead |
| **5. Intentional Containment** | Group controls by task using tonal luminance steps, whitespace, and hairline dividers | Avoid wrapping every row, metric, or field in nested cards; isolate destructive actions from primary CTAs |
| **6. Dual-Channel Physics Motion** | Separate interruptible **spatial** transitions (position, size, shape morph) from monotonic **effects** transitions (opacity, color, blur) | Escalate feedback cleanly across 4 levels; honor `prefers-reduced-motion` with a designed still frame |

### Four-Level Feedback Escalation Hierarchy
Choose the quietest feedback level that makes the outcome unmistakable:
1. **Inline state:** field validation, connection status, inline progress or helper text.
2. **Component state:** pressed, selected, expanded, loading (`aria-busy`), or disabled control feedback.
3. **Transient message:** brief non-blocking toast/snackbar with an optional Undo action for recoverable operations.
4. **Modal interruption:** reserved strictly for permissions, irreversible destructive confirmations, or tasks requiring an immediate blocking decision.

### Where Expression Helps vs. Where Restraint Wins
- **Expression helps:** primary hero claims, primary actions, meaningful status/progress transitions, active selection toggles, completion payoffs, and top-level spatial navigation continuity.
- **Restraint wins:** dense operational tables, admin settings, long-form technical reading, multi-step forms, and repetitive workflow grids where scan speed and predictability beat novelty.

---

## 4. Five Creative Structural Archetypes

Select an archetype to match the product's mode and job—never mix conflicting visual grammar into one view:

| Archetype | Best Fit | Desktop Proportion (`>= 840px`) | Mobile Proportion (`< 600px`) | Typography, Shape & Motion Signature |
| --- | --- | --- | --- | --- |
| **Editorial Kinetic** | Brand launches, stories, case studies | `61.8% / 38.2%` (`1.618fr / 1fr`) or Phi triad; `64–104px` section bands | Vertical `61.8%` visual headline zone + `38.2%` thumb CTA dock; `40–64px` bands | High-ratio `clamp()` serif/display (`1.500–1.618`), minimal sharp or editorial `4–16px` frames, narrative scroll-linked reveal |
| **Precision Workbench** | SaaS consoles, IDEs, telemetry tools | `260px` rail + `minmax(0, 1fr)` canvas (`8:4` secondary stream) | Single-pane task stack, sticky filter/action bar, `16px` gutters | Crisp `1.250` Major Third scale + `tabular-nums`, `0–8px` radii, `1px` OKLCH hairlines, fast `160ms` Expo-Out (`cubic-bezier(0.16, 1, 0.3, 1)`) |
| **Tactile Expressive** | Consumer apps, creative tools, mobile-first UI | `7:5` or List-Detail `38.2% / 61.8%`; centered max measure `1200px` | Thumb-arc bottom navigation + `48px` touch targets, `1 / 1.618` or `4 / 5` cards | Expressive variable sans (`1.333–1.414`), `12–24px` concentric radii + state shape morphing, interruptible `linear()` spatial springs |
| **Architectural Swiss** | Portfolios, galleries, design specs | Continuous `1px` hairline structural grid (`gap: 1px`), `8:4` asymmetric lead | Full-bleed horizontal rule separators, `16px` padding, strong index numbers (`01`, `02`) | Geometric/grotesque display (`1.414` Silver Ratio), `0px` crisp radii, monotonic effects fades + directional `1px` underlines |
| **Atmospheric Showcase** | Product tours, spatial interactive scenes | Full-bleed `min(88svh, 860px)` stage + anchored narrative controls | `100svh` non-clipping vertical chapters, simplified mobile motion | Sculptural display headlines, translucent controlled top chrome only, single normalized scroll-progress controller + designed still fallback |

---

## 5. Cross-Platform Honesty & Adaptation Policy

Material 3 Expressive and platform-native primitives do not share one universal cross-platform API. Use native APIs where verified; otherwise adapt semantic tokens and document differences honestly.

- **Web (HTML / CSS / React / Next.js):** Build on semantic HTML (`<button>`, `<nav>`, `<main>`), WCAG 2.2 AA focus/contrast, responsive CSS Grid/Container Queries, OKLCH custom properties, and `prefers-reduced-motion`. Never describe Android Jetpack Compose Material 3 symbols or spring specs as native browser APIs. Evaluate third-party web UI libraries for active maintenance and real accessibility before adopting them.
- **Android (Jetpack Compose Material 3):** Verify the exact `androidx.compose.material3` artifact and BOM version in Gradle catalogs; distinguish stable symbols from `@ExperimentalMaterial3ExpressiveApi` or alpha releases, handle edge-to-edge `WindowInsets` and adaptive window size classes (`Compact / Medium / Expanded / Large / Extra-Large`).
- **Wear OS:** Require dedicated Wear Compose Material 3 dependencies and round-screen, glanceable, short-session ergonomics—never port phone layouts or standard phone Material 3 dependencies.
- **Flutter:** Inspect `pubspec.yaml` and SDK version (`ThemeData`, `ColorScheme`, adaptive widgets); verify whether expressive shapes/components exist in the resolved SDK or build a clearly documented semantic adaptation rather than copying Compose signatures into Dart.
- **React Native & SwiftUI:** Respect platform navigation, focus, and accessibility roles (`AccessibilityInfo`, native buttons/sheets, iOS/Android parity testing separately); map color/type/shape roles into the codebase's existing theme system.

When designing or porting across multiple platforms, include this **Cross-Platform Support Matrix**:

| Feature / Pattern | Native Support | Adaptation Strategy | User-Visible Difference |
| --- | --- | --- | --- |
| Component / Control | Exact library, symbol & version verified | Semantic native fallback or custom accessible primitive | State visual or silhouette difference |
| Motion & Physics | Verified platform motion scheme / CSS `linear()` | Calibrated easing or instant reduced-motion frame | Spring overshoot vs crisp deceleration |
| Dynamic Color | OS/library dynamic palette API verified | Static brand OKLCH tokens with contrast checks | Personalized palette vs deterministic brand palette |
| Adaptive Layout | Verified window-size / container query API | Responsive constraints & single/list-detail reflow | Pane count & navigation placement by width |

---

## 6. Internationalization, Diacritics & RTL Baseline

- **CSS Logical Properties:** Use `padding-inline`, `margin-block`, `inset-inline-start/end`, `border-inline-start`, and `text-align: start` so layouts flip cleanly under `dir="rtl"`.
- **Selective RTL Mirroring:** Mirror directional navigation icons (back/forward arrows, chevrons, steppers); never mirror clocks, media playback controls, checkmarks, or mathematical charts.
- **Multi-Script & Vietnamese Typography:** Keep `line-height >= 1.16` on large display headings and `>= 1.5` on body copy, and avoid `text-box-trim` on Vietnamese, Arabic, or Indic scripts so stacked diacritics and ascenders/descenders never clip.
- **Expansion & Zoom Resilience:** Allow containers to wrap and grow without fixed heights so `200%` browser zoom and longer translated labels (German/Vietnamese/French) never clip or overlap controls.
