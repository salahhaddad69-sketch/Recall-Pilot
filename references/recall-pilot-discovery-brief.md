# Discovery Brief: Recall Pilot

*Working title. AIPM capstone, Neue Fische, January 2027. Version 0.3, 2026-12-08.*

This brief defines the decision the team needs to make and the evidence that
could change it. It is not an early product requirements document.

Labels used below: **[E]** evidence, **[I]** inference, **[A]** assumption,
**[D]** decision, **[X]** external source still to be checked.

## The One Problem

**Patients who are due for their health check-up (Gesundheits-Check-up) don't
get reminded, because nobody in the practice has time to find them and contact
them.** **[A]** The same gap applies to chronic-care follow-ups (DMP), which
follow the same pattern and are in scope.

Everything in this brief serves this one problem. Other recall types
(vaccinations, children's check-ups, cancer screenings), other practices and
booking are out of scope until this problem is understood and tested.

Why the check-up:

- the rule for who is due is simple and fixed;
- it concerns every adult patient; and
- a missed check-up is a missed early diagnosis, and a lost visit for the
  practice. **[I]**

## Product Hypothesis

We believe the MFAs at Praxis Dr. Balan do not regularly remind patients who are
due for their check-up or chronic-care follow-up, because finding them takes
too long. If an MFA gets a weekly list of these patients and can send each one a neutral reminder in a few
clicks, more due patients will book their check-up, because the work changes
from "search and remember" to "review and send" (about 15 minutes a week).

We will reconsider this direction if:

- most patients already have their check-up and follow-ups on time (few are
  overdue);
- the MFAs already remind them with an existing tool (T2med, other practice
  software, Doctolib, TeleClinic) and only the routine is missing, which would
  make it a process fix;
- few patients have consent and a valid mobile number or e-mail address on
  record;
- the practice has no free check-up appointments for the patients it would
  remind; or
- the MFAs see the weekly list as extra work.

## Scope

- **Primary user:** one MFA at Praxis Dr. Balan (Zentrum Innere Medizin, Bad
  Aibling), working through the list once a week. **[D]**
- **Affected group:** adult patients of the practice whose check-up is due
  under the fixed check-up rule, and patients enrolled in a chronic-care
  programme (DMP) whose follow-up is due.
- **Decision this discovery must support:** build the prototype below and test
  it with MFAs, reframe, or stop.
- **In scope:**
  - recall types: health check-ups and chronic-care (DMP) follow-ups;
  - one practice: Praxis Dr. Balan;
  - one channel: SMS or e-mail, only to patients who have agreed to be
    contacted;
  - one user: an MFA who goes through the list once a week;
  - one journey: weekly list → MFA reviews → reminder sent → status visible.
- **Out of scope:**
  - vaccinations, children's check-ups, cancer screenings;
  - booking the appointment (the message points to the practice's existing
    booking way: phone or online booking);
  - patients without consent (shown, never contacted);
  - phone callbacks and letters;
  - any clinical decision or risk ranking of patients;
  - real integration with T2med or any other system;
  - other practices, including the Wir sind Hausärzte network;
  - AI features (see Responsible-AI Constraints).
- **Constraints:** real patient data never leaves the practice and never goes
  into an external AI tool or the prototype; one PM with part-time MFA access;
  no budget beyond existing tools.
- **Decision deadline:** capstone presentation, January 2027. **[D]**

## The Prototype

**Learning question:** Can an MFA get through 20 patients in under 15 minutes
without contacting a single wrong patient, and would they use it every week?

**What it is:** a clickable web prototype with made-up patients. One screen,
one journey:

1. **Weekly list.** The MFA opens "Due this week" and sees 20 made-up
   patients, each with recall type (check-up or chronic-care follow-up), age,
   date of last visit of that type (or "never"), consent status and contact
   channel.
2. **Review.** The MFA ticks who to remind. Patients without consent are
   greyed out and can't be ticked. A patient can be removed with a reason, like
   "moved away", "deceased" or "already booked".
3. **Preview.** The MFA sees the one neutral message that will go out. It
   names no illness: "Your next appointment at Praxis Dr. Balan is due. Please
   call us on … or book online." The same text is used for both recall types.
4. **Send.** The MFA hits send. The sending is simulated.
5. **Status.** Each patient shows as "reminded on [date]". Next week's list
   leaves them out.

**Cases that go wrong or are empty, which the prototype must show:**

- nobody is due this week;
- a patient with no consent;
- a patient removed with a reason; and
- one message that fails because the number is invalid, and the MFA sees it.

**Simulated, and labelled as such on screen:** every patient and every date;
reading the data from T2med; sending the SMS or e-mail; any booking.

**What it cannot prove:** whether the real data in T2med is clean enough;
whether patients actually book after the reminder.

**Pass criteria, out of 3 MFAs:**

- at least 2 finish in under 15 minutes;
- none makes a wrong send; and
- at least 2 say they would use it weekly.

## Current Evidence

| ID | Claim | Evidence or source | Confidence | Limitation |
|---|---|---|---|---|
| E1 | The owner and the practice see recall as a real, current business problem. | Owner statement, 2026-12-07 **[E]** | Medium | One stakeholder's view; not yet observed. |
| E2 | The practice runs on T2med. | Owner's IT role at the practice **[E]** | High | How check-up reminders are handled today is unknown. |
| E3 | Adults are entitled to a health check-up at fixed intervals by age. | G-BA health check-up guideline **[X]** | Medium | Check intervals against the current version. |
| E7 | Chronic-care (DMP) patients have follow-ups at fixed intervals set by their programme. | DMP programme rules **[X]** | Medium | Check intervals per programme the practice runs. |
| E4 | Missed check-ups cost patients early detection and cost the practice billable visits. | General reasoning **[I]** | Low | No practice numbers yet. |
| E5 | MFAs lack time to find due patients manually. | Common in GP practices **[A]** | Low | Must be observed. |
| E6 | Reminders by SMS or e-mail need recorded patient consent. | German data protection and competition law guidance **[X]** | Medium | Confirm with the practice's data protection officer. |

## Discovery Questions

| ID | Question | Why it matters | Method | Decision criterion |
|---|---|---|---|---|
| Q1 | How are patients due for their check-up or chronic-care follow-up found and reminded today, if at all? | Defines the current alternative. | Observe and interview 2–3 MFAs and 1 doctor. | Continue if there is no working routine; process fix if there is one that just isn't kept up. |
| Q2 | How many patients are overdue for their check-up or follow-up? | Shows whether the problem is big enough. | Anonymous count inside the practice (numbers only). | Continue if a meaningful share is overdue; stop if very few are. |
| Q3 | Does an existing tool already do this job (T2med, other practice software, Doctolib, TeleClinic)? | The buy or no-build option may be enough. | Vendor documentation or support; ask the MFAs. | If one does it with acceptable effort: recommend it and stop. |
| Q4 | How many of these patients have consent and a valid mobile number or e-mail? | Decides whether the channel works. | Anonymous count. | If very few: reframe (letter or phone) before prototyping. |
| Q5 | Are there free check-up appointments for the patients we would remind? | Reminders are useless without capacity. | Ask the practice manager; look at the calendar. | If not: reframe to a capacity problem. |
| Q6 | Can an MFA work the list fast and safely, and would they use it? | The prototype's learning question. | Prototype test with 3 MFAs. | See prototype success criteria. |

## Learning Sequence

| Priority | Assumption | Smallest credible test | Evidence expected | Owner |
|---|---|---|---|---|
| 1 | Due patients are not reminded today. | Q1 + Q2 | Current routine; overdue count. | Owner with practice manager |
| 2 | No existing tool already does it. | Q3 | Feature check per tool. | Owner (IT) |
| 3 | Patients can be reached by SMS or e-mail. | Q4 | Share with consent and contact data. | Owner with an MFA |
| 4 | The practice can take the extra check-ups. | Q5 | Free slots per week. | Owner with practice manager |
| 5 | The weekly list is fast and safe for MFAs. | Q6 prototype test | Time, errors, willingness. | Owner |

## Responsible-AI Constraints

- **No AI in the first version.** Who is due follows a fixed rule (age, date of
  last check-up, DMP enrolment and its interval), so a rule is enough and easier to check. AI is added later
  only if research shows a clear job for it (for example, sorting patient
  replies). **[D]**
- **Data boundaries:** no real patient data in any external AI tool, the
  prototype or course material. Counts for Q2 and Q4 are made inside the
  practice; only totals leave it.
- **Human oversight:** an MFA approves every message before it is sent.
- **Material risks:** contacting a deceased patient or one who changed
  practice; contacting without consent; a message that reveals health
  information.
- **Controls:** one fixed, neutral message text; no contact without recorded
  consent; removal with a reason; data protection officer review before any
  real use.

## Decision Record

- **Current direction:** research Q1–Q5 first, build the prototype in parallel
  with made-up data, test it with 3 MFAs (Q6). **[D]**
- **Alternatives retained:** (a) today's process; (b) an existing tool used
  with a weekly routine; (c) the weekly list described here.
- **Parked for later:** vaccinations and other recall types, phone and letter, booking, AI
  features, other practices.
- **Next review trigger:** when Q1–Q5 are answered or the prototype test is
  done, or by mid-January 2027, whichever comes first.

## Handoff to Product Discovery

- **Evidence ledger location:** `scoping/evidence-ledger.md` in this repo (E1–E7; new
  evidence from E8).
- **First question:** Q1. How are patients due for their check-up or
  chronic-care follow-up found and reminded today?
- **First prototype question:** Q6, as defined under The Prototype.
- **Conditions that would stop or reframe the work:** few patients are overdue;
  an existing tool already does it; few patients can be reached; no free
  appointments; the MFAs see it as extra work.
