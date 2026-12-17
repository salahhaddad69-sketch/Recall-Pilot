# Pipeline

Run from the repository root, in order. Each script reads the previous step's output from `data/processed/`.

| Script | Does | Issue |
|---|---|---|
| `01_ingest_and_check.py` | Load CSVs into DuckDB, run quality checks, build one row per delivered order with the `is_late` label | M0 |
| `02_features.py` | Leakage-safe features at carrier handoff, time-based train/test split | M1 |
| `03_baseline.py` | Rule-based risk score and evaluation | M2 |
| `04_model.py` | XGBoost training, comparison with the baseline, threshold | M3 |
| `05_score_and_explain.py` | Score orders, add SHAP reasons, save the file the app reads | M3 |

Scripts 02–05 are created by their issues.
