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

**Solved on 22 December 2026:** a different grouping allows at most one ordered follow with lanes balanced. The [new draw](../contrib/issues-2026-12-22/39-qual-12x10/README.md) is published. What follows is the earlier record.

For three lane pairs of four over ten blocks, the published draw has at most three meetings per couple and two follows in the same direction. An open question is whether the follow maximum can fall to one while preserving lane balance and the meeting cap.

For fixed groups, a foursome admits six directed cycles up to rotation. Choosing one cycle per group and allowing each ordered pair of bowlers in at most one chosen cycle is an exact feasibility test. It rules out the published grouping and all 55 ways of deleting one block from the five archived eleven-block schedules. Moving those groups to other lanes cannot change the follow result. Run the [fixed-group checker](check_follow12.py) with `python3 qualifying/check_follow12.py`.

An unrestricted ten-block solver searching groups, lanes and follows together reached its 60-second limit. Feasibility for other groupings remains open.

## Playing orders

Number bowlers by their seats in block 1. In each cell, the numbers give playing order on that lane pair.

### 5 lane pairs of 4, 11 blocks

| Block | Pair 1 | Pair 2 | Pair 3 | Pair 4 | Pair 5 |
|---|---|---|---|---|---|
| 1 | 1 2 3 4 | 5 6 7 8 | 9 10 11 12 | 13 14 15 16 | 17 18 19 20 |
| 2 | 18 16 11 5 | 1 15 10 19 | 20 4 13 8 | 9 17 6 2 | 12 14 3 7 |
| 3 | 19 9 8 14 | 12 17 4 16 | 18 7 2 15 | 5 10 20 3 | 11 1 13 6 |
| 4 | 15 6 20 12 | 13 9 18 3 | 17 5 1 14 | 7 11 4 19 | 2 16 8 10 |
| 5 | 7 13 17 10 | 14 20 2 11 | 6 3 19 16 | 18 8 12 1 | 15 4 5 9 |
| 6 | 16 5 4 9 | 2 18 3 15 | 8 12 14 7 | 19 17 10 20 | 11 1 6 13 |
| 7 | 3 13 7 20 | 10 12 1 5 | 11 9 17 2 | 15 14 16 6 | 4 8 18 19 |
| 8 | 19 1 14 2 | 6 20 9 8 | 10 16 13 18 | 12 3 11 4 | 5 15 17 7 |
| 9 | 10 11 8 15 | 4 13 14 17 | 3 5 19 6 | 9 18 7 1 | 20 2 16 12 |
| 10 | 17 6 12 18 | 7 19 16 11 | 20 15 1 4 | 2 8 5 13 | 3 10 9 14 |
| 11 | 16 7 20 1 | 14 11 5 18 | 8 3 15 17 | 13 19 12 9 | 4 2 6 10 |

### 4 lane pairs of 5, 7 blocks

| Block | Pair 1 | Pair 2 | Pair 3 | Pair 4 |
|---|---|---|---|---|
| 1 | 1 2 3 4 5 | 6 7 8 9 10 | 11 12 13 14 15 | 16 17 18 19 20 |
| 2 | 14 20 1 7 16 | 18 12 5 10 11 | 4 9 15 17 8 | 13 6 19 2 3 |
| 3 | 17 19 12 18 9 | 15 14 3 16 13 | 2 10 7 20 6 | 8 5 11 1 4 |
| 4 | 16 4 10 13 9 | 20 8 14 5 19 | 3 1 17 12 6 | 7 15 18 11 2 |
| 5 | 20 5 6 15 12 | 9 13 2 18 1 | 19 16 4 11 7 | 10 14 17 3 8 |
| 6 | 7 3 15 8 18 | 11 16 1 6 17 | 5 2 9 19 14 | 4 13 20 10 12 |
| 7 | 14 11 10 17 2 | 12 3 19 4 7 | 13 18 20 8 1 | 9 6 16 15 5 |

### 4 lane pairs of 5, 8 blocks

