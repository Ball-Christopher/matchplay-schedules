# Regular hybrids for 25 and 31 bowlers: two of three solved (22 December 2026)

Every couple meets exactly once and every bowler has the same number of trios and fours weeks.

| Bowlers | Weeks | Mix 2/3/4 | Lane pairs | Off | Wrapped | File | Before |
|---:|---:|---|---:|---:|---:|---|---|
| 25 | **10** | 0/6/4 | 8 | 0 | 0 | [`v25_10w_0-6-4.json`](v25_10w_0-6-4.json) | 13 weeks (6/3/4), also 8 lane pairs, exact |
| 31 | **13** | 0/9/4 | 10 | 0 | 0 | [`v31_13w_0-9-4.json`](v31_13w_0-9-4.json) | 16 weeks (6/6/4), also 10 lane pairs, exact |
| 31 | 11 | 0/3/8 | | | | not found | |

- **Ten weeks is the shortest regular hybrid for 25.** The bowlers' doubles weeks must be even in number, trios weeks a multiple of 3 and fours weeks a multiple of 4. With 24 opponents, 0/6/4 is the shortest mix that fits.
- **The lane pairs are the fewest possible.** 25 has weeks of 8 groups. 31 has 124 groups in 13 weeks, more than 9 a week. No doubles, so nothing can be wrapped.
- Positions are perfectly even in both: twice in each trio seat and once in each fours seat for 25, three times and once for 31.
- 31 in 11 would be the shortest for 31. It is still open.

## How they were found

Both use a symmetry that moves the bowlers and the weeks together.

**25 in 10: order five, searched completely.** Five weeks have 7 trios and a four, five have 3 trios and 4 fours. Counting leaves one layout: bowlers in 5 five-cycles, weeks in 2. That is 60 couple orbits and two base weeks. [`exh25z5.c`](exh25z5.c) places the five fours first, then the ten trios by exact cover, and finishes in under ten minutes: 480 solutions. That is the number one season gives if it has no extra symmetry (24 track orders x 4 multipliers x 5 rotations), and colour refinement ([`classes25.py`](classes25.py)) can't tell them apart. So there appears to be **one season with this symmetry**, up to renaming the bowlers. Annealing had stopped one couple orbit short, with nothing to show how rare the answer was.

**25's lanes: also searched completely.** Annealing kept stopping at two bowlers off. The groups can't be sorted into weeks any other way ([`reweek25.py`](reweek25.py)), so the lanes were the only freedom. [`lanecol.c`](lanecol.c) lists every season a single lane pair could have (one group a week, each bowler once or twice). There are only 1,794, and eight that share no group were found in under a second. This is worth trying on other rows where annealed lanes are stuck.

**31 in 13: order nine (Z3 x Z3).** Annealing with order three got to one orbit twice and one missed (cost 2), but no further. Counting for order nine leaves one layout: bowlers in cycles of 9, 9, 9, 3 and 1, weeks in 9 (nine trios and a four), 3 (one trio, seven fours) and 1 (nine trios and a four). The bowler 3-cycle and the week 3-cycle are held still by different subgroups. CP-SAT solved it in 16 seconds on one core ([`qsweep.py`](qsweep.py)), and the later bitmask search in 0.1 seconds. The lanes annealed to exact in 9 seconds.

## Which symmetries are possible

[`counts.py`](counts.py) checks every prime order by counting. A group with two fixed bowlers is fixed, so is a fixed bowler's group in a fixed week, and the cycles must fit. Every layout it drops is impossible; those it keeps may still be. The order-three rows were also worked out by hand and agree.

| Target | Order 2 | Order 3 | Order 5 | 7 and over |
|---|---|---|---|---|
| 25 in 10 | 1, 3, 5 or 7 fixed bowlers | 1 fixed bowler, 4 fixed weeks (two of each kind) | no fixed bowlers or weeks: **solved** | impossible |
| 31 in 11 | 1, 3, 5 or 7 fixed bowlers | 1 fixed bowler and 2 or 5 fixed weeks, or 4 and 2 | impossible | impossible |
| 31 in 13 | 1, 3, 5, 7 or 9 fixed bowlers | 1 fixed bowler and 1 or 4 fixed weeks, or 4 and 1: **solved** | impossible | impossible |

For 31 in 13 the table also keeps 10 fixed bowlers of order three; a hand argument rules that out.

## 31 in 11: what is ruled out

Counting leaves only elements of order two and three, so any symmetry group bigger than three contains one of order 4, 6 or 9. Those were taken in turn, with every action on bowlers and weeks that passes the counts:

| Group | Actions | Result |
|---|---:|---|
| Order 9 | 0 | none passes the counts |
| Z2 x Z2 | 293 | all impossible |
| Z4 | 20 | all impossible (17 by CP-SAT, 1 has no possible week, 2 by hand below) |
| S3 | 58 | all impossible (40 by CP-SAT, 6 while setting up the model, 5 that CP-SAT left open by `qcover`; 7 have no possible week) |
| Z6 | 10 | all impossible (4 by CP-SAT, 3 while setting up the model, 2 have no possible week, 1 by `qcover`) |
| Orders 8, 12 and 24 (Q8, Z8, D4, Z4 x Z2, A4, D6, Z12, Dic3, S4) | 774 | all impossible, a second route to part of the above |

