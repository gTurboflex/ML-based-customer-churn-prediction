# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Stack

Vanilla HTML5, CSS3, and JavaScript (no frontend build step), served directly by Python FastAPI so development and demo execution work identically on Windows and macOS.

## Users

- **Primary:** Small and medium business owners, marketers, and startup founders (coffee/fast-food, entertainment venues such as PC clubs and karting, FMCG/production, local services, and online subscription businesses) who need to estimate customer churn risk and 12-month revenue trajectories without an internal data science team.
- **Secondary (Evaluation):** Diploma thesis supervisor (Aigerim Bakiyeva) and university defense committee evaluating the live web system, empirical rigor, and offline reliability.

## Product Purpose

ChurnSight ML (v2.0) is a dual-layer web decision-support tool for customer churn prediction and 12-month sales simulation. Users open directly into the working analytical tool, enter their business profile manually (7 structured inputs) or via optional AI Smart Fill (free text parsed into structured JSON for explicit human review before ML calculation), optionally attach a customer CSV in Established Business mode, test What-If changes to marketing budget and retention channels, inspect exact feature risk drivers, and receive three grounded retention recommendations in RU, KZ, or EN.

## Positioning

Combines an empirically benchmarked, deterministic single-model core (L2-regularized Logistic Regression selected over Random Forest, XGBoost, LightGBM, and MLP across 25 multi-seed runs) with a dual-mode Cold-Start (`α = 0.45`, Top-15 peer similarity) and Established Business (`α = 0.75`, optional Layer-1 CSV portfolio churn) simulator, strict separation between local Python math and LLM text verbalization (Gemini 2.5 Flash + deterministic Offline Fallback), and transparent human-in-the-loop JSON inspection.

## Operating Context

- Used interactively in desktop web browsers on Windows and macOS during SMB scenario planning and during live diploma defense presentations (including strictly offline rooms where internet or API access may be unavailable).
- Must open directly into the workspace (Operate mode) without marketing preamble, support RU / KZ / EN switching, currency switching (`₸` / `$`), and a visible Online / Offline Fallback switch.

## Capabilities and Constraints

- **Two explicit scenarios:** Scenario 1 (Startup / Cold-Start, no existing customer base, `α = 0.45`) and Scenario 2 (Established Business with audience + optional CSV customer upload, `α = 0.75`).
- **Single winning ML model in the user interface:** Only the primary winning classifier drives the displayed churn risk and 12-month trajectory so non-technical users are not confused by conflicting multi-model charts.
- **7 confirmed input dimensions:** (1) Business sector, (2) Team scale & business age, (3) Monthly revenue & price tier, (4) Retention / purchase model (including Loyalty Club / recurring customer program), (5) Marketing & retention channels, (6) Monthly marketing budget, (7) Service quality & team stability.
- **Human-in-the-loop AI Smart Fill:** Free-text descriptions never submit blindly to ML; extracted fields populate the 7 inputs with explicit filled vs. needs-confirmation states and an inspectable JSON payload.
- **No hard 0.5 binary cutoff:** Display continuous churn probability and calibrated risk tier instead of a raw 0.5 pass/fail label.
- **Strict honesty:** Never present unverified v1 placeholder metrics (`0.928`, `6.4%`, `18.4k` unverified profiles) as empirical benchmark results.

## Brand Commitments

- **Product Name:** ChurnSight ML (v2.0)
- **Official Diploma Topic:** *Development of an ML-based customer churn prediction and analysis system* (RU: *Разработка системы и анализа прогнозирования оттока клиентов на основе ML*; KZ: *ML-ге негізделген тұтынушылардың кетуін болжау және талдау жүйесін әзірлеу*).
- **Team:** Yessentemirov Yergun (SE-2418, macOS & Windows) and Sailaubek Zhangir (SE-2429, Windows).

## Evidence on Hand

- `docs/UNIFIED_CONCEPT.md` — unified v2.0 architectural and mathematical specification.
- `docs/PROJECT_PLAN.md` — staged implementation roadmap and cross-platform rules.
- `notebooks/churn_benchmark.ipynb` — reproducible 25-run benchmark on Kaggle IBM Telco Customer Churn (7,043 rows, 46 encoded features; Logistic Regression Test ROC-AUC `0.8447 ± 0.0000`, Recall `0.7794`, Churn F1 `0.6213`).
- `docs/research/Model_Selection_Benchmark_Report.docx` and `docs/research/IEEE_Paper_Churn_Benchmark.docx` — empirical benchmark report and IEEE student conference paper draft.
- **Absences not to fabricate:** FastAPI backend, SQLite SMB peer database, trained `.joblib` artifacts, and live Gemini API wiring are not yet connected; the current `frontend/index.html` is a standalone interactive UI preview using illustrative calculations calibrated to the v2.0 formulas.

## Product Principles

1. **Tool before pitch:** Open straight into actionable analysis without landing-page theater.
2. **Math stays transparent, never black-box:** Every number traces to visible inputs, exact risk drivers, and inspectable JSON metadata.
3. **Human verifies AI, always:** AI Smart Fill accelerates entry and highlights missing fields, while manual controls remain first-class and 100% functional offline.
4. **One clear signal over visual noise:** Present one authoritative forecast, clear money impact, and three concrete actions instead of cluttered competing charts.
5. **Defense-proof offline resilience:** Every workflow — scenario calculation, What-If tuning, and recommendations — must run cleanly without internet access.
