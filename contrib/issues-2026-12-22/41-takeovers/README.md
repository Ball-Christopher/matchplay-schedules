# Taking over a pair: qualifying draws from five blocks up · 22 December 2026

**167 of the 249 draws tried have a better draw, and one of the three six-block questions is solved.**
The new draws are in [`links/`](links/), in the `results/links` format. [`table.md`](table.md) has old and new for all 167, field by field. Nothing in the library was changed, and draws of two to four blocks were left alone.

- **Four pairs of four, six blocks: a worst gap of 3 exists** (was 4), and it also removes the draw's last repeated follow.
- **Six pairs: a gap of 2 not found.** The closest has 18 repeated meetings, one more than the published 17, so it can't be used. The takeover total falls from 258 to 254 at gap 3.
- **Eight pairs: a gap of 1 is impossible for any draw with a symmetry.** Draws with no symmetry are open.
- **Ten pairs: a gap of 1 not found.** Many symmetries are ruled out, not all.

## All draws of two or more blocks

| Worst takeover gap | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| Draws before | 3 | 91 | 74 | 81 | 51 | 39 | 12 | 1 |
| Draws after | 4 | 105 | 92 | 72 | 51 | 25 | 3 | 0 |

The three left at 6 are 8 × 5 at 12 blocks, 9 × 5 at 12, and 8 × 4 at 11 (one of the seven nested draws, which were not touched).
The worst of the old ones, 4 × 5 at 12 blocks, goes from 7 to 5. 4 × 5 at 10 goes from 6 to 3.

Over the 167 draws:

| Measure, added up | Old | New |
|---|---|---|
| Worst takeover gap | 578 | 470 |
| Takeover total | 60,179 | 54,255 |
| Worst sharing | 2,466 | 2,425 |
| Sharing over the even share | 4,601 | 3,443 |
| Fewest bowlers linking two pairs | 3,030 | 3,082 |
| Link spread | 146 | 31 |
| Worst walk | 3,615 | 3,578 |
| Total walk | 74,886 | 75,340 |

First field to improve: the ten fields in 8 draws, links in 32, worst gap in 64, worst sharing in 6, takeover total in 47, λ₂ in 1, walking in 9.

**The ten fields improve in eight draws** and are the same in the rest:

| Draw | What improves |
|---|---|
| 5 × 5, 5 blocks | repeated meetings 89 → 80 |
| 10 × 5, 9 blocks | repeated meetings 82 → 80 |
| 4 × 4, 5 and 6 blocks | nobody follows the same person twice either way round (1 → 0; most 2 → 1) |
| 3 × 5, 11 blocks | repeated follows either way 61 → 60, side spread 4 → 3, position spread 6 → 4 |
| 5 × 3, 12 blocks | side spread 12 → 5, position spread 12 → 6 |
| 4 × 4, 12 blocks | side spread 7 → 5, position spread 8 → 6 |
| 5 × 4, 12 blocks | position spread 6 → 5 |

## What got worse

Each is ranked below something that improved.

- **The worst takeover gap rises in five draws, because links rank above it:** 8 × 3, 9 × 3 and 10 × 3 at 6 blocks and 10 × 3 at 8 (1 → 2), and 8 × 4 at 6 blocks (2 → 3). In each, more bowlers link the worst-linked two pairs or the links are more even. 10 × 3 at 6 blocks goes from 6 linking bowlers to 10. **8 × 4 at 6 is the thinnest trade:** 16 → 17 linking bowlers for a gap of 3 and a total of 448 (was 320). Delete `links/M8_K4_B6.json` to keep the old one.
- Worst sharing rises by 1 in six draws, each with a smaller takeover gap.
- The takeover total rises in 25 draws, sharing over the even share in 22, λ₂ falls in 30.
- The worst walk rises in 51 draws and falls in 60. The longest move rises in 8.
- **70 draws have more stays or quick returns than the published draw.** These aren't in the ranking, but `build_schemes.py` limits them to what the best-walking candidate has. All 167 are inside that limit (`gate.json`, made by `gate.py`).

## Six blocks, four bowlers a pair

| Pairs | Links old → new (fewest, spread) | Gap, total old → new | The question |
|---|---|---|---|
| 4 | all linked | 4, 114 → **3, 110** | 3: **yes** |
| 6 | all linked | 3, 258 → 3, **254** | 2: open; reached with 18 repeats, not 17 |
| 8 | 16, 2 → **17, 1** | 2, 320 → 3, 448 | 1: no draw with a symmetry; otherwise open |
| 9 | 13, 6 → **15, 0** | 4, 628 → **2, 558** | |
| 10 | 10, 7 → **13, 1** | 5, 832 → **2, 570** | 1: open |

**Four pairs.** The draw has 8 stays and 5 quick returns (was 7 and 5), inside the build's limits of 13 and 7. The earlier proof that a gap of 2 is impossible allowed only 7 stays and 5 quick returns. With freer movement a gap of 2 is not ruled out; 1.6 billion moves (`six2.c`) got within one repeat of it.

