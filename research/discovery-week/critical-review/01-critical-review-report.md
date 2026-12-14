# 01 — Critical Review Report

*Reviewed: discovery brief v0.3 and project review (2026-12-08). Baseline: the
brief. Labels: **[E]** evidence, **[I]** inference, **[A]** assumption, **[D]**
decision, **[X]** external fact still to be checked.*

## 1. Overall Assessment

The brief is unusually disciplined for a first draft. It names one problem,
labels its claims, lists stop conditions, keeps AI out, keeps real data out,
and has an MFA approve every message. That discipline is worth protecting.

Its weakness is not in its structure but in what sits under it:

- **No observed evidence yet.** Every claim about the practice comes from one
  source: E1, a statement by the project owner, who is also the person who
  proposed the project. Nothing has been watched or counted.
- **The headline is an assumption written as a fact.** "Patients … don't get
  reminded, because nobody … has time" combines two separate assumptions (due
  patients are missed; the cause is time). Both are unverified, and the
  solution only works if the second one is true.
- **The prototype tests usability, not value.** The hypothesis is that *more
  due patients book*. The prototype can only show that an MFA *can* use a list.
  The brief says this openly, but its pass criteria are still presented as the
  test of the concept.
- **v0.3 widened the scope without evidence.** DMP follow-ups were added in a
  commit with no new evidence, and the "why the check-up" reasoning was not
  extended to cover them.

**Verdict in one line:** a well-formed hypothesis with no evidence behind it.
The right decision for now is **research first**: answer Q1–Q3, and spend no
more than two days on the prototype until they are answered.

## 2. Strengths

| Strength | Why it matters |
|---|---|
| One problem, one user, one practice, one journey | Makes the work testable inside a four-week capstone. |
| Explicit stop and reframe conditions, written before any research | Protects the team from confirmation bias. Rare and valuable. |
| "No AI in v1", with a reason (a fixed rule is enough and is easier to check) | Proportionate. Avoids inventing an AI feature to satisfy the course. |
| Real patient data never enters the prototype or any external tool | Correct boundary for a student team in a medical setting. |
| Human approval before every send; patients without consent can't be ticked; removal requires a reason | The right controls for the material risks. |
| Neutral message that names no illness | Reduces disclosure risk on shared phones and inboxes. |
| An existing tool and a process fix are kept as real alternatives (Q3) | The no-build option is still on the table. |
| Simulated parts are named and labelled on screen | Honest prototype contract. |

## 3. Weaknesses

### W1. The problem is assumed, and so is its cause

The brief treats "finding due patients takes too long" as the bottleneck. At
least five other explanations would make a weekly list useless or secondary:

| Possible real bottleneck | If true, the weekly list… |
|---|---|
| T2med already flags due patients; nobody owns the routine | is redundant. A process fix is enough. |
| Most check-ups already happen when patients come in for something else, flagged at the counter | targets a small remainder: patients who rarely visit and are the least likely to have consent and current contact data on record. |
| Contact data or consent is missing for most patients | can't send. The problem is data, not effort. |
| No free check-up slots | creates demand the practice can't meet. The problem is capacity. |
| Reminders go out but patients don't respond | addresses the wrong side. The problem is the patient's motivation. |

Q1–Q5 cover most of these. The point here is that the **headline and the
hypothesis should not presuppose the answer**.

### W2. Adding DMP made the case weaker, not stronger

The reasons given for choosing the check-up ("the rule is simple and fixed",
"every adult patient") do not carry over to DMP:

- DMP intervals vary by programme (quarterly or half-yearly documentation is
  commonly cited **[X]**). That is several rules, not one.
- DMP patients are chronically ill and tend to be in regular contact with the
  practice, so they are more likely to be caught when they come in anyway.
  **[I]**
- DMP documentation is tied to programme participation and billing. Practice
  software and routines often already support it. **[I/X]** That makes DMP
  the recall type where Q3 ("an existing tool already does this") is most
  likely to come back "yes".

DMP is kept in scope here as the task definition requires. It should, however,
be **tracked separately in every count and question**, with an explicit
rule: *if Q1 or Q3 shows DMP recall already works, drop DMP from the
prototype.*

