---
name: ChurnSight ML
description: Dark-first graphite analytical console for customer churn prediction and 12-month revenue simulation.
colors:
  graphite-ground: "#0D1117"
  graphite-panel: "#151A22"
  graphite-elevated: "#1B212B"
  graphite-input: "#0B0F14"
  seam-hairline: "#262C36"
  seam-subtle: "#1D232C"
  seam-strong: "#37404E"
  ink-primary: "#E6EDF3"
  ink-secondary: "#B1BAC4"
  ink-muted: "#8B949E"
  pure-white: "#FFFFFF"
  daylight-ground: "#F6F8FA"
  daylight-elevated: "#F0F3F6"
  daylight-seam: "#D0D7DE"
  daylight-ink: "#1F2328"
  daylight-muted: "#57606A"
  daylight-primary: "#0969DA"
  daylight-string: "#1A7F37"
  daylight-danger: "#CF222E"
  syntax-keyword: "#79C0FF"
  action-primary: "#1A5FD0"
  action-primary-border: "#388BFD"
  syntax-string: "#56D364"
  syntax-string-border: "#23592E"
  syntax-number: "#C678DD"
  syntax-number-border: "#553563"
  syntax-warning: "#E3B341"
  syntax-warning-border: "#6E541A"
  syntax-danger: "#F85149"
  syntax-danger-border: "#6E2D2C"
typography:
  kpi:
    fontFamily: "Golos Text, Segoe UI, -apple-system, BlinkMacSystemFont, Roboto, sans-serif"
    fontSize: "1.75rem"
    fontWeight: 700
    lineHeight: 1.15
    letterSpacing: "-0.02em"
    fontFeature: "\"tnum\" 1"
  title:
    fontFamily: "Golos Text, Segoe UI, -apple-system, BlinkMacSystemFont, Roboto, sans-serif"
    fontSize: "0.9375rem"
    fontWeight: 700
    lineHeight: 1.3
    letterSpacing: "-0.01em"
  body:
    fontFamily: "Golos Text, Segoe UI, -apple-system, BlinkMacSystemFont, Roboto, sans-serif"
    fontSize: "0.875rem"
    fontWeight: 400
    lineHeight: 1.5
  panel-label:
    fontFamily: "Golos Text, Segoe UI, -apple-system, BlinkMacSystemFont, Roboto, sans-serif"
    fontSize: "0.75rem"
    fontWeight: 600
    lineHeight: 1.3
  mono-code:
    fontFamily: "JetBrains Mono, ui-monospace, Consolas, monospace"
    fontSize: "0.71875rem"
    fontWeight: 400
    lineHeight: 1.5
    fontFeature: "\"tnum\" 1"
rounded:
  xxs: "1px"
  xs: "2px"
  sm: "3px"
  md: "4px"
  full: "9999px"
spacing:
  xs: "6px"
  sm: "10px"
  md: "16px"
  lg: "20px"
  xl: "24px"
components:
  button-primary:
    backgroundColor: "rgba(121, 192, 255, 0.11)"
    textColor: "{colors.syntax-keyword}"
    rounded: "{rounded.sm}"
    padding: "7px 14px"
  button-primary-hover:
    backgroundColor: "{colors.action-primary}"
    textColor: "#FFFFFF"
  button-secondary:
    backgroundColor: "{colors.graphite-elevated}"
    textColor: "{colors.ink-primary}"
    rounded: "{rounded.sm}"
    padding: "6px 11px"
  button-danger-dashed:
    backgroundColor: "transparent"
    textColor: "{colors.syntax-danger}"
    rounded: "{rounded.sm}"
    padding: "5px 10px"
  input-field:
    backgroundColor: "{colors.graphite-input}"
    textColor: "{colors.ink-primary}"
    typography: "{typography.body}"
    rounded: "{rounded.md}"
    padding: "6px 9px"
  topbar:
    backgroundColor: "{colors.graphite-panel}"
    textColor: "{colors.ink-primary}"
    height: "52px"
    padding: "8px 20px"
---

# Design System: ChurnSight ML

## Overview

**Creative North Star: "The Graphite Analytical Console"**

ChurnSight ML is a dark-first decision-support console built for precision, speed, and zero visual theater. Rather than floating white cards over light gray or decorating machine learning outputs with purple gradients and emoji icons, every workspace region tiles flush on a deep graphite ground separated solely by crisp 1px hairline seams.

