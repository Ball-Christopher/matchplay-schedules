# 37 bowlers in 13 weeks, mix 1/1/11: still open, order two is too big to search (23 December 2026)

**No draw was found, and none of the four remaining cases is settled.** What changed:

1. **The list of order-two cases is confirmed** by a second, separate derivation: (f, F) = (3,3), (5,3), (5,5) and (7,5), where f is the number of fixed bowlers and F of fixed weeks. (7,3) is ruled out again by a second program.
2. **(7,5) can't be ruled out from its fixed weeks.** The seven fixed bowlers can be seated in the five fixed weeks in 35,496 ways. 4,484 of them fit a whole season's scoring pattern.
3. **A complete search of order two is out of reach** with the route method: about 10^15 processor-hours or more for each case (table below).
4. **Symmetry groups of order four are ruled out a second time**: Z4 by a short hand proof, Z2 × Z2 by counting alone. Until now both rested on one search program.

Symmetry means one that takes weeks to weeks and scored couples to scored couples.

## The four cases

A job is one seating of the fixed bowlers with one choice of shapes for everything else. A route is one swapped couple's whole season.

| f, F | Swapped couples | Seatings | Jobs | Routes in a job | Nodes per job, sampled average | Processor-hours for the case |
|---|---:|---:|---:|---:|---:|---:|
| 7, 5 | 15 | 35,496 | 21,668 | 1.7 to 4.4 million | 2 × 10^19 (12 jobs) | about 10^15 |
| 5, 5 | 16 | 19,086 | 21,674 | 13 to 21 million (sampled) | 6 × 10^23 (12 jobs) | about 10^19 |
| 5, 3 | 16 | 106 | 792 | 26 to 51 million | 1 × 10^26 (8 jobs) | about 10^20 |
| 3, 3 | 17 | 207 | 3,943 | 160 to 470 million | 4 × 10^28 (4 jobs) | about 10^23 |

- **No job was completed, so no part of any case is ruled out by search.**
- The hours assume 160,000 nodes a second, the speed on the small 28-bowler control. The one (7,5) job run for a minute managed 1,800 a second at the top of its tree, so these are low. Sampled averages can be out by ten times either way.
- For comparison, the hardest job at 25 bowlers took 57 million nodes.

