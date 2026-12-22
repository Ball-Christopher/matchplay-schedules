# Mixed sizes not found: 26, 34 and 39 bowlers (22 December 2026)

**No new draw.** 26 bowlers in nine weeks (1/0/8) is still open, but a season can now have at most one symmetry, of order two, that leaves zero or two bowlers in place. The 34 and 39 mixes can be closed: none can beat the existing files on weeks, lane pairs or shared lane pairs, with one small exception at 34.

A "symmetry" here renames the bowlers and takes every week to a week of the same season.

## 26 bowlers in nine weeks

With only doubles and fours, the asymmetric version of this problem (row "26 in 9 weeks" in OPEN_ISSUES.md) is the same problem. Its results apply here too: order three and every larger odd prime are ruled out, and so is a symmetry that swaps every doubles couple.

**Weeks.** Each week has an odd number of doubles, 13 in all. So the weeks hold either 5 doubles once and 1 eight times, or 3 twice and 1 seven times.

### What is ruled out now

| Fixed bowlers | Fixed weeks | Weeks with extra doubles | Input, second argument | Result |
|---:|---:|---|---|---|
| 4 | 3 | fixed | `z2_000`, 3,4 | **complete, no draw** (43,608 classes, 1.20 billion nodes) |
| 0 | 7 | fixed | `z2_003`, 1,2 | **complete, no draw** (2,865,099 classes, 5.02 billion nodes) |
| 0 | 1 | fixed | `z2_006`, 4 | **complete, no draw** (31,157 classes, 2.16 billion nodes) |
| 0 | 1 | a swapped pair | `z2_006`, 0 | open, 2% searched, about 13 billion nodes in all |
| 0 | 3 | fixed | `z2_005`, 3,4 | open, 3% searched, about 5 billion |
| 0 | 5 | fixed | `z2_004`, 2,3 | open, under 1% searched, very roughly 36 billion |
| 0 | 5 | a swapped pair | `z2_004`, 0 | open, size estimate only, at least 3 billion |
| 0 | 9 | fixed | `z2_002`, 0,1 | open, 4% searched, about 4 billion |
| 2 | 1 | fixed | `z2_001`, 4 | open, size estimate only, at least 23 billion |
| 2 | 1 | a swapped pair | `z2_001`, 0 | open, 2% searched, about 15 billion |

Any other combination is impossible by counting. The sizes come from random samples of the classes. The open cases need about 100 billion nodes, some 25 processor-hours at 1.1 million a second.

"Complete" means the program reached its own final line with every class searched. "Open" means time ran out, not that the case is impossible.

**No symmetry group of order four or more.** Every element has order a power of two, so a larger group contains one of order four. Counting leaves 12 actions of Z2 x Z2 and 2 of Z4, and all 14 were searched completely with no draw.

### Counting for order two

[`cases.py`](cases.py) does the arithmetic. Take a symmetry that leaves f bowlers in place and swaps the rest in couples.

- A group with two fixed bowlers in it is fixed, and a fixed foursome holds 4, 2 or 0 fixed bowlers. A fixed bowler's doubles partner is fixed, so f is even. Counting couples leaves f = 0, 2 or 4.
- In a fixed week, a fixed bowler's group is fixed, so it holds another fixed bowler.
- **f = 4:** the four pair up two and two in each fixed week. There are three ways to do that, and each must happen once, so exactly three weeks are fixed.
- **f = 2:** only their own double can put the two in a fixed week, so exactly one week is fixed.
- **f = 0:** an odd number of weeks is fixed. Counting the swapped couples then limits which weeks can hold the extra doubles.

These arguments are by hand. The script checks the sums, not the reasoning.

### The search

[`solve.cpp`](solve.cpp) is an exact cover on orbits: couples, bowlers in each week, each bowler's double, and the double of each ordinary week.

1. Breadth first, keeping one partial draw from each class of equivalent ones (canonical labels from nauty). This removes nearly all the symmetry, which starts at up to 4 x 10^14.
2. Depth first from each class with bitsets, about 1.1 million nodes per processor-second.

### Controls

