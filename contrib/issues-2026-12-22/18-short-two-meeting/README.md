# Shorter regular seasons, two meetings

Every couple meets twice (once per round), every couple in a group scores, and every bowler has the same season number of 2-, 3- and 4-way weeks.

## Result

| Bowlers | Weeks | 2/3/4 mix | Before | Lane pairs | Off, season | Off, each round alone | Same lane two weeks running | Shared lane pairs | Repeated groups | File |
|---:|---:|---|---|---:|---:|---|---:|---:|---:|---|
| 37 | **28** | 0/12/16 | 34 weeks | 11 | 0 | 3, 3 | 3 | 0 | 0 | `v37_28w_0-12-16.json` |
| 38 | **30** | 2/12/16 | no file | 11 | 0 | 0, 0 | 10 | 12 | 0 | `v38_30w_2-12-16.json` |
| 38 | 32 | 2/18/12 | no file | 13 | 0 | 0, 0 | 2 | 0 | 0 | `v38_32w_2-18-12.json` |
| 23 | **19** | 2/9/8 | 22 weeks | 8 | 0 | 14, 6 | 11 | 1 | 1 couple | `v23_19w_2-9-8.json` |
| 17 | **18** | 8/6/4 | no file | 7 | 0 | 0, 7 | 9 | 2 | 0 | `v17_18w_8-6-4.json` |

"Off" counts bowlers whose visits to the lane pairs are not as even as possible. Positions are balanced over the season in all five.

- **37.** 28 weeks is the shortest that passes the counting conditions. Against `v37_34w_12-6-16`: 4 off becomes 0, 72 shared lane pairs becomes 0, 3 repeated doubles becomes 0, 12 lane pairs becomes 11. Nothing measured got worse.
- **38.** The 30-week season depends on the 15-week round in `../22-hybrid-38/v38_15w_1-6-8.json`, which is not in the library yet. It uses two fewer lane pairs than the 32-week one, but 12 lane pairs are shared by two groups.
- **23.** Three weeks shorter than `v23_22w_8-6-8` on one lane pair fewer, with 1 shared lane pair instead of 14. Worse: one couple meets as a double twice, each round alone is uneven on lanes (0 off in both rounds before), and the same lane two weeks running is 11, was 9. The mix is even only over the whole season: two bowlers have a different mix within each round.
- **17.** The mix is even only over the season here too: six bowlers have 3/5/1 then 5/1/3, the other eleven 4/3/2 twice. The shortest regular season before was the 10-week round played twice, 20 weeks, with no file.

The three lengths in the issue:

- **17 in 15 weeks: impossible**, by a complete computer search. 17 bowlers cannot all meet once in 7 weeks, whatever the mixes, and a 15-week season needs such a round.
- **23 in 17 weeks: open.** No draw found. Partly ruled out, below.
- **26 in 19 weeks: open.** No draw found. Partly ruled out, below.

## Method

**37 and 38.** The one-meeting round is played twice. `match_two.py` renames bowlers and lane pairs in round 2 (bipartite matching) so that lane visits even out and no group repeats. `polish_season.py` then runs the library's lane polisher on a copy, and `finish_part1.py` adds the headers.

**17 and 23.** The two rounds need not be fair, only complementary. A 9-week round of 17 with mixes 4/3/2 (11 bowlers) and 3/5/1 (6) goes with one of 4/3/2 (11) and 5/1/3 (6). For 23, the 24-bowler 8-week round without bowler 1 leaves 21 bowlers on 0/2/6 and 2 on 1/0/7. It goes with a new 11-week round: 21 on 2/7/2 and 2 on 1/9/1. `race.py` found the new rounds (`raw_*.json`) by annealing with a symmetry imposed: order 2 for both 17s, order 3 for 23. `join.py` numbers the bowlers alike in both rounds, and `f-multi-round/build_season.py` sets the lanes.

## 17 in 15 weeks

Counting couples and seats leaves no complete round of 17 in 5 or 6 weeks, so 15 weeks can only be 7 + 8. The question is whether 17 bowlers can all meet once in 7 weeks. In 7 weeks each bowler has mix 0/5/2, 1/3/3 or 2/1/4, and the totals of doubles, trios and fours are 7/19/12 or 13/11/15.

Fix a bowler X and the seven groups X plays in. These cases cover everything:

- **B**, 13 doubles. Let n0 and n2 be the number of bowlers with no double and with two. Then n2 = 9 + n0, and at most 8 bowlers with two doubles can partner someone with only one. So some bowler with two doubles has partners who also have two. Take that bowler as X.
- **A1**, 7 doubles and some bowler with two of them. Take that bowler as X.
- **A0**, 7 doubles between 14 different bowlers. The other three, X, Y and Z, have mix 0/5/2. Either all three share a group (a trio, **A00**, or a four, **A03**), or their three meetings are in different groups. Then two of those meetings are trios, or two are fours. Take X as the bowler in both: **A01** or **A04**.

`xcover.cpp` searches each case exhaustively as an exact cover (each couple once, each bowler once a week). It branches on the item with the fewest options, removes choices equivalent under relabelling, and cuts on the number of groups of each size still available. Each case was split into 60 parts.

