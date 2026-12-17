# Streamlit Control Tower

`app.py` (created in milestone M2) reads `data/processed/scored_orders.parquet` and shows:
1. A KPI header: orders in today's replay, at-risk count, expected late orders caught.
2. A ranked at-risk order list.
3. An order detail view: risk score and its top 3 reasons (SHAP), with a suggested action.
4. A capacity slider (should-have): how many orders the team can handle per day.

The "today" view replays historical test-period orders. The app must label this as **simulated**.

Run from the repo root: `streamlit run app/app.py`