### W3. "The rule is simple and fixed" is now an overstatement

v0.2 stated the rule (35+, every three years). v0.3 dropped the age limit and,
with it, the rule itself. The commonly cited rule is once between 18 and 34,
then every three years from 35 **[X]**. That means:

- for 18–34-year-olds, "due" depends on whether they *ever* had one, which may
  have happened at a previous practice and is invisible in this practice's
  records. These are **false positives by design**; and
- the brief no longer contains the rule needed to build even the fictional
  data.

### W4. "20 patients a week" has no basis

The check-up is a backlog problem, not a weekly-flow problem. The first run
would contain every patient who never had a check-up, which could be hundreds.
After that, the weekly number depends on practice size. No count exists (Q2).
A prototype with 20 patients tests the steady state and skips the hardest
moment: the first list.

The list also needs a non-clinical order (for example, longest overdue first),
or the MFA will ask for one and the team will drift towards "risk ranking",
which is out of scope.

### W5. The reminder lifecycle stops at "reminded"

"Next week's list leaves them out" — forever? A patient who is reminded and
does not book disappears from every future list. Without a defined outcome
("booked", "no response after N weeks → eligible again or closed") the team
cannot:

- measure the hypothesis ("more due patients book"); or
- avoid either losing patients silently or reminding them every week.

This needs **one rule**, not a feature: for example, *a reminded patient
returns to the list after 8 weeks if no check-up was recorded; at most two
reminders.* **[A, team decision]**

### W6. The pass criteria cannot fail in a meaningful way

| Criterion | Problem |
|---|---|
| "At least 2 of 3 finish in under 15 minutes" | With fictional data, the MFA can't do the real work: checking in T2med whether a patient moved, died or already booked. The prototype measures clicking, not reviewing. There is also no baseline: how long does the current process take? |
| "None makes a wrong send" | Patients without consent can't be ticked, so a wrong send is close to impossible by design. The test checks the UI rule, not the MFA's judgement. |
| "At least 2 of 3 say they would use it weekly" | Stated intent, from colleagues of the person running the test, in the same practice. High social-desirability bias. |

Fix: seed the 20 fictional patients with **review traps** that the MFA has to
catch from information on screen (an already-booked appointment, a duplicate
record, a record marked as moved away), and judge "safe" by how many are
caught. Compare the time against an observed baseline from Q1. Replace "would
you use it" with a behavioural question ("Which day and time would you do this
next week? What would you stop doing instead?").

### W7. The message may create the workload it is meant to remove

"Your next appointment at Praxis Dr. Balan is due. Please call us …" is neutral
but vague. Someone who has never had a check-up has no "next appointment". A
vague message tends to produce calls asking "what is this about?", and those
calls land with the same MFAs. Neutrality and actionability pull in opposite
directions. That trade-off belongs in the MFA test and with the data protection
officer, and should not be settled by the team alone. The text must also be in
German.

### W8. One person holds all the access

All six discovery questions are owned by one team member, who is also the
practice's IT person and the source of E1. That is a single point of failure
(capacity, illness) and a bias risk: the person who proposed the idea collects
the evidence for it, from colleagues. At least Q3 (desk research) and the
research guide can be owned by someone else, and a second person should read
the raw notes from Q1.

### W9. Conflict with the capstone requirements is unresolved

The capstone requires "one meaningful data-powered feature using real data
from a small dataset, API, or another credible source" with a baseline and an
improved version. The brief forbids AI and real data. The project review flags
the AI half of this conflict but not the "real data" half, and it suggests
"sorting patient replies" as the improvement. That suggestion adds AI, a
two-way channel and new data. It is a scope violation.

A proportionate resolution that stays inside scope: **the data-powered feature
is the due-list rule itself.**

- **Baseline:** the simple eligibility rule (recall type + date of last visit
  of that type).
- **Improved version:** the same rule plus exclusion logic for the material
  risks: deceased or moved-away flag, duplicate records, already booked,
  missing or invalid contact, missing consent.
- **Evaluation:** both versions run on the same labelled fictional test set.
  Measure how many patients each one puts on the list who should not be there
  (wrong contacts), and how many truly due patients each one misses.

