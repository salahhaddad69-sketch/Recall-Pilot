# 04 — Discovery Synthesis, Stress Test and Prototype Brief

*Lesson: [Synthesize and Stress-Test](../02-ai-product-discovery/04-synthesize-and-stress-test.md).
Version 0.1, 2026-12-09. Evidence IDs refer to the
[evidence ledger](../../../scoping/evidence-ledger.md).*

## Decision Memo

*For a decision maker who did not take part in the work: the practice owner,
the course coaches.*

**Decision needed:** should the team build and test the Recall Pilot
prototype now, research first, reframe, or stop?

**Recommendation: research first.** The idea is plausible, safe and small,
but its central uncertainty is about the *problem*, and a prototype cannot
answer that. We have one internal statement that recall is a problem (E1), and
nothing observed or counted. Three cheap checks come first:

1. **Does T2med already do this?** (T1, at most one day.) If yes, the answer
   is a weekly routine, not a product.
2. **How does recall work today, and where does it break?** (T2, 1–2
   observation sessions.) If it breaks at anything other than *finding*
   patients, the weekly list solves the wrong step.
3. **How many patients are overdue, reachable, and can be seen?** (T3, counts
   made inside the practice.) If few, the tool helps few.

A clickable prototype with fictional data may be built in parallel (at most
two days) so it is ready, but it is **tested with MFAs only if checks 1–3 do
not stop the work.**

**What would change this recommendation:**

| If we find… | We recommend… |
|---|---|
| T2med lists due patients and can contact them with little effort | **No-build:** a weekly routine with an owner (O1) |
| No working routine, and finding patients is the bottleneck | **Prototype test** with 3 MFAs (T5) |
| DMP follow-ups are booked forward or reliably recalled | Drop DMP; check-up only; book-forward (O4) for DMP |
| Few patients have consent or working contact details | **Reframe** to consent collection, letter or phone |
| No free slots | **Reframe** to capacity |
| Few patients overdue | **Stop** |

**What remains unproven even if everything passes:** whether reminded
patients actually book more often. Only a pilot run by the practice itself
(T4) could show that.

## Discovery Synthesis

### 1. Decision

Prototype / research first / reframe / stop for O3, the weekly due list with
neutral reminders, at Praxis Dr. Balan.

### 2. Users and Context

One MFA, once a week, deciding which due patients to remind
([02](02-users-and-problems.md)). Affected: patients due for a check-up or
DMP follow-up, in four groups that differ by visit frequency and
contactability (P1–P4). Only P2 (rare visitors with consent) clearly benefits
from a reminder list.

### 3. Evidence, Weighted

| Source | Relevance | Directness | Independence | Limitation |
|---|---|---|---|---|
| E1 project owner's statement | High | Low: a view, not an observation | **None**: same person proposed the project and works at the practice | Single source |
| E2 T2med in use | High | High | Same person | Says nothing about recall functions |
| E3, E6, E7 external rules | High | – | Independent once checked | **Not yet checked [X]** |
| E4–E15 | Varied | None: inference or assumption | – | Untested |

**All evidence about the practice comes from one person.** Repeating it
across the brief, the review and this synthesis does not make it stronger.
No percentages or frequencies are given anywhere, because no study supports
them.

### 4. Insights (Provisional)

Written in the lesson's insight format, with "observed" replaced by
"reasoned", because nothing has been observed yet.

> **I1.** We reasoned that many due patients are caught when they visit
> anyway (E11), and that DMP patients visit regularly (E9). This may mean the
> gap is concentrated in rare visitors (P2), who are also the least likely to
> have consent and contact data (E12). If true, the list's reach is much
> smaller than "all due patients". We still need to test this with T2
> (observation) and T3 (counts by last-visit date).

> **I2.** We reasoned that the cause of the gap is unknown (E1 vs. E5). It may
> be missing ownership rather than missing time, because recall has no fixed
> slot. If true, a routine (O1) beats a tool. We still need T2 to show where
> today's process stops.

> **I3.** We reasoned that a neutral message (E14) protects privacy but may
> produce calls. If true, the time saved on searching is spent on the phone.
> We still need the MFAs' judgement in T5 and the data protection officer's
> view on wording.

### 5. Opportunity

