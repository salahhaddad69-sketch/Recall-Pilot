# Recall Pilot

A weekly recall list for MFAs (Medizinische Fachangestellte) at Praxis Dr. Balan, Zentrum Innere Medizin, Bad Aibling. It helps the practice remind patients who are due for their health check-up [and, pending decision C1, their DMP follow-up], while an MFA reviews and approves every reminder.

AIPM capstone project, neue fische, December 2026 – January 2027.

> **Everything in this prototype is simulated.** All patients are fictional. Reading data from T2med and sending SMS or e-mail are simulated. No real patient data is used or stored in this repository.

## Status

| Area | State |
|---|---|
| Discovery (Discovery Week) | Done. Snapshot in [`research/discovery-week/`](research/discovery-week/) |
| Validation with the practice (M1) | Not started |
| Data feature: baseline and improved | Not started |
| Prototype app | Not started. The discovery-week HTML prototype is in the snapshot. |
| Open decisions | See [`scoping/decision-log.md`](scoping/decision-log.md) |

Work is tracked in GitHub milestones M1–M6, issues #2–#31, and the project board "RECALL PILOT-Project".

## The weekly workflow

1. The app shows the patients due this week.
2. The MFA reviews the list. Patients without consent are shown but can't be selected.
3. The MFA excludes patients with a reason (moved away, deceased, already booked, other).
4. The MFA previews one neutral message that names no illness.
5. The MFA explicitly approves, and the reminders are sent (simulated).
6. Each patient's status is shown, and reminded patients drop off next week's list.

## Repository layout

| Folder | Contents | Capstone deliverable |
|---|---|---|
| [`references/`](references/) | Frozen inputs: capstone requirements, discovery brief | All |
| [`scoping/`](scoping/) | Problem & value, feasibility, scope & roadmap, evidence ledger, decision log | 1, 2, 3 |
| [`research/`](research/) | Discovery-week snapshot; anonymised M1 and M5 research notes | 1, 2, 8 |
| [`data/`](data/) | Public reference rules and fictional patient data, with provenance | 4, 5 |
| `src/`, `app/`, `tests/`, `notebooks/`, `evaluation/` | Added when their issues start | 4, 5, 6 |
| `docs/`, `presentation/` | Architecture, privacy & safety, slides | 7, 8 |

## Setup

No code yet. The planned stack is Python, pandas, SQLite, Streamlit and pytest (see [`requirements.txt`](requirements.txt)). Setup and run instructions will be added together with the first code.
