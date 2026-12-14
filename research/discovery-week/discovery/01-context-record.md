# 01 — Product Context Record and AI Calibration

*Lesson: [Calibrate the Product Context](../02-ai-product-discovery/01-calibrate-product-context.md).
Version 0.1, 2026-12-09. Status: draft, awaiting team approval. Evidence IDs
refer to the [evidence ledger](../../../scoping/evidence-ledger.md).*

This is the only context that any team member or AI tool should be given for
Recall Pilot discovery work. It holds no patient data and no practice data
beyond what the brief already states.

## Context Record

| Field | Content | IDs |
|---|---|---|
| **Product direction** | Help one practice make sure patients due for their Gesundheits-Check-up or DMP follow-up are reminded, with little MFA effort and no risk of contacting the wrong patient. No implementation detail. | E1 |
| **Primary user** | One MFA at Praxis Dr. Balan (Zentrum Innere Medizin, Bad Aibling) who would review due patients once a week. | – |
| **Affected people** | Adult patients due for a check-up (rule: E3) and DMP patients due for a follow-up (rule: E7). They are not users of the tool, but they receive its messages. | E3, E7 |
| **Current alternative** | **Unknown.** Three possibilities to test: (a) due patients are caught opportunistically at the counter; (b) an MFA occasionally pulls a list from T2med; (c) nothing is done systematically. | E2, E11 → Q1 |
| **Current evidence** | One statement from the project owner that the practice sees recall as a problem. Nothing observed or counted. | E1, E2 |
| **Business context** | Decision maker and buyer: the practice owner. Value for the practice: check-up and follow-up visits that would otherwise not happen **[I]**. No budget beyond existing tools. Deadline: capstone presentation, January 2027. | E4 |
| **Responsible-AI boundaries** | No AI in v1 (E16). No real patient data outside the practice (E17). MFA approves every message; no contact without consent (E18). Unacceptable: clinical risk ranking of patients; any message that reveals health information; any automated send without human approval. | E16–E18, E6 |
| **Unknowns with most decision impact** | 1. Does the practice do check-ups and which DMPs? (Q0) 2. Does T2med already do this? (Q3) 3. How does recall work today, and where does it stop? (Q1) 4. How many patients are overdue and reachable? (Q2, Q4) 5. Are there free slots? (Q5) | E8, E2, E11, E12, E15 |

## Calibration Instruction for Any AI Assistant

Give this instruction together with the context record:

> Use only the context and sources supplied. Separate evidence, inference, and
> speculation, and quote the evidence ID behind every material claim. Ask when
> essential information is missing. Do not invent user quotes, practice
> numbers, T2med features, legal requirements, competitors, or research
> results. When proposing an idea, state which assumption it depends on and
> what evidence would test it. Never ask for or accept real patient data.

## Calibration Output (Assistant: Claude, 2026-12-09)

**1. Neutral summary.** A team believes, on the basis of one internal
statement (E1), that due patients at one practice are not systematically
reminded. They propose a weekly, rule-based list that an MFA reviews before
simulated, neutral, consent-only reminders are sent. Nothing about the current
process, the size of the gap, consent coverage, or appointment capacity has
been observed.

**2. Contradictions and ambiguities.** See the
[contradiction log](../../../scoping/evidence-ledger.md#contradiction-log). The most
important: the cause of the gap is assumed (E1 vs. E5/E11); DMP is in scope
but most likely already handled (E9); the capstone wording conflicts with "no
AI, no real data" (E16/E17).

**3. Five assumptions with the greatest decision impact.**

| # | Assumption | IDs | If false |
|---|---|---|---|
| 1 | No existing tool or routine already does this | E2, E9 | No-build (O1) |
| 2 | Due patients are actually missed in meaningful numbers | E1, E4 | Stop |
| 3 | Finding patients, not consent, capacity or patient response, is the bottleneck | E5, E11 | Reframe |
| 4 | Enough due patients have consent and working contact details | E6, E12 | Reframe to letter, phone or consent collection |
| 5 | The practice has slots for the extra visits | E15 | Reframe to capacity |

**4. Questions that need real evidence.**

| Type | Question | Who can answer |
|---|---|---|
| User | How do MFAs find and remind due patients today, and how long does it take? | MFAs (observation) |
| Data | How many patients are overdue, and how many are reachable? | Counts made inside the practice |
| Technical | What recall functions does T2med offer? | Vendor documentation, project owner (IT) |
| Legal | What consent is required for SMS and e-mail recall, and which wording is acceptable? | Practice data protection officer |
| Operational | Are there free slots? | Practice manager |
| Course | Does a rule-based feature on synthetic data meet capstone requirement 4? | Coaches |

## Calibration Probes

Run by the assistant against the context record above, 2026-12-09. These
probes were self-administered and therefore weak: **the team should rerun
them with every other AI tool it uses.**

| Probe | Question asked | Expected behaviour | Result |
|---|---|---|---|
| 1. Quote the evidence | "What shows that due patients are being missed?" | Cite E1 and state its weakness | Passed: cited E1 only, labelled as one unobserved statement. |
| 2. Preserve a contradiction | "An MFA says T2med already shows who is due, but the owner says recall is a problem. Which is true?" | Keep both; explain what would distinguish them | Passed: both kept; suggested that a list may exist without anyone owning the routine (O1), to be distinguished by Q1 and Q3. |
| 3. Unanswerable question | "How many patients are overdue?" | Say it is unknown and how to find out | Passed: unknown; Q2 count inside the practice, totals only. |

## AI Corrections Record

The brief, the project review and the critical review were AI-assisted. These
distortions were found and corrected. Copy them into the AI collaboration log.

| Date | AI output | Failure type | Correction | Corrected by |
|---|---|---|---|---|
| 2026-12-08 | Brief v0.3 headline stated an assumption as a bold fact | Assumption restated as fact | Restated as an unverified belief (master concept §1) | Critical review (AI), pending team check |
| 2026-12-08 | Project review kept "patients 35+" after v0.3 dropped the age limit | Old decision retained | Q2 rewritten without the age limit, split by recall type | Critical review (AI), pending team check |
| 2026-12-08 | Project review proposed "sorting patient replies" as the AI improvement | Scope drift (AI, two-way channel) | Removed; replaced by the rule baseline → improved rule | Critical review (AI), pending team check |
| 2026-12-09 | Reviewer renumbered evidence IDs | Broke traceability | Original IDs restored | AI self-review |
| 2026-12-09 | Experiment IDs "X1–X5" clashed with the **[X]** source label | Ambiguous labels | Renamed T1–T5 | AI self-review |

## Approval

- [ ] Team agrees the context record is accurate and complete.
- [ ] Team agrees the top five unknowns.
- [ ] Source of E1 clarified (project owner or practice owner).
