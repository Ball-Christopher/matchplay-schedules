# Sharing a pair, qualifying draws · 22 December 2026

**48 better draws, and 238 of the 352 draws of two or more blocks now have worst sharing proved the lowest possible (139 before).**
The draws are in [`links/`](links/), in the `results/links` format. [`table.md`](table.md) has old and new for each, field by field. [`proved.md`](proved.md) lists every proved draw and what its proof assumes, and the best bound for the other 114. Nothing in the library was changed.

| Worst couple above the even share | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| Draws before | 139 | 171 | 38 | 4 |
| Draws after | 153 | 175 | 24 | 0 |

## The nine named draws

All nine have a better draw, and worst sharing falls by at least 1 in each.

| Pairs × bowlers, blocks | Worst sharing | Even share | Lowest possible |
|---|---|---|---|
| 5 × 3, 12 | 30 → 28 | 27 | 28, proved |
| 7 × 4, 11 | 19 → 18 | 16 | at least 17 |
| 8 × 5, 12 | 20 → 19 | 17 | at least 17 |
| 9 × 5, 12 | 18 → 17 | 15 | at least 16 |
| 7 × 3, 4 | 4 → 3 | 2 | 3, proved with the draw's links and takeover gap |
| 7 × 4, 4 | 4 → 3 | 2 | 3, proved with the draw's links and takeover gap |
| 7 × 5, 4 | 4 → 3 | 2 | 3, proved outright |
| 9 × 3, 4 | 4 → 3 | 2 | open |
| 8 × 5, 4 | 4 → 3 | 2 | open |

The five draws of four blocks also gain on links, and four of them on the takeover gap. 9 × 3 goes from a gap of 3 to 1, and a sharing of 2 was found there only with a gap of 2, which ranks lower.

## The 48 draws

- Worst sharing falls in 35 and rises in none. The other 13 gain on a field ranked above or below it.
- First field to improve: worst sharing 20, links 11, takeover total 7, the ten fields 6, takeover gap 4.
- No draw has a worse takeover gap. Added up, the worst gaps go from 144 to 133.
- **The ten fields improve in six draws**, none of their values worse:

| Draw | What improves |
|---|---|
| 3 × 3, 6 blocks | repeated meetings 27 → 20, side spread 3 → 2. 20 is the fewest possible if nobody follows the same bowler twice (`logs/fewer.txt`, solver only) |
| 5 × 3, 12 blocks | repeated meetings 90 → 75, everyone now meets, side spread 5 → 3, position spread 6 → 5 |
| 4 × 4, 7 blocks | repeated meetings 50 → 49 |
| 6 × 4, 8 blocks | repeated meetings 34 → 33 |
| 10 × 5, 12 blocks | repeated meetings 168 → 167 |
| 3 × 5, 7 blocks | side spread 4 → 3 |

**What got worse**, always ranked below something that improved: the takeover total in 16 draws, sharing over the even share in 11, λ₂ in 15, worst walk in 15, longest move in 3, total walk in 21. Stays rise in 10 and quick returns in 5, all inside the build's limits. 6 × 3 at 3 blocks was a one-rule movement and becomes a table.

## Why worst sharing has a floor

Write the number of blocks as B = qM + r. Balanced lanes mean each bowler visits every pair q times, and r of them (the set E) once more. Then for two bowlers a and b:

    sharing = q²M + 2qr + (pairs in both E sets) − (times they meet)

1. **B a multiple of M.** r = 0, so worst sharing is B²/M less the fewest meetings. 12 draws above the even share are settled this way.
2. **Counting** ([`bound.py`](bound.py)). Sharing at most t limits how far two E sets can overlap for each number of meetings. The program asks whether whole numbers of couples can have the right totals: couples, meetings, repeats, overlaps, and Delsarte's inequalities for sets of r pairs out of M. It settles 52 draws, 51 of them whatever the links are.
3. **Three blocks, nobody meeting twice** (part of `bound.py`). With sharing at most 1, any two bowlers who both use pairs p and q must meet on one of them. "Meet on p" passes along a chain of bowlers, and so does "meet on q", so at most two bowlers can use both. That needs M − 1 ≥ 3K, which rules out sharing 1 for three or more bowlers a pair, except 10 × 3.
4. **Complete searches** ([`dfs2.c`](dfs2.c), repeated by [`proofs.sh`](proofs.sh)). Each bowler is a word giving the pair in each block. The search picks words two of which always fit, branching on the place with the fewest spare candidates. It settles 20 draws: 10 whatever the links and gap are, 10 with both no worse than now.
5. **3 × 3 at 4 blocks** needs the follows, stays and quick returns as well (`exact.py three`).

