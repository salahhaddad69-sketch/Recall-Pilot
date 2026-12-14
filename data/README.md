# Data

No data yet. Each data file must have its provenance recorded here before it's committed.

| Planned folder | Contents | Real or fictional |
|---|---|---|
| `reference/` | Due-date rules extracted from public sources (G-BA Gesundheitsuntersuchungs-Richtlinie [, DMP intervals]), each with URL, version and date checked | **Real** (public) |
| `synthetic/` | 20 demo patients; about 100 labelled evaluation cases (labels frozen, hash in `evaluation/evaluation-plan.md`) | **Fictional** |

Practice-derived numbers (issue #4) are aggregate totals only and are recorded in `research/`, not here. Real patient-level data must never be placed in this repository. `data/raw/` and `data/private/` are git-ignored as a safeguard.

How the evaluation meets the capstone's "real data" requirement is open decision C2 (see [`../scoping/decision-log.md`](../scoping/decision-log.md)). Fictional cases are not real data, and this repo doesn't claim they are.
