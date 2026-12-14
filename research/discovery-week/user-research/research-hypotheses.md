# Research Hypotheses: Recall Pilot

*AIPM capstone, module 04. Version 1.0, 2026-12-11.*

Each hypothesis follows the structure from
[module 04, lesson 2](../04-ai-user-research/02-analyse-patterns-and-bias.md):

> In [context], [group] may [behaviour or difficulty] because [interpretation]. Seen in [record IDs].
> It would be weakened by [evidence].

**Evidence keys:** E20–E43 = desk research ([secondary-research.md](secondary-research.md));
E1–E19 = project ledger ([scoping/evidence-ledger.md](../../../scoping/evidence-ledger.md));
SIM-1…4 = **fictional** simulated interviews ([simulated-interviews.md](simulated-interviews.md)).
A SIM record never raises confidence on its own. It only shows that a hypothesis is worth testing.

**Confidence:** Low / Medium / High, judged only on the non-simulated evidence.

---

## Part 1 — Hypotheses

### H1 — The real software gap is bulk eligibility, not the list

> In practices using T2med, the MFA responsible for recall may not run a check-up recall because recalls
> must be **assigned to each patient by hand**, while T2med already lists, tracks and letters every
> *assigned* recall. Seen in E35, E36, E37, SIM-2. It would be weakened if a T2med combined search can
> find all patients due for a check-up and assign them a recall in one step.

| Confidence | Test | Kills or reframes? |
|---|---|---|
| Medium (official help supports per-patient assignment; bulk option not verified) | **T1:** in the practice's own T2med, try to list all patients ≥ 35 with no check-up billed in 3 years, and assign a recall in bulk. Ask T2med support. | **Yes.** If T2med can do it: no build, recommend a configuration plus a weekly routine. |

### H2 — Frequent visitors are already caught at the counter; the gap is rare visitors

> In GP-type practices, most check-ups may already be offered when patients visit for something else,
> because T2med's check-up messages flag due items when the record is opened. The patients nobody
> reaches are the ones who rarely visit. Seen in E41, E11, SIM-1. It would be weakened if the check-up
> messages aren't configured, or are routinely ignored at the counter.

| Confidence | Test | Kills or reframes? |
|---|---|---|
| Medium for the mechanism (E41); Low for actual use | **T2:** observe the counter, watch whether check-up messages appear and are acted on. **T3:** count overdue patients, split by "last visit < 12 months" vs. "≥ 12 months". | **Reframes** the target group to rare visitors (already E11). |

### H3 — DMP follow-ups are already covered and should leave the prototype

> In practices running DMPs, follow-ups may already be secured by the interval set at enrolment, the DMP
> overview of expected documentations, and insurer reminders, so a second DMP list would duplicate work.
> Seen in E27, E28, E29, E43, SIM-1, SIM-2. It would be weakened if the practice regularly loses DMP
> documentations, or if the patients' insurers don't send reminders.

| Confidence | Test | Kills or reframes? |
|---|---|---|
| Medium–High (three documented safety nets; AOK Bayern not confirmed) | Ask MFAs and the manager how many DMP documentations were missed last quarter (count only); check AOK Bayern's DMP pages. | **Reframes scope:** check-up only. |

### H4 — Few patients have recorded consent, so a consent-only digital channel reaches few

> In this practice, the "notification allowed" field may be empty for most patients, because consent was
> never collected systematically, so a consent-only reminder would reach a small minority, mostly the
> frequent visitors who need it least. Seen in E39, E12, SIM-2, SIM-4. It would be weakened if most
> patients are "yes", or if the DPO confirms another lawful basis.

| Confidence | Test | Kills or reframes? |
|---|---|---|
| Low (no data) | **T3:** totals of "notification allowed = yes / no / not set", split by last visit. DPO on lawful basis. | **Yes, if very low:** reframe to collecting consent at the counter first, or to letters. |

### H5 — Appointment capacity, not finding patients, is the binding constraint

> In a busy practice, reminding more patients may not produce more check-ups, because check-up slots are
> already booked weeks ahead. Seen in E15, SIM-3, SIM-4. It would be weakened if the practice has
> unused check-up capacity or can add it.

| Confidence | Test | Kills or reframes? |
|---|---|---|
| Low (no data) | **Q5:** free check-up slots per week over the next 8 weeks (calendar, count only). | **Reframes** to capacity planning (e.g. a check-up block). |

### H6 — SMS is a weak channel for this patient population; letters are realistic

> In an internal medicine practice with many older patients, SMS may reach fewer patients than letters or
> phone, and T2med already supports recall letters. Seen in E31, E38, SIM-1. It would be weakened if
> most due patients have a valid mobile number and are under 70.

| Confidence | Test | Kills or reframes? |
|---|---|---|
| Low | **T3:** share of due patients with a mobile number, an e-mail, only a postal address; age band totals. | **Reframes the channel**, not the concept. |

### H7 — The review checks are valuable on their own

> MFAs may value catching wrong records (duplicates, deceased, moved, invalid numbers) before any contact,
> because these errors cause embarrassment and extra work at the counter regardless of recall. Seen in
> E23, SIM-1, SIM-2, SIM-3. It would be weakened if MFAs miss the seeded traps in the prototype test,
> or say the checks add nothing to what T2med shows.

