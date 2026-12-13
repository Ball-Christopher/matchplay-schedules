# Qualifying draws settled on 1 December 2026

These 14 draws attain the minimum possible maximum meetings and maximum ordered follows under lane-pair balance. In every draw, each bowler visits each lane pair equally often to within one block and never follows the same bowler twice.

The table compares the largest number of meetings for any pair of bowlers with the previous published draw. The final column gives the number of consecutive scoring fields that match their lower bounds, in the [library’s scoring order](README.md#scoring).

| Bowlers | Lane pairs × group size | Blocks | Previous maximum meetings | New maximum meetings | Fields at bound |
|---:|---|---:|---:|---:|---:|
| 20 | 5 × 4 | [11](#5-lane-pairs-of-4-11-blocks) | 3 | 2 | 6/10 |
| 20 | 4 × 5 | [7](#4-lane-pairs-of-5-7-blocks) | 3 | 2 | 3/10 |
| 20 | 4 × 5 | [8](#4-lane-pairs-of-5-8-blocks) | 3 | 2 | 3/10 |
| 20 | 4 × 5 | [12](#4-lane-pairs-of-5-12-blocks) | 4 | 3 | 3/10 |
| 24 | 6 × 4 | [12](#6-lane-pairs-of-4-12-blocks) | 3 | 2 | 3/10 |
| 25 | 5 × 5 | [9](#5-lane-pairs-of-5-9-blocks) | 3 | 2 | 10/10 |
| 25 | 5 × 5 | [10](#5-lane-pairs-of-5-10-blocks) | 3 | 2 | 10/10 |
| 25 | 5 × 5 | [11](#5-lane-pairs-of-5-11-blocks) | 3 | 2 | 10/10 |
| 25 | 5 × 5 | [12](#5-lane-pairs-of-5-12-blocks) | 3 | 2 | 10/10 |
| 30 | 10 × 3 | [9](#10-lane-pairs-of-3-9-blocks) | 2 | 1 | 10/10 |
| 30 | 10 × 3 | [10](#10-lane-pairs-of-3-10-blocks) | 2 | 1 | 10/10 |
| 30 | 10 × 3 | [12](#10-lane-pairs-of-3-12-blocks) | 2 | 1 | 10/10 |
| 40 | 10 × 4 | [8](#10-lane-pairs-of-4-8-blocks) | 2 | 1 | 10/10 |
| 40 | 10 × 4 | [9](#10-lane-pairs-of-4-9-blocks) | 2 | 1 | 10/10 |

## Constructions

For 30 bowlers in trios, nine cyclic shifts of a starting block rotate nine lane pairs and three sets of nine bowlers. The tenth lane pair and one bowler in each set stay fixed under the shift. An additional block completes a ten-block draw in which every bowler visits every pair exactly once. Nine blocks can be taken directly from this draw. For twelve blocks, a second ten-block draw of the same form was extended with two partitions into trios chosen from opponents who had yet to meet.

For 40 bowlers in fours, each of four sets of ten bowlers moves by a block-specific offset modulo ten. The offsets within each set are distinct, which prevents a second visit to a lane pair. The differences between the offsets of any two sets are also distinct across blocks, which prevents repeat opponents.

For 25 bowlers, label the players by points of a 5 × 5 grid. In each of two coordinate systems, lines of a given slope form one block of five groups. Each pair of points lies on exactly one line in each system, so it meets at most twice. The twelve-block draw uses all six directions in both systems. Every pair meets twice, and every pair appears exactly once as neighbours in the bowling cycle. Shorter draws use selected directions and their own lane assignments and playing orders.

The remaining draws use cyclic sets of blocks or combine two shorter draws after relabelling the players. Each explicit draw below can be checked directly. The repository verifier recomputes all ten scores with `python3 qualifying/verify.py`.

**Update, 13 December 2026.** The playing orders below are now the library's low-walking versions. The lane pairs and block order of each draw were chosen again so that bowlers walk less between blocks, with no score field worse ([walking](README.md#walking)). The groups are those described above, except that the 30-bowler twelve-block draw has new groups. So the lanes no longer follow the cyclic shifts and offsets. The 1 December tables are in [archive/schemes-2026-12-13.json](archive/schemes-2026-12-13.json).

## Remaining 12-bowler case

For three lane pairs of four over ten blocks, the published draw has at most three meetings per couple and two follows in the same direction. An open question is whether the follow maximum can fall to one while preserving lane balance and the meeting cap.

For fixed groups, a foursome admits six directed cycles up to rotation. Choosing one cycle per group and allowing each ordered pair of bowlers in at most one chosen cycle is an exact feasibility test. It rules out the published grouping and all 55 ways of deleting one block from the five archived eleven-block schedules. Moving those groups to other lanes cannot change the follow result. Run the [fixed-group checker](check_follow12.py) with `python3 qualifying/check_follow12.py`.

An unrestricted ten-block solver searching groups, lanes and follows together reached its 60-second limit. Feasibility for other groupings remains open.

## Playing orders

Number bowlers by their seats in block 1. In each cell, the numbers give playing order on that lane pair.

### 5 lane pairs of 4, 11 blocks

| Block | Pair 1 | Pair 2 | Pair 3 | Pair 4 | Pair 5 |
|---|---|---|---|---|---|
| 1 | 1 2 3 4 | 5 6 7 8 | 9 10 11 12 | 13 14 15 16 | 17 18 19 20 |
| 2 | 12 19 4 7 | 15 5 1 11 | 14 17 2 3 | 6 20 16 10 | 9 13 8 18 |
| 3 | 2 18 1 6 | 10 13 7 17 | 16 11 19 8 | 3 15 4 9 | 14 12 20 5 |
| 4 | 11 3 20 13 | 19 14 6 9 | 18 4 5 10 | 12 1 17 8 | 7 15 16 2 |
| 5 | 10 8 14 15 | 18 16 12 3 | 1 7 9 20 | 13 19 5 2 | 6 4 11 17 |
| 6 | 9 17 5 16 | 20 8 2 4 | 12 6 13 15 | 14 7 18 11 | 3 10 1 19 |
| 7 | 7 11 2 13 | 17 5 15 1 | 4 10 14 9 | 20 12 6 19 | 16 8 18 3 |
| 8 | 4 15 12 18 | 20 16 11 10 | 8 1 6 7 | 3 9 17 13 | 19 5 14 2 |
| 9 | 19 16 9 1 | 7 12 3 14 | 18 20 13 5 | 8 2 10 15 | 6 4 17 11 |
| 10 | 17 20 8 14 | 2 6 9 18 | 15 11 3 19 | 16 7 4 5 | 10 1 13 12 |
| 11 | 5 3 10 6 | 8 13 19 4 | 2 17 16 12 | 11 14 18 1 | 15 9 7 20 |

### 4 lane pairs of 5, 7 blocks

| Block | Pair 1 | Pair 2 | Pair 3 | Pair 4 |
|---|---|---|---|---|
| 1 | 1 2 3 4 5 | 6 7 8 9 10 | 11 12 13 14 15 | 16 17 18 19 20 |
| 2 | 14 11 10 17 2 | 12 3 19 4 7 | 13 18 20 8 1 | 9 6 16 15 5 |
| 3 | 17 19 12 18 9 | 15 14 3 16 13 | 2 10 7 20 6 | 8 5 11 1 4 |
| 4 | 16 4 10 13 9 | 20 8 14 5 19 | 3 1 17 12 6 | 7 15 18 11 2 |
| 5 | 14 20 1 7 16 | 18 12 5 10 11 | 4 9 15 17 8 | 13 6 19 2 3 |
| 6 | 20 5 6 15 12 | 9 13 2 18 1 | 19 16 4 11 7 | 10 14 17 3 8 |
| 7 | 7 3 15 8 18 | 11 16 1 6 17 | 5 2 9 19 14 | 4 13 20 10 12 |

### 4 lane pairs of 5, 8 blocks

| Block | Pair 1 | Pair 2 | Pair 3 | Pair 4 |
|---|---|---|---|---|
| 1 | 1 2 3 4 5 | 6 7 8 9 10 | 11 12 13 14 15 | 16 17 18 19 20 |
| 2 | 9 14 11 3 19 | 8 4 2 18 13 | 12 20 7 16 1 | 17 10 15 5 6 |
| 3 | 15 7 14 8 16 | 18 3 5 11 20 | 17 4 1 6 19 | 13 9 12 10 2 |
| 4 | 7 18 4 6 12 | 9 16 14 5 17 | 2 19 10 3 15 | 8 1 20 13 11 |
| 5 | 15 13 5 20 6 | 3 12 16 10 1 | 14 17 2 8 18 | 11 19 4 7 9 |
| 6 | 19 13 10 18 16 | 4 11 17 15 12 | 20 8 6 9 3 | 2 5 7 1 14 |
| 7 | 10 11 1 17 8 | 19 15 20 2 7 | 5 16 13 4 9 | 3 6 18 12 14 |
| 8 | 12 2 9 20 17 | 6 14 19 1 13 | 5 18 11 7 10 | 16 3 8 15 4 |

### 4 lane pairs of 5, 12 blocks

| Block | Pair 1 | Pair 2 | Pair 3 | Pair 4 |
|---|---|---|---|---|
| 1 | 1 2 3 4 5 | 6 7 8 9 10 | 11 12 13 14 15 | 16 17 18 19 20 |
| 2 | 20 11 10 19 8 | 17 7 4 14 3 | 2 1 16 9 13 | 12 15 6 5 18 |
| 3 | 16 18 5 7 3 | 11 14 12 2 20 | 9 6 19 10 17 | 15 4 1 8 13 |
| 4 | 15 20 14 6 8 | 13 16 10 2 5 | 18 4 17 12 7 | 3 19 9 11 1 |
| 5 | 13 3 16 12 6 | 7 8 15 4 19 | 14 1 20 17 5 | 10 9 2 11 18 |
| 6 | 4 13 20 6 9 | 1 14 11 3 18 | 5 2 19 8 12 | 15 10 7 16 17 |
| 7 | 17 5 11 9 4 | 19 20 2 16 15 | 3 18 8 10 13 | 6 12 1 7 14 |
| 8 | 16 11 17 8 12 | 5 10 18 6 1 | 9 3 7 15 20 | 19 13 4 2 14 |
| 9 | 7 19 12 1 10 | 3 15 13 17 11 | 18 20 6 4 2 | 8 14 9 5 16 |
| 10 | 14 7 18 13 19 | 1 9 12 20 16 | 10 11 15 5 4 | 8 6 3 17 2 |
| 11 | 2 15 14 18 9 | 17 19 5 13 6 | 8 16 7 1 11 | 12 10 3 20 4 |
| 12 | 10 17 1 15 2 | 4 8 9 18 12 | 19 16 14 3 6 | 20 5 11 13 7 |

### 6 lane pairs of 4, 12 blocks

| Block | Pair 1 | Pair 2 | Pair 3 | Pair 4 | Pair 5 | Pair 6 |
|---|---|---|---|---|---|---|
| 1 | 1 2 3 4 | 5 6 7 8 | 9 10 11 12 | 13 14 15 16 | 17 18 19 20 | 21 22 23 24 |
| 2 | 7 9 18 8 | 12 3 22 13 | 19 21 14 2 | 23 5 17 10 | 16 24 6 11 | 4 1 20 15 |
| 3 | 12 13 17 24 | 2 15 23 16 | 20 6 8 3 | 19 4 22 9 | 1 7 21 10 | 5 18 11 14 |
| 4 | 23 15 11 19 | 14 9 20 1 | 24 4 16 5 | 18 21 6 12 | 2 22 8 13 | 3 17 10 7 |
| 5 | 21 16 5 20 | 19 10 24 18 | 22 15 7 17 | 8 11 3 1 | 4 23 12 14 | 2 13 9 6 |
| 6 | 10 14 22 6 | 11 17 21 4 | 13 18 23 1 | 20 24 2 7 | 15 3 9 5 | 16 8 12 19 |
| 7 | 24 2 15 17 | 20 14 13 11 | 6 21 4 22 | 5 12 1 19 | 16 10 9 8 | 3 7 18 23 |
| 8 | 3 23 14 4 | 17 2 8 1 | 9 20 12 24 | 7 21 13 16 | 18 6 5 15 | 22 19 10 11 |
| 9 | 12 8 21 11 | 9 5 23 22 | 15 19 13 3 | 10 18 4 2 | 14 1 24 7 | 6 16 20 17 |
| 10 | 16 22 1 18 | 10 12 6 15 | 11 5 7 2 | 14 17 3 9 | 21 20 19 23 | 8 24 4 13 |
| 11 | 6 7 19 9 | 18 3 24 21 | 1 16 10 23 | 8 20 15 22 | 4 11 17 13 | 14 5 2 12 |
| 12 | 13 20 5 10 | 7 19 16 4 | 17 8 18 14 | 11 23 24 6 | 22 12 2 3 | 15 9 1 21 |

### 5 lane pairs of 5, 9 blocks

| Block | Pair 1 | Pair 2 | Pair 3 | Pair 4 | Pair 5 |
|---|---|---|---|---|---|
| 1 | 1 2 3 4 5 | 6 7 8 9 10 | 11 12 13 14 15 | 16 17 18 19 20 | 21 22 23 24 25 |
| 2 | 11 8 21 16 1 | 19 4 9 12 24 | 6 25 17 15 3 | 2 18 23 13 10 | 14 22 20 5 7 |
| 3 | 9 23 20 3 11 | 15 2 16 7 24 | 4 13 17 22 8 | 19 1 25 10 14 | 5 21 12 18 6 |
| 4 | 23 5 15 8 19 | 16 3 12 10 22 | 7 11 18 25 4 | 17 14 21 2 9 | 24 20 1 6 13 |
| 5 | 25 7 24 17 19 | 21 18 13 15 23 | 20 9 10 1 12 | 22 4 11 6 5 | 3 8 16 14 2 |
| 6 | 18 10 6 24 14 | 13 5 3 17 20 | 1 16 19 22 21 | 4 12 7 23 8 | 15 25 11 9 2 |
| 7 | 2 17 22 12 18 | 14 20 4 21 25 | 24 9 5 23 16 | 7 15 6 3 1 | 8 10 19 11 13 |
| 8 | 12 6 25 13 16 | 23 11 14 1 17 | 10 21 5 2 7 | 8 24 22 20 15 | 9 19 4 18 3 |
| 9 | 13 14 9 7 22 | 25 1 8 5 18 | 20 23 2 19 6 | 12 3 24 21 11 | 10 16 15 4 17 |

### 5 lane pairs of 5, 10 blocks

| Block | Pair 1 | Pair 2 | Pair 3 | Pair 4 | Pair 5 |
|---|---|---|---|---|---|
| 1 | 1 2 3 4 5 | 6 7 8 9 10 | 11 12 13 14 15 | 16 17 18 19 20 | 21 22 23 24 25 |
| 2 | 8 5 12 25 16 | 4 13 6 20 22 | 9 24 11 17 3 | 14 2 23 18 7 | 15 19 10 21 1 |
| 3 | 6 16 24 1 14 | 25 11 4 7 19 | 20 21 9 2 12 | 17 5 10 23 13 | 3 18 22 15 8 |
| 4 | 4 14 21 8 17 | 1 9 25 13 18 | 7 15 20 5 24 | 2 16 22 10 11 | 12 23 19 3 6 |
| 5 | 25 17 15 6 2 | 8 20 1 11 23 | 13 3 7 16 21 | 5 14 19 22 9 | 24 10 18 12 4 |
| 6 | 23 7 11 15 18 | 3 22 14 17 21 | 10 8 6 19 5 | 13 12 24 4 1 | 2 25 16 9 20 |
| 7 | 19 9 7 24 22 | 21 23 5 16 12 | 18 25 1 10 17 | 20 15 3 8 4 | 14 6 2 13 11 |
| 8 | 10 13 9 3 23 | 12 19 17 2 15 | 22 6 4 18 16 | 11 24 21 25 8 | 5 1 14 20 7 |
| 9 | 18 20 13 21 19 | 15 10 16 14 24 | 23 1 8 22 2 | 7 3 12 6 25 | 17 4 5 11 9 |
| 10 | 22 11 20 12 10 | 24 18 2 5 3 | 19 4 25 23 14 | 9 21 15 1 6 | 16 8 17 7 13 |

### 5 lane pairs of 5, 11 blocks

| Block | Pair 1 | Pair 2 | Pair 3 | Pair 4 | Pair 5 |
|---|---|---|---|---|---|
| 1 | 1 2 3 4 5 | 6 7 8 9 10 | 11 12 13 14 15 | 16 17 18 19 20 | 21 22 23 24 25 |
| 2 | 15 9 3 8 12 | 6 18 4 2 19 | 11 1 24 22 5 | 16 25 10 7 21 | 13 20 17 14 23 |
| 3 | 24 10 8 23 18 | 19 11 21 15 17 | 5 16 9 20 2 | 4 22 25 3 13 | 1 6 14 12 7 |
| 4 | 21 5 20 11 10 | 3 24 8 13 17 | 18 14 7 23 2 | 6 15 19 1 22 | 25 9 12 16 4 |
| 5 | 1 25 7 11 17 | 20 3 22 9 14 | 10 13 19 4 23 | 5 18 12 6 24 | 15 8 21 2 16 |
| 6 | 19 23 9 7 22 | 25 12 20 18 11 | 8 17 4 1 16 | 14 2 24 21 3 | 13 6 5 10 15 |
| 7 | 2 13 25 20 6 | 24 14 1 10 16 | 12 21 19 7 3 | 17 23 15 5 9 | 4 11 22 18 8 |
| 8 | 12 19 16 13 24 | 23 25 2 15 1 | 22 20 21 6 8 | 10 14 11 9 4 | 18 3 5 17 7 |
| 9 | 8 5 14 25 19 | 23 16 6 3 11 | 9 1 13 21 18 | 17 10 2 12 22 | 7 4 15 24 20 |
| 10 | 14 4 6 17 21 | 5 7 16 22 13 | 18 10 3 15 25 | 20 8 1 12 23 | 2 11 24 19 9 |
| 11 | 22 15 18 16 14 | 4 21 23 5 12 | 9 24 17 25 6 | 7 13 11 8 2 | 3 19 10 20 1 |

### 5 lane pairs of 5, 12 blocks

| Block | Pair 1 | Pair 2 | Pair 3 | Pair 4 | Pair 5 |
|---|---|---|---|---|---|
| 1 | 1 2 3 4 5 | 6 7 8 9 10 | 11 12 13 14 15 | 16 17 18 19 20 | 21 22 23 24 25 |
| 2 | 9 6 12 5 13 | 10 2 18 16 3 | 15 25 4 1 21 | 24 22 8 17 7 | 19 11 14 20 23 |
| 3 | 3 7 19 21 13 | 1 9 16 24 11 | 23 15 5 10 17 | 25 12 2 8 20 | 18 6 4 14 22 |
| 4 | 5 23 10 15 17 | 7 13 19 3 21 | 24 1 16 11 9 | 14 6 22 4 18 | 12 20 2 25 8 |
| 5 | 8 1 15 22 19 | 5 14 21 20 9 | 18 23 11 2 7 | 4 13 25 16 10 | 17 24 12 3 6 |
| 6 | 9 21 23 8 18 | 22 16 13 15 20 | 17 2 6 1 19 | 25 5 3 24 14 | 4 11 7 10 12 |
| 7 | 13 11 18 25 17 | 23 3 1 22 12 | 21 10 20 6 24 | 14 9 7 15 2 | 4 16 19 5 8 |
| 8 | 22 10 11 20 3 | 7 14 17 1 25 | 24 8 13 18 5 | 19 12 9 23 4 | 16 15 6 21 2 |
| 9 | 16 21 17 12 14 | 2 4 24 13 23 | 25 22 9 19 10 | 15 3 11 6 8 | 7 5 20 18 1 |
| 10 | 2 19 14 10 24 | 17 4 21 8 11 | 5 16 12 7 22 | 13 20 1 23 6 | 3 18 15 9 25 |
| 11 | 20 24 15 4 7 | 6 19 25 11 5 | 8 3 14 23 16 | 10 18 21 12 1 | 2 13 22 17 9 |
| 12 | 6 25 23 7 16 | 12 18 24 19 15 | 20 17 3 9 4 | 11 21 5 2 22 | 14 8 10 13 1 |

### 10 lane pairs of 3, 9 blocks

| Block | Pair 1 | Pair 2 | Pair 3 | Pair 4 | Pair 5 | Pair 6 | Pair 7 | Pair 8 | Pair 9 | Pair 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 2 3 | 4 5 6 | 7 8 9 | 10 11 12 | 13 14 15 | 16 17 18 | 19 20 21 | 22 23 24 | 25 26 27 | 28 29 30 |
| 2 | 8 29 20 | 10 27 14 | 21 15 17 | 5 18 3 | 22 2 16 | 23 19 26 | 30 6 12 | 4 7 13 | 11 24 28 | 1 9 25 |
| 3 | 15 10 22 | 29 3 17 | 12 4 20 | 23 6 16 | 26 21 11 | 9 28 14 | 24 27 1 | 18 30 25 | 2 7 5 | 8 13 19 |
| 4 | 19 25 6 | 16 12 15 | 3 24 30 | 2 4 9 | 23 27 29 | 22 1 11 | 26 28 13 | 20 5 14 | 17 10 8 | 7 21 18 |
| 5 | 13 12 27 | 20 1 18 | 2 26 6 | 28 8 15 | 9 5 30 | 7 25 24 | 14 16 11 | 3 10 21 | 29 22 19 | 17 23 4 |
| 6 | 28 23 7 | 13 2 25 | 1 16 5 | 21 30 27 | 24 17 20 | 29 6 10 | 8 22 4 | 15 11 19 | 18 9 12 | 14 26 3 |
| 7 | 30 14 17 | 11 8 23 | 27 19 28 | 25 20 22 | 12 7 1 | 5 13 21 | 10 18 2 | 9 29 26 | 4 3 16 | 6 15 24 |
| 8 | 5 24 26 | 21 22 28 | 11 25 29 | 14 19 7 | 6 18 8 | 27 15 4 | 3 9 23 | 17 12 2 | 30 1 13 | 20 16 10 |
| 9 | 16 21 9 | 26 30 7 | 18 14 22 | 24 13 29 | 19 4 10 | 12 3 8 | 25 17 5 | 6 28 1 | 15 20 23 | 27 11 2 |

### 10 lane pairs of 3, 10 blocks

| Block | Pair 1 | Pair 2 | Pair 3 | Pair 4 | Pair 5 | Pair 6 | Pair 7 | Pair 8 | Pair 9 | Pair 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 2 3 | 4 5 6 | 7 8 9 | 10 11 12 | 13 14 15 | 16 17 18 | 19 20 21 | 22 23 24 | 25 26 27 | 28 29 30 |
| 2 | 29 7 4 | 27 3 19 | 21 16 11 | 2 15 5 | 23 30 20 | 24 6 26 | 17 1 14 | 9 25 10 | 18 28 8 | 12 13 22 |
| 3 | 5 8 16 | 9 29 13 | 27 14 23 | 19 30 17 | 26 11 22 | 7 20 15 | 4 28 24 | 12 6 2 | 10 1 21 | 18 3 25 |
| 4 | 24 27 11 | 14 18 10 | 25 19 6 | 23 16 29 | 3 12 8 | 28 2 9 | 30 15 26 | 1 13 20 | 22 7 5 | 21 17 4 |
| 5 | 6 23 28 | 25 8 2 | 30 18 1 | 26 14 21 | 7 24 10 | 4 27 12 | 22 9 3 | 29 17 15 | 19 16 13 | 5 11 20 |
| 6 | 14 22 25 | 30 12 7 | 20 24 17 | 8 27 1 | 6 9 16 | 3 10 29 | 11 18 13 | 5 21 28 | 15 4 23 | 26 19 2 |
| 7 | 20 12 18 | 16 1 22 | 10 4 26 | 28 3 7 | 17 5 25 | 21 13 23 | 8 29 6 | 11 19 14 | 24 2 30 | 27 15 9 |
| 8 | 15 10 19 | 20 26 28 | 13 5 3 | 6 22 18 | 29 21 27 | 11 25 1 | 2 23 7 | 8 4 30 | 17 9 12 | 16 24 14 |
| 9 | 13 26 17 | 15 21 24 | 2 22 29 | 9 20 4 | 1 28 19 | 14 30 5 | 12 25 16 | 18 7 27 | 3 6 11 | 23 10 8 |
| 10 | 21 9 30 | 11 23 17 | 15 12 28 | 25 24 13 | 4 18 2 | 8 19 22 | 27 5 10 | 3 26 16 | 14 29 20 | 7 1 6 |

### 10 lane pairs of 3, 12 blocks

| Block | Pair 1 | Pair 2 | Pair 3 | Pair 4 | Pair 5 | Pair 6 | Pair 7 | Pair 8 | Pair 9 | Pair 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 2 3 | 4 5 6 | 7 8 9 | 10 11 12 | 13 14 15 | 16 17 18 | 19 20 21 | 22 23 24 | 25 26 27 | 28 29 30 |
| 2 | 2 5 17 | 1 8 14 | 13 16 11 | 20 15 3 | 10 9 24 | 7 21 6 | 28 26 4 | 25 30 12 | 22 19 18 | 27 23 29 |
| 3 | 16 21 8 | 23 12 3 | 6 1 18 | 2 29 9 | 20 5 7 | 24 28 14 | 25 11 15 | 10 19 13 | 27 4 30 | 26 22 17 |
| 4 | 9 3 6 | 26 10 2 | 5 8 12 | 25 14 18 | 19 29 16 | 17 15 30 | 27 1 24 | 28 7 22 | 21 23 11 | 4 20 13 |
| 5 | 13 26 30 | 9 18 15 | 22 25 29 | 10 27 7 | 11 6 14 | 19 4 12 | 5 3 16 | 23 1 17 | 28 20 8 | 2 24 21 |
| 6 | 7 18 11 | 24 6 29 | 27 15 19 | 23 30 16 | 17 12 13 | 22 8 2 | 20 10 14 | 4 3 21 | 26 1 9 | 5 25 28 |
| 7 | 19 28 23 | 11 20 22 | 24 30 7 | 26 12 6 | 4 25 1 | 13 9 27 | 29 17 21 | 14 16 2 | 5 10 15 | 3 18 8 |
| 8 | 20 25 24 | 30 5 19 | 2 4 23 | 1 28 13 | 21 18 27 | 3 26 11 | 12 9 22 | 8 15 29 | 14 7 17 | 6 16 10 |
| 9 | 15 22 1 | 21 13 25 | 3 28 10 | 17 11 4 | 8 23 26 | 18 29 5 | 7 2 19 | 6 27 20 | 12 24 16 | 30 14 9 |
| 10 | 29 4 10 | 17 27 28 | 14 21 26 | 8 24 19 | 30 3 22 | 1 16 20 | 18 13 23 | 9 11 5 | 6 2 25 | 15 12 7 |
| 11 | 16 9 28 | 8 17 10 | 14 22 4 | 29 7 26 | 12 21 1 | 11 27 2 | 24 13 5 | 18 30 20 | 15 6 23 | 3 19 25 |
| 12 | 12 14 27 | 16 7 4 | 9 17 20 | 21 22 5 | 18 2 28 | 23 10 25 | 30 6 8 | 15 24 26 | 29 13 3 | 11 19 1 |

### 10 lane pairs of 4, 8 blocks

| Block | Pair 1 | Pair 2 | Pair 3 | Pair 4 | Pair 5 | Pair 6 | Pair 7 | Pair 8 | Pair 9 | Pair 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 2 3 4 | 5 6 7 8 | 9 10 11 12 | 13 14 15 16 | 17 18 19 20 | 21 22 23 24 | 25 26 27 28 | 29 30 31 32 | 33 34 35 36 | 37 38 39 40 |
| 2 | 7 32 9 18 | 19 24 1 14 | 3 40 13 6 | 11 36 17 2 | 15 28 5 10 | 27 8 29 34 | 35 20 21 38 | 23 4 37 26 | 39 16 25 30 | 31 12 33 22 |
| 3 | 25 10 35 40 | 33 2 39 32 | 21 14 27 36 | 29 18 23 28 | 37 6 31 24 | 13 30 11 4 | 9 22 3 8 | 17 38 15 12 | 1 26 7 20 | 5 34 19 16 |
| 4 | 6 33 20 23 | 18 37 16 27 | 2 25 8 31 | 10 21 4 39 | 14 29 12 35 | 26 9 36 19 | 34 1 40 15 | 22 13 28 7 | 38 5 32 11 | 30 17 24 3 |
| 5 | 31 16 21 26 | 23 12 25 34 | 39 20 29 22 | 35 8 37 30 | 27 4 33 38 | 7 40 17 14 | 19 32 13 10 | 3 36 5 18 | 15 24 9 2 | 11 28 1 6 |
| 6 | 12 27 30 5 | 4 35 22 17 | 16 23 38 1 | 20 31 34 9 | 8 39 26 13 | 32 15 6 25 | 24 11 18 33 | 40 19 2 21 | 28 3 14 37 | 36 7 10 29 |
| 7 | 28 39 34 17 | 36 31 38 13 | 24 35 26 5 | 32 27 22 1 | 40 23 30 9 | 16 3 10 33 | 12 7 2 37 | 20 11 14 25 | 4 19 6 29 | 8 15 18 21 |
| 8 | 22 37 36 15 | 26 29 40 11 | 30 33 28 19 | 38 25 24 7 | 34 21 32 3 | 18 1 12 39 | 14 5 4 31 | 6 9 16 35 | 10 17 8 23 | 2 13 20 27 |

### 10 lane pairs of 4, 9 blocks

| Block | Pair 1 | Pair 2 | Pair 3 | Pair 4 | Pair 5 | Pair 6 | Pair 7 | Pair 8 | Pair 9 | Pair 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 2 3 4 | 5 6 7 8 | 9 10 11 12 | 13 14 15 16 | 17 18 19 20 | 21 22 23 24 | 25 26 27 28 | 29 30 31 32 | 33 34 35 36 | 37 38 39 40 |
| 2 | 5 22 11 16 | 13 30 3 24 | 1 14 19 8 | 21 38 7 32 | 9 6 27 4 | 29 34 15 40 | 17 2 35 12 | 37 26 23 36 | 25 10 39 20 | 33 18 31 28 |
| 3 | 30 17 8 15 | 38 9 16 23 | 22 25 4 7 | 34 1 24 31 | 14 33 12 3 | 26 5 32 39 | 6 37 20 11 | 18 13 40 35 | 2 29 28 19 | 10 21 36 27 |
| 4 | 32 23 6 33 | 40 31 14 25 | 24 15 2 37 | 36 39 22 17 | 16 7 10 29 | 28 35 30 9 | 8 3 18 21 | 20 27 38 1 | 4 11 26 13 | 12 19 34 5 |
| 5 | 39 24 29 18 | 35 32 37 10 | 31 16 21 26 | 27 40 33 2 | 23 8 13 34 | 19 36 25 6 | 15 4 5 38 | 11 28 17 14 | 7 12 1 30 | 3 20 9 22 |
| 6 | 14 21 20 35 | 22 29 12 27 | 6 13 28 39 | 30 37 4 19 | 2 5 36 31 | 38 33 8 11 | 10 1 40 23 | 34 25 16 3 | 18 9 32 15 | 26 17 24 7 |
| 7 | 12 31 38 13 | 4 39 34 21 | 20 23 30 5 | 8 35 26 29 | 28 15 22 1 | 16 27 18 37 | 36 7 14 9 | 24 19 10 33 | 40 3 6 17 | 32 11 2 25 |
| 8 | 37 34 7 28 | 33 26 15 20 | 29 38 3 36 | 25 18 23 12 | 21 30 11 40 | 17 10 31 4 | 13 22 19 32 | 9 2 39 8 | 5 14 27 24 | 1 6 35 16 |
| 9 | 19 40 9 26 | 11 36 1 18 | 27 32 17 34 | 3 28 5 10 | 35 24 25 38 | 7 20 13 2 | 39 16 33 30 | 15 12 21 6 | 31 8 37 22 | 23 4 29 14 |
