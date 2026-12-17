# Decision Log

Newest last. Every scope change, assumption or deviation from the brief goes here.

| # | Date | Decision | Reason | Decided by |
|---|---|---|---|---|
| D1 | 2026-12-17 | Use idea 3: Predictive Logistics Control Tower on the Olist dataset | Fastest data-to-model path, clear label, strong AI PM story | Team |
| D2 | 2026-12-17 | Predict at **carrier handoff** (Option B) | Stronger, more reliable signal; earlier prediction stays a future extension | Team |
| D3 | 2026-12-17 | Use DuckDB as the local database; no database server | The CSVs are already relational; embedded SQL is enough for the MVP | Team |
| D4 | 2026-12-17 | Data scope: orders, items, sellers, customers, products, geolocation. Reviews for the business case only. Payments not used | Brief, section 4.4 | Team |
| D5 | 2026-12-17 | Schedule: 16 working days (17–18 Dec, 5–22 Jan), feature freeze 16 Jan, final presentation 22 Jan | Christmas break 19 Dec – 4 Jan | Team |
| D6 | _open_ | Definition of "late": any delay vs estimated date (date-level)? | Kickoff decision | |
| D7 | _open_ | Daily team capacity N for top-N evaluation | Kickoff decision | |
| D8 | _open_ | Midpoint presentation date (assumed 12 Jan) | Confirm with the course team | |
| D9 | 2026-12-17 | Commit the 9 raw Olist CSVs to `data/raw/` (about 125 MB) | The team asked for the data in the repo so a clone works without Kaggle accounts. Licence CC BY-NC-SA allows non-commercial sharing with attribution. Replaces the earlier "no data in git" rule | Salah |
