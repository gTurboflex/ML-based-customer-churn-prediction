# ChurnSight ML

**Official Diploma Project Title:**
- **EN:** *Development of an ML-based customer churn prediction and analysis system*
- **RU:** *Разработка системы и анализа прогнозирования оттока клиентов на основе ML*
- **KZ:** *ML-ге негізделген тұтынушылардың кетуін болжау және талдау жүйесін әзірлеу*

**ChurnSight ML (v2.0)** is a dual-layer web decision-support platform that combines an **empirically verified account-level churn prediction core** (Logistic Regression + Random Forest) with a **dual-mode business & cold-start 12-month sales simulator** powered by Top-15 peer similarity search, exact feature attribution, and grounded Gemini Flash recommendations (RU / KZ / EN).

> - Complete unified specification (RU), including the changelog merging the original concept with the empirical benchmark and IEEE paper: [`docs/UNIFIED_CONCEPT.md`](docs/UNIFIED_CONCEPT.md)
> - Project execution plan, team responsibilities, and macOS/Windows development standards: [`docs/PROJECT_PLAN.md`](docs/PROJECT_PLAN.md)

---

## Team and Supervision

| Member | Group | GitHub | Dev Platform | Primary Focus |
| :--- | :---: | :---: | :---: | :--- |
| **Yessentemirov Yergun** | SE-2418 | `gTurboflex` | macOS + Windows | System architecture, FastAPI backend, SQLite & Macro simulator (Layer 2), Gemini Flash + Offline Fallback, Frontend v2.0 |
| **Sailaubek Zhangir** | SE-2429 | `ynagi-1` | Windows | Empirical ML benchmark (Layer 1), reproducible training & validation (`churn_benchmark.ipynb`), extended CV/multi-sector experiments, IEEE paper |

**Academic Supervisor:** **Aigerim Bakiyeva**

> *Repository migration note:* This repository previously hosted an earlier roguelike diploma draft. Following advisor approval of the official topic (*Development of an ML-based customer churn prediction and analysis system*), the repository was fully transitioned to **ChurnSight ML (v2.0)**.

---

## Verified Benchmark Summary (25 Runs)

Before implementing the production backend, we benchmarked five classifier families across five random seeds (`42, 123, 2024, 3407, 777`) on the public **IBM Telco Customer Churn** dataset (`blastchar/telco-customer-churn`, 7,043 records, 46 encoded features after train-only median imputation, `StandardScaler`, and `OneHotEncoder`, stratified `70/15/15` split). Model selection was pre-locked on mean validation ROC-AUC prior to test evaluation, and all 25 `.joblib` pipelines passed reload verification (`10^-9` tolerance).

**Held-out Test Performance (`N = 1,057`, mean over 5 seeds):**

| Model / Baseline | Accuracy | Precision | Recall | Churn F1 | ROC-AUC (mean ± SD) | PR-AUC | Fit Time (s) | Artifact Size |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Logistic Regression (Primary)** | 0.7474 | 0.5165 | **0.7794** | **0.6213** | **0.8447 ± 0.0000** | 0.6588 | **0.03** | **~4 KB** |
| **Random Forest (Secondary)** | **0.7714** | **0.5564** | 0.6918 | 0.6167 | 0.8395 ± 0.0006 | **0.6676** | 0.74 | ~4.5 MB |
| LightGBM | 0.7595 | 0.5353 | 0.7246 | 0.6157 | 0.8310 ± 0.0027 | 0.6530 | 0.10 | ~0.3 MB |
| XGBoost | 0.7565 | 0.5304 | 0.7324 | 0.6152 | 0.8307 ± 0.0017 | 0.6536 | 0.51 | ~0.4 MB |
| MLP (64, 32) | 0.7574 | 0.5495 | 0.4890 | 0.5171 | 0.7873 ± 0.0088 | 0.5429 | 3.01 | — |
| Majority Class (No churn) | 0.7342 | — | — | 0.0000 | 0.5000 | — | — | — |
| Stratified Random | 0.6008 | — | — | 0.2464 | 0.4875 | — | — | — |

### Key Empirical Findings
- **Hypothesis H1 refuted:** L2-regularized Logistic Regression outperformed both XGBoost (`-0.0140` ROC-AUC) and LightGBM (`-0.0137` ROC-AUC) across all 5 seeds while offering deterministic predictions (`SD = 0.0000`), sub-millisecond inference, and exact zero-overhead log-odds attribution ($w_j x_j$).
- **Cost-sensitive weighting over SMOTE:** Inverse-frequency class weighting ($w_{\text{pos}} = 3622 / 1308 = 2.769$) preserves calibrated probabilities without synthetic oversampling distortion.
- **No hard 0.5 cutoff:** Contract-tier disaggregation showed two-year contracts have 2.0% churn (`ROC-AUC = 0.800` within segment) yet `Recall = 0.000` at a global `0.5` cutoff. The web UI therefore displays continuous probabilities and segment-calibrated risk tiers.

---

## Unified Two-Layer Architecture

