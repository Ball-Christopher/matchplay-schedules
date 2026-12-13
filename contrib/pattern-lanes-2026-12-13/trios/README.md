# Trios rounds with lane pairs balanced inside every oil pattern (13 December 2026)

Work in progress, not a finished result. The aim was one-round 3-way schedules for 12, 18, 24,
30 and 36 bowlers in which every bowler's lane pairs are even inside each oil pattern
("excess" 0), not just over the season. **That aim was not reached for any size.** What is
here: better lanes for the published groups of 12, 24, 30 and 36, nothing better for 18,
a proof that 12 can never reach zero, and a list of routes that are now closed.

The machine was heavily loaded by other jobs during this work (load average about 40 on 18
cores), so every "no answer in N seconds" below is weak evidence. Answers marked *proved*
are CP-SAT returning INFEASIBLE or OPTIMAL, or an argument written out here.

## The files

`v12.json`, `v18.json`, `v24.json`, `v30.json`, `v36.json`: same groups and same patterns
as `3way/v12.json` and `3way/vN_oil.json`. Lanes and week order may differ. Run
`python check.py` for the figures (it reads only the JSON and shares no code with the search).

| Bowlers | Patterns | Excess per pattern (total) | Published lanes | Same lane pair two weeks running | Repeated trios | Worst spread | Couples in consecutive weeks |
|---|---|---|---|---|---|---|---|
| 12 | 4+4+3 | 18/16/6 (40) | 66 | 10 (was 22) | 3 | 2 | 3 |
| 18 | 8+5+4 | 22/19/12 (53) | 53 | 15 (was 33) | 3 | 2 | 3 |
| 24 | 11+6+6 | 0/10/14 (24) | 85 | 2 (was 45) | 0 | 2 | 0 |
| 30 | 14+9+6 | 25/40/15 (80) | 245 | 5 (was 72) | 0 | 2 | 0 |
| 36 | 10+9+16 | 80/60/60 (200) | 304 | 15 (was 77) | 0 | 2 | 0 |

The repeated trios in 12 and 18 come with the published groups. In `v36.json` the 16-week
pattern is last (`finalize.py` picked the pattern order with the fewest same-lane repeats).

Requirements 1 to 3 (every couple twice, never twice in a pattern, season lane balance exact)
hold in all five files.

## What was found

**The season balance and the pattern balance pull against each other.** The per-pattern
minimum excess (each pattern laned on its own) is not reachable once the season balance has
to be exact as well:

- 12 bowlers, published groups: 12/0/12 pattern by pattern, but the least total with an exact
  season balance is **40** (*proved*, `lanes_joint.py`, CP-SAT OPTIMAL). The published week
  order admits no lanes at all with an exact season balance and nobody on the same lane pair
  two weeks running (*proved*). For the week order in `v12.json`, 40 excess with 10 such
  repeats is the optimum of 100 x excess + repeats (*proved*).
- 18 bowlers, published groups: 0/6/2 pattern by pattern, but 0/6/2 with an exact season
  balance is impossible, and so is 0/<=10/<=6 (*proved*, `lanes_joint.py` with `BUDGET`).
  Nothing better than the published lanes (53) was found, so `v18.json` only reorders weeks.
- The published lanes of 12 and 18 are a strict local optimum: re-laning any 4 weeks while
  keeping the season exact never lowers the excess (`lns_lanes.py`, about 30 000 tries each).

**12 bowlers can never reach zero** (*proved*, any groups):

1. In a 4-week pattern with zero excess each bowler has each of the 4 lane pairs once, so a
   bowler is a permutation (week to lane pair). Two bowlers sharing a week and lane pair twice
   would meet twice in the pattern, so two permutations agree in at most one place. Then for
   any two weeks the 12 bowlers give 12 different ordered pairs of lane pairs, which is all
   of them: a sharply 2-transitive set of degree 4. Such a set is an affine plane of order 4
   with two parallel classes picked as weeks and lanes; the plane is unique and any two
   parallel classes look alike, so the pattern is unique up to renaming: the 4x4 array of
   three orthogonal Latin squares of order 4. The 3 bowlers each bowler never meets in it
   form three groups of four.