**Six pairs.** With no limit on repeats a gap of 2 is easy: 20 runs out of 20, with 48–59 repeats. At a limit of 17, roughly 20 billion moves (logs not kept) reached 18 repeats several times and never 17. That draw is in [`near_miss_6x4.txt`](near_miss_6x4.txt), one word per bowler giving the pair in each block. Complete searches rule out symmetries that turn the pairs in threes, fours or sixes (with or without running the blocks backwards), and two order-four groups. Symmetries of order two were started and not finished.

**Eight pairs.** A symmetry here renames the pairs, with or without running the blocks backwards, and maps the draw to itself. Any symmetry has a power of prime order.
- Order 3, 5 or 7 can't happen. Nobody could be fixed (that needs six fixed pairs), and 32 is not a multiple of 3, 5 or 7.
- Order 2 leaves nine cases, by how many couples of pairs swap and whether time reverses. `symex.c` completed all nine and found no draw; bowlers fixed by a reversal are included.

A full search without symmetry is estimated at 2.4 × 10¹² nodes, from 200,000 random descents. None of those descents got past 12 of the 32 bowlers, so a gap of 1 looks unlikely.

**Ten pairs.** Completed with no draw: turns of ten, of five and of four, three swaps, and the order 10 and 20 groups in `exact.log`. The remaining order-two cases are estimated at 10⁹ to 10¹⁰ nodes or more each and were not finished.

**Nine pairs.** The gap-1 draw from 15 December links its worst two pairs with only 12 bowlers. All 42 gap-1 draws found with a three- or nine-fold turn have the same links (12, spread 6), so the new one with links 15, 0 ranks higher at gap 2.

## Method

1. **Block order, exactly** (`order.c`). Each couple's takeovers between every two blocks are worked out once as bytes, so an order is a sum of rows. A depth-first search carries, for every couple, the smallest gap it can still end on. Even 12 blocks takes about 21 million nodes, a few seconds. This alone improved 73 draws that the first annealing had left, for example 7 → 5 for 4 × 5 at 12 blocks.
2. **Whole draws** (`fast.c`). Annealing in which a swap of two bowlers is scored with byte-vector sums before anything is changed. It tries 1.4–5 million swaps a second, against 0.2–0.6 million for the first version (`sa.c`).
3. **Turned draws** (`fast.c` mode 4). Bowlers fall into orbits that a turn of the pairs carries round, and one orbit moves at a time: about 4 million tries a second, against 80,000 in `sa.c`. This gave most of the gains where nobody meets twice, and the better links.
4. **Groups first, bowling order after** (`two.py`), where couples meet more than once.
5. **Last pass** (`polish.py`): exact order again, then λ₂ and walking with everything above held.

**No block order improves any of the 249 final draws** on worst gap and total, within the stay and quick-return limits. All 249 searches completed (`order_final.log`).
For the six draws tried with `relay.c`, no other balanced way of laying the same groups on the pairs was found either, and that search was complete for two of them. More progress there needs new groups.

`how.json` says which step produced each draw.

## Checks

- [`check.py`](check.py) shares no code with the library or the searches. It plays out 12 frames of every block to read off the follows and recounts everything. It reproduces the stored numbers for the old draws, and confirms each new draw ranks strictly higher, has no ten-field value worse, has one group and no unlinked pairs, and is inside the movement limits. Output: `check.log`.
- `qualifying/verify.py` on a copy of the library with the new draws and `check.py`'s numbers: 384 checked, 0 mismatches.
- `build_schemes.py` on a full copy of `qualifying/` with these files in `results/links`: it picks all 167, changes no other draw, and `verify.py` passes.
- `order.c` agrees with scoring every order through `model.py` on three draws (`reorder.py --brute`). `fast.c` mode 64 compares its running totals with a full recount.
- `symex.c` finds the known gap-1 draw for nine pairs, and six-pair draws when the repeat limit is loosened.

## Tried without success

- Turned draws where couples meet more than once: only five gains, since the repeat count seldom fits the symmetry.
- Annealing for a gap of 1 on eight and ten pairs: far off. It also fails on nine pairs, where a draw exists, so its failure proves nothing.

## What is left

- Six pairs at gap 2 with 17 repeats: one repeat short.
- Eight pairs at gap 1 with no symmetry: a complete search looks possible with more symmetry breaking and pruning.
- 82 draws did not improve. Longer runs of `sweep2.py` and `two.py` may still help the ones with 9 to 12 blocks, as each start had only 6–16 seconds.

## To use these

Copy `links/*.json` over `qualifying/results/links/`, then run `build_schemes.py` and `verify.py`. To rebuild the programs: `./build.sh`. To repeat the check: `uv run -q --with numpy python check.py`.