| Confidence | Test | Kills or reframes? |
|---|---|---|
| Low (one study on error worry; the rest simulated) | **T5:** prototype test with 3 MFAs; count traps caught; ask which checks they'd keep. | No. It sharpens what to build. |

### H8 — The first run is a backlog, not a weekly list of 20

> The first list may contain hundreds of patients (everyone overdue since records began), which would
> break the "15 minutes a week" promise. Seen in E13 (contradiction log), SIM-2. It would be weakened if
> the overdue count is small.

| Confidence | Test | Kills or reframes? |
|---|---|---|
| Medium (follows from the rule) | **T3:** total overdue now vs. newly due per week. | No. It changes the design: batches, a weekly cap, sort order. |

### H9 — Reminders shift work to the phone, and MFAs and managers judge this differently

> Reminders may cause many calls ("why did I get this?") at the busiest time, so MFAs may see net extra
> work where the manager sees billable visits. Seen in E14, SIM-3, SIM-4. It would be weakened if a
> clear, actionable message (with booking times) produces few calls.

| Confidence | Test | Kills or reframes? |
|---|---|---|
| Low | **T5:** MFA judgement of the message; **T4:** practice-run pilot, count calls per 100 reminders. | **Yes, if the net workload rises.** |

### H10 — Adoption depends on ownership and staying inside T2med

> MFAs may only keep a weekly recall routine if a named person owns it, the doctors back it, and it runs
> inside T2med without another login. Seen in E22, SIM-2, SIM-3, SIM-4. It would be weakened if MFAs
> say they would use a separate tool weekly.

| Confidence | Test | Kills or reframes? |
|---|---|---|
| Low | Ask in T2 and T5: "Who would do this, when?" Pass criterion "a named weekly slot" (already in the brief). | **Reframes** the deliverable towards a routine and configuration if a separate tool is rejected. |

---

## Part 2 — What Happened to the Original Assumptions

| Ledger ID | Original assumption | Status after this research | Why |
|---|---|---|---|
| E3 | Check-up interval by age **[X]** | **Confirmed [E]** | E24 (G-BA). |
| E5 | MFAs lack time to find due patients **[A]** | **Weakened as stated.** The workload is documented (E22), but "finding" may not be the blocker: T2med flags due recalls (E36, E40). The blocker may be bulk assignment, consent or capacity. | E22, E35, E36 |
| E6 | SMS/e-mail need consent **[X]** | **Still [X].** Sources conflict; DPO decides. | §3 of secondary research |
| E7 | DMP intervals fixed by programme **[X]** | **Partly confirmed:** set by the doctor at enrolment, quarterly or half-yearly (E27, E28). | E27, E28 |
| E9 | DMP is likely already handled **[I]** | **Strengthened.** | E29, E43 |
| E11 | Frequent visitors are caught at the counter **[A]** | **Mechanism confirmed** (check-up messages, E41); actual use unknown. | E41 |
| E12 | Rare visitors lack consent and contact data **[A]** | Unchanged; consent field now known to exist (E39). | E39 |
| E13 | 20 patients take 15 minutes **[A]** | Unchanged; backlog problem remains (H8). | — |
| E14 | A neutral reminder leads to bookings without many calls **[A]** | Unchanged; now a named risk (H9). | — |
| E15 | Free slots exist **[A]** | Unchanged; now a named risk (H5). | — |
| Brief hypothesis | "No existing tool already does it" | **Contradicted in large part.** T2med has recalls, a cross-patient list, consent fields, letters and status (E33–E40); competitors add SMS (tomedo, Doctolib). | E33–E40, §5 |

---

## Part 3 — Questions That Need Real-World Validation (ranked)

| Rank | Question | Method | Why it ranks here |
|---|---|---|---|
| 1 | Can the practice's T2med list **all** patients due for a check-up and recall them in bulk? Is the Recalls feature set up at all? | T1: hands-on in T2med + T2med support | Can end the build (H1). |
| 2 | How do check-ups happen today: counter, letter, nothing? Who owns it? | T2: observe 2–3 MFAs, 1 doctor | Can reframe (H2, H10). |
| 3 | How many patients are overdue for a check-up, split by last visit? How big is the backlog? | T3: totals only | Can stop (too few) or reshape (H8). |
| 4 | How many due patients have "notification allowed = yes" and which contact data? | T3: totals only | Can reframe the channel (H4, H6). |
| 5 | Are there free check-up slots? | Q5: calendar | Can reframe to capacity (H5). |
| 6 | Are DMP follow-ups being missed at all? | Ask + count | Decides whether DMP leaves scope (H3). |
| 7 | What wording and channel would the DPO accept? | DPO review | Gate for any real use. |
| 8 | Can MFAs review a list fast and catch wrong records? | T5: prototype test | Tests the remaining value (H7). |
| 9 | Do reminders create more calls than bookings? | T4: practice-run pilot only | Tests the value claim (H9). |
| 10 | Do reminded patients book more often? | T4 only | No prototype can show this. |
