# Subgroups in qualifying draws · 20 December 2026

The aim (Chris, 20 December): each squad should be comparable on its own, with no separate subgroups. Every bowler should be about equally likely to have met any other, directly or through someone else, before places are decided. The ten fields only limit repetition: nobody meets, follows or bowls a pair too often. None of them rewards spread, and walking (scored last) prefers local, clustered draws.

## Survey of the published draws ([`survey.py`](survey.py))

- **Two separate events** (two groups that never meet, each on its own half of the centre): 10×2 for 2 blocks, 8×3 for 4 blocks, 10×4 for 3 blocks.
- **Two groups that never meet but share the lanes:** 10×4 for 4 blocks, 6×2 for 3 blocks, and 2-per-pair draws of 2 blocks on 4–9 pairs.
- **31 draws** have two pairs that no bowler bowls on both.

## Measures tried ([`connect.py`](connect.py))

| Measure | Meaning |
|---|---|
| groups | separate groups in the meeting graph (1 = none) |
| pair links | for every two pairs, how many bowlers bowl on both |
| far | couples who neither met nor met a common bowler |
| λ₂ | algebraic connectivity of the meeting graph: 0 when split, higher means harder to cut into subgroups |

## Test: 10 pairs of 4, 3 blocks ([`compare.py`](compare.py))

All three new draws keep the published ten fields exactly: no repeat meeting or follow, and sides and positions balanced.

| Draw | Groups | Pair links | Far | λ₂ | Worst walk | Longest move | Total walk | Takeover gap (max, sum) | Sharing (max, over) |
|---|---|---|---|---|---|---|---|---|---|
| Published | 2 | 0–6 | 400 + split | 0 | 5 | 4 | 160 | 2, 200 | 2, 180 |
| Every two pairs linked at least once (`m10k4b3_link1.json`) | 1 | 1–6 | 100 | 2.71 | 9 | 5 | 180 | 2, 336 | 3, 101 |
| Every two pairs linked 2–3 times (`m10k4b3_connected.json`) | 1 | 2–3 | 71 | 4.02 | 9 | 7 | 234 | 2, 378 | 3, 70 |
| The same, polished for far (`m10k4b3_far.json`) | 1 | 2–3 | 58 | 4.05 | 11 | 8 | 246 | 2, 378 | 3, 67 |

Findings:
- **Removing the split costs nothing on the ten fields.**
- **Linking every two pairs directly forces someone to walk the length of the centre.** Some bowler must bowl on both pair 1 and pair 10. With one link per pair couple, CP-SAT proves worst walk + longest move ≥ 14 (published: 9). Even pair links (2–3) cost more again.
- **Far = 0 (everyone within two steps) wasn't reached.** It isn't ruled out by counting: each bowler reaches up to 9 + 54 others in two steps, and there are only 39.
- **Sharing's worst couple rises from 2 to 3** in all three versions, though the total over the even share falls.

## Library rebuild (20–21 December)

Decided 20 December: links rank above walking, and walking is the lowest priority. λ₂ ranks after takeovers and sharing. In a first build with λ₂ inside the links key, 21 already-connected draws switched for tiny λ₂ gains, at up to five more on the worst takeover gap.

- [`library_links.json`](library_links.json) holds the survey before the rebuild ([`score_library.py`](score_library.py)).
- [`relink.py`](relink.py) re-laid the 31 split or unlinked draws, three at a time, for 10 minutes each ([`relink.log`](relink.log), order in `relink_order.txt`). 28 improved. 4×2 at 2 blocks was solved by an exhaustive search over block 2.
- 6×4 at 3 blocks and 8×4 at 4 didn't improve with bowler swaps or group swaps. An exhaustive relabelling shows 6×4's published groups must leave one couple of pairs unlinked. Both now use draws already on file that link every two pairs.
- Result: 51 draws changed. No draw of two or more blocks splits into groups. Unlinked couples of pairs fell from 246 to 98, all in nine 2-block draws that can't link every two pairs by counting. Totals before and after are in [`qualifying/archive/README.md`](../../qualifying/archive/README.md).