| Block | Pair 1 | Pair 2 | Pair 3 | Pair 4 |
|---|---|---|---|---|
| 1 | 1 2 3 4 5 | 6 7 8 9 10 | 11 12 13 14 15 | 16 17 18 19 20 |
| 2 | 12 10 8 3 16 | 7 1 17 19 13 | 9 18 5 11 4 | 15 20 14 2 6 |
| 3 | 19 7 9 12 14 | 18 15 2 17 3 | 10 16 1 20 5 | 4 13 11 8 6 |
| 4 | 9 17 15 1 11 | 12 8 4 2 20 | 16 14 6 3 19 | 13 5 7 10 18 |
| 5 | 2 13 10 14 18 | 6 11 3 5 19 | 4 20 17 7 12 | 8 16 15 9 1 |
| 6 | 17 4 16 6 13 | 20 11 14 1 10 | 15 3 7 18 8 | 5 9 19 12 2 |
| 7 | 20 6 5 15 7 | 14 4 18 16 9 | 2 19 1 13 8 | 3 10 11 17 12 |
| 8 | 19 8 20 18 11 | 13 15 12 5 16 | 10 2 9 6 17 | 3 1 4 7 14 |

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
| 2 | 15 24 6 17 | 9 14 19 2 | 22 3 7 4 | 21 18 5 11 | 16 10 12 23 | 20 1 13 8 |
| 3 | 7 9 13 18 | 24 21 16 3 | 20 23 6 1 | 4 8 10 19 | 15 5 2 22 | 11 17 14 12 |
| 4 | 16 8 22 11 | 4 12 20 15 | 19 13 5 24 | 3 23 17 9 | 1 14 7 21 | 18 2 6 10 |
| 5 | 14 5 10 20 | 23 13 18 11 | 2 17 16 21 | 22 6 12 1 | 8 24 4 9 | 7 3 19 15 |
| 6 | 12 19 23 21 | 22 1 17 10 | 15 18 8 14 | 24 7 20 2 | 6 3 11 13 | 5 4 9 16 |
| 7 | 9 20 21 15 | 23 11 14 7 | 16 2 1 19 | 4 18 17 12 | 10 5 24 6 | 8 22 3 13 |
| 8 | 11 5 1 4 | 6 15 18 19 | 13 22 12 21 | 14 10 9 3 | 17 16 20 8 | 23 7 2 24 |
| 9 | 18 14 24 22 | 10 4 16 13 | 17 9 7 6 | 2 21 8 11 | 3 15 1 23 | 20 12 5 19 |
| 10 | 3 16 12 6 | 2 9 22 20 | 14 23 8 5 | 24 19 13 1 | 21 4 18 7 | 10 11 15 17 |
| 11 | 2 13 23 17 | 12 8 24 1 | 18 20 10 3 | 5 16 15 7 | 19 9 11 22 | 4 6 21 14 |
| 12 | 19 7 8 10 | 3 17 21 5 | 11 15 4 24 | 6 20 22 23 | 13 12 14 2 | 1 16 9 18 |

### 5 lane pairs of 5, 9 blocks

| Block | Pair 1 | Pair 2 | Pair 3 | Pair 4 | Pair 5 |
|---|---|---|---|---|---|
| 1 | 1 2 3 4 5 | 6 7 8 9 10 | 11 12 13 14 15 | 16 17 18 19 20 | 21 22 23 24 25 |
| 2 | 3 10 21 14 16 | 7 20 12 5 22 | 2 18 9 13 24 | 19 23 15 6 1 | 4 11 8 17 25 |
| 3 | 15 7 17 20 13 | 25 2 5 3 18 | 8 22 1 23 19 | 9 11 14 4 21 | 24 6 16 10 12 |
| 4 | 11 19 22 10 2 | 20 21 13 1 8 | 3 24 17 12 6 | 16 5 25 15 9 | 18 23 4 7 14 |
| 5 | 23 21 20 18 6 | 14 24 1 25 17 | 5 10 4 22 15 | 12 8 2 11 7 | 13 16 19 9 3 |
| 6 | 9 12 22 17 18 | 23 14 2 15 16 | 19 25 21 7 10 | 8 20 3 24 4 | 1 6 5 13 11 |
| 7 | 24 16 7 1 11 | 12 4 9 21 19 | 25 14 6 20 2 | 13 17 10 5 23 | 22 18 15 8 3 |
| 8 | 4 25 23 12 13 | 15 19 11 18 24 | 17 5 16 21 8 | 7 3 14 6 22 | 10 1 20 2 9 |
| 9 | 5 8 24 19 14 | 22 13 6 16 4 | 20 9 11 3 23 | 18 1 10 25 12 | 17 15 7 2 21 |

### 5 lane pairs of 5, 10 blocks