Color is strictly semantic, inspired by code syntax highlighting: neutral graphite surfaces carry structure and hierarchy, while saturated accents appear only to signal active focus, retention gain, AI-parsed confirmation, warning states, or churn risk. Destructive or reset actions sit isolated in dashed red outlines separated from primary controls by deliberate space.

**Key Characteristics:**
- Hairline-tiled architecture with zero drop shadows and zero nested card shells.
- Single-step tonal elevation (`#0D1117` ground, `#151A22` panel, `#1B212B` elevated control).
- Syntax-derived semantic accents reserved exclusively for state, selection, and quantitative data.
- Tabular monospace numerals (`JetBrains Mono`) paired with compact Cyrillic/Kazakh/Latin UI sans (`Golos Text`).

## Colors

A quiet graphite neutral foundation paired with five disciplined syntax-derived semantic accents.

### Primary
- **Syntax Keyword Blue** (`#79C0FF`): Active selection borders, focused input carets, active scenario weight indicators, and primary chart lines under normal churn risk.
- **Action Primary Blue** (`#1A5FD0`): Hover/active fill for primary action buttons and active language toggle (paired with `#FFFFFF` text for high legibility).

### Secondary
- **Syntax String Green** (`#56D364`): Retention-improving XAI drivers, low-risk churn tier, verified AI Smart Fill stamps, Online Gemini indicator, and active retention channels.
- **Syntax Number Violet** (`#C678DD`): Strictly limited to read-only JSON schema / metadata badges (`text → JSON → preview`, JSON payload inspector summary). Never used as a full-panel wash or gradient.
- **Syntax Warning Amber** (`#E3B341`): Medium-risk churn tier, Smart Fill fields requiring manual confirmation, and active Offline Fallback mode indicator.
- **Syntax Danger Red** (`#F85149`): High-risk churn tier, churn-increasing XAI drivers, negative revenue delta, and isolated dashed reset/detach actions.

### Neutral
- **Graphite Ground** (`#0D1117`): Primary canvas behind charts, bottom data panes, and main document ground.
- **Graphite Panel** (`#151A22`): Persistent top console bar, left parameter rail, KPI seam strip, and chart/What-If containers.
- **Graphite Elevated** (`#1B212B`): Interactive unselected chips, segmented controls, secondary buttons, and hover surfaces.
- **Graphite Input** (`#0B0F14`): Recessed textareas, numeric inputs, and read-only JSON inspector blocks.
- **Hairline Seam** (`#262C36`): Primary 1px structural divider between tiled regions and controls.
- **Ink Primary / Secondary / Muted** (`#E6EDF3` / `#B1BAC4` / `#8B949E`): Three crisp luminance steps maintaining ≥ 4.5:1 contrast across all dark surfaces, including input placeholders.

### Named Rules
**The Syntax-Only Color Rule.** No accent color may appear as decorative chrome, background gradient, or inactive icon tint; every colored pixel must map to a state, selection, or data direction.

## Typography

**Body & UI Font:** Self-hosted `Golos Text` (`frontend/fonts/golos-text-*.woff2`, fallback: `-apple-system, BlinkMacSystemFont, Segoe UI, Roboto, sans-serif`) — compact, legible humanist-geometric sans with full offline Russian, Kazakh (`ә, ғ, қ, ң, ө, ұ, ү, һ, і`), and English coverage.
**Data & Label Font:** Self-hosted `JetBrains Mono` (`frontend/fonts/jetbrains-mono-*.woff2`, fallback: `ui-monospace, Cascadia Mono, Consolas, monospace`) — strictly reserved for tabular numerals (`tabular-nums`), small-caps panel headers, model identifiers, and JSON inspection.

### Hierarchy
- **KPI Figure** (600, `28px` / `1.75rem`, line-height `1.15`, tracking `-0.02em`, tabular): Headline churn percentage, M12 revenue, and What-If monetary delta.
- **Brand & Panel Title** (700, `14.5px`, line-height `1.3`, tracking `-0.01em`): Topbar product title and recommendation headings.
- **Body & Control Text** (400–600, `13px–14px`, line-height `1.5`, measure ≤ 68ch in prose): Recommendation descriptions, Smart Fill input, and form options.
- **Small-Caps Panel Label** (600, `11px`, uppercase, tracking `0.06em`, `#8B949E`): Structural headers above each tiled input pane and analytical section.

