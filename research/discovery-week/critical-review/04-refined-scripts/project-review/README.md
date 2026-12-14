# Project Review: Recall Pilot

*Single source of truth for progress. Last updated 2026-12-09 (proposed by
review; links assume this file sits in `project-review/`).*

Every deliverable the course asks for is listed here once, with where it lives,
its status and what is still missing. If something is not in this file, it is
not tracked. Update this file in the same step as the work.

**Status:** ✅ done · 🔨 in progress · 📋 not started · ⚠️ blocked or at risk

## Project at a Glance

| Field | Value |
|---|---|
| Product | Recall Pilot (working title) |
| Problem (unverified) | We believe patients due for their health check-up or DMP follow-up are often not reminded, possibly because finding them takes too long. Not yet observed. |
| Primary user | One MFA at Praxis Dr. Balan, once a week |
| Current decision | Research first (Q0 → Q3 → Q1 → Q2/Q4/Q5); prototype with made-up data, timeboxed to 2 days; MFA test (Q6) only if Q0–Q3 don't stop the work |
| Team | Chris, Salah, Kashif |
| PM this week | ❓ not set |
| Project board | ❓ not set (Trello, Notion, Jira or Miro) |
| Team repo | [crsbln/aipm-discovery-week](https://github.com/crsbln/aipm-discovery-week) (private, Salah and Kashif invited) |
| Deadline | Capstone presentation, January 2027 (exact date ❓) |

## Where the Files Live

Everything lives in this repo, `crsbln/aipm-discovery-week`. There is no
second copy.

| Folder | Holds |
|---|---|
| [`scoping/`](../../../scoping/) | Phase 1 artifacts: discovery brief, master concept, evidence ledger |
| [`discovery/`](../discovery/) | Phase 2 outputs: context record, users and problems, opportunity portfolio, synthesis and prototype brief |
| [`project-review/`](./) | This progress report |
| [`critical-review/`](../critical-review/) | Review of brief v0.3 (2026-12-09): findings, filtering matrix, open questions |

## Discovery Week Deliverables

| # | Deliverable | Template | Status | File | Missing |
|---|---|---|---|---|---|
| 1 | Product direction and team charter | [team-charter](../templates/team-charter.md) | 📋 | – | Candidate problems compared, rejected alternatives, roles, working rules |
| 2 | Draft business model | [business-model-canvas](../templates/business-model-canvas.md) | 📋 | – | Everything |
| 3 | Responsible-AI review | [responsible-ai-review](../templates/responsible-ai-review.md) | 🔨 | Section in the brief | Own document; affected people, escalation path, data protection officer name and date |
| 4 | Discovery brief | [discovery-brief](../templates/discovery-brief.md) | 🔨 draft v0.4 | [scoping/discovery-brief.md](../../../references/recall-pilot-discovery-brief.md) | No observed evidence yet; [X] sources E3, E6, E7 unchecked |
| 5 | Evidence ledger and opportunity record | [evidence-ledger](../templates/evidence-ledger.md) | 🔨 v0.1 | [scoping/evidence-ledger.md](../../../scoping/evidence-ledger.md), detail in [discovery/](../discovery/) | Team approval; no observed evidence yet (E1–E19 are statements, inferences, assumptions and decisions) |
| 6 | Prototype contract and prototype | [prototype-contract](../templates/prototype-contract.md) | 🔨 | Prototype section in the brief | Own contract; fictional dataset with 3 review traps; the prototype itself (2-day timebox) |
| 7 | Research plan and findings | [research-plan](../templates/research-plan.md) | 📋 | – | Interview and observation guide for Q1, consent for MFA participation, MFA dates |
| 8 | Measurement plan | [measurement-plan](../templates/measurement-plan.md) | 📋 | – | Baseline time (Q1); Q6 pass criteria; booking outcome as a count made inside the practice |
| 9 | MVP brief and roadmap | [mvp-roadmap](../templates/mvp-roadmap.md) | 📋 | – | Everything; depends on Q0–Q5 |
| 10 | Delivery plan | [delivery-plan](../templates/delivery-plan.md) | 📋 | – | Everything |
| 11 | AI collaboration log | [ai-collaboration-log](../templates/ai-collaboration-log.md) | 📋 | – | At least one accepted, one edited and one rejected AI contribution (brief v0.1–v0.3 and the 2026-12-09 review were AI-assisted: log them) |

## Capstone Deliverables

| # | Deliverable | Status | Builds on | Missing |
|---|---|---|---|---|
| C1 | Problem definition and value proposition (1 page) | 🔨 | Brief: The One Problem, Hypothesis | Evidence from Q1–Q2; value proposition as its own page |
| C2 | Feasibility analysis: data, model, ethics and safety (1–2 pages) | 📋 | Brief Q0–Q5, Responsible-AI | Data feasibility depends on the Q2 and Q4 counts |
| C3 | Scope and roadmap: 2–3 goals, 3–5 opportunities, 3–5 initiatives, Now-Next-Later | 📋 | Deliverables 9, 10 | Everything |
| C4 | One data-powered feature, baseline + improved version | ⚠️ | Master concept §5 | Proposal: baseline = eligibility rule; improved = rule + exclusions (deceased or moved, duplicate, booked, no consent, bad contact); both evaluated on the same labelled fictional set. **Needs coach confirmation that synthetic data counts as "a credible source".** |
| C5 | Minimal data backend | 📋 | C4 | Labelled fictional patient dataset (≈100 rows) and a reproducible generation script; no real data |
| C6 | Demoable interface | 📋 | Deliverable 6 | Prototype |
| C7 | GitHub repo: prototype, data scripts, notebooks, README, slides | 🔨 | This repo | Project README with setup and usage once the prototype exists |
| C8 | Final presentation, 12–15 min | 📋 | All | Narrative spine in master concept §9 |

## Milestones

| Milestone | When | Status | Must show |
|---|---|---|---|
| Weekly PM check-in (5–7 min) | Every week | 📋 | Done, in progress, learned; risks and blockers with owners; next plan |
| Midpoint stakeholder presentation (12–15 min) | After capstone week 2 (date ❓) | 📋 | Objective, problem, data and limits, planned feature and baseline, early prototype, roadmap, requests for help |
| Final presentation | January 2027 (date ❓) | 📋 | See C8 |

## Discovery Questions

Counts are split by recall type (check-up / DMP). Only totals leave the
practice.

| ID | Question | Owner | Status | Answer |
|---|---|---|---|---|
| Q0 | Does the practice do check-ups, and which DMPs does it run? | Chris | 📋 | – |
| Q3 | Does T2med or the practice's booking tool already find due patients and send reminders? | Salah or Kashif (desk research), checked by Chris (IT) | 📋 | – |
| Q1 | How are due patients found and reminded today, and how long does it take? | Chris + practice manager; notes reviewed by a second member | 📋 | – |
| Q2 | How many patients are overdue, by recall type? (counted inside the practice; threshold set beforehand) | Chris + practice manager | 📋 | – |
| Q4 | How many due patients have consent and a valid mobile or e-mail? | Chris + an MFA | 📋 | – |
| Q5 | Are there free check-up slots? | Chris + practice manager | 📋 | – |
| Q6 | Can an MFA work the list faster than today and safely, and would they make it a habit? | Chris; second member observes | 📋 | Prototype test with 3 MFAs; only after Q0–Q3 |

## Open Gaps

Things that are missing or contradict each other. Close each one or move it
into a table above.

1. ⚠️ **Capstone data feature.** Requirement 4 needs a baseline and an
   improved version on "real data from … another credible source". Proposal
   in C4 stays inside scope (no AI, fictional data). Ask the coaches whether a
   synthetic dataset qualifies, and agree it as a team.
2. ⚠️ **Single point of access.** Only Chris can reach the practice. Book MFA
   and practice manager time now; define a fallback (proxy MFAs from other
   practices, clearly labelled as proxies) if access slips.
3. **Evidence ledger drafted** (v0.1, 2026-12-09); awaits team approval.
4. **Unchecked sources.** E3 (G-BA check-up rule), E6 (consent for SMS and
   e-mail) and E7 (DMP follow-up intervals) are marked [X].
5. **Team roles.** PM rotation, project board and who owns which deliverable
   are not set.
6. **Dates.** Midpoint and final presentation dates not recorded.
7. **Data protection officer.** Named as a control in the brief, but no name or
   date for the review.
8. **Team decisions pending from the 2026-12-09 review.** DMP drop rule;
   re-reminder rule (8 weeks, max. 2); revised Q6 pass criteria; prototype
   timebox and gate; C4 proposal.

## Change Log

| Date | Change |
|---|---|
| 2026-12-07 | Capstone topic chosen: recall management for Praxis Dr. Balan. |
| 2026-12-08 | Discovery brief v0.2: narrowed to one problem (check-up reminders 35+). |
| 2026-12-08 | Brief copied to `scoping/`. This review created. |
| 2026-12-08 | Separate `crsbln/recall-pilot` repo deleted: this team repo is the only home. Salah and Kashif invited here. |
| 2026-12-08 | Brief v0.3: age limit removed, chronic-care (DMP) follow-ups added to scope, prototype and pass criteria reworded. Course repo made private. |
| 2026-12-09 | Critical review of v0.3 (`critical-review/`). Proposed v0.4: problem restated as unverified; DMP marked as the fragile half with a drop rule; Q0 added and research reordered; pass criteria now use baseline, traps and habit; reminder lifecycle rule; prototype timeboxed and gated; "sorting patient replies" removed from the gaps; C4 proposal. |
| 2026-12-09 | Phase 2 discovery outputs drafted (`discovery/`, `scoping/evidence-ledger.md`): recommendation "research first", experiments T1–T5. |
