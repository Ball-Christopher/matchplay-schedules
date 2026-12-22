# 37 bowlers in 13 weeks, mix 1/1/11: no draw yet, but every symmetry above order two is ruled out (22 December 2026)

**No exact draw was found, and none is ruled out in general.** Three things are new:

1. **A trial that scores 664 of the 666 couples** with every bowler's mix exact: [`v37_trial.json`](v37_trial.json). No trial can get closer without being a complete draw.
2. **A draw whose symmetry has order three is impossible**, and so are all symmetry groups of order four or more. Any draw has either no symmetry or a single one of order two. Symmetry here means one that maps weeks to weeks.
3. **At least six of the trial's 13 weeks would have to change** to turn it into a draw.

| Question | Before | Now |
|---|---|---|
| Best trial | none | **664 of 666** |
| Symmetry of prime order five or more | impossible | impossible |
| Order three | open | **impossible** |
| Orders four and more | open | **impossible** |
| Order two | open | open for 3 or 5 fixed bowlers, and for 7 fixed bowlers with 5 fixed weeks |

## The trial

It came from the 38-bowler draw in 13 weeks found today ([35-asym-38](../35-asym-38/), copied here as `weeks_a.json`; I recounted it: 703 couples, once each).

Taking out one bowler nearly gives the right mix. In 12 weeks he leaves a trio behind, so 36 bowlers go from 1/0/12 to 1/1/11. Only his doubles partner is wrong: no opponent in one week and three in the other 12. [`starts.py`](starts.py) puts the partner with another doubles pair and refits the weeks to an allowed shape. [`near.cpp`](near.cpp) then anneals, swapping bowlers and changing which couples score.

- Missing: 20–33 and 30–31. Scored twice: 20–30 and 31–33.
- It has the last of the 14 scoring patterns: 15 pairs, 3 paths on three, 10 triangles, 101 full foursomes, a paw and a diamond.
- **Why 664 is the most short of a draw.** With the mix right, each bowler has 36 scored matches, so his missed couples equal his extra ones. If only one couple were missing, both its bowlers would need an extra match, and it could only be against each other.
- Lanes: 10 lane pairs, 6 bowlers off, nobody visits a pair more than twice, no same-lane moves, positions balanced. One lane pair holds two doubles matches in one week. The lanes had 90 seconds of annealing and aren't claimed to be the best.

Most starts stopped at 663. Three of 14 longer runs (10 to 11 seconds each) reached 664.

**It doesn't look repairable.** [`refit.cpp`](refit.cpp) keeps the scored groups of some weeks and searches every way to finish the others. For every choice of up to five weeks to redo, there is no exact draw:

| Weeks redone | Choices | Kept weeks already clash | Searched, impossible | Out of time |
|---:|---:|---:|---:|---:|
| 1 | 13 | 12 | 1 | 0 |
| 2 | 78 | 65 | 13 | 0 |
| 3 | 286 | 210 | 76 | 0 |
| 4 | 715 | 450 | 265 | 0 |
| 5 | 1,287 | 672 | 615 | 0 |

Six weeks was started, with 3 seconds a choice, and stopped after 11 minutes without a result either way.

Walks of 190 million moves from the trial at five fixed temperatures always came back to the same four faulty couples. A rough count of possible weeks suggests eight or nine weeks would have to be redone before a draw becomes likely. That is an estimate, not a proof.

## Order three is impossible

Take a symmetry of order three that maps weeks to weeks, with `f` fixed bowlers and `F` fixed weeks. Low nights are the nights scoring one or two.

1. A fixed bowler's opponents on a low night form a set of one or two that the symmetry keeps, so they are fixed too, and so is the week. Hence `f` is at least 2. As 37 − f is a multiple of three, `f` is 4, 7, 10 and so on.
2. In a week that moves, a fixed bowler scores three movers in a foursome of his own. So `3f ≤ 37 − f` and `f` is 4 or 7. If no week moved, 12 weeks would each need a fixed pair, so `f ≥ 24`. Each cycle of movers would then need a separate week for each fixed bowler, which is more than 13.
3. `F` is one more than a multiple of three, and it isn't 1, because the two low nights are in different weeks. An ordinary week has one pair, which must be two fixed bowlers. At most one week is odd, so at least `F − 1` such pairs are needed, and each uses two of the `f` nights scoring one. That leaves only **f = 7, F = 4, with one odd week**.
4. Seven fixed bowlers then score each other on three nights each (one, two and three opponents). Counting the nights of each kind leaves one possibility: three pairs, a paw, a diamond, a full foursome and a triangle.
5. [`fixed7.py`](fixed7.py) lists all 144 ways to split their 21 couples like that, with one foursome fixed by renaming. **None can be placed in the four weeks.**

[`fixedpart.py`](fixedpart.py) is a separate CP-SAT model that doesn't assume step 4. It is also infeasible. With the week shapes dropped it is feasible, as it should be. It also rules out f = 4 with F = 4.

