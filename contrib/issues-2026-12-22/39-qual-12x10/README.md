# 12 bowlers on three lane pairs, ten blocks · 22 December 2026

**Solved.** A draw exists with at most three meetings, no bowler following the same bowler twice, and balanced lane pairs.
The one in [draw.json](draw.json) reaches the library's stated lower bound on all ten score fields, so none of them can be improved.

Playing order on each lane pair, bowlers numbered by their block 1 seat:

| Block | Pair 1 | Pair 2 | Pair 3 |
|---|---|---|---|
| 1 | 1 2 3 4 | 5 6 7 8 | 9 10 11 12 |
| 2 | 4 9 6 12 | 10 5 2 3 | 1 7 8 11 |
| 3 | 5 11 2 7 | 8 9 1 3 | 6 12 4 10 |
| 4 | 8 6 3 10 | 12 2 11 1 | 4 9 7 5 |
| 5 | 12 1 6 7 | 10 5 11 9 | 3 8 4 2 |
| 6 | 7 10 2 9 | 5 8 12 4 | 3 11 1 6 |
| 7 | 8 4 10 11 | 3 6 9 7 | 12 1 5 2 |
| 8 | 9 5 1 8 | 2 11 6 4 | 7 3 10 12 |
| 9 | 11 3 12 5 | 4 7 10 1 | 2 8 9 6 |
| 10 | 11 4 9 3 | 7 12 8 2 | 6 10 5 1 |

## Compared with the published draw

| Measure | Published | New | Lower bound |
|---|---|---|---|
| pair_spread | 1 | 1 | 1 |
| max_meet | 3 | 3 | 3 |
| **max_follow** | 2 | **1** | 1 |
| repeats | 114 | 114 | 114 |
| **follow_repeats** | 5 | **0** | 0 |
| max_ufollow | 3 | **2** | 2 |
| ufollow_repeats | 55 | **54** | 54 |
| fewest meetings of a couple | 2 | 2 | 2 |
| **side_spread** | 5 | **0** | 0 |
| **pos_spread** | 5 | **1** | 1 |
| Links: groups, unlinked, fewest linking, spread | 1, 0, 12, 0 | the same | |
| Takeover gap, worst couple | 3 | 3 | not known |
| Takeover gaps, total | 96 | **88** | |
| Sharing a pair, worst couple | 32 | 32 | 31 (even share) |
| Sharing above the even share | 3 | **1** | |
| λ₂ | 12 | 12 | |
| Walking: worst bowler / longest move / total | 12 / 2 / 120 | 12 / 2 / **114** | |

Nothing got worse.

## Method

Each bowler follows 10 of the other 11, so 120 of the 132 ordered follows are used once each. The 12 unused ones send every
bowler to one other bowler. On a pair of four, a playing order is a directed 4-cycle (seats 1, 3, 2, 4) plus a starting seat.
The lane and starting seat don't affect meetings or follows, so the work splits into three steps.

1. **Grouping and cycles.** `sym.py` (CP-SAT) looked for groupings with a prescribed symmetry and found order-10 and order-5
   ones within seconds, which settled existence. Two bowlers stay fixed under those symmetries and can never meet.
   `search.c` (annealing, no symmetry) then found draws in which every couple meets two or three times.
   The kept one came from seed 42.
   Build: `clang -O3 -march=native -DTT=0.36 -DTR=0.4 -DNIT=30000000 -DTOL=0 -o search search.c`, then `./search 42 780`.
2. **Lanes and block order.** `exhaust.c` tries every balanced lane assignment and every block order (up to reversal) for a
   grouping and keeps the best on takeovers and sharing, then walking.
3. **Starting seats.** `finish.py` (CP-SAT) sets left-lane starts to five each and every seat to two or three blocks each.

`pool.txt` has the 48 distinct groupings collected without symmetry. The number at the start of each line is 100 for each meeting
a couple is short of two, plus 1 for each couple who never follow either way. 19 have a cost of 0. Only two of the 48
can be balanced over the lane pairs, one of them with cost 0; each has a single balanced assignment. About 28% of random
groupings can be balanced (832 of 3,000), so balance is the scarce part here.

## Checks

- `check.py` shares no code with the search. It simulates 12 frames on both lanes to read off the follows, recomputes all ten
  fields, takeovers, sharing and walking, and agrees with `qualifying/model.py` on both draws. Output: `logs/check.log`.
- `qualifying/verify.py` on a temporary copy of `schemes.json` with this draw put in: 384 schemes checked, 0 mismatches.
- Control for the lane step: it finds balanced lanes for the published grouping.

## Ruled out, and not

- For the chosen grouping, (3, 32, 88, 1) is the best possible takeover and sharing result, by exhaustion. That is not a bound for other groupings.
- The three order-10 groupings kept in `logs/groupings_relaxed.txt` and `logs/found.jsonl`, and one order-5 grouping, cannot be balanced.
  Other order-5 groupings weren't enumerated.
- `groupings.py strict` tried symmetries of order 2, 3 and 4 with every couple meeting at least twice. 24 cases came back
  infeasible and 10 were undecided at 60 seconds (`logs/strict.log`). That stricter model never had a positive control, so don't cite these as proofs.
- The first line of `logs/sym.log`, meant as a positive control (11 blocks with an 11-fold symmetry), came back infeasible, so
  it tested nothing. No impossibility claim here rests on it.
- `balanced.c`, a single search over grouping and lanes together, found nothing in three 150-second runs.

## What is left

Only the tie-breaks. A total of 36 takeover gaps with a worst gap of 1 and no sharing above 31 is the ideal by counting; no
grouping found so far allows a sharing maximum of 31. More groupings from `search.c` passed through `exhaust.c` might improve on
(3, 32, 88, 1).

The same step suggests a general polish: for the published grouping, `exhaust.c` finds a takeover total of 66 against the published 96,
with the same worst gap (3), the same sharing (32, 3) and slightly more walking (13 for the worst bowler, 118 in total).
