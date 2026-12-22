# 16 bowlers in 6 weeks on 4 lane pairs with exact lanes · 22 December 2026

**Impossible, for 0/3/3, 1/1/4 and any other scoring mix.** Sixteen bowlers can't all meet in six weeks on four lane pairs if everybody visits each lane pair once or twice. Scoring doesn't come into it: a couple who never share a group can't be scored.

- At least **3 couples** must miss each other with exact lanes, so the best found before (3) can't be beaten.
- The other way round, everybody can meet if lane balance gives a little. New draws on four lane pairs, for both mixes, have every couple scored once and **4 bowlers off**: each visits one pair three times and the others once. Whether 1, 2 or 3 off is possible is open.

| Draw | Mix | Lane pairs | Off | Couples meeting twice | Same pair as the week before |
|---|---|---:|---:|---:|---:|
| [`v16_6w_0-3-3_4lanes_4off.json`](v16_6w_0-3-3_4lanes_4off.json) | 0/3/3 | 4 | 4 | 24 | 16 of 80 |
| [`v16_6w_1-1-4_4lanes_4off.json`](v16_6w_1-1-4_4lanes_4off.json) | 1/1/4 | 4 | 4 | 24 | 16 of 80 |

Both use the same groups. No couple meets more than twice, and positions are even (1 or 2 of each). The library's 0/3/3 hybrid has exact lanes but needs five lane pairs. Weeks haven't been reordered to cut the stays.

## The proof

Write each bowler as a six-letter word: the lane pair they are on each week. Two bowlers meet once for every week in which their words agree. Exact lanes means two letters appear twice and two once, which gives 1,080 words. A season is 16 of these words, with each lane pair used by four of them every week, and every two agreeing somewhere.

Renaming the lane pairs and reordering the weeks takes any word to any other, so one bowler can be fixed as 001123.

**Few spare meetings.** A bowler has 6 × 3 = 18 places beside them for 15 opponents, so exactly 3 spare meetings.

**Some couple meets three times** (from the 21 December findings, checked again by hand):
1. Take two weeks. If t bowlers stay on their lane pair, at least 4 − t couples meet in both weeks. This holds pair by pair: a lane pair with d stayers repeats at least 1 − d couples.
2. A bowler's word has two letters that appear twice, so the stays over all 15 pairs of weeks total 32. The repeats therefore total at least 15 × 4 − 32 = 28, where a couple meeting m times counts C(m,2).
3. The spare meetings total 24, where a couple counts m − 1. The difference is the sum of C(m − 1, 2), so it is at least 4, and some couple has m ≥ 3.

That couple uses at least 2 of each bowler's 3 spare meetings. Nearly everyone else must then meet each of them exactly once, and the search is tiny.

**Search.** `words.c` tries every couple of words agreeing in three or more weeks (15 cases after symmetry) and completes each exhaustively: 42,242 nodes, no season. No case was left unfinished.

## Checks

| Check | Result |
|---|---|
| `words.c` without the counting step: only the first bowler fixed | 7,546,883 nodes, none |
| `check_words.py`, written separately in Python, all 193 second bowlers with no symmetry between them | 2,435,019 nodes, none |
| `check_latin.py`, the older claim that no three weeks can be clash-free: all 576 Latin squares, no solver | 184,740 nodes, none. **The claim is right**, though the proof above doesn't use it and covers it |
| CP-SAT on bowler × week × lane pair (`check_cpsat.py`) | **Undecided**: the first of two cases reached its 400 s limit, and the second was stopped. It is not part of the proof |

Positive controls, all passed:
- `words.c` finds 12 bowlers in 5 weeks on 3 lane pairs, which the library has. It needs `COPIES=2`, because bowlers in that draw share words. In this problem they can't: two bowlers with one word would meet six times and need 5 spare meetings.
- `words.c` finds a known draw with three misses when three are allowed, from the four bowlers in two of the missed couples.
- `check_words.py` finds the 4-off draw from its four off-balance words.
- `check_latin.py` finds the affine plane plus a sixth week when the lane rule is dropped.

## At least three couples miss

Also with `words.c`, run to completion:
- **One miss:** the counting argument still gives a couple meeting three times (misses plus the sum above is at least 4). 11,809,635 nodes, none.
- **Two misses:** fix the two missed couples (every choice up to symmetry of the first), then nobody else may miss. 283,296,623 nodes over two halves, none ([log](miss2_log.txt)). `plant.py` checks this mode: two 3-miss draws were each found again from the search's own list of starts.

Two bowlers sharing a word are still ruled out: each would need two misses, and they would miss the same people, making four.

These two rest on one program. The main result rests on two.

## The 4-off draws

`lc_near.c` is `lanecover.c` with a target. With everybody meeting and up to four visits out of balance it finds covers quickly. All ten distinct covers found have 4 bowlers off, and CP-SAT scores every one for both mixes (`score.py`). Aiming for 3 or fewer found nothing in 200 million moves each at 3 and at 2. Checked with `check_draw.py` and the library's `contrib/asymmetric-2026-12-02/check_asym.py`.

## What is left

Can everybody meet with 1, 2 or 3 bowlers off? `OFF=1..3` in `words.c` fixes the off-balance words first. `OFF=1` was stopped before finishing its first of the off-balance word types, so nothing is ruled out, and this mode has had no positive control. The counting step would speed it up, as it did above.

## Running it

```sh
S=4444,4444,4444,4444,4444,4444
cc -O3 -march=native -o words words.c
./words 6 4 $S 0 3 1          # the proof
./words 6 4 $S 0 0 1          # without the counting step
./words 6 4 $S 1 3 1          # one miss
./words 6 4 $S 2 -1 1 0 2     # two misses, first half (then 1 2)
COPIES=2 ./words 5 3 444,444,444,444,444 0 0 1
python3 check_words.py; python3 check_words.py v16_6w_0-3-3_4lanes_4off.json
python3 check_latin.py; python3 check_latin.py --anylanes
python3 plant.py              # needs ./words
python3 check_draw.py v16*.json
```

## Second check in the main session

[`main_session_check.cpp`](main_session_check.cpp) is a separate search with no counting step. It takes the 56 kinds of pairs of bowlers who share a lane pair at least once, up to week order and lane-pair names. For each it looks for a full draw, then removes that kind for good. All 56 finished with none found (257 million nodes). As a control, its search completes the four-off draw from 10, 7 or 5 of its bowlers. The recount of both draws also agrees.