1. **Layer 1 — Micro (Account-Level Churn Analyzer):**
   - Single customer form or batch CSV upload powered by **Logistic Regression** (primary) with an optional **Random Forest** ensemble comparison toggle (`TreeSHAP`).
   - Outputs continuous churn probability, segment-calibrated risk tier, and exact signed log-odds feature contributions.
2. **Layer 2 — Macro (Dual-Mode Business & Cold-Start 12-Month Simulator):**
   - Supports **Established Business** ($\alpha = 0.75$) and **Startup / Cold-Start** ($\alpha = 0.45$) modes using Top-15 Cosine + Softmax ($\tau = 5.0$) peer similarity search stored in SQLite (`peer_companies`, `sector_parameters`, `prediction_logs`).
   - Projects 12-month sales trajectories with a 90% interval and interactive What-If budget/channel sliders. Batch portfolio churn from Layer 1 feeds directly into Layer 2.
3. **Grounded AI Recommendations:**
   - Strict separation between math and text: **Google Gemini 2.5 Flash API** (`google-genai`) only verbalizes exact precomputed ML outputs and risk drivers into 3 actionable recommendations (**RU / KZ / EN**), backed by a deterministic **Offline Fallback** template engine.

---

## Repository Structure

```text
.
├── .github/
│   └── pull_request_template.md
├── .impeccable/
│   ├── design.json
│   └── surfaces/frontend-index-html.md
├── backend/                                       # FastAPI server (Stage 2)
├── database/                                      # SQLite & Excel/CSV knowledge base (Stage 2)
├── docs/
│   ├── UNIFIED_CONCEPT.md                         # Complete merged project concept (RU)
│   ├── PROJECT_PLAN.md                            # Execution plan, roles & cross-platform guide
│   ├── original/
│   │   └── ChurnSight_ML_Original_Concept.docx    # Initial draft concept (v1)
│   └── research/
│       ├── Model_Selection_Benchmark_Report.docx  # 25-run empirical benchmark report
│       └── IEEE_Paper_Churn_Benchmark.docx        # IEEE student conference paper draft
├── frontend/
│   ├── index.html                                 # Interactive UI v2.0 (Dark/Light, RU/KZ/EN)
│   └── fonts/                                     # Self-hosted offline WOFF2 fonts
├── ml/                                            # Reproducible training pipeline (Stage 1)
├── models/
│   ├── chosen_model/                              # Primary Logistic Regression artifact
│   └── all_models/                                # All benchmarked models + selection.json
├── notebooks/
│   └── churn_benchmark.ipynb                      # Reproducible 5-model × 5-seed experiment
├── scripts/
│   └── check_materials.py                         # Documentation & repository integrity checker
├── tests/                                         # Automated ML & API tests
├── DESIGN.md                                      # Visual design system specification
├── PRODUCT.md                                     # Product specification & constraints
├── requirements.txt                               # Cross-platform Python dependencies
├── .env.example                                   # Environment variables template (no secrets)
├── .gitattributes                                 # LF normalization across macOS & Windows
├── .gitignore
├── CONTRIBUTING.md
└── README.md
```

---

## Cross-Platform Quick Start (Windows & macOS)

1. **Create and activate a Python 3.12+ virtual environment:**

   - **Windows (PowerShell):**
     ```powershell
     py -m venv .venv
     .\.venv\Scripts\Activate.ps1
     pip install -r requirements.txt
     ```

   - **macOS (zsh):**
     ```bash
     python3 -m venv .venv
     source .venv/bin/activate
     pip install -r requirements.txt
     # Note: LightGBM on macOS may require OpenMP: brew install libomp
     ```

2. **Configure environment variables (optional, Offline Fallback works without a key):**
   - Copy `.env.example` to `.env` and set `GEMINI_API_KEY` locally (never commit `.env`).

3. **Run repository integrity check:**
   ```bash
   python scripts/check_materials.py
   ```

4. **Preview the interactive UI (v2.0):**
   - Open `frontend/index.html` directly in a desktop browser (works 100% offline with self-hosted fonts, Dark/Light themes, and RU/KZ/EN switching; no build step required).

---

## Roadmap

See [`docs/PROJECT_PLAN.md`](docs/PROJECT_PLAN.md) for detailed milestones, ownership, and acceptance criteria.

- [x] Draft original product concept (`v1`) and benchmark on Kaggle Telco Customer Churn (`notebooks/churn_benchmark.ipynb`)
- [x] Write model-selection report and IEEE conference paper draft
- [x] Merge product vision and empirical research into `docs/UNIFIED_CONCEPT.md`
- [x] Migrate team diploma repository to ChurnSight ML with cross-platform setup and `docs/PROJECT_PLAN.md`
- [x] Redesign interactive UI to v2.0 (`frontend/index.html`, Dark & Light themes, RU/KZ/EN, self-hosted offline fonts, `PRODUCT.md`, `DESIGN.md`)
- [ ] Export reproducible `.joblib` pipelines into `models/` and sync library versions in the IEEE draft
- [ ] Build FastAPI backend (`/predict/customer`, `/predict/batch`, `/simulate/business`, `/smart-fill`, `/recommendations`) with SQLite & Offline Fallback
- [ ] Connect `frontend/index.html` to live FastAPI endpoints and expand ML benchmarks (repeated CV & multi-sector datasets)