| Block | Pair 1 | Pair 2 | Pair 3 | Pair 4 | Pair 5 |
|---|---|---|---|---|---|
| 1 | 1 2 3 4 5 | 6 7 8 9 10 | 11 12 13 14 15 | 16 17 18 19 20 | 21 22 23 24 25 |
| 2 | 24 13 15 7 14 | 2 4 20 10 23 | 25 19 17 21 5 | 22 1 9 11 8 | 16 18 12 6 3 |
| 3 | 5 20 21 15 9 | 1 25 7 12 16 | 4 6 18 13 23 | 14 24 10 3 19 | 2 11 22 8 17 |
| 4 | 17 14 4 8 16 | 21 11 2 18 15 | 7 20 25 3 1 | 23 6 5 22 24 | 10 13 9 12 19 |
| 5 | 9 19 2 23 12 | 5 17 25 6 14 | 15 1 10 18 22 | 13 8 16 21 3 | 20 4 11 7 24 |
| 6 | 12 3 20 22 6 | 9 24 17 1 13 | 23 5 16 10 11 | 18 7 14 2 21 | 19 15 4 25 8 |
| 7 | 25 16 11 24 10 | 3 22 21 13 4 | 8 2 7 19 6 | 15 12 1 23 17 | 18 14 5 9 20 |
| 8 | 7 10 22 17 18 | 19 23 3 14 11 | 24 21 8 20 12 | 4 9 6 15 25 | 13 16 1 5 2 |
| 9 | 6 21 19 11 1 | 12 8 24 5 18 | 22 9 14 16 4 | 10 25 13 20 2 | 3 23 15 17 7 |
| 10 | 8 18 23 25 13 | 20 15 19 16 22 | 17 3 24 2 9 | 11 5 12 4 7 | 14 10 6 1 21 |

### 5 lane pairs of 5, 11 blocks

| Block | Pair 1 | Pair 2 | Pair 3 | Pair 4 | Pair 5 |
|---|---|---|---|---|---|
| 1 | 1 2 3 4 5 | 6 7 8 9 10 | 11 12 13 14 15 | 16 17 18 19 20 | 21 22 23 24 25 |
| 2 | 11 10 24 21 6 | 17 14 25 13 19 | 18 22 4 1 23 | 12 15 3 8 2 | 7 20 5 16 9 |
| 3 | 13 21 12 20 18 | 5 2 24 19 23 | 10 17 1 16 8 | 6 15 7 22 25 | 9 3 11 14 4 |
| 4 | 22 19 5 7 13 | 8 1 20 23 12 | 24 16 2 9 11 | 21 18 4 6 14 | 15 25 17 3 10 |
| 5 | 19 8 24 3 14 | 17 11 1 22 6 | 25 9 20 13 4 | 12 5 21 10 16 | 7 23 2 15 18 |
| 6 | 18 6 9 17 2 | 5 13 15 4 10 | 23 8 14 7 21 | 24 1 3 25 20 | 12 19 16 11 22 |
| 7 | 14 16 7 25 1 | 22 9 18 12 3 | 5 24 6 20 15 | 4 23 10 19 11 | 2 13 17 8 21 |
| 8 | 16 4 8 15 22 | 3 20 21 11 7 | 25 12 6 2 19 | 23 14 9 5 17 | 13 10 1 18 24 |
| 9 | 11 23 15 17 20 | 2 25 16 21 4 | 19 3 18 10 7 | 9 24 22 8 13 | 6 5 14 12 1 |
| 10 | 10 25 23 9 12 | 14 18 16 15 24 | 21 17 22 5 3 | 1 13 11 2 7 | 20 4 19 6 8 |
| 11 | 3 6 13 23 16 | 15 21 19 1 9 | 4 7 12 24 17 | 20 14 10 2 22 | 8 11 25 18 5 |

### 5 lane pairs of 5, 12 blocks

