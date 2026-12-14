# 02 — Content Filtering Matrix

*One row per meaningful section or feature. Decisions: **KEEP**, **REFINE**,
**REMOVE**, **PARK** (for later). Rows marked **Team decision** change the
concept and need team agreement before adoption.*

## Discovery Brief v0.3 (`scoping/discovery-brief.md`)

| Material / Section | Current purpose | Core relevance | Problem identified | Decision |
|---|---|---|---|---|
| Label legend [E] [I] [A] [D] [X] | Separate evidence from assumption | High | None | **KEEP** |
| "The One Problem", headline | State the problem | High | Two assumptions (missed patients + lack of time as the cause) stated as one fact; presupposes the bottleneck the solution addresses | **REFINE**: state as a belief, separate the "what" from the "why" |
| "The One Problem", DMP sentence | Widen scope to DMP | Medium | Added without evidence; reasoning not extended; DMP is the recall type most likely already handled | **REFINE**: keep, with its own justification and an explicit drop rule. **Team decision** |
| "Why the check-up" bullets | Justify the choice | High | "Rule is simple and fixed" and "every adult patient" are overstated now that the age limit is gone; no reason given for DMP | **REFINE** |
| Product Hypothesis | The testable bet | High | Outcome names only check-ups; "about 15 minutes" is unlabelled; causal clause presupposes the bottleneck | **REFINE** |
| "Reconsider if" conditions | Stop and reframe triggers | High | Strong. Missing one: "the list mostly contains patients who aren't really due" (false positives) | **KEEP**, add one condition |
| Scope: primary user, one practice, one channel, one journey | Boundaries | High | None | **KEEP** |
| Scope: affected group | Who is reminded | High | No rule stated; DMP programmes not named | **REFINE** |
| Out of scope list | Boundaries | High | Complete and correct | **KEEP** |
| Constraints (no real data, one PM, no budget) | Boundaries | High | "One PM" hides the single-owner risk | **KEEP**, note the risk |
| Prototype learning question | What the prototype must teach | High | Good, but "under 15 minutes" has no baseline | **REFINE**: compare against the observed baseline |
| Prototype step 1, weekly list with 20 patients | Core workflow | High | 20 is arbitrary; first-run backlog not represented; no order defined | **REFINE**: add a backlog variant; sort by "overdue since" |
| Prototype step 2, review, consent lock, removal with reason | Core workflow and safety control | High | Wrong-send test is trivial by design | **KEEP** the controls; **REFINE** the test (seeded traps) |
| Prototype step 3, neutral message preview | Safety + core workflow | High | Vague text may drive phone calls; English text | **REFINE**: German text; neutrality vs. actionability as a test question |
| Prototype step 4, simulated send | Core workflow | High | None | **KEEP** |
| Prototype step 5, status, "next week leaves them out" | Close the loop | High | No re-eligibility rule; patients disappear forever | **REFINE**: one rule for re-reminding. **Team decision** |
| Failure and empty states (nobody due, no consent, removed, invalid number) | Show realistic exceptions | High | Missing the "first-run backlog" state | **KEEP**, add one |
| Simulated / cannot-prove lists | Honest boundary | High | Booking uplift should be named as the key thing not proven | **KEEP**, sharpen |
| Pass criteria (2/3 time, 0 wrong sends, 2/3 would use) | Decision rule for Q6 | High | Measures UI use, not review quality; stated intent; no baseline | **REFINE**. **Team decision** |
| Current Evidence table E1–E7 | Evidence base | High | Only E1 and E2 are evidence, both from one person; IDs out of order; "Owner" ambiguous | **REFINE**: name the source; group by topic with IDs unchanged; move to the evidence ledger |
| Discovery Questions Q1–Q6 | Research plan | High | Good. Missing: A8 (does the practice do check-ups and DMPs at all?); counts not split by recall type; TeleClinic irrelevant | **REFINE**: add Q0; split counts; trim Q3 |
| Learning Sequence | Order of tests | High | Q3 is the cheapest stop test but ranked 2nd; all owners are one person | **REFINE**: reorder by cost × decisiveness; spread ownership |
| Responsible-AI: "No AI in v1" | Proportionality | High | None | **KEEP** |
| Responsible-AI: "AI later … sorting patient replies" | Future idea | Low | Speculative; implies a two-way channel and AI; tempts scope creep (already picked up by the project review) | **PARK**: one line in the parking lot, no example in the main text |
| Responsible-AI: data boundaries, oversight, risks, controls | Safety | High | Correct. The data protection officer has no name or date | **KEEP**, add an owner |
| Decision Record: research Q1–Q5, build the prototype in parallel | Current direction | High | Parallel build invites sunk cost | **REFINE**: 2-day timebox; MFA test gated on Q0–Q3. **Team decision** |
| Alternatives retained (a)(b)(c) | Keep no-build options alive | High | Missing the simplest variant: a saved T2med query or export plus an existing SMS tool | **KEEP**, make (b) concrete |
| Parked for later | Scope memory | Medium | Fine | **KEEP** |
| Handoff | Link to the next phase | Medium | Points to a file that doesn't exist | **REFINE** |