## Layout

- **Desktop (≥ 1141px):** Persistent `50px` topbar above a two-column seam-tiled split — `500px` left parameter rail (collapsible AI Smart Fill + 7 structured fields + optional CSV strip) and flexible right analytical canvas (3-cell KPI bar, flush 12-month SVG chart band with 1px dot-grid plot surface, flush 2-row What-If grid band, and 2-column bottom split for XAI drivers and recommendations).
- **Tablet & Mobile (≤ 1140px / ≤ 640px):** Structural single-column collapse; topbar becomes static (`position: static`) on `≤ 640px`, 5-column sector grid reflows to 2 columns, 3-cell KPI bar stacks vertically with horizontal seams, SVG chart switches to a responsive `350×195` viewBox, and the What-If dashed reset control moves cleanly to the bottom row below the toggle chips.
- **Spacing Rhythm:** Tight `6px–10px` gaps inside control groups, `16px–24px` pane padding separated by 1px seams.

## Elevation & Depth

**Strictly flat with tonal layering and 1px hairline seams — zero drop shadows.**

Depth comes exclusively from four calibrated luminance tiers (`#0B0F14` recessed inputs → `#0D1117` ground → `#151A22` tiled panels → `#1B212B` elevated controls) bounded by `#262C36` seams. Focus rings use a crisp `2px solid #79C0FF` outline (`2px` offset) with zero blur halo.

## Shapes

- **Uniform 4px radius** (`3px` inside nested segmented toggles and compact stamps) across buttons, inputs, chips, and chart frames.
- **Full 1px perimeter borders** on controls and panels — never one-sided accent stripes.
- **Dashed 1px borders** reserved strictly for isolated destructive/reset buttons (`#6E2D2C`) and unloaded optional dropzones (`#37404E`).

## Components

- **Primary Button (`button-primary`):** Quiet tinted keyword fill (`rgba(121, 192, 255, 0.11)`), `#388BFD` border, `#79C0FF` text, `4px` radius, `7px 14px` padding; fills to `#1A5FD0` with `#FFFFFF` text on hover; `0.55` opacity while busy.
- **Secondary Button (`button-secondary`):** Elevated graphite (`#1B212B`), `#37404E` border, `#E6EDF3` text, `6px 11px` padding; border shifts to `#79C0FF` on hover.
- **Isolated Reset / Destructive Button (`button-danger-dashed`):** Transparent fill, `1px dashed #6E2D2C`, `#F85149` text, separated from primary actions by a vertical seam or empty space; fills to `rgba(248, 81, 73, 0.11)` on hover/focus.
- **Segmented Controls & Sector Grid:** Recessed `#0B0F14` track with 1px internal dividers; active option receives `#1B212B` / tinted `#79C0FF` selection state.
- **Zero-Axis XAI Driver Bar (Signature Component):** Three-column row (factor name, centered calibrated `0%` axis track, signed monospace delta) where red bars extend right for churn drag and green bars extend left for retention anchors.
- **Inspectable JSON Drawer:** Native `<details>` accordion on `#0B0F14` ground with `#C678DD` summary label exposing the exact read-only JSON payload sent to ML and Gemini.

## Do's and Don'ts

### Do:
- **Do** separate workspace regions with crisp `1px solid #262C36` seams and single-step tonal shifts (`#0D1117` / `#151A22` / `#1B212B`).
- **Do** isolate reset and detach controls in dashed red outline buttons (`#6E2D2C` / `#F85149`) away from primary actions.
- **Do** use `font-variant-numeric: tabular-nums` and `JetBrains Mono` on every KPI, axis tick, and signed XAI delta.
- **Do** keep all SVG icons uniform (`12px–15px`, `1.8–2px` stroke) and maintain ≥ 4.5:1 text contrast on dark inputs (`#8B949E` minimum).

### Don't:
- **Don't** add CSS gradients, blurred glow halos, drop shadows, or nested rounded cards.
- **Don't** use Unicode emojis as UI icons or purple gradient banners for AI features.
- **Don't** apply uppercase transforms to mathematical symbols such as `α = 0.75`.
- **Don't** display multiple competing ML models' charts on the main workspace; keep one authoritative forecast on screen.