| Block | Pair 1 | Pair 2 | Pair 3 | Pair 4 | Pair 5 |
|---|---|---|---|---|---|
| 1 | 1 2 3 4 5 | 6 7 8 9 10 | 11 12 13 14 15 | 16 17 18 19 20 | 21 22 23 24 25 |
| 2 | 23 8 17 3 12 | 19 1 15 21 6 | 9 24 13 4 16 | 18 7 22 11 2 | 10 20 5 14 25 |
| 3 | 20 17 10 15 6 | 23 13 16 12 21 | 19 4 1 18 22 | 5 24 7 9 25 | 11 14 2 8 3 |
| 4 | 22 6 9 21 2 | 11 4 10 5 13 | 8 12 7 20 18 | 14 23 25 15 19 | 17 24 16 3 1 |
| 5 | 8 11 19 25 4 | 3 7 15 20 24 | 2 6 14 16 23 | 1 22 17 13 10 | 12 18 21 5 9 |
| 6 | 18 9 14 10 16 | 25 11 17 12 22 | 19 21 20 3 5 | 6 8 24 4 23 | 7 2 15 13 1 |
| 7 | 13 20 14 24 22 | 2 5 18 23 17 | 21 10 8 25 1 | 4 9 3 15 12 | 6 16 19 7 11 |
| 8 | 7 5 23 19 13 | 14 18 24 1 8 | 15 17 25 2 9 | 10 3 21 16 11 | 12 6 4 22 20 |
| 9 | 16 1 12 25 7 | 3 19 9 22 14 | 5 11 24 6 17 | 13 2 20 8 21 | 4 18 10 23 15 |
| 10 | 24 15 18 11 21 | 20 25 16 2 4 | 22 10 7 23 3 | 12 14 1 6 5 | 8 13 9 17 19 |
| 11 | 21 14 4 17 7 | 10 19 2 12 24 | 13 25 6 18 3 | 9 23 11 1 20 | 22 15 5 16 8 |
| 12 | 24 19 12 10 2 | 17 21 4 7 14 | 1 9 11 20 23 | 15 16 22 5 8 | 25 3 6 13 18 |

### 10 lane pairs of 3, 9 blocks

| Block | Pair 1 | Pair 2 | Pair 3 | Pair 4 | Pair 5 | Pair 6 | Pair 7 | Pair 8 | Pair 9 | Pair 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 2 3 | 4 5 6 | 7 8 9 | 10 11 12 | 13 14 15 | 16 17 18 | 19 20 21 | 22 23 24 | 25 26 27 | 28 29 30 |
| 2 | 13 22 4 | 30 3 12 | 18 23 15 | 19 24 9 | 20 26 29 | 21 8 27 | 1 7 14 | 6 25 28 | 10 5 17 | 16 2 11 |
| 3 | 24 7 6 | 27 18 19 | 4 10 29 | 3 5 16 | 23 1 30 | 25 9 14 | 26 11 15 | 20 17 8 | 2 13 28 | 21 22 12 |
| 4 | 20 30 10 | 24 15 29 | 6 12 16 | 2 25 4 | 9 21 5 | 26 22 1 | 17 3 28 | 14 27 11 | 23 19 8 | 18 13 7 |
| 5 | 28 15 16 | 8 10 1 | 2 14 30 | 23 29 21 | 12 18 25 | 4 11 20 | 27 13 5 | 7 19 3 | 22 9 6 | 24 17 26 |
| 6 | 8 29 18 | 17 14 23 | 5 20 25 | 28 27 7 | 6 3 11 | 12 15 2 | 10 16 22 | 9 26 13 | 30 21 24 | 1 19 4 |
| 7 | 27 9 17 | 21 7 26 | 11 24 13 | 15 1 20 | 8 28 22 | 30 6 19 | 12 4 23 | 5 18 2 | 29 16 14 | 3 10 25 |
| 8 | 11 25 21 | 22 2 20 | 19 28 26 | 13 6 17 | 16 24 27 | 7 23 10 | 18 30 9 | 29 12 1 | 15 4 3 | 14 8 5 |
| 9 | 14 12 19 | 25 16 13 | 3 27 22 | 26 30 8 | 17 4 7 | 5 28 24 | 29 6 2 | 15 21 10 | 11 1 18 | 9 20 23 |

### 10 lane pairs of 3, 10 blocks