The odd-week rule comes from the 14 scoring patterns, which `../../asymmetric-2026-12-13/profiles.py` lists again when run.

## Order two and groups of order four

**Fixed bowlers and weeks.** For order two, counting leaves (f, F) = (3,3), (5,3), (5,5), (7,3) and (7,5):

- Both are odd. A fixed bowler's low nights are in fixed weeks, so `F ≥ 2`, and his one-opponent partner is fixed, so `f ≥ 3`.
- Every fixed week has an invariant trio with a fixed bowler scoring two, so `F ≤ f`.
- In a moving week each fixed bowler needs his own foursome and there are at most eight, so `f ≤ 7`. If no week moved, `f ≥ 13`. A swapped pair can meet at most five fixed bowlers, so that fails.
- A fixed bowler meets `3F − f − 2` movers in the fixed weeks, so `F ≥ (f + 2)/3`.
- (7,7) needs at least 18 foursomes holding a swapped pair. At most 12 can score that pair and at most 4 can leave it out.

**(7,3) is impossible too.** The seven would have to play only each other for three weeks. [`fixed73.py`](fixed73.py) finds no way. If it ignores the low nights it finds 2,694, so the program can find them. The CP-SAT model for the fixed weeks is feasible for (3,3), (5,3) and (5,5), and undecided after 10 minutes for (7,5).

**Order four.** [`actions.py`](actions.py) lists every way a group can act on the bowlers and weeks that fits these counts. [`exact37.cpp`](exact37.cpp) searches each layout completely as an exact cover with bitmasks.

| Group | Layouts | Completed, impossible |
|---|---:|---:|
| Z4 | 9 | 9 |
| V4 (Z2 × Z2) | 168, or 48 up to renaming | all 48 |

Every group whose order is a multiple of four contains one of these, and orders 6, 9 and 12 contain order three. So a draw's symmetry group has order one or two. Before the order-three proof, all 3 Z6, 23 S3 and 10 A4 layouts also came out impossible, as did all 16 for Z8. They are no longer needed, but agree. `tally.py` recounts all this from the result files `r_*.txt`.

Most layouts end in under a second. The hardest V4 layout (number 28) took 813,000 nodes and nearly ten minutes. It was completed. Numbers 45 and 58 are the same layout with the three swaps renamed, and were stopped early.

## Checks

- [`check.py`](check.py) recounts the trial from its file: couples, mixes, lanes and positions.
- `exact37` finds the 38-bowler draw again in its symmetry of order nine, with only the draw's groups and a small random share of the others allowed (`plant38.txt`, `PLANT=… CLOSED=1 FREE=1`).
  My first version of this control failed: the random share left out relabelled copies that the shortcuts rely on. With whole classes kept, or the shortcuts off, it succeeds.
- [`controls.py`](controls.py) compares `exact37` with and without its shortcuts, and with a CP-SAT model built from the definition. For 4 and 7 bowlers, all 147 layouts agree, 22 of them solvable. For 10 and 19 bowlers there was no disagreement, but only 39 layouts were run and none is known to be solvable.
- `refit` finds the published 19 in 7 (1/1/5) again for all 21, 35 and 35 choices of two, three and four weeks.
- **Not checked:** the rule in `exact37` that every ordinary week has one pair and one trio has no solvable control, because no draw of that shape is known. The counts for order two have no second derivation. The V4 and Z4 results had no second program; both were ruled out again by other methods on 23 December ([proofs](../../issues-2026-12-23/02-asym-37/README.md)).

## Tried without success

- Order three, before the proof: annealing the ten cycles of movers first, then solving the shifts between them exactly (`z3lift.cpp`, `z3walk.cpp`, 60 million moves a second). It never got the first stage exact.
- Removing a bowler and repairing, as above.

## Left

Only order two or no symmetry. Order two still has over 330 couple orbits to cover, against about 80 for the order-nine symmetry that solved 38. The one tractable step is (7,5), where the fixed weeks might be ruled out like (7,3).

## To repeat

```sh
python3 actions.py 13 z4 > l_z4.txt      # writes cfgs/
c++ -std=c++17 -O3 -march=native -DNW=8 -o ex8 exact37.cpp
./sweep.sh z4 120 ex8; python3 tally.py
python3 fixed7.py; python3 fixed73.py
uv run -q --with ortools python fixedpart.py 3 7 4
c++ -std=c++17 -O3 -march=native -o near near.cpp; python3 starts.py
./near 5 11 0.9 0.25 100 trial.txt st/29_11_11.txt
c++ -std=c++17 -O3 -march=native -DNW=9 -o refit refit.cpp; ./refit trial.txt 5 10 rf.sol
```

`cfgs/` holds the generated layouts. The files there starting `7_` are left over from an interrupted control and can be deleted.
