# Decision Log

Newest last. Every scope change, assumption or deviation from the brief goes here.

| # | Date | Decision | Reason | Decided by |
|---|---|---|---|---|
| D1 | 2026-12-17 | Use idea 3: Predictive Logistics Control Tower on the Olist dataset | Fastest data-to-model path, clear label, strong AI PM story | Team |
| D2 | 2026-12-17 | Predict at **carrier handoff** (Option B) | Stronger, more reliable signal; earlier prediction stays a future extension | Team |
| D3 | 2026-12-17 | Use DuckDB as the local database; no database server | The CSVs are already relational; embedded SQL is enough for the MVP | Team |
| D4 | 2026-12-17 | Data scope: orders, items, sellers, customers, products, geolocation. Reviews for the business case only. Payments not used | Brief, section 4.4 | Team |
| D5 | 2026-12-17 | Schedule: 16 working days (17–18 Dec, 5–22 Jan), feature freeze 16 Jan, final presentation 22 Jan | Christmas break 19 Dec – 4 Jan | Team |
| D6 | 2026-12-18 | **Late** = delivered on a later calendar day than the estimated delivery date (`delivered_date > estimated_date`, dates only, no time of day). 6.78% of orders in `orders_base` are late | The estimate has no time of day, so a timestamp comparison would wrongly count same-day deliveries as late. Easy to explain to the ops manager. Matches the brief's leakage rules and `src/01_ingest_and_check.py` | Salah + Kashif (reviewed in PR #61) |
| D7 | 2026-12-18 | Daily team capacity **N = 20** orders for top-N evaluation. Also report N = 10 and N = 50 as a sensitivity check | Jan–Jul 2018: about 256 carrier handoffs per day, of which about 20 turn out late on average (median 12). 20 checks at 10–15 min each is about half a day for one person. **Assumption:** the minutes per check are not from the data; validate with proxy users in #41 | Salah + Kashif (reviewed in PR #61) |
| D8 | _assumed_ | Midpoint presentation on **12 Jan 2027** (M2 milestone due date). **Waiting for confirmation from the course team**; if the date changes, move the M2 milestone | Cannot be decided by the team | Team (to confirm) |
| D9 | 2026-12-17 | Commit the 9 raw Olist CSVs to `data/raw/` (about 125 MB) | The team asked for the data in the repo so a clone works without Kaggle accounts. Licence CC BY-NC-SA allows non-commercial sharing with attribution. Replaces the earlier "no data in git" rule | Salah |
