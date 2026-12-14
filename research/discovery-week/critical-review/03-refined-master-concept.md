# Recall Pilot: Master Concept

*Reference document. Version 1.0 (proposed), 2026-12-09. Supersedes the concept
parts of discovery brief v0.3 once the team accepts it. Labels: **[E]**
evidence, **[I]** inference, **[A]** assumption, **[D]** decision, **[X]**
external fact still to be checked.*

## 1. The Problem, As Far As We Know It

**What we believe:** at Praxis Dr. Balan, patients who are due for their
Gesundheits-Check-up or their chronic-care (DMP) follow-up are often not
reminded. **[A]**

**Why we believe it:** the project owner, who works in IT at the practice,
reports that the practice sees recall as a current problem (E1). Nothing has
been observed or counted yet.

**Why we think it happens:** finding due patients takes MFAs more time than
they have. **[A]** This is one of several possible causes. Others are: no one
owns the routine, missing consent or contact data, no free appointments, or
patients who don't respond. Discovery must find out which one is true before
any solution is justified.

**Why it would matter:** for patients, a missed check-up or follow-up can mean
something is found later than it could have been; for the practice, it is a
visit that does not happen. **[I]**

## 2. Who It Is For

**Primary user:** one MFA at Praxis Dr. Balan who, once a week, decides which
due patients to remind. **[D]**

**Affected people:** patients who are due under one of two rules:

| Recall type | Rule (to be verified) | Known limitation |
|---|---|---|
| Gesundheits-Check-up | Once between 18 and 34, then every three years from 35 **[X]** | For 18–34-year-olds, a check-up done at a previous practice is invisible. Those patients will appear as due when they are not. |
| DMP follow-up | Interval set by each programme the practice runs **[X]** | The practice's programmes are not yet known (Q0). The prototype uses one generic "DMP follow-up" type. |

**DMP is the fragile half of the scope.** DMP patients tend to be in regular
contact with the practice, and DMP documentation is often already supported by
practice software. **[I]** If Q1 or Q3 shows DMP recall already works, DMP is
dropped from the prototype. **[D]**

## 3. Product Hypothesis

> We believe that if an MFA at Praxis Dr. Balan gets a weekly list of patients
> due for their check-up or DMP follow-up, reviews it, and sends approved
> patients a neutral reminder in a few clicks, then **more due patients will
> book** (outcome), with **less MFA time than the current way of finding and
> contacting them** (effort).

The effort target ("about 15 minutes a week") is an assumption **[A]**. It is
replaced by the observed current-process time as soon as Q1 provides it.

## 4. The Smallest Workflow That Tests It

One journey, five steps:

| Step | What the MFA does | Why it exists |
|---|---|---|
| 1. Weekly list | Opens "Due this week". Each patient shows: recall type, age, last visit of that type (or "never"), overdue since, consent, channel, and a free-text record note. Sorted by "overdue since". | Replaces searching. The sort is non-clinical on purpose: no risk ranking. |
| 2. Review | Ticks who to remind. Patients without consent are greyed out and can't be ticked. Removes a patient with a reason (moved away, deceased, already booked, other). | Human approval; the consent lock; the MFA's judgement on what the data can't tell. |
| 3. Preview | Sees the single neutral message, in German, that names no illness and no examination. | No disclosure of health information. |
| 4. Send | Confirms. Sending is simulated. | Completes the task. |
| 5. Status | Each patient shows "reminded on [date]". A reminded patient with no recorded visit returns to the list after **8 weeks**; after **two** reminders the patient is closed with "no response". **[A, team decision]** | Closes the loop; makes the outcome measurable; avoids losing patients or nagging them. |

**States the prototype must show:** nobody due; first-run backlog (a long
list); patient without consent; patient removed with a reason; one invalid
number that fails and is shown as failed.

**Simulated, and labelled on screen:** every patient, date and note; reading
data from T2med; sending; any booking.

**Not built:** booking, phone or letter, reply handling, any AI, any other
recall type, any real data, any T2med integration.

## 5. The Data-Powered Feature (Capstone Requirement 4)

The feature is step 1: **deciding who goes on the list.** No AI is needed,
because eligibility follows fixed rules. **[D]**

| Version | Logic | Evaluated on |
|---|---|---|
| Baseline | Eligibility rule only: recall type + date of last visit of that type | A labelled fictional test set (≈100 patients), with every case marked "should be contacted: yes/no" by hand before either version is run |
| Improved | Baseline + exclusions: deceased or moved-away flag, duplicate record, already booked, missing consent, missing or malformed contact | The same test set |

