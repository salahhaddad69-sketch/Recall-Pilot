# Evidence Ledger and Opportunity Record: Recall Pilot

*Version 0.1, 2026-12-09. Concept reference:
[master concept](../research/discovery-week/critical-review/03-refined-master-concept.md). Discovery
detail: [`discovery/`](../research/discovery-week/discovery/).*

Use stable IDs so claims can be traced from source material into discovery,
prototype, research, roadmap, and backlog decisions. IDs E1–E7 come from the
discovery brief and never change. New entries start at E8. **No research with
MFAs, patients or practice data has taken place yet**: every row below is
either the project owner's statement, an inference, an assumption, an
unchecked external source, or a decision.

Types: **E** evidence · **I** inference · **A** assumption · **D** decision ·
**X** external source still to be checked.

## Evidence Ledger

| ID | Claim or observation | Type | Source and date | Confidence | Limitation | Next action |
|---|---|---|---|---|---|---|
| E1 | The practice sees recall as a real, current business problem. | E | Statement by the project owner (IT role at the practice), 2026-12-07 | Low–medium | One person, who also proposed the project; not observed; unclear whether the practice owner said it too. | Clarify the source; test with Q1 and Q2. |
| E2 | The practice runs on T2med. | E | Project owner's IT role, 2026-12-07 | High | How T2med supports recall is unknown. | Q3 |
| E3 | Adults are entitled to a Gesundheits-Check-up at fixed age-based intervals (commonly cited: once 18–34, every three years from 35). | X | G-BA Gesundheitsuntersuchungs-Richtlinie, not yet checked | Medium | Rule not verified against the current version. | Check the current version of the guideline. |
| E4 | Missed check-ups and follow-ups cost patients early detection and cost the practice visits. | I | General reasoning, brief v0.3 | Low | No practice numbers. | Q2 gives the size. |
| E5 | MFAs lack time to find due patients manually. | A | Common belief about GP practices, brief v0.3 | Low | Not observed. | Q1 |
| E6 | SMS and e-mail reminders need recorded patient consent. | X | German data protection and competition law, not yet checked | Medium | No legal interpretation by the team. | Data protection officer |
| E7 | DMP patients have follow-ups at fixed intervals set by their programme. | X | DMP programme rules, not yet checked | Medium | Programmes run by the practice unknown. | Q0, then check per programme |
| E8 | The practice provides GP-type care, including check-ups and DMP. | I | Practice name ("Zentrum Innere Medizin") and the Hausärzte network reference in brief v0.3 | Medium | Not confirmed; a specialist internal medicine practice might not do check-ups. | Q0 |
| E9 | DMP patients are in regular contact with the practice, and DMP follow-ups are often already supported by practice software. | I | Reasoning from how DMP documentation works; review 2026-12-09 | Low–medium | Not checked for T2med or this practice. | Q1, Q3 |
| E10 | Check-ups done at a previous practice are invisible in this practice's records, so some patients (especially 18–34) will appear due when they are not. | I | Follows from E3 + single-practice records | Medium | Size unknown. | Estimate during Q2. |
| E11 | Many due patients are already caught when they visit for another reason; a proactive list mainly targets patients who rarely visit. | A | Reviewer reasoning, 2026-12-09 | Low | Not observed. | Q1 |
| E12 | Patients who rarely visit are less likely to have recorded consent and current contact data. | A | Reviewer reasoning, 2026-12-09 | Low | Not observed. | Q4, split by last-visit date |
| E13 | Reviewing a weekly list of 20 patients takes about 15 minutes. | A | Brief v0.3 | Low | No baseline; the first run is a backlog, not 20 patients. | Q1 baseline, Q6 |
| E14 | A neutral, non-specific reminder leads to bookings without causing many extra phone calls. | A | Brief v0.3 message design | Low | Neutrality and actionability conflict. | Q6 (MFA judgement), data protection officer |
| E15 | The practice has free check-up and follow-up slots for reminded patients. | A | Brief v0.3 | Low | Not checked. | Q5 |
| E16 | No AI in the first version; due status follows fixed rules. | D | Brief v0.3, 2026-12-08 | – | Conflicts with the capstone data-feature wording; see contradiction log. | Coach confirmation of the C4 proposal |
| E17 | No real patient data in any external tool, the prototype or course material; only totals leave the practice. | D | Brief v0.3, 2026-12-08 | – | – | – |
| E18 | An MFA approves every message; patients without recorded consent can't be selected. | D | Brief v0.3, 2026-12-08 | – | – | – |
| E19 | Research first; prototype timeboxed to 2 days; MFA test only after Q0–Q3. | D (proposed) | Critical review, 2026-12-09 | – | Pending team agreement. | Team decision |

