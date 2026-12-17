# 2. Feasibility Analysis

> Capstone deliverable 2. Target: one or two pages. Status: **draft template**. Fill it in during milestone M1.

## Data feasibility
| Question | Finding | Evidence |
|---|---|---|
| Availability and access | Public Kaggle dataset, CC BY-NC-SA 4.0 | `data/README.md` |
| Quality | _TODO: missing values, impossible timestamps (from the ingestion output)_ | |
| Representativeness | _TODO: 2016–2018, Brazil only, sample of orders that received a review_ | |
| Gaps | No carrier tracking events, no intervention data | |

## Model feasibility
| Question | Finding |
|---|---|
| Is ML appropriate? | _TODO_ |
| Is there a usable signal? | _TODO: top EDA findings (handoff delay, distance, seller history)_ |
| Baseline | Rule-based risk score (milestone M2) |
| Class imbalance | About 8% late: use F1 and Recall for the late class, not accuracy |

## Ethical and safety feasibility
| Risk | Mitigation |
|---|---|
| Bias against remote regions or small sellers | Fairness check by state (`evaluation/fairness-check.md`) |
| Harmful errors (missed late orders, false alarms) | Threshold chosen on team capacity, human decides the action |
| Over-trust in predictions | SHAP reasons on every alert; "simulated" labels |
| Privacy | Data is anonymised and public; nothing personal is added |
