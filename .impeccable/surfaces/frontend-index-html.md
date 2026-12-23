---
version: 1
slug: "frontend-index-html"
primary_target: "frontend/index.html"
related_targets: []
---

# Surface Brief — frontend/index.html

- **Scope:** Primary interactive web workspace for ChurnSight ML (v2.0) — dual-scenario customer churn predictor and 12-month revenue simulator.
- **Mode:** Operate
- **Audience:** SMB owners, marketers, startup founders, and diploma thesis defense committee on Windows/macOS desktop browsers.
- **Job:** Configure a 7-field business profile manually or via human-verified AI Smart Fill (plus optional CSV in Scenario 2), inspect the single winning ML model's churn risk and 12-month revenue projection, test What-If levers, and read three grounded recommendations in RU/KZ/EN (online or offline).
- **Proof:** Live responsive recalculation tied to verified v2.0 benchmark identity (Logistic Regression L2, ROC-AUC 0.8447), zero-baseline XAI risk attribution, inspectable JSON payload, and working Offline Fallback toggle.
- **Constraints:** Standalone vanilla HTML5/CSS3/JS (no build step, offline-capable), single winning ML model on screen, zero emojis or decorative gradients, full RU/KZ/EN localization.

## Direction contract

- **THESIS:** ChurnSight ML is a quiet, dark-first graphite analytical console where business parameters, 12-month revenue trajectories, and signed ML risk drivers tile on crisp 1px hairline seams — refusing the generic light-gray SaaS card grid and glowing purple AI-sparkle trope.
- **OWN-WORLD:** Deep graphite ground (`#0D1117`), single-step tiled panels (`#151A22`) and elevated controls (`#1B212B`) separated solely by 1px hairline seams (`#262C36`), crisp `#E6EDF3` copy and `#8B949E` small-caps section labels, `Golos Text` UI sans paired with `JetBrains Mono` tabular figures, and syntax-derived semantic accents (`#79C0FF` selection/focus, `#56D364` retention/verified, `#E3B341` needs-review/offline, `#F85149` churn risk and isolated dashed reset actions).
- **STORY:** The operator opens straight into the workspace, chooses Scenario 2 (Established Business, `α = 0.75`) or Scenario 1 (Cold-Start, `α = 0.45`), optionally parses a free-text business note into visibly stamped AI-filled and needs-review fields, tunes What-If levers to watch baseline-vs-projected revenue shift in real money, and inspects exact risk drivers, JSON metadata, and three recommendations.
- **FIRST VIEWPORT:** Persistent 52px top bar with scenario switcher, model/status telemetry, and RU/KZ/EN switch; two-column seam-tiled workspace (500px left parameter console with collapsible Smart Fill + 7 structured fields + optional CSV strip; right main canvas with 3-cell hairline KPI bar, live 12-month SVG forecast with baseline/What-If comparison and inline What-If controls, and bottom split XAI driver bars + grounded recommendations).
- **FORM:** Challenger `digital-design-canon-dark-first-developer-console` (competitive, chosen by user on visual decision page; candidate pool ordered 1–7, assigned 6), `seed:98e2a9d3841ea8f2`.
- **FINISH:** "unreviewed and undocumented is unfinished; this build ends with the finish review, the verdict, DESIGN.md, and every shipping raster carrying its provenance"
