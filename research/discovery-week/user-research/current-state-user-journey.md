# Current-State User Journey: Patient Recall

*AIPM capstone, module 04. Version 1.0, 2026-12-11.*

> **Status of this journey:** reconstructed from software documentation and **fictional** simulated
> interviews. **Not observed** at Praxis Dr. Balan. Each step carries its source. Treat every step marked
> [SIM] or [A] as a question for the observation (T2), not as a fact.

Labels: **[E]** documented in a source · **[SIM]** fictional simulation · **[A]** our assumption ·
**[I]** our inference.

---

## Journey A — Health Check-up

### A1. Frequent visitor (opportunistic route)

| Step | What happens | Who | Tool | Source | Friction |
|---|---|---|---|---|---|
| 1 | Patient visits for another reason. | Patient | — | [I] | — |
| 2 | The MFA opens the record; a T2med check-up message shows a preventive exam is due. | Front-desk MFA | T2med check-ups | [E] E41 | Only if check-ups are configured [A]; the message may be overlooked in a rush [SIM-1]. |
| 3 | The MFA or doctor offers the check-up; it is booked or done. | MFA / doctor | T2med calendar | [SIM-1] | Slots may be weeks out [SIM-3, SIM-4]. |
| 4 | Check-up done and billed; the next one is due in 3 years (≥ 35). | Doctor | T2med | [E] E24 | Done at another practice → invisible here [I] E10. |

### A2. Rare visitor (proactive route): where the gap is

| Step | What happens | Who | Tool | Source | Friction |
|---|---|---|---|---|---|
| 1 | Patient hasn't visited in a long time; check-up overdue. | — | — | [I] | Never opened → no check-up message. |
| 2 | **Option a:** nothing happens. | — | — | [SIM-1, SIM-2] | **The patient is never reminded.** This is the core problem, size unknown (Q2). |
| 2' | **Option b:** someone runs a combined search for eligible patients. | Recall owner | T2med combined search | [E-weak] E42; [SIM-2] | Unverified whether a check-up search across all patients is possible; needs know-how. |
| 3' | Assign a recall type to each patient. | Recall owner | T2med Recalls (Ctrl+R) | [E] E35 | **Per patient, by hand**; only if consent = yes. |
| 4' | Open "Recalls verwalten": due recalls listed, deceased filtered. | Recall owner | T2med recall list | [E] E36 | No duplicate, notes or number check described. |
| 5' | Print letters from the list; status → "reminded". | Recall owner | T2med letter template | [E] E36, E38 | Letters only; e-mail "not yet finished"; no SMS found; postage and time. |
| 6' | Patient calls to book, or doesn't. | Patient → front desk | Phone, calendar | [SIM-3] | Call peaks; full calendar; "why did I get this?" calls (H9). |
| 7' | MFA sets the status ("appointment received", "done"). | MFA | T2med recall list | [E] E36 | Recall–calendar link "not yet finished" [E] E34 → manual. |

## Journey B — DMP Follow-up

| Step | What happens | Who | Tool | Source | Friction |
|---|---|---|---|---|---|
| 1 | At enrolment the doctor sets the documentation interval (quarterly or half-yearly). | Doctor | eDMP in T2med | [E-weak] E27, [E] E28 | — |
| 2 | The next appointment is often booked when the patient leaves. | Front-desk MFA | Calendar | [SIM-1] | — |
| 3 | The T2med DMP overview shows expected documentations. | Recall owner / doctor | T2med DMP overview | [E] E43 | Unknown how often it's checked [A]. |
| 4 | If no documentation after 5 or 7 months, the AOK reminds the patient. | Insurer | Letter (insurer) | [E] E29 (AOK Niedersachsen) | Other insurers / AOK Bayern not confirmed. |
| 5 | Documentation done and exported. Two missing in a row (breast cancer) end enrolment. | Doctor / MFA | eDMP export | [E] E43 | Missed documentation costs the practice. |

**Observation [I]:** the DMP journey has more safety nets than the check-up journey. The real gap sits
in **Journey A2, steps 2–3**.

## Friction Summary

| # | Friction point | Journey step | Evidence | Matters because |
|---|---|---|---|---|
| FP1 | Rare visitors are never flagged | A2.2 | [I] + [SIM] | The core problem; size unknown. |
| FP2 | Recall assignment is per patient | A2.3' | [E] E35 | Makes a check-up campaign laborious (H1). |
| FP3 | Consent often not recorded | A2.3' | [SIM-2]; field exists [E] E39 | Blocks the recall and digital contact (H4). |
| FP4 | No checks for duplicates, notes, bad numbers | A2.4' | [E] (not described) + [SIM] | Wrong-patient risk (H7). |
| FP5 | Letters only | A2.5' | [E] E38 | Cost and effort; slow (H6). |
| FP6 | Call peaks and full calendar after reminders | A2.6' | [SIM] | Net workload; capacity (H5, H9). |
| FP7 | Status not linked to bookings | A2.7' | [E] E34 | Manual follow-up; no outcome view. |
| FP8 | Check-ups elsewhere invisible | A1.4 | [I] E10 | False "due" for young and new patients. |

## Moments That Matter

1. **Deciding who goes on the list** (FP1, FP2, FP8): where Recall Pilot's rule-based feature sits.
2. **Checking before contact** (FP3, FP4): where wrong contacts are prevented.
3. **After the reminder** (FP6, FP7): where value is created or destroyed, and outside the prototype's reach.

## What to Verify in the Observation (T2)

- Are T2med check-up messages configured, and are they acted on at the counter? (A1.2)
- Is any recall type set up for the check-up? Is the recall list used at all? (A2.3'–4')
- What does the consent field usually say? (A2.3')
- How long from "patient wants a check-up" to a free slot? (A1.3, A2.6')
- How are DMP appointments booked, and are documentations missed? (B2–B5)