## Project Review (`project-review/README.md`)

| Material / Section | Current purpose | Core relevance | Problem identified | Decision |
|---|---|---|---|---|
| Single-source-of-truth rule | Avoid drift | High | Good rule; the file already drifts from the brief (Q2 "35+") | **KEEP** |
| Project at a Glance | Orientation | High | Problem line repeats the unverified headline as fact | **REFINE** |
| Where the Files Live | Navigation | Medium | Add `critical-review/` | **REFINE** |
| Discovery Week deliverables table | Course tracking | High | Brief marked "✅ done" while unverified | **REFINE**: status "draft" |
| Capstone deliverables table | Course tracking | High | C4 ⚠️ is correct but has no resolution path | **REFINE**: point to the rule baseline → improved rule proposal |
| Milestones | Dates | Medium | Dates unknown (honestly marked) | **KEEP** |
| Discovery Questions table | Tracking | High | Q2 "35+" stale; no Q0; one owner | **REFINE** |
| Open Gap 1: "sorting patient replies" as the AI improvement | Close the capstone gap | Low | Scope violation (AI, two-way channel, new data) | **REMOVE** the suggestion; keep the gap with an in-scope proposal |
| Open Gaps 2–6 | Track missing items | High | Correct | **KEEP**; add "coach confirmation of synthetic data" |
| Change Log | History | Medium | Fine | **KEEP**, add a v0.4 entry |

## Course Material (not project content)

| Material | Decision | Reason |
|---|---|---|
| Modules 01–05, assets, handout, capstone requirements, templates | **KEEP, untouched** | Course reference. Not part of the concept and not reviewed as such. Used only to check the project against requirements. |
| Root `README.md` | **KEEP, untouched** | Course README. The project has no README of its own. A short project README is needed for capstone C7, but only once there is something to set up. **PARK** until the prototype exists. |

## New Items Proposed by This Review

Each one is justified by a learning question. None adds product functionality
outside scope.

| Item | Justification | Type |
|---|---|---|
| Q0: does the practice do check-ups, and which DMPs? | Five-minute question that can invalidate a recall type | Research question |
| Re-eligibility rule for reminded patients who don't book | Without it, the hypothesis ("more book") cannot be measured and patients disappear | One business rule, not a feature |
| Seeded review traps in the fictional data | Turns "no wrong send" into a real test of MFA judgement | Test design |
| Observed baseline time (from Q1) | Without it, "less effort" is not a claim anyone can check | Measurement |
| Backlog (first-run) list state | The first run is the hardest moment and is currently untested | Prototype state |
| Capstone feature = due-list rule, baseline → improved exclusion logic | Meets requirement 4 inside scope; serves the safety learning question | Interpretation of existing step 1 |
