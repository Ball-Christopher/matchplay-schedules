# 24 bowlers: a round that is best at everything

**Result: everything asked for except exact season lanes, in one round.**
`v24_gap2.json` has 4 oil patterns, lane gap at most 2 after every week, meeting
spread at most 2 and no foursome twice. 14 of 24 bowlers miss the exact season
lane counts: each has a lane pair 5 times instead of 3 or 4 (nobody is under 3).
Exact season lanes together with the rest is **not found and not ruled out**.

| | v24_gap2 | v24_season10 | v24_oil (library) | v24_even (library) |
|---|---|---|---|---|
| oil patterns | 4 | 4 | 4 | 16 |
| largest meeting spread after any week | 2 | 2 | 2 | 2 |
| weeks at spread 2 | 10 | 9 | 9 | 16 |
| largest lane gap after any week | **2** | 3 | 4 | 2 |
| bowler-weeks with lane gap 3 or more | **0** | 2 | 140 | 0 |
| bowlers off exact season lanes | **14 (worse)** | **10 (worse)** | 0 | 0 |
| repeated foursomes | 0 | 0 | 3 | 0 |
| positions, season and running gap | 1, 1 | 1, 1 | 1, 1 | 1, 1 |
| same lane pair next week (bowler-weeks) | 48 (worse) | 44 (worse) | 32 | 10 |
| couples meeting in consecutive weeks | 24 | 8 | 4 | 31 |
| mean lane pairs moved per week | 2.05 | 2.07 | 2.18 | 2.23 |
| lane excess inside the patterns | 229 | 256 | 306 | 12 |

`v24_season10.json` is the compromise. `v24_symmetric_12repeats.json` has gap 2
and 10 bowlers off, but repeats 12 foursomes.
These are options, not replacements: both library rounds have exact season lanes.

## Method

1. Bowlers are 4a+u; the patterns are kept by the four shifts of u. Three
   patterns are turned into each other by an order-3 symmetry; the fourth (5
   weeks) covers a class set kept by it. `dsets`, `ablock`, `expand`, then
   `valid.py`.
2. The search of that family finished: **84 rounds up to renaming**, 8 with no
   repeated foursome, 4 with 3, 72 with 12 (`rounds.txt`; the 8 are in
   `zero_repeat_rounds.txt`). The family uses single weeks kept by the shifts and
   pairs of weeks; sets of four weeks swapped by the shifts were left out.
3. Lanes and week order by parallel tempering (`fast`, then `refine`), then the
   best week order for those lanes by exact dynamic programming (`order`).
   `v24_gap2` is a saved state (`state_gap2.txt`) after `order`.

## Checks

- `verify.py` (written separately, reads only the weeks) gives the table.
- The library's `verify.py`, on a copy, passes both main draws: couples 3 times,
  positions balanced, spread 2, 14 and 10 bowlers off.
- `valid.py` recounts every couple. Control: it finds the library's `v24_oil`
  among the 84.
- A bug caught by the checker: `ablock` once let a couple class be covered too
  often, giving many false rounds. It is fixed, the family search was rerun, and
  nothing here uses the false ones.

## Tried and failed

- Exact lanes only, no limit on the gap (`season`): best 5 visits too many, on two
  of the 8 rounds. **This says nothing about existence**: on the `v24_oil` groups,
  where an exact answer is known, the same program also stopped at 5.
- About 20 long tempering runs on the 8 rounds never beat 14 off at gap 2.
- A lane symmetry of order 2 makes the lane search much easier, but needs every
  week it keeps to keep exactly 2 groups. None of the 8 rounds has it. Complete
  searches for rounds that do: 40 found (32 up to renaming), all with 12 repeats
  (`m2`); three twisted versions, none (`m2t`).
- Redoing two of the four patterns of one of those rounds (`resolve`, one round,
  one choice of patterns, complete): never under 12 repeats.
- Rounds where an involution swaps two patterns (`u2`): 87 of 121,344 cases done,
  none found. Undecided.
- All four patterns kept by the shifts and an order-3 symmetry (`nz3`): complete
  for the splits 5666, 7556, 7466 and 7745, none.

## Left

A round with no repeated foursome that allows the order-2 lane symmetry, without
the order-3 symmetry; `u2` is a start. A better season-lane solver should first
be shown to solve the `v24_oil` groups.

Build: `c++ -std=c++20 -O3 -march=native code/X.cpp -o X`; usage is at the top of
each file.