## Contradiction Log

| Evidence IDs | Tension or contradiction | Possible explanation | What would distinguish it? |
|---|---|---|---|
| E1 vs. E5, E11 | The practice says recall is a problem, but the cause is unknown. Patients may be missed because of time, or because nobody owns the routine, or the gap may be small because most patients are caught at the counter. | One stakeholder's view of a symptom, not a diagnosis. | Q1 observation: where the process actually stops; Q2 count. |
| E3 vs. E10 | "The rule is simple and fixed", yet the list will contain patients who are not really due. | The rule is simple; the practice's records are incomplete. | Q2: share of "never had one" patients who are new to the practice or aged 18–34. |
| E9 vs. brief v0.3 scope | DMP was added to scope, but it is the recall type most likely already handled. | DMP was added for completeness, not because of evidence. | Q1 and Q3, split by recall type. |
| E13 vs. E10, first run | "20 patients, 15 minutes a week" vs. a first list that could be a large backlog. | The estimate describes the steady state only. | Q2: backlog size and weekly flow. |
| E14 vs. E6 | The message must reveal nothing medical, but a vague message may not lead to bookings and may cause calls. | Privacy and actionability pull in opposite directions. | Q6: MFA judgement on calls; data protection officer review of wording. |
| E16, E17 vs. capstone requirement 4 | No AI and no real data vs. "one data-powered feature using real data … or another credible source". | The course requirement is broader than AI; a rule-based feature may qualify. | Coach confirmation that the rule baseline → improved rule on synthetic data qualifies. |
| Hypothesis vs. prototype | The hypothesis claims "more patients book"; the prototype cannot measure booking. | The prototype tests the workflow, not the value. | Only a pilot run inside the practice (T4 in the opportunity portfolio). |

## Opportunity Portfolio

Detail, comparison and experiment cards:
[`discovery/03-opportunity-portfolio.md`](../research/discovery-week/discovery/03-opportunity-portfolio.md).

| Opportunity | User and job | Mechanism | Evidence IDs | Key assumption | Simpler alternative | Cheapest useful test |
|---|---|---|---|---|---|---|
| O1 Recall routine with existing tools | MFA: make sure due patients are reminded | Process: an owner and a weekly slot, using whatever T2med already offers | E2, E5, E9 | T2med can already list due patients (and perhaps send) | Today's process | T1 capability check (≤1 day) |
| O2 Prompt at the counter | MFA: offer the check-up or follow-up when a due patient is already in the practice | Visibility: due status shown at check-in | E11 | Most due patients do visit for other reasons | O1 | T2 observation of check-in |
| O3 Weekly due list + neutral reminder (Recall Pilot) | MFA: remind due patients who don't come in, safely, in little time | Rules-based list, human review, one-click simulated reminder | E1, E5, E13, E14, E16–E18 | Finding patients is the bottleneck; enough are reachable | O1 | T2 + T3, then T5 prototype test |
| O4 Book-forward | Doctor/MFA: book the next follow-up before the patient leaves | Redesign: the next appointment is set at the current visit, so no recall is needed | E9 | DMP patients accept a booked date months ahead | O1 | T2: ask MFAs how DMP follow-ups are booked today |
| O5 AI-ranked or AI-written reminders | MFA: prioritise or personalise reminders | AI augmentation | – | A ranking or a text is the bottleneck | O3 | **Not tested**: outside scope (E16), no data, and no evidence of need |

## Discovery Recommendation

- **Decision:** **research first.**
- **Recommended opportunity:** O3 (weekly due list + neutral reminder) stays
  the concept to prototype, but only after T1–T3. O1 is kept as the simpler
  alternative it must beat; O4 is kept for DMP.
- **Evidence supporting the recommendation:** E1 (one stakeholder sees a
  problem); E16–E18 (a safe, small mechanism is defined). Nothing observed
  yet: the central uncertainty is about the problem itself, which a prototype
  cannot answer.
- **Strongest contradictory evidence:** E9 and E11 (inferred and assumed):
  existing routines, software or counter prompts may already cover most
  patients, especially for DMP.
- **Evidence that would change the recommendation:**
  - to **prototype (test with MFAs):** Q0 confirms both recall types, T1 finds
    no adequate existing function, and T2 shows no working routine;
  - to **reframe:** T3 shows few reachable patients (→ consent or letter), no
    free slots (→ capacity), or DMP already handled (→ check-up only, or O4);
  - to **stop / no-build:** T1 shows T2med already produces the list and
    sends reminders with acceptable effort (→ O1), or Q2 shows few overdue
    patients.
