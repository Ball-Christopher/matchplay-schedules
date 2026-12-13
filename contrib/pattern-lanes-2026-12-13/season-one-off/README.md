# Lanes within each pattern, with season lanes allowed one off (13 December 2026)

With exact season lanes, lanes within each oil pattern can't get much evener (METHODS section 18). These searches drop the exact season rule and allow each bowler's season count on a lane pair to be one away from ⌊b/n⌋ or ⌈b/n⌉. The groups, weeks, patterns and playing order stay those of the published oil file, so couple counts, the no-repeat rule within a pattern, positions and prefix spread are unchanged. Only the lane pair given to each group changes.

League nights rarely follow the draw's lanes exactly anyway: people get moved for lane breakdowns, and groups get closed up when someone is absent. So both versions are published: the exact one (`vN_oil`, or `v12` for 12 trios) and the evener-within-patterns one (`vN_oil_lanes`).

| File | Visits off even within patterns (exact version) | Bowlers one off over the season | Season visits off | Same lane pair next week (exact version) |
|---|---|---|---|---|
| `3way/v12_oil_lanes` | 24 (40) | 2 of 12 | 4 | 9 (10) |
| `3way/v18_oil_lanes` | 8 (53) | 9 of 18 | 13 | 17 (15) |
| `3way/v24_oil_lanes` | 18 (24) | 23 of 24 | 32 | 6 (2) |
| `3way/v30_oil_lanes` | 40 (80) | 26 of 30 | 49 | 20 (5) |
| `3way/v36_oil_lanes` | 69 (200) | 34 of 36 | 79 | 25 (17) |
| `4way/v20_oil_lanes` | 96 (120) | 6 of 20 | 12 | 14 (21) |
| `4way/v24_oil_lanes` | 152 (306) | 20 of 24 | 35 | 39 (32) |
| `4way/v32_oil_lanes` | 350 (539) | 31 of 32 | 89 | 72 (61) |

No bowler is ever more than one visit off. Not published:

- **36 in fours.** Two runs (300 s and 600 s) didn't beat the exact version's 216.
- **12 in fours, oil.** 67 → 55, with 4 bowlers off instead of 1.

Big gains within patterns cost most bowlers a one-visit miss over the season (18 trios and 20 fours are the exceptions). The same-lane counts are mostly a little higher, because the week order was left as published.

## Method

- `relax.py FILE SECONDS 1`: CP-SAT over the lane pair of every group, with season counts in [⌊b/n⌋ − 1, ⌈b/n⌉ + 1]. It minimises 1000 × (visits off even within patterns) + 30 × (season visits off) + (same lane next week). It is hinted with the published lanes.
- `relax2.py FILE HINT TARGET SECONDS OUT`: keeps the within-pattern total at or below TARGET and minimises the bowlers off, then the season visits off, then same-lane repeats. It found no answer in time for 24 and 30 trios, which keep the first-pass lanes.
- `write_lanes.py SRC WEEKS`: checks that the groups match `SRC` week by week, then writes `SRC_lanes` (`.json` and `.toml`) with the figures in the header.

The machine was loaded by other jobs, and none of these figures is proven optimal except 12 trios (CP-SAT OPTIMAL on the first pass). `results.jsonl` has every run.