HMW1: help the MFA make sure due patients are reminded, with little effort,
never contacting a patient without consent or revealing health information
([03](03-opportunity-portfolio.md#opportunity-questions)).

### 6. Alternatives

Today's process; O1 routine with existing tools (the simpler alternative O3
must beat); O2 counter prompt; O4 book-forward (likely better for DMP); O5 AI
(rejected). Detail: [03](03-opportunity-portfolio.md).

### 7. Risks That Could Invalidate the Direction

| Risk | IDs | Test |
|---|---|---|
| An existing tool already does it | E2, E9 | T1 |
| The bottleneck is not finding patients | E5, E11 | T2 |
| Few overdue, few reachable, no slots | E4, E12, E15 | T3 |
| The list contains many patients who aren't really due | E10 | T3 estimate |
| Reminders cause more work than they save | E14 | T5 |
| The capstone doesn't accept a rule-based feature on synthetic data | E16, E17 | Ask the coaches |

### 8. Recommendation

**Research first.** See the decision memo above.

## Stress Test

Questions from the perspectives the lesson requires, ranked by how much the
answer could change the decision. Answers use **available evidence only**.

| Rank | Perspective | Hardest question | Available evidence | Changes the decision? |
|---|---|---|---|---|
| 1 | Decision maker who prefers today's way | "Can't T2med already do this, if someone just did it every Monday?" | None (E2 only) | Yes: no-build. → T1 |
| 2 | Operator (MFA) | "Where does recall actually fail today? Are you sure it's the searching?" | None (E5 is an assumption) | Yes: reframe. → T2 |
| 3 | Finance | "How many overdue patients are we talking about, and how many extra visits a month?" | None | Yes: stop if small. → T3 |
| 4 | Affected patient | "I never gave you my number for this. Why are you texting me?" | E6 [X], E18 (consent lock) | Yes, if consent coverage is low. → T3, data protection officer |
| 5 | Privacy or legal reviewer | "Does a text from an internal medicine practice already reveal something about my health on a shared phone?" | E6 [X], E14 | May change message and channel. → data protection officer |
| 6 | Operator (MFA) | "Who answers the calls your reminders trigger?" | E14 [A] | Yes, if net workload rises. → T5 |
| 7 | Patient who doesn't want the change | "I already had my check-up at my old doctor." | E10 [I] | Affects list quality, not direction. → T3 estimate, exclusion rule |
| 8 | Technical lead | "How would this ever read from T2med, and who maintains it?" | E2; integration out of scope | Not for the capstone; decisive for any real use. → Later |
| 9 | Practice manager | "Do we have the slots if this works?" | E15 [A] | Yes: reframe to capacity. → T3 |

**Unanswered by any evidence: ranks 1–3, 6 and 9.** That is the case for
researching first.

## Prototype Brief

*Ready for when the gate is passed (T1–T3 haven't stopped the work). Full
specification: [master concept §4](../critical-review/03-refined-master-concept.md#4-the-smallest-workflow-that-tests-it).
The prototype contract (deliverable 6) is written from this brief in module 03.*

| Element | Content |
|---|---|
| Target user | One MFA at Praxis Dr. Balan |
| Task | Review this week's due patients and send neutral reminders to the right ones |
| Learning question (one) | Can an MFA review a weekly list faster than today's process, without contacting a single patient they shouldn't, and would they make it a weekly habit? |
| Core flow | Weekly list (sorted by "overdue since") → review (consent lock, removal with a reason) → preview of one neutral German message → simulated send → status ("reminded on [date]"; back on the list after 8 weeks with no visit; closed after 2 reminders **[A]**) |
| Necessary states | Nobody due; first-run backlog; patient without consent; patient removed with a reason; one failed send (invalid number); 3 seeded review traps |
| Responsible-AI constraints | No AI (E16); fictional data only, labelled on screen (E17); MFA approves every send; no contact without consent (E18); message names no illness |
| Simulated and labelled | Every patient, date and note; reading from T2med; sending; booking |
| Non-goals | Booking; phone or letter; patient replies; other recall types; risk ranking; T2med integration; any real data; any AI |
| Cannot prove | Whether real T2med data is clean enough; whether patients book |
| Timebox | At most 2 days of building |

## Quality Gate

| Check | Status |
|---|---|
| Conclusions trace to sources or labelled inference | Yes: every row carries IDs or labels |
| Contradictory evidence remains visible | Yes: [contradiction log](../../../scoping/evidence-ledger.md#contradiction-log) and insights I1–I3 |
| Concept compared with a simpler alternative | Yes: O1 is the alternative O3 must beat |
| Prototype has one primary learning question | Yes |
| Team can explain what would stop or change it | Yes: decision memo table |
