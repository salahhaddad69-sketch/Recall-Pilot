# 02 — Users and Problems

*Lesson: [Investigate Users and Problems](../02-ai-product-discovery/02-investigate-users-and-problems.md).
Version 0.1, 2026-12-09. Evidence IDs refer to the
[evidence ledger](../../../scoping/evidence-ledger.md).*

> **Status: hypothesis map, not findings.** No MFA, doctor or patient has been
> observed or interviewed yet. Everything below is a structured guess to be
> confirmed or overturned by Q1 (observation) and Q2–Q5 (counts made inside
> the practice). Feelings and frequencies are deliberately left out: they are
> research questions, not content.

## Which Artifacts, and Why

| Artifact | Used? | Reason |
|---|---|---|
| Experience map of today's recall process | **Yes** | The central uncertainty is *where today's process breaks*. The map turns that into concrete observation targets for Q1. |
| Behavioural segments | **Yes, minimal** | One user segment (the MFA) is enough. The *patients* split into groups whose differences decide whether a reminder list can reach them at all. |
| Full personas | **No** | One user group; no evidence yet to separate MFA types. A fictional biography would add nothing to the decision. |
| User flow | **Not here** | Belongs to the prototype brief ([04](04-discovery-synthesis.md#prototype-brief)). |

## Experience Map: Today's Recall Process (Hypothesised)

Two paths can lead a due patient to a visit. The proposed product addresses
only path B.

```mermaid
flowchart LR
    Due[Patient becomes due] --> A{Visits the practice<br/>for another reason?}
    A -- yes --> A1[Path A: noticed at the counter?] --> Book[Appointment booked]
    A -- no --> B1[Path B: someone must find<br/>and contact the patient]
    B1 --> B2{Consent and<br/>working contact?}
    B2 -- yes --> B3[Reminder sent] --> B4{Patient responds?}
    B4 -- yes --> Book
    B4 -- no --> B5[Follow-up or lost]
    B2 -- no --> B6[Letter, phone, or nothing]
    Book --> Slot{Free slot?} -- yes --> Visit[Visit happens]
```

| Stage | MFA goal | Actions and tools (hypothesis) | Friction or risk (hypothesis) | IDs | Open questions for Q1 |
|---|---|---|---|---|---|
| 1. Patient becomes due | – | Nothing happens automatically, unless T2med flags it | The practice may not know who is due | E2, E3, E7 | Does T2med flag due check-ups or DMP follow-ups? Where, and does anyone look? |
| 2A. Patient visits for another reason | Use the visit | MFA or doctor may notice the due status at check-in | Depends on someone noticing during a busy shift | E11 | How often does this happen? Is there a prompt on screen? |
| 2B. Patient does not visit | Find patients who need a reminder | Manual search in T2med, or nothing | Time-consuming (E5), or not owned by anyone | E5, E11 | Who is responsible for recall? When was the last time a list was made? How long did it take? |
| 3. Decide whom to contact | Avoid wrong contacts | Check consent, contact details, deceased or moved, already booked | Wrong-patient contact; missing consent | E6, E18 | What does an MFA check before contacting someone? Where is consent recorded? |
| 4. Contact | Reach the patient | Phone, letter, SMS or e-mail; which tool? | Time per contact; unreachable patients | E12, E14 | Which channels are used today? Does the practice already send SMS? |
| 5. Patient responds | Book the appointment | Patient calls or books online | Calls add workload at the reception | E14 | How do patients book check-ups today? Is online booking available? |
| 6. No response | Try again or close | Probably nothing | Patients are silently lost | – | Is anyone ever reminded twice? |
| 7. Visit | Do the check-up or follow-up | Appointment calendar | No free slots | E15 | How far ahead are check-up slots booked? |

**Map for DMP separately during Q1.** If DMP follow-ups are booked at the end
of each visit (E9), path B rarely applies to DMP. That is the case for
book-forward (O4) and against keeping DMP in the list.

## Behavioural Segments

### User: the MFA responsible for recall (one segment)

| Element | Content | Basis |
|---|---|---|
| Context and responsibility | Works at reception and in administration at Praxis Dr. Balan; recall competes with phone, check-in and prescriptions. | **[A]** Typical MFA role; not observed here |
| Job to be done | "When patients are due and haven't come in, I want to remind the right ones quickly, so that they come in and nobody is contacted by mistake." | **[A]** Derived from the brief; check wording against Q1 |
| Current behaviour and alternative | Unknown (see context record) | Q1 |
| Constraints | Little uninterrupted time; must not contact without consent; must not reveal health information | E5 **[A]**, E6, E18 |
| Decision criteria for adopting anything new | Does it save time compared with today? Can I trust the list? Does it create calls? | **[A]**: to be asked in Q1 and Q6 |
| Assumptions to validate | E5, E11, E13, E14 | – |

A second user segment (for example, a "recall lead" vs. a "reception MFA")
should be added only if Q1 shows that different MFAs do this work differently.

### Affected people: patients (four behavioural groups)

These groups matter because they decide **whether a list-and-reminder
mechanism can reach anyone at all**.

| Group | Behaviour that matters | Reached by today's counter path (A)? | Reached by a reminder list (B)? | Basis |
|---|---|---|---|---|
| P1 Frequent visitor (typical for DMP) | Visits regularly for other reasons | Likely | Not needed | E9, E11 **[I/A]** |
| P2 Rare visitor, due for a check-up | Visits seldom, has had check-ups before | Unlikely | Yes, **if** consent and contact data are recorded | E11, E12 **[A]** |
| P3 Never had a check-up in this practice (new patients, 18–34) | May be wrongly listed as due (check-up elsewhere) | Unlikely | Yes, but with false positives | E10 **[I]** |
| P4 Not contactable (no consent or outdated contact details) | Cannot receive SMS or e-mail | Only by chance | **No** | E6, E12 **[A]** |

**Implication to test:** if most overdue patients are P1 (already reached) or
P4 (unreachable), the list helps few people. Q2 and Q4 should be counted per
group, where the practice can do so with totals only.

## Pain-Point Hierarchy (Ranked by Decision Impact)

Every pain point is an assumption until Q1 or the counts confirm it. Ranking
is by **how much the answer changes the product decision**, then by
consequence, because no frequency data exist.

| Rank | Pain point | Type | Consequence | Confidence | IDs | If confirmed, it points to… |
|---|---|---|---|---|---|---|
| 1 | Nobody owns recall; there is no weekly slot for it | Organisational | Due patients are missed even if tools exist | Low | E1, E11 | **O1** process fix (no build) |
| 2 | Finding due patients in T2med is slow or impossible | Functional | Recall doesn't happen, or costs a lot of time | Low | E2, E5 | **O3** weekly list |
| 3 | Consent or contact data are missing for many patients | Data | Any digital reminder misses them | Low | E6, E12 | Reframe: consent collection, letter or phone |
| 4 | No free slots for extra check-ups | Capacity | Reminders create demand that can't be met | Low | E15 | Reframe: capacity |
| 5 | Fear of contacting the wrong patient (deceased, moved, no consent) | Trust and risk | MFAs avoid recall, or harm occurs | Low (high consequence) | E18 | Review step and exclusions in O3 |
| 6 | Reminders trigger "what is this about?" calls | Workaround cost | Net workload rises | Low | E14 | Message wording; O3 may not save time |
| 7 | Patients forget or don't know they are due | Patient-side, functional | Missed check-up | Low | E4 | O3 or an insurer reminder **[X]** |
| 8 | Patients know but don't act | Patient-side, motivation | Missed check-up despite reminders | Low | – | Outside the product's reach; limits the value claim |

### From Symptom to Underlying Friction

| Surface signal | Possible underlying causes | Evidence needed |
|---|---|---|
| "Due patients aren't reminded" (E1) | No owner (1); slow search (2); no contact data (3); no slots (4); fear of mistakes (5) | Q1 observation of where the process stops; Q2, Q4, Q5 counts |
| "MFAs have no time" (E5) | Real overload; recall not prioritised by the practice; recall not anyone's task | Q1: who is responsible, and what displaces recall |
| "Patients don't come" | Not reminded (7); reminded but unmotivated (8); no slot offered (4) | Q5 and, later, the practice-run pilot T4 |

No single cause is chosen here. The weekly list (O3) is only justified if
causes 2 and 7 turn out to dominate.

## Synthesis With AI, Once Research Exists

There are no research notes to cluster yet. After Q1, give an AI assistant
only **anonymised** notes (no patient or staff names) with the ledger and this
prompt from the lesson:

> Cluster these observations into behavioural patterns. For each pattern,
> preserve the evidence IDs, include contradictory observations, and state the
> confidence level. Suggest provisional jobs to be done and research
> questions. Do not invent quotations, frequencies, or motivations.

Then check every cluster by hand against the notes and update this file.

## Quality Review

| Check | Status |
|---|---|
| Segments differ by behaviour, goal or constraint | Yes (patient groups differ by visit frequency and contactability) |
| Experience map goes beyond the proposed interface | Yes (counter path, booking, capacity) |
| Pain points describe a consequence and context | Yes |
| Contradictory and minority experiences visible | Partly: no research yet; competing causes kept open |
| Open questions written where evidence is missing | Yes, per stage |