2. Two such patterns cannot be in one round: a group of four of the first would have two
   bowlers in the same group of the second, a couple left to meet twice in the 3-week pattern.
3. Stronger, by CP-SAT: with that array as weeks 1 to 4, there is no way to finish a round
   with clash-free patterns 4+4+3 (`v12_min.py A`, INFEASIBLE in about a minute, also when
   repeated trios are allowed).

So in every 12-bowler round both 4-week patterns have excess, at least 4 each (one bowler
twice on a lane pair forces a second bowler off it), so **at least 8 in total**. The best
known is 40. The gap is open: only one design with a clash-free 4+4+3 split is known (the
published one; round 2 of `v12_x2` is the same design renamed), it has exactly one such split
(exhaustive), and CP-SAT did not find another design in the time available. A 4-week pattern
with excess 12 exists on its own (`v12_block.py`); whether one with 4 to 10 exists was not settled.

**The published designs cannot reach zero by re-splitting their weeks** (*proved* per block,
`explore_splits.py`):

- 18: six clash-free 3-splits exist; the best is the published 8+5+4 with 0/6/2.
- 24: 128 clash-free 3-splits (11+6+6, 11+7+5, 11+8+4); in every one a short pattern
  (6, 7 or 8 weeks) cannot be laned with zero excess.
- 30: the published 9-week pattern cannot have zero excess. Other splits were not finished.
- 36: not settled.

**Lane-rotating designs have a parity obstruction** (*proved*, argument): on Z_L x {a,b,c}
with L even, if a week is developed mod L and the lanes rotate with it, the bowlers cannot all
get each lane pair exactly once over the L weeks. Each class would need its base lanes minus
positions to be a permutation, which forces the lanes of each class to sum to 0 mod L; over
the three classes that is 3 x (0+1+...+L-1) = 3L(L-1)/2, which is L/2 mod L, not 0.

**New groups: every family tried came up empty or unfinished.**

| Family | Result |
|---|---|
| `gen_rot.py`: Z_6 x 3 for 18 (orbit + invariant weeks, half orbits) | no design for invariant-week shares (2,2,1), (1,2,2), (0,3,2), (2,3,0) (*proved* by CP-SAT); (1,3,1), (0,4,1), (1,4,0) not finished |
| `gen_rot.py` + `hunt.py`: Z_8 x 3 for 24, about 70 fresh designs over shares (3,2,2), (0,4,3), (1,3,3), (2,3,2), (3,3,1), (3,4,0), (1,4,2), (2,4,1) | designs exist in seconds, but the pattern "half orbit + 2 or more invariant weeks" could not be laned with zero excess in any of them (*proved* per design; looks structural, no proof) |
| `gen_rot2.py`: the same with lanes inside the model | asks for exact rotating orbits, so it is impossible by the parity argument above (found afterwards; 15 minutes of CP-SAT gave no answer) |
| `gen_hh.py`: patterns L+L+(L-1) from two half-orbit pairs and an invariant pattern | no design for L = 4, 6, 8 (CP-SAT INFEASIBLE, for 6 and 8 even without lane conditions; the model itself was not cross-checked) |
| `gen_track.py`: Z_3 x 6 classes, 2 tracks of 3 lanes, for 18 as 6+6+5 or 8+5+4 | no answer in 15 minutes (2 workers, loaded machine). Still the most promising route for 18, 30 and 36 (Z_3 x 12, 4 tracks), because an odd group has no antipodal pairs and no parity problem |
| `joint.cpp`: annealing groups and lanes together | does not even reach a valid 12-bowler design with a 4+4+3 split |

A cleaner target than 8+5+4 came out of this: **patterns of L, L and L-1 weeks** (6+6+5,
8+8+7, 10+10+9, 12+12+11). With zero excess each bowler then has every lane pair exactly once
in the two long patterns and L-1 different ones in the short one, so the season balance is
automatic and nobody can repeat a lane pair inside a pattern. For 12 this is 4+4+3 and
impossible (above); for the others it is open.

