# Discovery Brief: Recall Pilot

*Working title. AIPM capstone, Neue Fische, January 2027. Version 0.4
(proposed by review), 2026-12-09. Concept reference:
[master concept](../../03-refined-master-concept.md).*

This brief defines the decision the team needs to make and the evidence that
could change it. It is not an early product requirements document.

Labels used below: **[E]** evidence, **[I]** inference, **[A]** assumption,
**[D]** decision, **[X]** external source still to be checked.

## The One Problem

**We believe, but have not yet observed, that patients at Praxis Dr. Balan who
are due for their health check-up (Gesundheits-Check-up) or their chronic-care
follow-up (DMP) are often not reminded.** **[A]**

Our working explanation is that finding due patients takes MFAs more time than
they have. **[A]** Other explanations are just as possible: nobody owns the
routine, consent or contact data are missing, there are no free appointments,
or patients don't respond. Discovery has to tell them apart before any solution
is justified.

Everything in this brief serves this one problem. Other recall types
(vaccinations, children's check-ups, cancer screenings), other practices and
booking are out of scope until this problem is understood and tested.

**Why the check-up:**

- one national rule decides who is due **[X]**;
- it concerns most adult patients; and
- a missed check-up can mean something is found later, and it is a lost visit
  for the practice. **[I]**

**Why DMP, and why it is the fragile half:** DMP follow-ups have the same
shape (a fixed interval, a known group of patients). However, DMP patients tend
to be in regular contact with the practice, and DMP documentation is often
already supported by practice software. **[I]** **If Q1 or Q3 shows DMP recall
already works, DMP is dropped from the prototype.** **[D]**

## Product Hypothesis

We believe that if an MFA at Praxis Dr. Balan gets a weekly list of patients
due for their check-up or DMP follow-up, reviews it, and sends approved
patients a neutral reminder in a few clicks, then more due patients will book
their check-up or follow-up, with less MFA time than today's way of finding
and contacting them. The effort target of about 15 minutes a week is an
assumption **[A]** until Q1 gives an observed baseline.

We will reconsider this direction if:

- most patients already have their check-up and follow-ups on time (few are
  overdue);
- the MFAs already remind them with an existing tool (T2med or the practice's
  booking tool) and only the routine is missing, which would make it a process
  fix;
- few due patients have consent and a valid mobile number or e-mail address on
  record;
- the practice has no free check-up appointments for the patients it would
  remind;
- the list would mostly contain patients who are not really due (for example,
  check-ups done at a previous practice); or
- the MFAs see the weekly list as extra work.

## Scope

- **Primary user:** one MFA at Praxis Dr. Balan (Zentrum Innere Medizin, Bad
  Aibling), working through the list once a week. **[D]**
- **Affected group:**
  - check-up: patients due under the G-BA rule, commonly cited as once between
    18 and 34, then every three years from 35 **[X]**. Limitation: a check-up
    done at a previous practice is invisible, so some 18–34-year-olds will
    show as due when they are not;
  - DMP: patients enrolled in a programme the practice runs, whose follow-up
    interval has passed **[X]**. Which programmes: see Q0.
- **Decision this discovery must support:** build the prototype below and test
  it with MFAs, reframe, or stop. A no-build recommendation is a valid result.
- **In scope:**
  - recall types: health check-ups and DMP follow-ups;
  - one practice: Praxis Dr. Balan;
  - one channel: SMS or e-mail, only to patients who have agreed to be
    contacted;
  - one user: an MFA who goes through the list once a week;
  - one journey: weekly list → MFA reviews → reminder sent → status visible.
- **Out of scope:**
  - vaccinations, children's check-ups, cancer screenings;
  - booking the appointment (the message points to the practice's existing
    booking route: phone or online booking);
  - patients without consent (shown, never contacted);
  - phone callbacks, letters, and handling patient replies;
  - any clinical decision or risk ranking of patients;
  - real integration with T2med or any other system;
  - other practices, including the Wir sind Hausärzte network;
  - AI features (see Responsible-AI Constraints).
- **Constraints:** real patient data never leaves the practice and never goes
  into an external AI tool or the prototype; one team member has practice
  access (a single point of failure, see Learning Sequence); no budget beyond
  existing tools.
- **Decision deadline:** capstone presentation, January 2027. **[D]**

## The Prototype

**Learning question:** Can an MFA review a weekly list faster than today's
process, without contacting a single patient they shouldn't, and would they
make it a weekly habit?

**What it is:** a clickable web prototype with made-up patients. One journey:

1. **Weekly list.** The MFA opens "Due this week" and sees 20 made-up
   patients, each with recall type (check-up or DMP follow-up), age, date of
   last visit of that type (or "never"), overdue since, consent status, contact
   channel and a free-text record note. The list is sorted by "overdue since"
   (no clinical ranking).
2. **Review.** The MFA ticks who to remind. Patients without consent are
   greyed out and can't be ticked. A patient can be removed with a reason:
   "moved away", "deceased", "already booked" or "other".
3. **Preview.** The MFA sees the one neutral German message that will go out.
   It names no illness. Draft: *"Guten Tag, bei Ihnen steht ein Termin in der
   Praxis Dr. Balan an. Bitte rufen Sie uns an unter … oder buchen Sie online.
   Ihr Praxisteam."* The same text is used for both recall types. Whether a
   more specific wording ("eine Vorsorge- bzw. Kontrolluntersuchung") is
   acceptable is a question for the MFA test and the data protection officer,
   since a vague message may cause extra calls.
4. **Send.** The MFA hits send. The sending is simulated.
5. **Status.** Each patient shows as "reminded on [date]". A reminded patient
   with no recorded visit comes back on the list after 8 weeks; after two
   reminders the patient is closed as "no response". **[A, team decision]**

**Cases that go wrong or are empty, which the prototype must show:**

- nobody is due this week;
- the first run: a long backlog list;
- a patient with no consent;
- a patient removed with a reason; and
- one message that fails because the number is invalid, and the MFA sees it.

**Review traps:** 3 of the 20 made-up patients must not be contacted, and only
their free-text note shows it (for example, "zieht Ende des Monats weg",
"possible duplicate of another record", "Termin am 14.01. vereinbart").

**Simulated, and labelled as such on screen:** every patient, date and note;
reading the data from T2med; sending the SMS or e-mail; any booking.

**What it cannot prove:** whether the real data in T2med is clean enough;
whether patients actually book after the reminder. Booking uplift is the core
value claim. It stays unproven unless the practice runs its own pilot.

**Timebox:** at most 2 days of building. The MFA test runs only after Q0–Q3
have not triggered a stop. **[D]**

**Pass criteria, out of 3 MFAs (fixed before testing):**

- **faster:** at least 2 finish faster than the current process for the same
  number of patients (from Q1); if no current process exists, under 15
  minutes for 20 patients;
- **safe:** no MFA sends to a review trap, and at least 2 catch all three; and
- **habit:** at least 2 name a concrete weekly slot and what they would stop
  doing to make room. Saying "I would use it" does not count.

## Current Evidence

| ID | Claim | Evidence or source | Confidence | Limitation |
|---|---|---|---|---|
| E1 | The practice sees recall as a real, current business problem. | Statement by the project owner, who works in IT at the practice, 2026-12-07 **[E]** | Low–medium | One person, who also proposed the project; not observed. Clarify whether the practice owner said this too. |
| E2 | The practice runs on T2med. | Project owner's IT role at the practice **[E]** | High | How T2med supports recall is unknown. |
| E3 | Adults are entitled to a health check-up at fixed intervals by age. | G-BA Gesundheitsuntersuchungs-Richtlinie **[X]** | Medium | Check the rule against the current version. |
| E7 | DMP patients have follow-ups at fixed intervals set by their programme. | DMP programme rules **[X]** | Medium | Check the intervals for each programme the practice runs. |
| E6 | Reminders by SMS or e-mail need recorded patient consent. | German data protection and competition law **[X]** | Medium | Confirm with the practice's data protection officer. |
| E4 | Missed check-ups and follow-ups cost patients early detection and cost the practice visits. | General reasoning **[I]** | Low | No practice numbers yet. |
| E5 | MFAs lack time to find due patients manually. | Common in GP practices **[A]** | Low | Must be observed. |

*IDs unchanged from v0.3; rows grouped by topic. New evidence starts at E8.*

## Discovery Questions

All counts are made inside the practice and split by recall type. Only totals
leave the practice.

| ID | Question | Why it matters | Method | Decision criterion |
|---|---|---|---|---|
| Q0 | Does the practice perform Gesundheits-Check-ups, and which DMPs does it run? | A recall type the practice doesn't do is out. | Ask the practice manager. | Drop any recall type the practice doesn't do. |
| Q1 | How are patients due for their check-up or DMP follow-up found and reminded today, if at all, and how long does it take? | Defines the current alternative and the time baseline. | Observe and interview 2–3 MFAs and 1 doctor; a second team member reads the raw notes. | Continue if there is no working routine; process fix if there is one that just isn't kept up. |
| Q2 | How many patients are overdue for their check-up or follow-up? | Shows whether the problem is big enough. | Count inside the practice (numbers only). | Team sets the stop threshold **before** counting. Stop for a recall type below it. |
| Q3 | Does T2med or the practice's booking tool already find due patients and send reminders? | The no-build option may be enough. | Vendor documentation or support; ask the MFAs. | If one does it with acceptable effort: recommend it and stop. |
| Q4 | How many due patients have consent and a valid mobile number or e-mail? | Decides whether the channel works. | Count inside the practice. | If very few: reframe (letter, phone, or collecting consent) before testing. |
| Q5 | Are there free check-up appointments for the patients we would remind? | Reminders are useless without capacity. | Ask the practice manager; look at the calendar. | If not: reframe to a capacity problem. |
| Q6 | Can an MFA work the list faster than today and safely, and would they make it a habit? | The prototype's learning question. | Prototype test with 3 MFAs. | See the pass criteria above. |

## Learning Sequence

Ordered by how cheaply each test can stop or reframe the work.

| Priority | Assumption | Smallest credible test | Evidence expected | Owner |
|---|---|---|---|---|
| 1 | The practice does check-ups and runs DMPs. | Q0 | Yes/no per recall type; list of DMPs. | Project owner |
| 2 | No existing tool already does it. | Q3 | Feature check per tool. | A team member other than the project owner (desk research), confirmed by the project owner (IT) |
| 3 | Due patients are not reminded today, and finding them is the bottleneck. | Q1 | Current routine; time taken; where it stops. | Project owner with the practice manager; notes reviewed by a second member |
| 4 | Enough patients are overdue, reachable, and can be seen. | Q2, Q4, Q5 | Counts; free slots per week. | Project owner with the practice manager and an MFA |
| 5 | The weekly list is faster and safe, and MFAs would make it a habit. | Q6 prototype test | Time vs. baseline, traps caught, a named weekly slot. | Project owner; a second member observes |

## Responsible-AI Constraints

- **No AI in the first version.** Who is due follows fixed rules (age, date of
  last check-up, DMP enrolment and its interval), so rules are enough and
  easier to check. **[D]** Any AI idea goes to the parking lot and is
  considered only if research shows a clear job for it.
- **Data boundaries:** no real patient data in any external AI tool, the
  prototype or course material. Counts for Q2 and Q4 are made inside the
  practice; only totals leave it.
- **Human oversight:** an MFA approves every message before it is sent.
- **Material risks:** contacting a deceased patient or one who changed
  practice; contacting without consent; a message that reveals health
  information; contacting patients who aren't really due.
- **Controls:** one fixed, neutral message text; no contact without recorded
  consent; removal with a reason; a re-reminder limit; data protection officer
  review before any real use (name and date still open).

## Decision Record

- **Current direction:** research first (Q0 → Q3 → Q1 → Q2/Q4/Q5). Build the
  prototype with made-up data in at most 2 days. Run the MFA test (Q6) only if
  Q0–Q3 don't trigger a stop. **[D]**
- **Alternatives retained:** (a) today's process; (b) the existing tool used
  with a weekly routine, for example a saved T2med query or export plus the
  practice's existing messaging; (c) the weekly list described here.
- **Parked for later:** vaccinations and other recall types; phone and letter;
  booking; patient replies; AI features; other practices.
- **Next review trigger:** when Q0–Q3 are answered, when the prototype test is
  done, or by mid-January 2027, whichever comes first.

## Handoff to Product Discovery

- **Evidence ledger location:** `scoping/evidence-ledger.md`, to be created
  with E1–E7; new evidence from E8.
- **First question:** Q0, then Q3.
- **First prototype question:** Q6, as defined under The Prototype.
- **Conditions that would stop or reframe the work:** the practice doesn't do
  the recall type; an existing tool already does it; few patients are overdue;
  few can be reached; no free appointments; the list is mostly wrong patients;
  the MFAs see it as extra work.
