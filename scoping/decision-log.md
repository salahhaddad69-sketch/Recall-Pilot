# Decision Log

Newest first. Each entry: date, decision, who decided, reason, evidence, consequences.

## Open decisions

| ID | Question | Options | Recommendation | Blocks |
|---|---|---|---|---|
| C1 | Is DMP follow-up in scope? | (a) check-ups + DMP, as in the Version 2 project prompt; (b) check-ups only, as in the team reframe of 2026-12-11 (course repo commit `2a8ead9`, `research/discovery-week/user-research/user-research-summary.md`) | Decide explicitly; (b) unless DMP was deliberately brought back. Issue #6 (discovery decision) confirms with M1 evidence. | Eligibility rules, test set, issue texts marked [DECISION] |
| C2 | How does the data feature meet "evaluated on real data"? | A fictional only · B real public rules + fictional cases · C B + real practice totals · D counts-only run inside the practice | B+C as the guaranteed path, D as a stretch goal; **ask Dan** | Issues #4, #7, #13, #14 |
| C3 | Final presentation length | 12–15 min (capstone requirements) vs 10–12 min (project prompt) | 12–15 min; confirm with Dan | Issue #31 |
| C4 | Milestone due dates | M1 is due 2026-12-16, which isn't realistic; no midpoint date | Set real dates for the midpoint and final; move M1 back | Board Roadmap view, issue #28 |
| C5 | Brief version | v0.3 (team-approved) vs v0.4 (proposed by the review) | v0.3 is the reference copy; adopt v0.4 changes one by one, logged here | — |

## Decisions

### D-003 · 2026-12-14 · Lean repository structure
- **Decision:** Use the structure in the README. Create folders and files only when an issue needs them; no empty placeholder documents.
- **Who:** Team (approved in the planning session).
- **Reason:** Avoid documentation that duplicates other documents or shows activity without progress.

### D-002 · 2026-12-14 · This repository is the capstone home
- **Decision:** `salahhaddad69-sketch/Recall-Pilot` holds all capstone work. Discovery Week outputs were **copied** (not moved) from the course repo at commit `2a8ead9` into `research/discovery-week/`. The evidence ledger continues in `scoping/evidence-ledger.md`. The course repo was not changed.
- **Who:** Team.
- **Consequence:** The course repo's note "Make this team repo the only home for the project" (commit `387d822`) no longer applies to capstone work.

### D-001 · 2026-12-14 · GitHub Version 2 structure applied, plus 5 gap issues
- **Decision:** Milestones M1–M6 renamed to the exact Version 2 titles. Labels `discovery`, `design`, `prototype`, `safety`, `testing` created. The 25 agreed issues plus 5 approved gap issues created (#2–#31), all on the "RECALL PILOT-Project" board in Backlog.
- **Gap issues:** feasibility analysis (M1), goals and roadmap (M2), labelled evaluation set + baseline rule (M3), improved rule + comparison (M3), midpoint presentation (M6).
- **Who:** Team (approved in the planning session).
- **Reason:** No Version 2 issue covered capstone deliverables 2, 3 and 4 or the mandatory midpoint presentation.

### Carried over from Discovery Week
- 2026-12-11 · Team reframed to health check-ups only; DMP out of scope (course repo commit `2a8ead9`). **Now contested; see C1.**
- 2026-12-08 · No AI in the first version; who is due follows fixed rules (brief v0.3, ledger E16).
- 2026-12-08 · No real patient data in any external tool, the prototype or course material (E17).
- 2026-12-08 · An MFA approves every message; no contact without recorded consent (E18).