## How the lanes in the files were made

- 12: `lanes_joint.py` (CP-SAT on all weeks, season balance hard), then `finalize.py` for the
  week order, then `lanes_joint.py` again with `NOSTAY=soft` on that order.
- 18: published lanes; `finalize.py` reorders weeks inside patterns (same-lane repeats 33 to 15).
- 24 and 36: `sym_lanes.py` (24: pattern 1 forced to zero, 4 minutes; 36: no hint, 14 minutes,
  and a second round from that result did not improve it). The designs have the automorphism x -> x+1; if the lanes rotate
  with it, only the base weeks and the invariant weeks need lanes, which CP-SAT can handle.
  Then `finalize.py`. The figures are the best found, not minima (CP-SAT bound 0).
- 30: `sym_lanes.py` with n = 5 (two tracks of 5 lane pairs), started from the published lanes,
  three rounds (245, 90, 85, 80), then `finalize.py`.

## What failed for the lanes

- CP-SAT on all weeks at once with a soft objective: no improvement on the published lanes of
  18 in 7 minutes; no feasible point at all without a hint.
- `combine.py` (lane the short patterns, then fit the long one to the season): always
  infeasible. Per lane pair the season balance fixes almost every bowler's count, so the
  patterns cannot be laned one at a time.
- `anneal.cpp` on lanes (and `sym_anneal.py`, the same inside the rotating family): trades
  pattern excess for season imbalance and does not get the season back to exact.
- `lns_lanes.py`: see above, the published lanes are a strict local optimum.
- `order_lanes.py` (12 bowlers: random week orders, each laned with season balance exact and
  no same-lane repeat allowed): 12 orders tried, none solved inside 8 seconds each. Inconclusive.

## Open

- Zero excess for 18, 24, 30, 36: no schedule found, no impossibility proved.
- The true minimum for 12 (between 8 and 40).
- `gen_track.py` on an unloaded machine, for 18 (6+6+5), 30 (10+10+9) and 36 (Z_3, 12+12+11).
  24 has no odd group that rotates 8 lanes, so it needs another idea.
- Better lanes for the published 18: the joint problem is small (612 yes/no choices) but
  CP-SAT got nowhere here; a SAT solver or a quieter machine may. The 24, 30 and 36 figures
  are also only the best found.

## Reproducing

    python prep.py                                   # work/pubN.json from 3way/
    PY="uv run --with ortools==9.15.6755 python"
    c++ -std=c++17 -O3 -o anneal anneal.cpp
    # 12
    NOSTAY=0 $PY lanes_joint.py work/pub12.json work/relane12.json 80 2
    python finalize.py work/relane12.json work/f12.json 6 2
    NOSTAY=soft $PY lanes_joint.py work/f12.json v12.json 80 1
    $PY v12_min.py A 1200 1                          # the impossibility proof
    # 18
    KEEPORDER=1 python finalize.py work/pub18.json v18.json 8 2
    NOSTAY=0 BUDGET=0,6,2 $PY lanes_joint.py work/pub18.json x.json 600 3     # INFEASIBLE
    NOSTAY=0 BUDGET=0,10,6 $PY lanes_joint.py work/pub18.json x.json 800 1    # INFEASIBLE
    # 24, 36 (30 the same with n = 5)
    HARD=1 $PY sym_lanes.py work/pub24.json work/h24.json 8 240 2
    python finalize.py work/h24.json v24.json 6 1
    NOHINT=1 $PY sym_lanes.py work/pub36.json work/n36.json 12 840 2
    python finalize.py work/n36.json v36.json 7 1
    $PY sym_lanes.py work/pub30.json work/n30b.json 5 470 2      # then twice more from its own output
    python finalize.py work/n30d.json v30.json 7 1
    # splits of the published designs
    $PY explore_splits.py work/pub24.json 20 4

CP-SAT runs are time-limited and multi-threaded, so a rerun can land on different lanes with
a different excess. The `method` field of each JSON records what produced it.
