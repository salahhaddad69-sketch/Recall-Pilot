# 06 — Final Reviewer Verdict

## In One Paragraph

Recall Pilot is a **well-scoped hypothesis with no evidence behind it yet**.
The brief's structure is better than most: one problem, labelled claims,
stop conditions, no AI where none is needed, no real data, human approval
before every send. What is missing is any observation of the practice. The
headline problem, its cause, and the size of the gap all rest on one statement
from the person who proposed the project. The honest decision today is
**research first**, not build. The most likely good outcome of discovery may
well be *"T2med can already do this; the practice needs a routine, not a
product"*, and that would be a strong capstone result if it is backed by
evidence.

## What Is Genuinely Strong

- Narrow scope that a four-week team can actually test.
- Stop and reframe conditions written before research. Keep them.
- "No AI in v1" with a reason. It is proportionate, and it is easy to defend
  to an evaluator.
- Safety controls in the right places: consent lock, removal with a reason,
  a single neutral message, MFA approval, no real data anywhere near the
  prototype.
- Honest list of what is simulated and what the prototype cannot prove.

## What Is Currently Weak

- **Evidence:** none observed; E1 is a single, self-referential source.
- **Problem framing:** the cause ("no time to find them") is assumed, and the
  solution only fits that one cause.
- **DMP:** added without evidence, and probably the recall type most likely
  to be handled already.
- **Prototype test:** the original pass criteria could not meaningfully fail
  (time without a baseline, wrong-sends prevented by design, stated intent).
- **Workflow edges:** first-run backlog and the "reminded but didn't book"
  case were undefined.
- **Capstone fit:** the data-feature requirement conflicted with "no AI, no
  real data", and the only proposed fix ("sorting patient replies") broke
  scope.
- **People:** one team member owns every question and is the only one with
  access.

## What Should Be Removed

- "Sorting patient replies" as the AI improvement (project review, Gap 1).
- The AI example in the brief's Responsible-AI section (moved to the parking
  lot as a single line).
- TeleClinic as an alternative to check (not a recall tool).
- "✅ done" on the brief.
- The unlabelled "about 15 minutes" inside the hypothesis (kept only as a
  labelled assumption).

## What Must Be Validated Before Further Development

1. The practice does check-ups and the named DMPs (Q0).
2. No existing tool or routine already does the job (Q3, Q1).
3. Finding patients is the actual bottleneck (Q1).
4. Enough patients are overdue, reachable and can be seen (Q2, Q4, Q5).
5. Coaches accept the rule-based feature on synthetic data for requirement 4.

## The Most Important Next Step

**This week: answer Q0 and Q3.** One question to the practice manager and at
most one day of desk research into T2med's recall functions. Together they
cost less than a day, and either one can end the build case. Book the Q1
observation sessions at the same time.

## Self-Review of the Refined Version

I reviewed the refined material (03, 04) against the ten evaluator questions
and corrected what failed.

| # | Question | Assessment | Correction made |
|---|---|---|---|
| 1 | Is the problem sufficiently evidenced? | **No**, and the refined version says so instead of hiding it. | Headline restated as an unverified belief. |
| 2 | Is the target user clearly defined? | Yes: one MFA, one weekly task. | None. |
| 3 | Is the solution proportionate? | Yes, if Q3 doesn't find an existing tool. The no-build option is explicit. | Alternative (b) made concrete (saved query + existing messaging). |
| 4 | Is the prototype the smallest useful experiment? | Mostly. Q0–Q3 are smaller and come first. | 2-day timebox; MFA test gated on Q0–Q3. |
| 5 | Are the success criteria measurable? | Now yes: time vs. baseline, traps caught, a named weekly slot. The Q2 threshold is still left to the team, by design: it must be set before counting, not invented by the reviewer. | Criteria rewritten. |
| 6 | Are the risks acknowledged? | Yes, including the risk of extra phone calls and false positives by design. | Added to the risks and stop conditions. |
| 7 | Are the assumptions testable? | All except booking uplift (A7). That one is now named as unprovable inside the capstone. | Value level separated from the problem and workflow levels. |
| 8 | Is the narrative defensible? | Yes, as long as the team presents uncertainty as uncertainty. | Narrative spine in master concept §9. |
| 9 | Does every feature have a purpose? | Checked each step against the learning question. The free-text note and the re-reminder rule were the only additions, each tied to a test. | – |
| 10 | Could it be simpler? | The simplest version is "no build: T2med + a routine". It stays a real option. Within the build option, nothing more can be cut without losing a safety control. | – |

**Issues found in my own first draft and fixed:**

- I had renumbered evidence IDs. That breaks the course rule of stable IDs, so
  the original IDs are restored and only the row order changed.
- I had first suggested keeping the brief and deleting the master concept, which
  contradicts the task. Now the master concept is the reference and the brief is
  its course-format view.

**Remaining limitations of this review:**

- No external fact was verified. Every [X] stays open.
- The proposed numbers (8-week re-reminder, max. 2 reminders, 3 traps, ≈100
  test rows) are placeholders for team decisions, not recommendations based on
  evidence.
- The capstone fit of the C4 proposal depends on the coaches.
- Proposed owners for Q3 and the second reader are suggestions; the team
  assigns them.
