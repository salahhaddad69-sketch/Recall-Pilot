# User Research Summary: Recall Pilot

*AIPM capstone, module 04 (AI User Research). Version 1.0, 2026-12-11.*

## Recommendation: **REFRAME**

Narrow Recall Pilot to **health check-ups only**, and refocus it on the gap T2med leaves open: getting
**all** eligible patients (including those who rarely visit) onto one list, and **checking that list before
any contact**. First check whether simply configuring T2med's existing recall is enough. That may be the
whole answer.

## What We Did

| Activity | Output | Evidence status |
|---|---|---|
| Desk research: G-BA, KBV, AOK, T2med help, competitor docs, MFA workforce sources | [secondary-research.md](secondary-research.md), E20–E43 | Verified or marked weak/unchecked |
| Four simulated interviews (3 MFAs, 1 practice manager) | [simulated-interviews.md](simulated-interviews.md), SIM-1–4 | **Fictional**; hypotheses only |
| Analysis, hypotheses, personas, journey, opportunities | the other five documents in this folder | Traceable to the records above |

No real MFA, manager or patient has been interviewed yet. No real patient data was used.

## Five Key Findings

1. **T2med already has recall** [E]. Its help documents recall types, a list of all due recalls across
   patients, statuses, letters, print/CSV export, and a consent field with preferred channel
   ([hilfe.t2med.de/recalls](https://hilfe.t2med.de/recalls/)). It also flags due check-ups when a patient's
   record is opened ([hilfe.t2med.de/check-up](https://hilfe.t2med.de/check-up)).
   → The brief's assumption "no existing tool does it" is largely wrong.

2. **But T2med assigns recalls per patient, by hand, and reminds by letter only** [E]. E-mail is "not yet
   finished", and no SMS function was found. Patients who rarely visit and were never assigned a recall
   fall through. → The remaining gap is **bulk eligibility** and **digital channel**, not the list itself.

3. **DMP follow-ups are already well covered** [E]. The interval is set at enrolment, T2med lists expected
   documentations, and the AOK reminds DMP patients itself after 5 or 7 months
   ([AOK Niedersachsen](https://www.aok.de/gp/fileadmin/user_upload/Arzt_Praxis/Publikationen/Niedersachsen/nds_UEbersicht_zu_den_Versichertenremindern.pdf)).
   → Remove DMP from the prototype.

4. **The check-up rule is confirmed** [E]: once at 18–34, every three years from 35
   ([G-BA](https://www.g-ba.de/themen/methodenbewertung/erwachsene/gesundheitsuntersuchungen/)).
   Uptake appears incomplete (about one in four eligible TK members, 2018), but there is no current national
   figure and no number for this practice.

5. **The simulations exposed risks the brief underplays** [SIM, fictional]: full check-up slots, phone load
   after reminders, empty consent fields, and a decision maker who prefers configuring T2med over a new
   tool. None of this is evidence. All of it is now a named hypothesis to test (H4, H5, H9, H10).

## Is Recall Pilot Worth Pursuing?

**Yes, in a narrower form and only after three cheap checks.** The idea isn't new as a category (recall
lists with SMS exist in tomedo and Doctolib), and much of it already exists in T2med. What could still be
valuable for this practice:

- a weekly **check-up** list built by rule, without assigning recalls patient by patient;
- **review checks** that stop wrong contacts (duplicates, "moved", "already booked", invalid numbers,
  "never had one here" for new and young patients);
- **batching** the first backlog.

The capstone's data-powered feature (baseline rule vs. improved rule with review checks, on fictional
data) is unaffected and stays the core of the project.

## What Needs to Change

| Change | From | To |
|---|---|---|
| Problem statement | "Finding due patients takes too long" | "Rare visitors never get onto a recall; the list can't be cleaned before contact" |
| Scope | Check-up **and DMP** | **Check-up only** |
| Competitive assumption | "No tool does it" | "T2med does most of it; test what's missing" |
| Channel | SMS or e-mail | Channel open: letter (exists in T2med), digital only after DPO approval |
| First recommendation option | Build the prototype | **Configure T2med + weekly routine (no build)**, if T1 shows it works |
| Persona | One MFA who can't find patients | Recall owner + front-desk colleague + practice manager |
| Prototype | DMP, A/B wording, charts | Remove DMP; one text; minimal KPIs; batching |

The original project documents are **not** changed by this research. These are recommendations for
the team to decide on.

## Next Steps: Validating With Real MFAs

| # | Step | How | Output | Stop / reframe if |
|---|---|---|---|---|
| 1 | **T1: T2med check** (≤ 1 day) | In the practice's own T2med: can a combined search list all patients ≥ 35 with no check-up in 3 years? Can recalls be assigned in bulk? Is anything already configured? Ask T2med support. | Yes/no + screenshots (no patient data) | Yes → recommend OP1, configuration + routine |
| 2 | **T2: observe 2–3 MFAs + interview 1 manager** (1–2 sessions) | Use the [revised interview guide](simulated-interviews.md#revised-interview-guide-for-real-mfas-3040-minutes). Watch the check-up message, recall list and consent field on screen. | Real records R1…, kept **separate** from SIM records | A routine exists and works → process fix |
| 3 | **T3: counts inside the practice** (totals only) | Overdue check-ups split by last visit; consent yes/no/not set; contact data type; backlog vs. weekly flow; free slots. | 6–8 numbers | Few overdue / few reachable / no slots → stop or reframe |
| 4 | **DPO conversation** | Consent basis, wording, channel. | Written answer | DPO rejects digital contact → letter or consent collection |
| 5 | **T5: prototype test with 3 MFAs** (after 1–3) | Reframed prototype, fictional data, seeded traps. | Time, traps caught, weekly slot named | Fails the pass criteria → stop |

**Research ethics for steps 2 and 5:** participation is voluntary, and MFAs are employees, so the request
must not feel compulsory. No recording without consent; participant codes, not names; no patient data
shown or written down.

## Documents in This Folder

| Document | Contents |
|---|---|
| [secondary-research.md](secondary-research.md) | Sources and verified findings, E20–E43 |
| [simulated-interviews.md](simulated-interviews.md) | Four fictional interviews, moderator review, revised guide |
| [research-analysis.md](research-analysis.md) | Findings by evidence type, the ten analysis questions, pattern table, bias audit |
| [research-hypotheses.md](research-hypotheses.md) | H1–H10, status of the original assumptions, ranked validation questions |
| [user-personas.md](user-personas.md) | Three hypothetical personas and patient segments |
| [current-state-user-journey.md](current-state-user-journey.md) | Check-up and DMP journeys with friction points |
| [product-opportunities.md](product-opportunities.md) | Gap analysis, opportunities, prototype changes, recommendation |
