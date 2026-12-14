# 03 — Opportunity Portfolio and Experiments

*Lesson: [Generate and Test Opportunities](../02-ai-product-discovery/03-generate-and-test-opportunities.md).
Version 0.1, 2026-12-09. Evidence IDs refer to the
[evidence ledger](../../../scoping/evidence-ledger.md). Pain points (PP) refer to
[02](02-users-and-problems.md#pain-point-hierarchy-ranked-by-decision-impact).*

## Opportunity Questions

Each question avoids naming a solution.

| # | Question | Pain points |
|---|---|---|
| HMW1 | How might we help the MFA at Praxis Dr. Balan make sure that patients due for a check-up or DMP follow-up are reminded, when recall competes with phone and counter work, while never contacting a patient without consent or revealing health information? | PP1, PP2, PP5 |
| HMW2 | How might we use the visits that already happen, so that due patients are offered their check-up or follow-up without a separate recall step? | PP1, PP7 |
| HMW3 | How might we reach due patients who rarely visit and may have no digital contact details on record? | PP3 |

HMW3 is kept visible but is not pursued until Q4 shows how large group P4 is.

## Alternatives Across Mechanisms

Generated across the five categories the lesson requires. Each changes *how*
value is created, not just how it looks.

| # | Category | Option | Mechanism | Who does the work | Information needed | Failure mode |
|---|---|---|---|---|---|---|
| O1 | Process, no new technology | **Recall routine with existing tools** | One named owner, one weekly slot, using whatever T2med already offers to list (and perhaps message) due patients | MFA | T2med recall function (unknown) | The routine erodes under daily pressure; T2med may not list due patients |
| O2 | Guidance or visibility | **Prompt at the counter** | Due status visible at check-in; MFA offers an appointment on the spot | MFA at check-in | Due status per patient on screen | Misses patients who don't visit (P2–P4) |
| O3 | Narrow, reversible automation (rules-based) | **Weekly due list + neutral reminder (Recall Pilot)** | Rules build the list; MFA reviews; one click sends a neutral reminder to consented patients; status tracked | Rules + MFA review | Last visit per recall type, consent, contact, exclusion flags | Wrong patients on the list; few reachable patients; extra calls |
| O4 | Redesign: the task becomes unnecessary | **Book-forward** | The next DMP follow-up (or check-up) is booked before the patient leaves the current visit | Doctor or MFA at the end of a visit | Interval per patient; calendar | Patients forget booked dates months ahead; no effect on patients who never come |
| O5 | AI augmenting a human task | **AI-ranked or AI-written reminders** | A model ranks patients by likelihood to respond, or drafts personalised messages | Model + MFA | Historical response data (doesn't exist); patient data in a model | Opaque ranking that edges towards clinical risk ranking; health information in text; no training data |

**Existing substitutes to check during Q3:** T2med's own functions; the
practice's online booking tool; reminders that patients may receive from
their health insurer **[X]**, unverified.

## Comparison

| Option | User value | Supporting evidence | Feasibility | Risk | Differentiation from today | Test |
|---|---|---|---|---|---|---|
| Today's process | Unknown | None observed | Exists | Patients missed (E1) | – | T2 observation |
| O1 Routine | Could be enough if T2med lists due patients | E2 only | High, if T2med supports it; no build | Erodes without ownership | Low: same tools, new habit | T1 capability check |
| O2 Counter prompt | High for frequent visitors; none for rare visitors | E11 **[A]** | Probably configurable in T2med **[X]** | Busy check-in; misses P2–P4 | Medium | T2 observation at check-in |
| O3 Recall Pilot | Reaches rare visitors with consent; makes review safe and quick | E1, E5 **[A]**, E13 **[A]** | Prototype: high (fictional data). Real use: depends on T2med data and a sending channel | Wrong-patient contact, false positives (E10), calls (E14) | High: a reviewable list replaces searching | T2 + T3, then T5 |
| O4 Book-forward | Strong for DMP; removes recall for frequent visitors | E9 **[I]** | High; no build | Forgotten appointments, no-shows | Medium | T2: ask how DMP follow-ups are booked |
| O5 AI | No evidence that ranking or wording is the bottleneck | None | Low: no response data; real patient data would be needed | Health information, opacity, out of scope (E16) | Superficial | **Rejected**, not tested |

### Why O5 Is Rejected

O5 fails on three counts, independently: there is **no evidence** that
prioritisation or wording is the bottleneck; there is **no data** to train or
evaluate it without real patient records (E17); and ranking patients by
predicted behaviour drifts towards the **risk ranking** excluded by scope. It
is recorded here so the rejection is visible, not because it is a contender.

### Why O3 Is the Concept to Prototype, and O1 the Alternative It Must Beat

- O3 is the only option that reaches patients who don't visit (P2) **and**
  makes the review step safe (PP5). O2 and O4 only help patients who already
  come in.
- O1 is the cheapest option and may be enough. If T1 shows T2med already lists
  due patients, O3 must prove it saves *more* time or prevents more errors than
  O1, or the recommendation is O1.
- O4 is likely the better answer **for DMP** (E9). If T2 confirms that DMP
  follow-ups are booked forward, DMP leaves the O3 prototype.

## Experiment Cards

Thresholds are set **before** each test. Where a number is given, it is a
proposal for the team to confirm, with its reasoning, not a value derived from
evidence.

### T1 — Existing-capability check (Q0, Q3)

| Element | Content |
|---|---|
| Assumption | The practice does check-ups and DMP (E8), and T2med cannot already list due patients and remind them with acceptable effort (E2). |
| Riskiest consequence | The team builds something T2med already does. |
| Method | Q0: ask the practice manager. Q3: T2med documentation and support; the project owner (IT) checks the live system without exporting patient data. |
| Sample or data | Vendor documentation; T2med configuration screens. |
| Threshold | **Stop (→ O1):** T2med produces a due list for a recall type *and* a way to contact patients in a few steps. **Continue:** no list, or a list that needs manual work per patient. **Drop a recall type:** Q0 says the practice doesn't do it. |
| Limitation | Says nothing about whether the routine is actually used. |

### T2 — Observation of today's recall (Q1)

| Element | Content |
|---|---|
| Assumption | There is no working recall routine, and *finding* patients is the bottleneck (E5, E11). |
| Riskiest consequence | The product solves a step that isn't the problem. |
| Method | Observe 2–3 MFAs at check-in and during any recall activity; interview 1 doctor. Ask them to show the last time they reminded a due patient. Time any list-making. Ask how DMP follow-ups are booked (O4). A second team member reads the raw notes. |
| Sample or data | MFAs and a doctor at Praxis Dr. Balan; anonymised notes only. |
| Threshold | **Continue O3:** no routine exists, or the routine fails at the finding step. **Process fix (O1):** a working method exists but isn't kept up. **Drop DMP from O3:** DMP follow-ups are booked forward or reliably recalled. |
| Limitation | Small sample in one practice; MFAs may behave differently while observed by a colleague. |

### T3 — Data audit inside the practice (Q2, Q4, Q5)

| Element | Content |
|---|---|
| Assumption | Enough patients are overdue (E4), reachable (E6, E12), and can be seen (E15). |
| Riskiest consequence | A working list that reaches almost nobody, or creates demand with no slots. |
| Method | The practice counts, inside T2med, by recall type: overdue patients; of those, with recorded consent and a working mobile or e-mail; free check-up slots per week. Only totals leave the practice. |
| Sample or data | All patients of the practice; totals only. |
| Threshold (proposed) | **Too small to need a tool:** the weekly flow could be reminded by phone within about one hour per week (team sets the number of patients this means before counting). **Channel fails:** fewer than half of overdue patients are reachable by SMS or e-mail → reframe to consent collection, letter or phone. **Capacity fails:** free slots per week are below the expected bookings → reframe to capacity. |
| Limitation | Data quality in T2med (duplicates, stale contacts) can inflate or deflate the counts. |

### T4 — Practice-run reminder pilot (value; optional, outside the team's data access)

| Element | Content |
|---|---|
| Assumption | Reminded patients book more often (the core value claim). |
| Riskiest consequence | A smooth workflow that changes nothing for patients. |
| Method | Only if the practice decides to do it itself, after a data protection officer review: for a few weeks, the MFA reminds a set of consented overdue patients with the practice's existing means, and counts bookings after 6 weeks. If possible, compare with a similar set that was not reminded. The team receives totals only. |
| Sample or data | Practice data, never handled by the team. |
| Threshold | Set with the practice before starting. |
| Limitation | Small numbers; not a controlled trial; may not fit the capstone timeline. **If it doesn't run, the final recommendation states booking uplift as unproven.** |

### T5 — Prototype task test (Q6)

| Element | Content |
|---|---|
| Assumption | A reviewed weekly list is faster than today and safe, and MFAs would make it a habit (E13, E14, E18). |
| Riskiest consequence | The tool adds work or lets wrong contacts through. |
| Method | 3 MFAs work through 20 fictional patients, 3 of them seeded review traps visible only in a free-text note. Measure time and traps caught; ask about expected phone calls; ask for a concrete weekly slot. Runs only after T1–T3 haven't triggered a stop. |
| Sample or data | Fictional patients only. |
| Threshold | Pass criteria in the [master concept §7](../critical-review/03-refined-master-concept.md#7-validation-three-questions-kept-separate): faster than the T2 baseline for 2 of 3; no trap sent, all traps caught by 2 of 3; a named weekly slot for 2 of 3. |
| Limitation | Fictional data skips the real checks in T2med; says nothing about patient response. |

### Order

T1 (hours) → T2 (1–2 sessions) → T3 (counts) → T5 (prototype test) in
sequence; T4 only if the practice chooses to run it. Each step can stop or
reframe the work more cheaply than the next.
