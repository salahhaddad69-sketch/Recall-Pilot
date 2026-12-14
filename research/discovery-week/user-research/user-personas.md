# Provisional User Personas: Recall Pilot

*AIPM capstone, module 04. Version 1.0, 2026-12-11.*

> **HYPOTHETICAL PERSONAS.** These personas are provisional. Their **context** draws on desk research
> (marked with evidence IDs). Their **goals, frustrations and quotes** come from the **fictional**
> simulated interviews and our own assumptions. They describe who to recruit and what to ask, not what
> real MFAs think. Replace them after T2 (observation of 2–3 real MFAs).

Evidence IDs refer to [secondary-research.md](secondary-research.md) (E20+) and the project ledger (E1–E19).
SIM records are fictional ([simulated-interviews.md](simulated-interviews.md)).

---

## P1 — The Recall Owner (primary user)

*Based mainly on SIM-2 (fictional). Hypothetical.*

| | |
|---|---|
| **Role** | MFA with back-office duties: billing, DMP export, vaccination recall; the team's "T2med person". |
| **Context (sourced)** | Works in T2med (E2), which has recall types, a recall list, a consent field and letters (E33–E39). Part of a workforce under documented strain (E22). |
| **Job to be done (our wording)** | "Once a week, get the patients who are due onto one list, take out the ones I shouldn't contact, and send the rest a reminder, without anyone getting the wrong message." |
| **Goals (simulated)** | Fewer manual steps; one place to work; no wrong contacts; manageable portions. |
| **Frustrations (simulated)** | Assigning recalls one by one; empty consent fields; letters that bounce; no way to see if reminders worked. |
| **Current workaround (simulated)** | Combined search, then manual recall assignment, then letters, mainly for vaccination campaigns. Nothing for check-ups. |
| **Would adopt if (simulated)** | It works inside T2med or with no extra login; she sees every text before it goes out; the DPO has approved it. |
| **Would reject if (simulated)** | A separate tool; a duplicate DMP list; a 600-patient first run. |
| **Open questions for real research** | Does this role exist in the practice? Is recall anyone's job? How long does a vaccination recall actually take? |

## P2 — The Front-Desk MFA (affected colleague, possible blocker)

*Based on SIM-1 and SIM-3 (fictional). Hypothetical.*

| | |
|---|---|
| **Role** | Reception and phone; part-time or full-time; long experience. |
| **Context (sourced)** | Sees T2med check-up messages when a patient's file is opened (E41). Workforce strain (E22); worry about errors linked to poor organisation (E23). |
| **Job to be done (our wording)** | "Get through the phone and the counter without mistakes, and offer patients what's due while they're here." |
| **Goals (simulated)** | Fewer calls; no surprises; correct patient data. |
| **Frustrations (simulated)** | Morning phone peak; new systems; full appointment book. |
| **Relationship to Recall Pilot** | Not the user, but **absorbs the consequences**: the calls and bookings that reminders trigger (H9). |
| **Would support if (simulated)** | Reminders don't add calls; data checks save trouble at the counter. |
| **Would block if (simulated)** | Reminders create calls she can't place in the calendar. |
| **Open questions for real research** | How many calls does a recall campaign create today? When could a reminded patient actually get a slot? |

## P3 — The Practice Manager (decision maker)

*Based on SIM-4 (fictional). Hypothetical. Not modelled on any real person at Praxis Dr. Balan.*

| | |
|---|---|
| **Role** | Staffing, software contracts, QM, data-protection coordination; reports to the practice owners. |
| **Context (sourced)** | Pays for T2med, which already contains recall functions (E33–E40). Digital reminders need consent and, with an external provider, an AVV (§3, [E-weak]). |
| **Job to be done (our wording)** | "Decide whether proactive recall is worth staff time, and do it in a way the DPO accepts." |
| **Decision criteria (simulated)** | MFA time saved or spent; billable visits the practice can actually handle; DPO approval; no new licence. |
| **Preferred route (simulated)** | Configure existing T2med functions; ask the vendor; avoid a new tool. |
| **Needs before deciding (simulated)** | Three numbers: overdue, reachable, bookable (= Q2, Q4, Q5). |
| **Open questions for real research** | Who decides software and workflow changes in this practice? Is the check-up a priority for the owners? |

---

## Patient Segments (affected group, not interviewed)

From the existing persona slide and the discovery work, refined by the desk research.
Patients are not interviewed in this project.

| Segment | Reached today by | Recall Pilot relevance |
|---|---|---|
| Frequent visitors | T2med check-up message at the counter (E41) | Low: already caught (H2). |
| DMP patients | Enrolment interval, DMP overview, insurer reminders (E27–E29, E43) | Low: proposed to leave scope (H3). |
| Rare visitors with consent and contact data | Nobody, unless a recall is assigned | **Main target.** Size unknown (T3). |
| Rare visitors without consent | Nobody; must not be contacted digitally | Shown, never contacted; maybe consent collection at next visit. |
| New or young patients "never had one here" | Wrongly appear due (E10) | Needs a review flag, not a reminder. |

## What Changed From the Earlier Persona

The earlier persona slide ("The recall MFA") assumed one MFA whose problem was **finding** patients.
This research splits it into an **owner** (P1), a **colleague who absorbs the consequences** (P2) and a
**decision maker** (P3). It also suggests the owner's problem may be **setup and data quality**, not finding.