**One exact restriction.** A draw with f = 5 and F = 3 has at least one star (one bowler scoring three who don't score each other). That leaves 5 of the 14 scoring patterns. (7,5) allows 12 of them: not three stars, and not two stars with a paw. The other two cases allow all 14 (`patterns.py`).

## The case list, derived again

[`cases.py`](cases.py) generates every scored group of two to four bowlers that a swap can keep (23 kinds) and asks an integer program for a consistent set of counts, for every f and F. It uses no result from issue 34. It leaves (3,3), (5,3), (5,5), (7,3) and (7,5), the same five.

[`seat.cpp`](seat.cpp) then lists every seating of the fixed bowlers in the fixed weeks. Each couple of them scores once, and each has one night of 1 and one of 2, all in fixed weeks. (7,3) has none.

## Order four, second proof

**Z4, by hand.** Let g have order four and s = g². The bowlers and weeks that s moves lie in cycles of four, so 37 − f and 13 − F are multiples of four. Only (5,5) fits.

1. g acts on the five bowlers fixed by s, so it fixes at least one. His nights of 1 and 2 are in weeks fixed by g, so g fixes at least two weeks. That number is odd, so it is at least three.
2. At most one week is odd, so at least two of these weeks have exactly one pair and one trio. g keeps both. A bowler moved by s would bring his whole cycle of four, which is too many. So the pair and the trio are the five fixed bowlers.
3. The two pairs use four of the five nights of 1. A path would need two more, so both trios are triangles. Those use six nights of 2, and there are five. Contradiction.

**Z2 × Z2, by counting.** [`v4count.py`](v4count.py) sorts bowlers by which swaps fix them, generates every scored group with its symmetry, and asks an integer program for whole numbers of each. All 32 layouts are infeasible, for ordinary and odd weeks alike. It shares nothing with issue 34's `actions.py` or `exact37.cpp`.

With the order-three result in issue 34, **any draw has a symmetry group of order one or two**. The order-three proof wasn't looked at here.

## Annealing with the symmetry built in

[`symwalk.cpp`](symwalk.cpp) anneals inside one job: week shapes stay fixed and the swapped couples move. The cost counts everything that should happen exactly once and doesn't; 0 is a draw. It makes about 19 million moves a second.

Three runs of 21 billion moves each (15 passes finished, 4 billion moves a pass) reached a best cost of **28** for (3,3) and 30 for (5,3). Single passes of a billion moves had reached 33 and 34.

That is nowhere near a draw, and four times the work gains only about three. More of the same isn't worth running. All 15 passes used random jobs; (5,5) and (7,5) weren't annealed.

**Should a draw exist?** [`entropy.cpp`](entropy.cpp) estimates the number of draws from the cost at each temperature.

Six jobs of each case were measured, and the count was carried on to cost 0 with three guesses for how fast the cost falls:

| f, F | Expected draws in the whole case, as a power of e |
|---|---:|
| 3, 3 | +5 to +19 |
| 5, 3 | 0 to +14 |
| 5, 5 | +1 to +14 |
| 7, 5 | −5 to +8 |

Treat this as a hint only. The same estimate predicts no draws at 28 and 40 bowlers, where they exist. It does suggest (3,3) is the likeliest home for a draw, and it is also the largest to search.

## Checks

- **Seatings.** [`seat_check.py`](seat_check.py) counts labelled seatings directly from the definition: 1,230 for (3,3) and 6,360 for (5,3), both equal to the list. For (7,5), all eight seatings built by hand are in the list ([`known75.py`](known75.py)). (7,3) has two seatings if the nights of 1 and 2 are ignored, so the program can find them.
- **The shortcut in `seat.cpp`** (`own`, drop seatings with too many own matches) gives the same jobs as the full list: 21,674 for (5,5) and 21,668 for (7,5).
- **The job lists.** [`jobs_check.py`](jobs_check.py), a second program that shares only the seating reader, counts the same jobs in all four cases: 3,943, 792, 21,674 and 21,668.
- **Every job's totals** are recounted when it is read: seats, own matches, nights of 1 and 2, and meetings.
- **Route search, 28 bowlers.** From the group sizes of the published draw's symmetry (four fixed bowlers, one fixed week), it completes in 1,936,991 nodes with 564 solutions. The first 20, turned back into weeks by [`lift.py`](lift.py), all score every couple once.
- **Route search, 40 bowlers.** The published draw has a symmetry with no fixed bowlers and five fixed weeks. Given 13, 12, 11 or 10 of its 20 couples, the search completes and finds that draw and no other. The 38-bowler draw has no symmetry of order two.
- **Size estimates.** On the 28-bowler control the sampled tree matches the real one where most of the nodes are: levels two to five really have 519, 17,427, 273,072 and 669,435 nodes, and the samples gave 520, 17,300, 270,000 and 657,000.
- **Z2 × Z2 count.** The real group counts of six published draws with such symmetries (65 layouts) satisfy every rule in the program.

**Not checked**
- The (5,5) and (7,5) seating lists have no complete second count. One was started for (5,5) and stopped before it finished.
- No control combines fixed bowlers, nights of 1 and 2 and swapped weeks, because no such draw is known.
- A search for the smallest set of rules that clash in the Z2 × Z2 layouts was stopped partway and removed. The proof doesn't use it. In the three layouts it finished, dropping rules did make the counting feasible, so the program can say yes.

## A memory fault, fixed

The first version of `route.cpp` stored every route before using the couples already seated, and didn't check its time limit while doing so. On the 40-bowler control it grew past 100 GB and had to be stopped from outside. That run never finished and nothing here relies on it. It was a control, not part of a search of 37.

Routes are now counted before any are stored, known couples are seated first, and long lists are sampled without being stored. [`guard.h`](guard.h) ends any run whose own footprint passes 1.5 GB. The same control now needs 5 MB. The (7,5), (5,3) and (3,3) estimates come from the fixed program. The (5,5) ones are from before it; each of those runs finished normally.

## What is left

- The four cases above, and draws with no symmetry.
- A search of order two needs a new idea that removes a factor of at least 10^10. Faster code won't do it.

## Reproduce

```sh
uv run -q --with ortools python cases.py; uv run -q --with ortools python v4count.py 40
D=../../../hybrid/asymmetric/draws
uv run -q --with ortools --with pynauty python v4count.py control $D/v24_8w_0-1-7.json $D/v20_7w_0-2-5.json $D/v11_5w_0-5-0.json $D/v12_5w_0-4-1.json ../../../4way/v16.json ../../../4way/v28.json
for p in seat route symwalk entropy count; do c++ -std=c++17 -O3 -march=native $p.cpp -o $p; done
./seat 7 5 own > n_7_5.txt; python3 jobs.py 7 5 n_7_5.txt > j_7_5.txt      # also 3 3, 5 3, 5 5, without "own"
python3 seat_check.py 5 n_5_3.txt; ./seat 7 5 > u_7_5.txt; python3 known75.py u_7_5.txt; python3 jobs_check.py 7 5 n_7_5.txt; python3 patterns.py 7 5 n_7_5.txt
bash est.sh 7_5 21668 12                                               # case, jobs, how many to sample, dives
uv run -q --with pynauty python control.py 4way/v28.json 4 1 c28; ./route 0 60 < c28.job > c28.out; python3 lift.py c28.job c28.out
uv run -q --with pynauty python control.py 4way/v40.json 0 5 c40; KNOWN=c40.known K=10 ./route 0 60 < c40.job
./symwalk -1 11 0.62 0.36 4000 12 < j_3_3.txt; bash many.sh 3_3 3943
```

`MEMGB` sets the memory limit (at most 2). [`results.txt`](results.txt) has the output behind the tables.