- 28 bowlers in nine weeks of fours: finds draws from scratch under four symmetry groups of orders 4, 6 and 7, and completes the published draw from 12 to 20 of its groups under order two.
- 32 bowlers, 1/0/10: completes the published draw from 30 to 50 of its groups under its symmetry of order two.
- Six of the 14 order-four cases were also finished by a different program (`exact.cpp` from [22-hybrid-38](../22-hybrid-38/README.md)), with the same answer. The other eight timed out there.
- There is no positive control with doubles and fixed bowlers together, because no such draw is known.
- The order-two results have no second program behind them.

**Interrupted runs.** Another agent stopped programs by name between about 18:53 and 19:41. Every result called complete here has its own final line with all classes covered. All 14 order-four cases overlapped that window or came near it. The 12 Z2 x Z2 cases and Z4 case 0 were rerun later with a faster build and gave the same answer. Z4 case 1 was first cut off, by this agent, and then run in full inside the window (56,134 of 56,134 classes). The f = 4 run (43,608 of 43,608) and the one-fixed-week run (31,157 of 31,157) started inside the window and finished after it. The seven-fixed-week run was wholly after it. Speed tests were not checked, and nothing rests on them.

### Is there likely to be one?

[`expect0.py`](expect0.py) treats weeks as random and expects about 0.006 seasons in all, up to renaming. That is weak evidence: the same estimate gives 10^-20 for 28 bowlers in fours, where draws exist because of their structure. Structure of that kind is what the symmetry results mostly remove.

### Literature

Web searches found nothing on splitting a 4-GDD of type 2^13 into weeks, and no count of those designs. Uniformly resolvable designs with sizes 2 and 4 need a multiple of 4. Only search summaries were read, not the papers.

## 34 bowlers

Fewest shared lane pairs by counting (51 doubles in every mix):

| Mix | Weeks | 9 lane pairs | 10 | 11 | 12 |
|---|---:|---:|---:|---:|---:|
| 3/0/10 (in the library) | 13 | 19 | 6 | 0 | 0 |
| 3/3/8 | 14 | impossible | 13 | 0 | 0 |
| 3/6/6 | 15 | impossible | 20 | 5 | 0 |
| 3/9/4 | 16 | impossible | impossible | 11 | 0 |

The library files have exact lanes with 19 shared on 9 lane pairs and 6 on 10, both the minimum. So the longer mixes lose everywhere except possibly a 3/3/8 season on 11 lane pairs with none shared.

The better target there is 3/0/10 on 11 lane pairs with none shared, which needs every week to have at most 5 doubles. Both known sets of groups have three weeks with 7, so they need 3 shared. Annealing lanes for them on 11 pairs stopped at 2 visits out of place. For new groups, annealing (`v34/`) with orders 5, 6 and 12 and S3 got to cost 2 with order six (0 is a draw), and CP-SAT was undecided after 100 seconds.

## 39 bowlers

Counting allows only mixes with an even number of doubles weeks and 0, 4, 8 or 12 fours weeks. The shortest are 0/1/12 (13 weeks), 2/0/12 (14), 0/7/8 (15), 2/6/8 (16), then 0/13/4 and 4/5/8 (17). The library has 0/1/12 on 10 lane pairs with exact lanes, no shared lane pairs and nobody on the same lane pair two weeks running. Thirteen weeks is the shortest and ten lane pairs the fewest possible for 39, so **no other mix can beat it on any of those**.

## To finish the open cases

They split into parts that can run at any time. `part` runs from 0 to `parts - 1`:

```
D=<nauty 2.8.8 folder, built with ./configure && make nauty.a>
python3 actions26.py z2 z4 v4      # writes cfgs/ (then makeg.py for the .g files)
c++ -std=c++17 -O3 -march=native -DT1=10 -DT2=32 -DB1=2 -DB2=6 -I$D -o solveF solve.cpp $D/nauty.a
nice -n 10 ./solveF cfgs/z2_002.g 0,1 300000 86400 <part> <parts>
```

The third number is how many classes to reach before going depth first: more classes split the heavy ones. The second argument is the base weeks allowed more than one double (see the table). In f = 2 a parity rule could halve the work: summing the sign conditions over all couples shows that the number of swapped couples the two fixed bowlers meet "the same way round" is even. It isn't in the program and has had no check.


`mk.py` and `mk2.py` in `v34/` write layouts for `gan.c` from [22-hybrid-38](../22-hybrid-38/README.md) and need its `layout.py` with N = 34. `logs/` holds the final lines of every run; names ending `_cut` were stopped before finishing.
