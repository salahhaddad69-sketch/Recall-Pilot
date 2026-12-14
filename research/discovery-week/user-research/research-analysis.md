# Research Analysis: Recall Pilot

*AIPM capstone, module 04. Version 1.0, 2026-12-11.*

This analysis combines the desk research ([secondary-research.md](secondary-research.md)) and four
**fictional** simulated interviews ([simulated-interviews.md](simulated-interviews.md)). No real MFA,
manager or patient has been interviewed yet. Simulated material is kept separate and never counted as
proof.

## 1. Findings by Evidence Type

### 1a. Verified facts from reliable sources

| # | Fact | IDs |
|---|---|---|
| F1 | Check-up entitlement: once at 18–34; every 3 years from 35. | E24, E25 |
| F2 | DMP documentation intervals are set by the doctor at enrolment (quarterly or half-yearly; breast cancer: half-yearly-or-more or yearly). | E27, E28 |
| F3 | AOK-Curaplan reminds DMP participants with no documentation 5 or 7 months after the last appointment (AOK Niedersachsen). | E29 |
| F4 | T2med has recall types, per-patient recall assignment, a cross-patient list of due recalls, statuses, print/PDF/CSV export and letter templates. | E33–E37 |
| F5 | T2med records consent ("notification allowed") and a preferred channel; recalls require consent = yes. | E39 |
| F6 | In T2med, e-mail notification for recalls is "not yet finished", and so is the recall–calendar link. No SMS function was found. | E38 |
| F7 | T2med check-up messages flag due items when a patient record is opened. | E41 |
| F8 | T2med lists expected DMP documentations. | E43 |
| F9 | Other systems offer recall lists with SMS/e-mail (tomedo, Doctolib, medatixx SMS module); vendor sources. | §5 secondary research |
| F10 | MFA workforce under strain: shortage, workload, 70 % feel undervalued (survey cited by vmf). | E22 |

### 1b. Simulated interview insights (fictional; for hypotheses only)

| # | Insight | Records |
|---|---|---|
| S1 | Check-ups may mostly happen "because they're here anyway". | SIM-1 |
| S2 | Bulk-assigning recalls may be the tedious step. | SIM-2 |
| S3 | The consent field may be mostly empty. | SIM-2 |
| S4 | Phone load and full check-up slots may outweigh the benefit. | SIM-3, SIM-4 |
| S5 | Catching duplicates or wrong data before contact may be valued even by sceptics. | SIM-1, SIM-3 |
| S6 | A separate tool next to T2med may be rejected; configuring T2med preferred. | SIM-2, SIM-4 |
| S7 | Older patients may not read SMS. | SIM-1 |
| S8 | DMP has its own routine and overview. | SIM-1, SIM-2 |

### 1c. Assumptions (ours, still untested)

- A meaningful number of patients are overdue (E4, Q2).
- MFAs would spend about 15 minutes a week on a review (E13).
- A neutral message leads to bookings without many calls (E14).
- The practice has free check-up slots (E15).
- The practice has not configured T2med's recall for check-ups (new; untested).

### 1d. Hypotheses needing real-world validation

H1–H10, written out with tests in [research-hypotheses.md](research-hypotheses.md).

---

## 2. The Ten Analysis Questions

### 2.1 Main problems and user frustrations

| Problem | Strength |
|---|---|
| Workload and phone pressure crowd out non-urgent tasks. | [E] in general (E22); specific to recall: simulated only. |
| Recall setup is manual per patient in T2med. | [E] for the mechanism (E35); frustration: simulated (SIM-2). |
| Wrong records (duplicates, deceased, moved) make contact risky. | Plausible [I]; simulated (SIM-1, SIM-3). |
| No digital channel in T2med recall; letters cost postage and time. | [E] for the channel status (E38); cost frustration simulated (SIM-1). |
| Unclear legal rules for digital reminders. | [E-weak], sources conflict. |

**Caution:** that MFAs find *recall* frustrating has **no real-user evidence**. It may simply not be on their
radar. That is a different problem: nobody owns it.

### 2.2 Current recall workflows

Two separate workflows, both **inferred** from software documentation and simulation, not observed.
See [current-state-user-journey.md](current-state-user-journey.md).

- **Check-up:** mostly opportunistic. The T2med check-up message appears while a patient is in the file
  and the MFA or doctor offers the check-up. Proactive letters are possible via Recalls but need setup.
- **DMP:** scheduled. The doctor sets the interval at enrolment, the next appointment is usually booked,
  the T2med DMP overview shows expected documentations, and the insurer reminds the patient.

### 2.3 Existing tools and workarounds

T2med check-up messages, T2med Recalls (list, letters, status), the T2med DMP overview, insurer DMP
reminders, CSV export (a possible workaround to external SMS, with data-protection risk), and Doctolib's
patient-side reminders for app users. Details: secondary research §4, §5, §7.

### 2.4 Unmet user needs

| Need | Met today? | Confidence |
|---|---|---|
| See **all** patients due for a check-up, including those who never visit | Unclear: depends on T2med's combined search (H1) | Low |
| Exclude wrong records before contact | Partly: deceased filtered; no duplicate/notes/number checks found | Medium |
| Remind by SMS or e-mail with consent | No: letters only in T2med recall (E38) | High (for T2med as documented) |
| Do it in portions, not one backlog | Unknown | Low |
| Know whether reminders worked | Partly: statuses exist, no outcome view described | Medium |