| Block | Pair 1 | Pair 2 | Pair 3 | Pair 4 | Pair 5 | Pair 6 | Pair 7 | Pair 8 | Pair 9 | Pair 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 2 3 | 4 5 6 | 7 8 9 | 10 11 12 | 13 14 15 | 16 17 18 | 19 20 21 | 22 23 24 | 25 26 27 | 28 29 30 |
| 2 | 20 16 5 | 15 10 7 | 26 28 4 | 29 9 27 | 3 21 8 | 25 14 11 | 23 13 17 | 18 6 30 | 1 22 19 | 24 12 2 |
| 3 | 17 30 10 | 3 22 26 | 25 18 29 | 8 24 28 | 6 11 23 | 20 13 2 | 27 16 1 | 4 19 9 | 14 7 12 | 21 15 5 |
| 4 | 19 14 28 | 8 20 11 | 1 10 6 | 5 13 22 | 17 9 25 | 4 29 24 | 12 30 26 | 16 15 3 | 2 21 23 | 18 27 7 |
| 5 | 27 11 4 | 24 9 13 | 5 17 3 | 30 21 14 | 26 7 19 | 28 22 10 | 15 2 18 | 12 1 8 | 29 20 6 | 25 23 16 |
| 6 | 12 9 15 | 27 23 28 | 16 21 24 | 19 17 2 | 22 4 20 | 7 30 1 | 10 25 5 | 26 29 11 | 13 3 18 | 8 6 14 |
| 7 | 6 24 25 | 18 19 12 | 30 15 23 | 7 3 20 | 2 10 16 | 9 26 21 | 29 8 22 | 14 27 17 | 11 28 5 | 1 4 13 |
| 8 | 29 7 23 | 30 25 2 | 20 27 12 | 16 6 26 | 28 18 1 | 8 5 19 | 14 3 4 | 13 10 21 | 17 24 15 | 11 22 9 |
| 9 | 21 18 22 | 14 16 29 | 11 19 13 | 15 1 25 | 24 27 30 | 23 12 3 | 9 28 6 | 2 5 7 | 10 8 4 | 26 17 20 |
| 10 | 13 26 8 | 21 1 17 | 22 2 14 | 23 4 18 | 5 12 29 | 6 15 27 | 11 24 7 | 20 25 28 | 9 30 16 | 3 19 10 |

### 10 lane pairs of 3, 12 blocks

| Block | Pair 1 | Pair 2 | Pair 3 | Pair 4 | Pair 5 | Pair 6 | Pair 7 | Pair 8 | Pair 9 | Pair 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 2 3 | 4 5 6 | 7 8 9 | 10 11 12 | 13 14 15 | 16 17 18 | 19 20 21 | 22 23 24 | 25 26 27 | 28 29 30 |
| 2 | 15 21 29 | 9 1 30 | 24 26 6 | 23 20 5 | 7 27 19 | 12 8 22 | 18 13 28 | 11 16 14 | 3 17 10 | 2 25 4 |
| 3 | 7 6 23 | 15 12 3 | 13 1 20 | 9 22 16 | 17 24 30 | 27 2 28 | 25 11 29 | 26 18 5 | 14 19 4 | 21 8 10 |
| 4 | 17 22 13 | 28 14 7 | 27 10 29 | 18 25 24 | 16 20 4 | 3 23 21 | 8 26 1 | 6 30 19 | 12 2 9 | 11 15 5 |
| 5 | 25 5 16 | 26 10 22 | 3 14 18 | 1 4 28 | 21 9 6 | 29 19 13 | 15 23 27 | 2 17 8 | 7 11 30 | 24 12 20 |
| 6 | 30 18 8 | 13 21 25 | 16 2 15 | 19 3 26 | 10 28 23 | 20 6 11 | 4 9 17 | 29 7 12 | 5 24 1 | 22 27 14 |
| 7 | 9 10 14 | 8 16 19 | 21 5 12 | 27 13 6 | 11 26 2 | 24 4 7 | 30 22 3 | 25 15 28 | 29 20 18 | 17 1 23 |
| 8 | 26 28 20 | 2 29 24 | 11 4 22 | 17 15 7 | 8 25 3 | 30 5 10 | 12 6 14 | 21 1 27 | 23 16 13 | 19 9 18 |
| 9 | 19 24 11 | 20 27 17 | 23 30 25 | 14 29 8 | 18 12 1 | 9 15 26 | 5 7 2 | 10 13 4 | 22 28 21 | 6 3 16 |
| 10 | 4 27 12 | 23 18 11 | 28 19 17 | 30 21 2 | 5 22 29 | 1 14 25 | 10 16 24 | 20 3 9 | 6 8 15 | 13 7 26 |
| 11 | 6 29 17 | 28 24 8 | 5 13 9 | 4 30 15 | 16 12 26 | 18 21 7 | 22 19 1 | 14 23 2 | 27 3 11 | 20 10 25 |
| 12 | 15 18 22 | 12 25 19 | 29 4 23 | 8 11 13 | 2 6 10 | 24 9 27 | 3 28 5 | 1 7 16 | 14 30 20 | 26 17 21 |

### 10 lane pairs of 4, 8 blocks