This makes the evaluation about the brief's own learning question ("not a
single wrong patient"). Whether a synthetic dataset counts as "a credible
source" is for the course coaches to decide, and the team should ask them
now. **[Team decision + coach confirmation]**

### W10. Small inconsistencies that weaken credibility

See [02](02-content-filtering-matrix.md) and the consistency check below.

## 4. Concept Consistency Check

| # | Contradiction or gap | Where | Resolution in the refined version |
|---|---|---|---|
| C1 | Q2 asks for "patients 35+", but v0.3 dropped the age limit | Project review, Discovery Questions | Q2 split by recall type (check-up / DMP), no age limit. |
| C2 | Hypothesis outcome mentions only "book their check-up"; DMP is missing | Brief, Product Hypothesis | Outcome covers both recall types. |
| C3 | "Why the check-up" does not justify DMP | Brief, The One Problem | Justification per recall type; DMP marked as the more fragile one. |
| C4 | "The rule is simple and fixed", but the rule is no longer stated | Brief | Rule stated as **[X]**, with the 18–34 false-positive limitation. |
| C5 | "About 15 minutes a week" stated inside the hypothesis with no label or source | Brief | Marked **[A]**; to be compared against the observed baseline. |
| C6 | Brief marked "✅ done" while all external sources are unchecked and the problem is unobserved | Project review | Status changed to "draft v0.4, evidence pending". |
| C7 | Brief hands off to `scoping/evidence-ledger.md`, which does not exist | Brief + project review | Listed as the first deliverable to create. |
| C8 | "Build the prototype in parallel" vs. a learning sequence that puts Q1–Q4 first | Brief, Decision Record | Prototype timeboxed to 2 days; the MFA test only runs after Q1–Q3 are answered. |
| C9 | Project review proposes "sorting patient replies" as an AI improvement | Project review, Open Gap 1 | Removed (scope violation); replaced by the rule baseline → improved rule (W9). |
| C10 | "One screen" vs. a five-step journey with preview and status | Brief, The Prototype | "One journey" kept; "one screen" dropped. |
| C11 | Q3 lists TeleClinic, a telemedicine service, not a recall tool | Brief, Q3 | Reduced to T2med and the practice's actual booking tool. **[X]** |
| C12 | "Owner" means both the project owner and possibly the practice owner (E1, E2) | Brief, Evidence | Named explicitly; see Q-00 in 05. |
| C13 | Evidence IDs out of order (E7 between E3 and E4) | Brief | Rows grouped by topic; IDs kept stable (course rule), new evidence from E8. |
| C14 | Stated hypothesis is "more patients book", but no measure of booking exists anywhere | Brief, Prototype | Booking outcome added to the validation plan as a count made inside the practice, not a prototype feature. |

## 5. Critical Assumptions, Ranked

| # | Assumption | Current status | What would show it | If false |
|---|---|---|---|---|
| A1 | Due patients are actually being missed (check-up and DMP, separately) | **[A]** Owner's view only | Overdue count by recall type, made inside the practice (Q2) | **Stop** for that recall type. |
| A2 | No existing tool or routine already does this | **[A]** | T2med feature check + MFA observation (Q1, Q3) | **No-build:** recommend the tool plus a weekly routine. |
| A3 | The bottleneck is *finding* due patients, not consent, capacity or patient response | **[A]** | Q1 observation: where does the current process actually stop? | **Reframe** to the real bottleneck. |
| A4 | Enough due patients have recorded consent and a working mobile or e-mail | **[A]** | Count inside the practice (Q4) | **Reframe** to letter or phone, or stop. |
| A5 | The practice has free check-up slots | **[A]** | Practice manager + calendar (Q5) | **Reframe** to capacity. |
| A6 | A reviewed list is less work than today, including the calls the reminders cause | **[A]** | Observed baseline time vs. prototype test; MFA judgement of call volume | **Stop or redesign** the message. |
| A7 | Patients who get a reminder book more often | **[A]**, untestable with the prototype | Only a real pilot inside the practice, run under its own data protection rules | Value not proven. Must be stated in the final recommendation. |
| A8 | The practice performs and bills Gesundheits-Check-ups and runs DMPs | **[I]** from "Zentrum Innere Medizin" + the Hausärzte network reference | Ask the practice manager (5 minutes) | The concept doesn't apply to that recall type. |

