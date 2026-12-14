# Recall Pilot — working rules

## Data and privacy (this repo is PUBLIC)
- Never commit real patient data, staff names, practice exports or anything identifying. Research notes name people by role only. Practice counts are totals only; report counts below 5 as "<5".
- Fictional data must look fictional: invented names, `@example.org` addresses, shortened phone numbers.
- No external AI or messaging APIs. Sending is always simulated, and every screen involved says so.
- Label simulated or AI-generated research as such. Never present it as evidence.

## Product rules (from the discovery brief)
- Scope: one practice, MFAs, health check-ups [+ DMP follow-ups, pending decision C1]. Don't add recall types, booking, clinical decisions or risk ranking without the team's approval.
- No sending without recorded consent. This is enforced in workflow logic, not only in the UI.
- An MFA approves every send. Nothing is sent autonomously.
- One neutral message that names no illness. The list is sorted by "overdue since", never by risk.
- No AI in v1. Who is due follows fixed public rules (G-BA check-up guideline [, DMP intervals]).

## Evidence and tracking
- Source hierarchy: capstone requirements → discovery brief → GitHub Version 2 structure (milestones M1–M6, issues #2–#31) → decisions in `scoping/decision-log.md`. Raise conflicts; don't resolve them silently.
- Close an issue only when its acceptance criteria are met and the evidence is linked.
- Evidence IDs in `scoping/evidence-ledger.md` are stable. Add new entries after the highest existing ID.
- Data feature: labels in the evaluation set are frozen before rule code is written. Baseline and improved versions are scored on the same cases. Don't claim fictional cases are "real data".

## Code conventions
- Python, pandas, SQLite (stdlib), Streamlit, pytest. Keep it minimal: no extra services.
- Eligibility logic is pure functions in `src/`, so tests and evaluation run without the app.
