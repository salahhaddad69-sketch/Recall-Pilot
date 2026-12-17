# Predictive Logistics Control Tower: working rules

## Scope (from the project brief)
- One user: the operations / logistics manager. One prediction: will a delivered order arrive after its estimated delivery date?
- Prediction moment: **carrier handoff (Option B)**. Use only information known at that moment.
- Unit: **one row per order**. Multi-item and multi-seller orders are combined.
- MVP features are M1–M8 in `docs/project-brief/CAPSTONE_PROJECT_BRIEF.md`. Anything else goes to "Future" unless both team members agree and it is logged in `docs/decision-log.md`.
- **Feature freeze: Fri 16 Jan 2027.** After that, only fixes, tests, docs and slides.

## Data rules
- The 9 raw Olist CSVs are committed in `data/raw/` (decision D9) so a clone works without Kaggle. Never edit them: all cleaning happens in `src/`.
- Never commit generated files (`*.duckdb`, `*.parquet`, `data/processed/`).
- Leakage rules (brief, section 4.4):
  - `order_delivered_customer_date` is used **only** to build the label.
  - `order_status` is used **only** to filter, never as a feature.
  - Reviews are **never** model inputs. Use them only for the business case.
  - A seller's past late rate uses only orders delivered **before** the current order's handoff.
  - The late label compares **dates**, not timestamps.
- Train/test split is **time-based** (older orders train, newer orders test). No random split.

## Evaluation rules
- Baseline and model are scored on the **same test set**.
- Report Precision, Recall and F1 for the **late** class. Never headline accuracy.
- Business value is an **estimate with stated assumptions**. The data cannot prove that interventions prevent late deliveries.
- The app's "today" view is a simulated replay of historical orders, and the app says so.

## Research rules
- Proxy users (classmates, mentors) are named by role only. Label AI-generated or assumed content as such. Never present it as evidence.

## Code conventions
- Python, pandas, DuckDB, scikit-learn, XGBoost, SHAP, Streamlit. No extra services.
- Pipeline scripts in `src/` are numbered and run from the repo root in order. Notebooks are for exploration. Logic the app needs lives in `src/`.
- Every change goes through a pull request reviewed by the other team member. Link the issue (`Closes #N`).
- Close an issue only when its acceptance criteria are met and the evidence is linked.