## 6. Scope Violations Found

| Item | Where | Severity | Decision |
|---|---|---|---|
| "Sorting patient replies" as the AI improvement | Project review, Gap 1; brief, Responsible-AI ("for example…") | High: brings in AI, a two-way channel and new data | REMOVE from project review; PARK in brief as a later idea only |
| TeleClinic as an alternative | Brief, Q3 / hypothesis | Low: irrelevant rather than out of scope | REFINE |
| Unbounded recall types via DMP's many programmes | Brief v0.3 | Medium | REFINE: name which DMPs the practice runs; prototype uses a single generic "DMP follow-up" type |
| "Already booked" removal reason implies reading booking data | Brief, Review step | Low: simulated, acceptable | KEEP, labelled as simulated |

No other expansion beyond the defined scope was found. The brief is mostly
inside its own boundaries; the problem is depth of evidence, not breadth of
scope.

## 7. Missing Evidence

- Any observation of the current recall process (Q1).
- Any number: overdue patients, consent rate, valid contact rate, free slots
  (Q2, Q4, Q5).
- T2med's actual recall and reminder capability (Q3).
- Confirmation that the practice does check-ups and which DMPs it runs (A8).
- G-BA check-up rule, DMP intervals, consent requirements for SMS and e-mail
  reminders (E3, E6, E7, all **[X]**).
- A baseline for MFA time spent on recall today.
- The practice's data protection officer: name, and agreement to review.
- Coach confirmation that a rule-based feature on synthetic data meets
  capstone requirement 4.

## 8. Major Risks

| Risk | Type | Likelihood | Effect | Mitigation |
|---|---|---|---|---|
| Q3 shows T2med already does this | Product | Medium **[I]** | The build case disappears | Answer Q3 first: it's the cheapest question. A "no-build" recommendation is a valid capstone result. |
| Discovery data can't be obtained in time (practice access, MFA time) | Delivery | Medium | No evidence for the decision | Book MFA slots now; split ownership; define a fallback (proxy MFAs from other practices, clearly labelled as proxies). |
| Capstone graders reject a synthetic dataset as "real data" | Certification | Unknown | Required deliverable missing | Ask the coaches this week. |
| Team builds the prototype before Q1–Q3, then defends it | Bias | Medium | Sunk-cost reasoning | 2-day timebox; the MFA test is gated on Q1–Q3. |
| Wrong-patient contact in any later real use (deceased, moved, no consent) | Patient safety, legal | Low in the prototype, material in real use | Harm, complaint, legal exposure | Controls in the brief; data protection officer review before any real use; out of capstone scope. |
| The message reveals a medical relationship on a shared device | Privacy | Low–medium | Disclosure | Neutral text; data protection officer to confirm wording. |
| Reminders drive phone calls to the same MFAs | Workload | Medium **[I]** | Net workload rises | Ask MFAs in the test; design the message to be actionable. |

## 9. Recommended Strategic Direction

1. **Reframe the headline as a question to be answered**, not a fact: *"We
   believe, but have not observed, that …"*.
2. **Research first.** In order: A8 (5 minutes) → Q3 (desk check, ≤1 day) →
   Q1 (observation) → Q2/Q4/Q5 (counts made inside the practice). Every one of
   these can stop the project more cheaply than the prototype can confirm it.
3. **Keep the prototype small and gated.** At most two days to build. Run the
   MFA test only if Q1–Q3 don't trigger a stop.
4. **Make the prototype test fair:** seeded review traps, an observed time
   baseline, behavioural rather than stated intent.
5. **Treat DMP as the fragile half** of the scope, with an explicit drop rule.
6. **Resolve the capstone feature now:** rule baseline → improved exclusion
   rule, evaluated on the same labelled fictional cases. Confirm with the
   coaches.
7. **Be explicit in the final recommendation** that booking uplift (A7) is not
   proven by anything the team can do inside the capstone.