All of these take lane balance and the most, fewest and repeated meetings as in the draw.

## Method for the draws

- [`fast.c`](fast.c) is 41-takeovers' annealer with one new setting, `FOC`. Only what breaks a limit counts: the ten fields, links, takeover gap, and worst sharing one below the present draw. Takeover totals barely count. The older version spent most of its effort on those totals.
- [`share.py`](share.py) finds groups and lanes first, then the bowling order. [`sym.py`](sym.py) tries draws that a turn of the pairs maps to themselves, which gave the four-block draws.
- [`fewer.py`](fewer.py) (solver) gave 3 × 3 at 6 blocks.
- [`polish.py`](polish.py) finds the exact best block order, then shortens the walk with everything above it held.

## Checks

- [`check.py`](check.py) imports nothing from the library or the searches. It reproduces the stored numbers of all 352 published draws. All 48 new draws rank strictly higher, with no ten-field value worse and moves inside the limits (`logs/check.txt`).
- `build_schemes.py` on a full copy of `qualifying/`: all 48 picked, no other draw changed. `verify.py` found 0 mismatches in 384 and `check_walk.py` passed (`logs/adopt.txt`). The copy is deleted.
- `dfs.c`, with a different branching order, repeats 17 of the 20 complete searches. It shares its word tables with `dfs2.c`, so it isn't fully independent. 6 × 4 at 4 blocks, 7 × 3 at 5 and 4 × 3 at 6 were run with `dfs2.c` only. A solver model written separately ([`exact.py`](exact.py)) agrees on the ten that hold whatever the links and gap are: nine directly, and 7 × 5 at 4 through [`allsets.py`](allsets.py).
- `dfs2.c` also confirms eight of the counting results (`logs/dfs_vs_bound.txt`).
- Controls: the published draw always fits its own counting model, and `dfs2.c` finds 11 of 13 cases known to have a draw. The other two (7 × 3 and 7 × 4 at 4 blocks, sharing 3) hit the 300-second limit.

**Runs cut off by another agent (18:53–19:41).** Four annealing calls were killed and rerun automatically, and one sweep crashed; its remaining draws were searched again later. No proof depends on them: every complete search was rerun after 20:13, and each reached its own end with exit code 0 (`logs/proofs.txt`).

## Tried without success

- 6 × 4 at 10 and 11 blocks and 6 × 5 at 10: groups and lanes with sharing one lower exist, but the bowling order always broke a follow, side or position limit, by one to four.
- 4 × 4 and 4 × 5 at 6 blocks and 4 × 5 at 10 stay 2 above both the even share and the bound. No search got lower.
- 3 × 4 at 11 blocks: sharing 38 and gap 3 exist, but at least 25 follow, side or position faults remain.
- 8 × 4, 8 × 5, 9 × 3 and 9 × 5 at 4 blocks: complete searches for sharing 2 stopped at 40 seconds, undecided.

## What is left

- 24 draws are 2 above the even share. Three are proved best (3 × 3 at 5, 3 × 5 at 9, 4 × 5 at 12) and seven are two above their bound. Four were left alone: three nested draws and 8 × 4 at 6 blocks.
- 4 × 3 at 9 blocks may have fewer repeats than 44, the way 3 × 3 at 6 did. The solver was undecided on 40 after 25 seconds.

## To use these

Copy `links/*.json` over `qualifying/results/links/`, then run `build_schemes.py` and `verify.py`. `build.sh` rebuilds the programs. To repeat the check: `uv run -q --with numpy python check.py`.
