# 05 — Outstanding Questions and Evidence Gaps

*Ranked by their effect on the build / reframe / stop decision, then by how
cheaply they can be answered. "Kills" means the answer alone can end the
project or a recall type.*

## Tier 1: Can stop the project. Answer before building anything beyond the 2-day prototype.

| # | Question | Kills? | Cheapest method | Owner (proposed) | Effort |
|---|---|---|---|---|---|
| 1 | **Q0:** Does the practice perform and bill Gesundheits-Check-ups? Which DMPs does it run? | Yes, per recall type | Ask the practice manager | Chris | Minutes |
| 2 | **Q3:** Can T2med (or the practice's booking tool) already list due patients and send reminders? With how much effort? | Yes: no-build | Vendor documentation, support ticket, look in the live system | Salah or Kashif + Chris | ≤1 day |
| 3 | **Q1:** How are due patients found and reminded today, separately for check-up and DMP? Where does the process stop? How long does it take? | Yes: process fix or reframe | Observe 2–3 MFAs, interview 1 doctor | Chris + second reader | 1–2 sessions |
| 4 | **Who is the source of E1?** The project owner (IT) or the practice owner (Dr. Balan)? | No, but it changes the weight of the only evidence | Ask | Chris | Minutes |

## Tier 2: Can reframe the project. Answer before the MFA test.

| # | Question | Effect | Method |
|---|---|---|---|
| 5 | **Q2:** How many patients are overdue, by recall type? What threshold counts as "meaningful", set **before** counting? | Stop for a recall type below the threshold | Count inside the practice; totals only |
| 6 | **Q4:** What share of due patients has recorded consent for SMS or e-mail and a working number or address? Is consent even stored in a field T2med can query? | Reframe to letter, phone or collecting consent | Count inside the practice |
| 7 | **Q5:** Are there free check-up and DMP slots for the extra patients? | Reframe to capacity | Practice manager + calendar |
| 8 | How large would the **first list** be (the backlog), and what weekly flow comes after it? | Changes the workflow (a cap per week, sort order) | Derived from Q2 |
| 9 | What share of 18–34-year-olds would show as due only because a check-up elsewhere isn't recorded? | Measures false positives by design | Estimate from Q2; ask MFAs |

## Tier 3: Shapes the design. Answer during or after the MFA test.

| # | Question | Effect | Method |
|---|---|---|---|
| 10 | Does a vague neutral message cause more phone calls than it saves? Which wording would the data protection officer accept? | Message wording; workload claim | MFA judgement in Q6; data protection officer review |
| 11 | After how long, and how many times, should a non-responding patient be reminded again? | Reminder lifecycle rule (8 weeks / max. 2 is a placeholder) | MFA and doctor input |
| 12 | Which information on screen does an MFA need to catch a wrong patient that rules can't catch? | Columns in step 1 | Q6: which traps are caught, and how |

## External Facts to Verify (all marked [X])

| ID | Fact | Authoritative source to check |
|---|---|---|
| E3 | Check-up eligibility (commonly cited: once 18–34, every 3 years from 35) | Current G-BA Gesundheitsuntersuchungs-Richtlinie |
| E7 | Follow-up and documentation intervals per DMP | DMP rules of the programmes the practice runs (G-BA DMP-A-RL / regional KV contracts) |
| E6 | Whether and how consent is needed for SMS or e-mail recall reminders | The practice's data protection officer. The team does not interpret the law itself. |
| – | Whether the capstone accepts a synthetic dataset as "a credible source" | Course coaches |

## Evidence That Does Not Exist Yet and Cannot Be Produced in the Capstone

- **Booking uplift** (do reminded patients book more often?). Only a real
  pilot inside the practice can show it, run under its data protection rules
  and reporting totals only. The final recommendation must say so plainly.
- **Real data quality in T2med** (duplicates, outdated contacts, missing death
  or move flags). The prototype and the fictional dataset can't show it. Q4
  gives a first indication.

## Process Gaps

- Evidence ledger file missing (`scoping/evidence-ledger.md`).
- Data protection officer: no name, no date.
- Presentation dates unknown.
- Only one team member can access the practice; no fallback.
- AI collaboration log empty, although the brief and this review were
  AI-assisted.
