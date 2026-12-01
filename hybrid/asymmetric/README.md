# Asymmetric seasons

Bowlers share a lane pair as usual, but only some head-to-head comparisons in a group count on some nights. Every couple is scored exactly once over the season, and every bowler gets the same mix of nights scoring one, two and three opponents (a1/a2/a3 in the file names). Because the lanes only need every couple to share a group at least once, these seasons can be shorter than any hybrid.

They're on the web page under **Asymmetric** (bowling.collapse.nz/schedules). The site build checks every file: couples scored once, identical mixes, scored couples sharing a group, and positions even within each group size.

| Bowlers | Weeks | Mix 1/2/3 | Lane pairs | Lanes | File | Notes |
|---:|---:|---|---:|---|---|---|
| 20 | 7 | 1/0/6 | 5 | exact | [v20_7w_1-0-6](draws/v20_7w_1-0-6.json) | shortest possible; all foursomes (Claude) |
| 20 | 7 | 0/2/5 | 5 | 4 off | [v20_7w_0-2-5](draws/v20_7w_0-2-5.json) | no one-opponent nights (Astra) |
| 22 | 8 | 0/3/5 | 7 | exact | [v22_8w_0-3-5](draws/v22_8w_0-3-5.json) | shortest possible (Astra) |
| 24 | 8 | 0/1/7 | 6 | 4 off | [v24_8w_0-1-7](draws/v24_8w_0-1-7.json) | all foursomes; 4 off is optimal for these groups (Astra) |
| 24 | 9 | 1/2/6 | 6 | exact | [v24_9w_1-2-6](draws/v24_9w_1-2-6.json) | same lanes as 2/0/7; see [v24.md](v24.md) (Astra) |
| 24 | 9 | 2/0/7 | 6 | exact | [v24_9w_2-0-7](draws/v24_9w_2-0-7.json) | see [v24.md](v24.md) (Astra) |
| 25 | 10 | 1/4/5 | 7 | exact | [v25_10w_1-4-5](draws/v25_10w_1-4-5.json) | 28-bowler round minus 3 (Astra) |
| 26 | 10 | 1/3/6 | 7 | exact | [v26_10w_1-3-6](draws/v26_10w_1-3-6.json) | 28-bowler round minus 2 (Astra) |
| 26 | 11 | 1/6/4 | 7 | exact | [v26_11w_1-6-4](draws/v26_11w_1-6-4.json) | |
| 26 | 11 | 2/4/5 | 7 | exact | [v26_11w_2-4-5](draws/v26_11w_2-4-5.json) | |
| 31 | 12 | 0/6/6 | 8 | exact | [v31_12w_0-6-6](draws/v31_12w_0-6-6.json) | no one-opponent nights |
| 31 | 12 | 1/4/7 | 8 | exact | [v31_12w_1-4-7](draws/v31_12w_1-4-7.json) | |
| 37 | 14 | 1/4/9 | 10 | exact | [v37_14w_1-4-9](draws/v37_14w_1-4-9.json) | 40-bowler round minus 3 (Astra) |
| 37 | 15 | 1/7/7 | 10 | exact | [v37_15w_1-7-7](draws/v37_15w_1-7-7.json) | |

Each file lists, per week, the groups with their lane pair (`lane`), bowling order (`group`) and the couples that score (`scored`). Each file's `method` field says how it was made.

- How the 24-bowler draw was found: [derivation.md](derivation.md); its own checker: `python3 hybrid/asymmetric/verify.py`.
- The general method, counting limits, questions and Astra's answers: [follow-ups-2026-12-02.md](follow-ups-2026-12-02.md).
- Independent checks of all files and the lane-optimality claims: [contrib/asymmetric-2026-12-02](../../contrib/asymmetric-2026-12-02/README.md) (`check_asym.py`).
- Fixed-group lane bound: `python3 hybrid/asymmetric/lane_bound.py <draw> --off K`.