**Measures:** patients put on the list who should not be contacted (target:
0 for the improved version); due patients missed (must not be higher than
the baseline). The free-text notes are cases the rules can't catch. These are
the reason the MFA review in step 2 stays necessary.

**Open:** whether a synthetic dataset counts as "a credible source" for the
capstone. To be confirmed with the coaches. **[X]**

## 6. What We Know and What We Don't

| ID | Claim | Status | Source | Limitation |
|---|---|---|---|---|
| E1 | The practice sees recall as a current problem | **[E]**, weak | Statement by the project owner (IT role at the practice), 2026-12-07 | One person, who also proposed the project; not observed. Who exactly said it is to be clarified (owner vs. practice owner). |
| E2 | The practice runs on T2med | **[E]** | Project owner's IT role | How T2med supports recall is unknown. |
| E3 | Check-up rule as in section 2 | **[X]** | G-BA Gesundheitsuntersuchungs-Richtlinie | Check the current version. |
| E7 | DMP follow-up intervals per programme | **[X]** | DMP programme rules | Which programmes the practice runs is unknown. |
| E6 | SMS and e-mail reminders need recorded consent | **[X]** | Data protection and competition law | Confirm with the practice's data protection officer. No legal interpretation by the team. |
| E4 | Missed recalls cost early detection and practice visits | **[I]** | General reasoning | No practice numbers. |
| E5 | MFAs lack time to find due patients | **[A]** | Common belief about GP practices | Must be observed. |

*IDs are kept from brief v0.3 so references stay stable; rows are grouped by
topic. New evidence starts at E8.*

## 7. Validation: Three Questions, Kept Separate

| Level | Question | Method | Inside the capstone? |
|---|---|---|---|
| Problem | Are due patients really missed, and is *finding them* the bottleneck? | Q0–Q5: observation and counts made inside the practice; only totals leave it | Yes |
| Workflow | Can an MFA review a list quickly and safely, and would they make it a habit? | Q6: prototype test with 3 MFAs, fictional data | Yes |
| Value | Do reminded patients book more often? | Only a real pilot, run by the practice under its own data protection rules, reporting only totals | **No.** Stated as unproven in the final recommendation. |

**Q6 pass criteria (set before testing):**

- **Faster:** at least 2 of 3 MFAs finish the list faster than the current
  process for the same number of patients (observed in Q1). If no current
  process exists, the target is 15 minutes for 20 patients. **[A]**
- **Safe:** the fictional list contains 3 seeded review traps that only the
  free-text note reveals. No MFA sends to a trap, and at least 2 of 3 catch
  all three.
- **Habit:** at least 2 of 3 can name a concrete weekly slot for it and what
  they would stop doing to make room. Saying "I would use it" does not count.

## 8. Decision Rules

| Finding | Decision |
|---|---|
| Q0: the practice doesn't do check-ups or DMP for a recall type | Drop that recall type. |
| Q1/Q3: T2med or an existing routine already does it with acceptable effort | **No-build:** recommend the existing tool plus a weekly routine. |
| Q2: overdue share below the threshold the team sets **before** counting | **Stop** for that recall type. |
| Q4: few due patients have consent and working contact data | **Reframe** to letter or phone, or to collecting consent. |
| Q5: no free slots | **Reframe** to a capacity problem. |
| Q6 fails on "safe" | Redesign the review step before anything else. |
| Q6 fails on "faster" or "habit" | **Reframe or stop:** the list is extra work. |
| All pass | Recommend a real pilot inside the practice, after a data protection officer review, to test value (booking uplift). |

## 9. Narrative Spine (for the Midpoint and Final Presentation)

1. **Problem:** due patients may go unreminded at one practice. A belief, not
   yet a fact.
2. **Current situation:** what Q1 found about how it works today.
3. **Evidence and uncertainty:** the counts (Q2, Q4, Q5) and what is still
   unknown.
4. **User:** the MFA and the weekly decision they make.
5. **Hypothesis:** list + review + neutral reminder → more bookings for less
   effort.
6. **Alternatives:** today's process; the existing tool plus a routine; the
   list.
7. **Prototype:** one journey, fictional data, controls on screen.
8. **Validation:** Q6 results, the baseline vs. improved rule on the same
   test set.
9. **What is not proven:** booking uplift (value).
10. **Decision:** build, reframe or stop, and what would change it.