| Block | Pair 1 | Pair 2 | Pair 3 | Pair 4 | Pair 5 | Pair 6 | Pair 7 | Pair 8 | Pair 9 | Pair 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 2 3 4 | 5 6 7 8 | 9 10 11 12 | 13 14 15 16 | 17 18 19 20 | 21 22 23 24 | 25 26 27 28 | 29 30 31 32 | 33 34 35 36 | 37 38 39 40 |
| 2 | 23 32 9 34 | 27 16 1 38 | 7 40 25 18 | 35 24 29 2 | 39 28 13 6 | 11 20 5 30 | 3 36 21 14 | 19 8 37 10 | 31 12 17 22 | 15 4 33 26 |
| 3 | 29 22 27 8 | 13 26 11 24 | 37 6 23 4 | 21 34 39 20 | 25 38 31 36 | 17 10 3 28 | 33 2 7 12 | 5 18 35 16 | 9 30 15 40 | 1 14 19 32 |
| 4 | 10 13 36 7 | 2 17 40 23 | 26 29 20 3 | 30 25 4 19 | 14 9 8 35 | 6 33 32 27 | 22 37 16 11 | 38 21 12 15 | 18 1 24 39 | 34 5 28 31 |
| 5 | 30 21 28 35 | 14 25 12 39 | 38 5 24 19 | 22 33 40 3 | 26 37 32 7 | 18 9 4 31 | 34 1 8 15 | 6 17 36 11 | 10 29 16 23 | 2 13 20 27 |
| 6 | 24 31 14 37 | 28 15 18 29 | 8 39 30 33 | 36 23 26 5 | 40 27 10 21 | 12 19 34 13 | 4 35 38 17 | 20 7 22 1 | 32 11 2 25 | 16 3 6 9 |
| 7 | 20 15 6 25 | 36 19 22 9 | 16 31 2 21 | 12 27 18 37 | 4 11 34 29 | 40 35 26 1 | 32 39 10 5 | 28 23 14 33 | 8 3 38 13 | 24 7 30 17 |
| 8 | 39 16 17 26 | 31 20 33 10 | 35 32 13 22 | 7 28 9 38 | 23 12 1 30 | 15 36 37 2 | 19 40 29 6 | 3 24 25 34 | 27 4 5 14 | 11 8 21 18 |

### 10 lane pairs of 4, 9 blocks

| Block | Pair 1 | Pair 2 | Pair 3 | Pair 4 | Pair 5 | Pair 6 | Pair 7 | Pair 8 | Pair 9 | Pair 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 2 3 4 | 5 6 7 8 | 9 10 11 12 | 13 14 15 16 | 17 18 19 20 | 21 22 23 24 | 25 26 27 28 | 29 30 31 32 | 33 34 35 36 | 37 38 39 40 |
| 2 | 35 13 22 18 | 16 9 25 21 | 5 31 34 20 | 2 8 32 38 | 39 26 10 1 | 30 14 40 12 | 4 11 29 33 | 19 28 6 23 | 15 27 17 37 | 7 24 36 3 |
| 3 | 20 39 11 27 | 32 13 40 3 | 23 8 14 25 | 36 17 1 22 | 6 29 34 9 | 2 7 37 35 | 30 19 21 5 | 12 16 24 38 | 10 31 4 28 | 26 15 18 33 |
| 4 | 21 10 8 15 | 26 12 20 2 | 16 19 1 35 | 31 18 7 9 | 38 4 5 13 | 11 36 28 32 | 3 34 37 23 | 40 17 25 33 | 29 24 39 14 | 22 27 30 6 |
| 5 | 24 40 34 26 | 28 29 38 22 | 32 33 21 27 | 23 35 39 30 | 36 37 31 25 | 3 15 9 5 | 12 1 6 18 | 10 7 20 14 | 19 13 11 2 | 4 16 8 17 |
| 6 | 33 23 38 7 | 24 27 19 31 | 26 4 30 36 | 12 37 29 21 | 28 35 40 15 | 6 25 13 10 | 39 9 2 17 | 8 11 18 34 | 20 22 3 16 | 32 5 14 1 |
| 7 | 14 9 36 19 | 23 1 15 11 | 13 17 29 7 | 40 20 4 6 | 27 3 12 8 | 31 39 33 16 | 35 32 10 24 | 22 5 26 37 | 18 25 38 30 | 34 2 28 21 |
| 8 | 17 28 12 5 | 37 14 4 18 | 15 6 24 2 | 3 10 33 19 | 30 7 16 11 | 1 38 27 34 | 8 40 22 31 | 36 21 13 39 | 9 23 32 26 | 25 20 35 29 |
| 9 | 37 32 16 6 | 34 30 17 10 | 18 3 28 39 | 11 24 5 25 | 14 33 2 22 | 8 19 26 29 | 38 36 15 20 | 27 35 9 4 | 7 21 1 40 | 31 12 23 13 |