| Case | Parts finished | Search nodes | Solutions |
|---|---:|---:|---:|
| B | 60 of 60 | 1,926 million | 0 |
| A00 | 60 of 60 | 147 million | 0 |
| A01 | 60 of 60 | 1,118 million | 0 |
| A03 | 60 of 60 | 38 million | 0 |
| A04 | 60 of 60 | 316 million | 0 |
| A1 | 60 of 60 | 1,421 million | 0 |

In total 4.97 billion nodes, all cases complete. This covers rounds where every couple in a group scores. The library's asymmetric 7-week draws for 17 are a different format and are not affected.

## 23 in 17 weeks

The only split is 8 + 9 weeks, season mix 2/3/12. If x is the number of bowlers with 1/0/7 in the 8-week round, x is 2 or 14. For x = 2 the 8-week round exists (24 less one bowler), so only the 9-week round is missing: 21 bowlers on 2/1/6 and 2 on 1/3/5.

- That round has no symmetry of order 3, 5 or 7: order 7 by counting, order 5 and all 12 actions of order 3 by completed CP-SAT runs. The last order-3 action was split into 292 cases, all infeasible. Any symmetry group it has is therefore a 2-group.
- Cyclic order 4: of the first 19 of 47 layouts with at most 13 bowler orbits, 14 impossible and 5 undecided after 15 seconds each. The other 28 were not run. Order 2 is far out of reach of an exhaustive search (estimates of 1e24 nodes and up).
- x = 14 needs two new rounds and was not searched.

## 26 in 19 weeks

The only split is 9 + 10 weeks, season mix 2/3/14, with x (bowlers on 1/0/8 in the 9-week round) equal to 2, 14 or 26. For x = 2 the 9-week round exists (28 in fours less two bowlers). The 10-week round is missing: 24 on 2/1/7 and 2 on 1/3/6.

- Order 5: impossible (completed).
- Order 3: 13 of 16 actions impossible. Undecided: eight 3-cycles and two fixed bowlers with weeks 3,3,3,1 or 3,3,1,1,1,1; six 3-cycles and eight fixed bowlers with weeks 3,3,1,1,1,1.
- Cyclic order 6: 86 of the 92 actions left by the order-3 result are impossible. The best annealing near-miss (two orbits off) was one of these, so it was never going to close. Undecided: orbits 6,6,6,6,2 with weeks 6,2,1,1 / 3,3,3,1 / 6,1,1,1,1 / 3,3,2,1,1 / 3,3,1,1,1,1, and 6,6,6,3,3,2 with weeks 6,3,1.
- S3: of the first 80 of 82 layouts with at most nine bowler orbits, 67 impossible and 13 undecided after 60 seconds each. The last two were not finished. Best annealing: 3 orbits off.
- Best annealing for Z4: 8 orbits off. For Z2 x Z2: 12, from 400 of 22,796 layouts.
- x = 14: only its 9-week round was tried, with order 6, and it was 10 orbits off at best. x = 26 was not tried.

"Undecided" means the time ran out, not that the case is impossible.

## Other searches

- 38 in 28 weeks, as 13 + 15 (the 40-bowler round less two, plus a 15-week round with 36 bowlers on 2/4/9 and 2 on 1/6/8): best 2 orbits off with A4 (orbits 12,12,12,1,1, weeks 6,4,4,1) in one 8-minute race. The 13 + 16 version for 29 weeks was stopped after about a minute.
- Annealing 17 in 7 weeks without symmetry: 50 runs of 10M moves, best 4 couples off.

## Checks

- `check.py` was written separately from the search. All five files pass, and it rejects a copy with two bowlers swapped. The library's `hybrid/seasons/verify.py` also reports all five valid.
- `xcover.cpp`: `controls17.py` finds rounds that exist (16 in 5 weeks, 14 in 5, 15 in 7) with and without the relabelling step, and refuses 14 in 5 weeks with everyone on 1/0/4, which was already ruled out. A slow version (`SLOW=1`) gives the same answers and node counts on these and on one part of case A04 (706,600 nodes).
- Splitting into parts loses nothing on two solvable cases: the parts add up to the unsplit counts, 2,592 and 491 solutions.
- The split into cases above is a hand argument. No second program has repeated the exhaustive search.
- The CP-SAT models solve known rounds (`control_z3.py`, and an 8-fold symmetric 9-week round for 26).

## Speed

- `gan_mix.c` (annealing on symmetry orbits, bitmasks, incremental scores): 15 to 20 million moves a second on one core.
- `xcover.cpp`: about 1.1 million nodes per CPU second below the symmetry levels.

## Files

- Adapted from other folders: `orbit_anneal_mix.*`, `one_family.py`, `sweep_mix.py`, `cycle_types_mix.py` from `mixed-weeks-2026-12-13/d-hybrid-34-38`; `gan_mix.c` from `../22-hybrid-38/gan.c`.
- To repeat the 17 search, compile `xcover.cpp` to `tmp/xc2`, run `xprob.py`, then `all17.sh`. `xlay.py` runs the same program on symmetric layouts.

## What is left

- 17 in 16 weeks (8 + 8) and 17 weeks (8 + 9) were not searched. `race.py` with order 2, which found both 9-week rounds in about two minutes each, is the obvious start.
- 23 in 18 weeks (8 + 10 or 9 + 9) was not searched either. 23 in 17 and 26 in 19 need a round with little or no symmetry, or the untried x = 14 pairs.
- 38 in 28 weeks: a longer race on the A4 layout above.