### 2.5 MFAs vs. practice manager

| Topic | MFAs (simulated) | Manager (simulated) |
|---|---|---|
| Main value | Fewer embarrassing errors; less work | Billable visits; quality |
| Main cost | Phone calls; another screen | Licence cost; staff time; data protection |
| Preferred route | Inside T2med, someone else does it | Configure T2med; ask the vendor |
| Decision trigger | A named owner and time slot | A number: overdue, reachable, bookable |

All of this is fictional. It still points to a real design need: **any recommendation has to satisfy both
sides**. MFAs must see no net extra workload. The manager must see a number and DPO approval.

### 2.6 Weaknesses in the original assumptions

1. **"No existing tool already does it."** Largely wrong for T2med: most of the journey exists (F4–F7).
2. **DMP in scope.** Weak: three existing safety nets (F2, F3, F8).
3. **SMS or e-mail as the one channel.** T2med recall supports letters; e-mail is unfinished and SMS
   absent, so the prototype's channel has no path into the practice's real system.
4. **"Finding patients takes too long."** Possibly the wrong cause. Setup, consent and capacity may be the
   real blockers.
5. **"About 15 minutes a week."** Ignores the first-run backlog.

### 2.7 Does T2med already provide a solution?

**Largely yes, for patients with an assigned recall. Unclear for finding all eligible patients.** T2med
documents everything needed for a manual weekly routine: list, filter, letter, status, consent. What it
does not document: automatic or bulk assignment by eligibility, data-quality checks, and SMS/e-mail
sending. **Whether the practice uses any of it is unknown** and is the first thing to check (T1).

### 2.8 What Recall Pilot could add beyond T2med

Only these, and each depends on T1:

1. **Eligibility in bulk:** a weekly list of everyone due for a check-up, generated by rule, with no
   per-patient assignment. Only valuable if T2med's combined search can't do it.
2. **Review checks:** possible duplicate, note suggests moved/booked/deceased, invalid contact,
   "never had one here" for new and young patients (E10).
3. **Batching** of the backlog.
4. **Digital sending**, which is out of scope for real use (needs a provider, an AVV and DPO approval),
   but can be simulated to learn whether MFAs would trust it.

### 2.9 Risks, limitations and reasons the product might fail

| Risk | Likelihood (judgement) | Consequence |
|---|---|---|
| T2med already does it with acceptable effort | Medium–High | No build is needed. This is a valid outcome, not a failure. |
| No path to production: a separate tool can't read T2med data | High | The prototype stays a concept; value depends on the vendor. |
| Few patients consented or reachable | Unknown | The channel fails. |
| No free check-up slots | Unknown | Reminders create frustration, not visits. |
| Net extra phone work | Unknown | MFAs reject it. |
| Wrong-patient contact | Low with review; high consequence | Reputational and legal harm. |
| The team's evidence base stays desk + simulation | High unless T1–T3 happen | The recommendation can't be defended. |

### 2.10 Most important open questions

Ranked list in [research-hypotheses.md, Part 3](research-hypotheses.md#part-3--questions-that-need-real-world-validation-ranked).
The top three: Can T2med list and recall all due patients in bulk? How do check-ups happen today? How
many patients are overdue and reachable?

---

## 3. Pattern Table

| Pattern or tension | Supporting | Contradicting | Evidence type | Confidence | Research need |
|---|---|---|---|---|---|
| T2med covers most of the recall journey | E33–E41 | None found | Official docs | High (docs); Unknown (practice use) | T1 |
| The gap is bulk eligibility | E35, SIM-2 | E42 hints at a combined search | Docs + simulation | Medium–Low | T1 |
| DMP is already covered | E27–E29, E43, SIM-1, SIM-2 | Practice might still miss some | Docs + practitioner + simulation | Medium–High | Count missed documentations |
| The channel problem: SMS absent, letters exist | E38, SIM-1 | Competitors offer SMS (§5) | Docs | High for T2med | DPO; T3 contact data |
| Capacity limits value | SIM-3, SIM-4 | None | Simulation only | Low | Q5 |
| Review checks are valued | SIM-1, SIM-2, SIM-3, E23 (indirect) | None | Mostly simulation | Low | T5 |

---

## 4. Bias Audit

| Check | What we found | Action |
|---|---|---|
| Overly cooperative simulated answers | We instructed disagreement. SIM-3 and SIM-4 reject parts of the idea. Still, all four are fluent and articulate in ways real interviews rarely are. | Treated as rehearsal only. |
| Our own framing leaking in | The simulations "know" T2med details from our desk research, so they partly echo it. | No SIM record is used to confirm an E record. |
| Stereotypes | "Older patients don't read SMS" (SIM-1) is a stereotype until counted. | Became H6, tested by counts. |
| Missing perspectives | No patient, no doctor (only a manager), no DPO, no T2med vendor. | Patients out of scope for interviews; DPO and vendor added as checks. |
| Vendor bias in sources | Doctolib and comparison blogs are marketing. | Marked [E-weak]; benefit claims not used. |
| Confirmation pressure | The brief assumed no tool exists; the research found one. | Reported prominently; the recommendation changes. |
