# Predictive Logistics Control Tower

Flags e-commerce orders that are likely to arrive **after the promised delivery date**, explains **why**, and ranks them so an operations manager knows **which orders to act on first**.

AIPM capstone project, neue fische, December 2026 – January 2027. Team of 2. **Final presentation: Thursday 22 January 2027.**

> **Data:** [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) (Kaggle, CC BY-NC-SA 4.0). About 100k real, anonymised orders from 2016–2018. The data is historical, so the "live" view in the app is a **simulated replay** of past orders.

## The idea in one picture

```mermaid
flowchart LR
    A["Olist orders<br/>(historical)"] --> B["Rule-based baseline<br/>risk score"]
    A --> C["ML model<br/>XGBoost"]
    B --> D["Compare on same test set<br/>Precision · Recall · F1"]
    C --> D
    C --> E["SHAP<br/>why is it risky?"]
    E --> F["Streamlit Control Tower<br/>ranked at-risk list"]
```

- **User:** operations / logistics manager of an e-commerce marketplace.
- **Prediction moment:** when the seller hands the parcel to the carrier (Option B, decided).
- **Label:** delivered date > estimated delivery date (compared on dates only).
- **Baseline → improvement:** business rules → XGBoost with SHAP explanations.

## Status

| Area | State |
|---|---|
| Project brief | ✅ Done: [`docs/project-brief/`](docs/project-brief/) |
| Data download and ingestion script | ✅ Script ready: [`src/01_ingest_and_check.py`](src/01_ingest_and_check.py) |
| Problem, feasibility, scope documents | ⏳ Not started (milestone M1) |
| Baseline, model, app | ⏳ Not started (milestones M2–M3) |

Work is tracked in **GitHub milestones M0–M4**, the **issues**, and the project board **"Control Tower – Capstone"**.

## Timeline (16 working days)

Christmas break **19 Dec 2026 – 4 Jan 2027**: no planned work.

| Milestone | Dates | Goal | Exit check |
|---|---|---|---|
| **M0 Kickoff & Setup** | 17–18 Dec | Decisions made, repo and data ready | Ingestion script runs on real data |
| **M1 Discovery, Data & Feasibility** | 5–8 Jan | EDA done; problem, feasibility and scope written | 5 key EDA findings agreed |
| **M2 Baseline & Midpoint** | 9–12 Jan | Rule baseline scored; first app screen; midpoint talk | Baseline F1 on test set |
| **M3 Improved Model & App** | 13–16 Jan | XGBoost + SHAP + full app | **Feature freeze Fri 16 Jan** |
| **M4 Test, Document & Present** | 19–22 Jan | User tests, report, slides, rehearsals | **Final presentation Thu 22 Jan** |

> ⚠️ The midpoint presentation date is **assumed** (Mon 12 Jan). Confirm it with the course team and move milestone M2 if needed.

## Team

| Role | Member | Leads |
|---|---|---|
| **A: Product & Evaluation lead** | Salah | Problem, users, feasibility, scope, metrics, threshold, user testing, report, slides |
| **B: Data, ML & App lead** | Kashif | Data pipeline, features, baseline code, model, SHAP, Streamlit app, README |
| **Both** | | Decisions, reviews, midpoint and final presentation, demo |

Roles are provisional: swap them in this table if strengths differ.

**Weekly PM rotation** (from the course requirements): **Salah** 17–18 Dec · **Kashif** 5–9 Jan · **Salah** 12–16 Jan · **Kashif** 19–22 Jan. The PM of the week keeps the board current and gives the weekly check-in (status, risks and blockers, plan).

## Repository layout

| Folder | Contents | Capstone deliverable |
|---|---|---|
| [`docs/`](docs/) | Project brief, problem & value, feasibility, scope & roadmap, decision log | 1, 2, 3 |
| [`references/`](references/) | Frozen inputs: capstone requirements | All |
| [`research/`](research/) | Proxy user interviews and usability tests (anonymised) | 1, 6 |
| [`data/`](data/) | How to get the data. CSVs and processed files are **not committed** | 5 |
| [`src/`](src/) | Reproducible pipeline: ingest → features → baseline → model → score | 4, 5 |
| [`notebooks/`](notebooks/) | EDA and modelling notebooks | 4, 7 |
| [`app/`](app/) | Streamlit Control Tower | 6 |
| [`evaluation/`](evaluation/) | Baseline vs model results, threshold choice, SHAP, fairness check | 4 |
| [`presentation/`](presentation/) | Midpoint and final slides, demo script | 8 |

## Setup

```bash
git clone https://github.com/salahhaddad69-sketch/logistics-control-tower.git
cd logistics-control-tower
python -m venv .venv
.venv\Scripts\activate            # Windows   (macOS/Linux: source .venv/bin/activate)
pip install -r requirements.txt
```

**Get the data:** download the zip from the [Kaggle page](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) (Kaggle account needed) and unzip the CSVs into `data/raw/`. See [`data/README.md`](data/README.md).

**Run the pipeline:**

```bash
python src/01_ingest_and_check.py
```

This creates `data/olist.duckdb` and `data/processed/orders_base.parquet` (one row per delivered order with the `is_late` label).

**Run the app** (from milestone M2):

```bash
streamlit run app/app.py
```