**So a regular 0/3/8 season for 31 has no symmetry group bigger than three.** At most it has a single symmetry of order two or three.

[`qcover.cpp`](qcover.cpp) is a bitmask exact-cover search on orbits, written for the cases CP-SAT couldn't settle. It packs the size limits into one word, always branches on the item with fewest options, and at the first levels tries one option from each class under every relabelling that keeps the action (up to 11 million of them). The general build does about 0.5 million nodes a second per core on the busy machine, the vector build about 0.8 million. The open Z6 case took 4.2 billion nodes in two parts, both finished.

The five open S3 cases took between 11,000 and 190 million nodes.

**Second check.** `qcover` shares only the list of cases with CP-SAT, not the model. It also proves 50 of the 51 S3 cases, all 8 Z6 cases, 255 of 274 Z2 x Z2 and 16 of 19 Z4. S3_009, 19 Z2 x Z2 cases and one Z4 case (Z4_005) hit its short limit (6 seconds, or 60 for S3_009), so they rest on CP-SAT alone, which refutes them in seconds. The other two Z4 cases are the ones done by hand.

**The two Z4 cases by hand.** Let h be the square of the generator; it fixes three bowlers. Those three can only meet as a trio in the one week the whole group keeps. The other 28 bowlers form seven 4-cycles, and in each of them opposite bowlers (a and h(a)) must meet once, in a group h keeps. The two nine-trio weeks settle five cycles: three in trios with the fixed bowlers, two in the four. So the kept week must settle exactly two. Its four trios use three cycles and settle none, and its four fours use the other four cycles. Those fours settle either none of them (one orbit of four groups) or all four (whole cycles, or pairs of opposite pairs). Two is impossible.

**Order three alone** (6 sets of weeks, 10 layouts) is too big to search completely: about 10^17 nodes even after symmetry. [`expect.py`](expect.py) gives a rough count of the seasons to expect if weeks were random:

| Target, order three | Expected seasons |
|---|---|
| 31 in 13 | 10^8 to 10^13, depending on layout |
| 25 in 10 | about 1 |
| 31 in 11, one fixed bowler | 10^-2.5 to 10^-1.3 |
| 31 in 11, four fixed bowlers | 10^0.3 to 10^1.6 |

It is only an order of magnitude and says nothing about seasons with extra structure. It does suggest that if 31 in 11 exists with this symmetry, it has four fixed bowlers and there are very few. Annealing agrees: 210 runs of 60 million moves on the three four-fixed-bowler layouts ended at a cost of 10 at best (27 runs), and an earlier 30 runs of 100 million reached 8 once. The one-fixed-bowler layouts reached 12 in a 20-run trial. The cost adds (times met - 1) squared over the 159 or 155 couple orbits, plus the error in each bowler's mix. The best for 31 in 13 was 2.

Order two alone, and no symmetry at all, were not searched.


## Checks

- `python3 hybrid/verify.py` on both files: valid, format-fair, 0 off lanes, 0 off positions.
- [`check.py`](check.py), written separately: couples, mix, lanes and positions pass. It rejects a copy of each file with two bowlers swapped.
- Positive control for `qsweep.py`: the same program, with the same counting filter, finds the 31-in-13 season.
- Positive control for `qcover`: it finds the 31-in-13 season too. The simple and vector builds visit the same 23,224 nodes on it.
- The impossible cases for 31 in 11 were checked by two programs, except the 21 listed above that rest on CP-SAT alone, the ones only `qcover` finished (5 S3, 1 Z6) and the two by hand.
- Not checked a second way: the counting filter (`counts.py`) for order two, and the completeness of the order-five search beyond the 480 count.

## To repeat

```
cc -O3 -march=native -o exh25z5 exh25z5.c && ./exh25z5 > z5.log          # 480 SOLUTION lines
python3 classes25.py z5.log cl                                          # cl/c0.json = raw_v25_10w_0-6-4.json
cc -O3 -o lanecol lanecol.c && ./lanecol 0 < groups.txt | python3 finish25.py raw_v25_10w_0-6-4.json out.json
sh qs.sh 31 0 9 4 'Z3^2' 900 raw31.json '1:1,4;4:1'                      # then lanean.py on 10 lane pairs
mkdir -p cases/S3 && DUMP=cases/S3 sh qs.sh 31 0 3 8 S3 1 x.json         # writes the cases for qcover
c++ -std=c++17 -O3 -march=native -o qcover qcover.cpp && CAP=60000 ./qcover cases/S3/S3_010 1500
c++ -std=c++17 -O3 -march=native -DNB=144 -DNW=3 -DC64 -o qcv qcover.cpp && CAP=12000000 ./qcv cases/Z6/Z6_000 3600 0 2   # part 0 of 2
```

`groups.txt` is the number of weeks, then per week the number of groups and each group as "size bowlers". `zpanneal.c` with the `l31_*.txt` layouts is the order-three annealer, and `expandp.py` expands its output. `exh25z3.c` is the matching complete search for 25 with order three; it was stopped after one of 258 cases, once order five had solved it.

Logs: `log_order4.txt` and `log_order6.txt` (CP-SAT, one line per action; "timeout" there means settled later by `qcover` or by hand) and `log_qcover.txt` (all `qcover` runs, including the short-limit and first Z6 runs marked TIME). `qs.sh` runs `qsweep.py`.
