# Archived qualifying library, 20 December 2026

`schemes-2026-12-20.json` is the library as it stood before links were scored. The current `../schemes.json` replaced it on 20 December.

## What changed

Each squad should be comparable on its own. Ten draws split into groups who never met, and three of those were really two separate events on the two halves of the centre. After the ten fields, draws now compare on:
1. separate groups, then couples of pairs no bowler bowls on both, then the fewest and the spread of bowlers linking two pairs;
2. takeovers and sharing;
3. algebraic connectivity;
4. walking, the lowest priority.

51 draws changed, with every one of the ten fields, stays and quick returns the same. 31 were re-laid (`contrib/qualifying-subgroups-2026-12-20/relink.py`, or an exhaustive search for 4×2 at 2 blocks). The rest switched to draws already on file. Takeovers, sharing and walking got worse in some changed draws, as links now come first. The seven nested draws are unchanged. On 21 December 8×3 at 4 blocks was replaced again by a [better draw](../../contrib/open-issues-findings-2026-12-21/README.md). The table is from before that.

| over the 352 draws | before | after |
|---|---|---|
| split into separate groups | 10 | 0 |
| with some two pairs unlinked | 31 | 9 |
| unlinked couples of pairs, added up | 246 | 98 |
| takeovers: every couple within 1 | 94 | 86 |
| worst sharing at the even share | 118 | 109 |
| total walking | 121550 | 122276 |
| worst bowler's walk, summed | 5775 | 5915 |

# Earlier: 15 December 2026

`schemes-2026-12-15.json` is the library as it stood before sharing a pair was
scored (takeover balance, with Astra's improvements for three and four per
pair). The current `../schemes.json` replaced it later on 15 December.

## What changed

A couple share a pair once for every earlier block in which one of them bowled
on the pair the other is on now: the two takeover counts added together. The
old library only asked that the two counts be level, so a couple could take
over from each other twice each way. The new library compares takeovers and
sharing together: worst takeover gap, worst sharing, takeover total, sharing
total (see "Sharing a pair" in the main README).

154 of the 352 draws with two or more blocks were re-laid, with every one of
the ten fields, the worst takeover gap, stays and quick returns the same or
better. Nobody's worst sharing went up. The seven nested draws and the 35 draws
from Astra's six-, eight- and ten-block searches are unchanged.

| over the 352 draws | before | after |
|---|---|---|
| worst couple at the even share (best possible) | 79 | 118 |
| worst couple 2 or more above it | 94 | 56 |
| sharing above the even share, added up | 11477 | 9508 |
| takeovers: every couple within 1 | 89 | 94 |
| takeovers: worst couple 5 or more apart | 63 | 49 |
| takeover gaps added up | 98058 | 100006 |
| total walking | 119996 | 121550 |
| worst bowler's walk, summed | 5672 | 5775 |
| longest moves, summed | 1752 | 1846 |
| somebody crosses the whole centre | 285 | 303 |

The short draws on many pairs gain most: with 2 to 4 blocks on 8 to 10 pairs
the worst couple often went from sharing a pair 3 or 4 times to the even share
of 1 or 2. Walking is the cost there: 8 pairs of 3 for 2 blocks walk 68 pairs
instead of 40, and 8 pairs of 2 for 4 blocks 136 instead of 72.

# Archived qualifying library, 14 December 2026

`schemes-2026-12-14.json` is the library as it stood before takeovers were
scored (the low-walking library of 13 December, described in the next section).
The current `../schemes.json` replaced it on 15 December.

## What changed

Bowler *a* takes over from *b* once for every earlier block in which *b*
bowled on the pair *a* is on now. The old library ignored this, so in some
draws one of a couple kept arriving on pairs the other had just left: on 32
bowlers (8 pairs of 4, 6 blocks), bowler 1 took over from bowler 11 four times
and 11 from 1 once. The new library scores the gap between the two counts after
the ten fields and before walking (see "Taking over a pair" in the main README).

289 of the 352 draws with two or more blocks were re-laid: new groups, lane
pairs, block order or bowling order, with every one of the ten fields the same
or better, and nobody staying on a pair or coming straight back to it more
often. In three draws a field improved (M4_K4_B9 and M7_K5_B11: side and position
balance; M7_K5_B12: repeated follows and side and position balance). The seven
nested draws were left alone. One former rule (M3_K5_B5) is now a table; the
rule is still listed beside it.

| over the 352 draws | 13 Dec (archived) | 15 Dec |
|---|---|---|
| every couple within 1 (best possible) | 44 | 82 |
| worst couple 5 or more apart | 160 | 71 |
| largest gap anywhere | 11 | 9 |
| gaps added over all draws | 123032 | 101358 |
| worst bowler's walk, summed | 4813 | 5668 |
| longest moves, summed | 1545 | 1751 |
| total walking (pairs) | 106718 | 119838 |
| someone crosses the whole centre | 222 | 284 |
| proven best on walking | 26 | 14 |

Examples: 25 bowlers on 5 pairs for 12 blocks, worst gap 11 to 4; 40 bowlers on
10 pairs for 6 blocks, 4 to 3 (worst walk 16 to 21 pairs). On 32 bowlers for 6
blocks the groups allow only four lane layouts; every layout and block order
was checked and a worst gap of 3 is the best they give (total gap 448 to 416).

# Archived qualifying library, 13 December 2026

`schemes-2026-12-13.json` is the library as it stood before walking was scored.
The current `../schemes.json` replaced it the same day.

## What is better in the replacement

Lane pairs stand in a line, and bowlers walk between blocks. A move from pair 1
to pair 10 is nine pairs. The old draws ignored this: in every one of the
352 draws with two or more blocks, somebody crossed the full width of the
centre in one move.

The new draws have the same groups of bowlers or new groups, but every one of
the ten score fields is the same or better. In 8 draws a
field improved, through a better choice of bowling order (listed below).
328 of the 352 draws walk less; for the other 24 the search found nothing better
(most have three to five pairs and two to four blocks).

* Longest single move: someone crosses the whole centre in 222 draws, against 352.
* Worst bowler's total walk, summed over the 352 draws: 4813, against 6795 (29% less).
* Longest moves, summed: 1545, against 1936 (20% less).
* Total walking: 106718 pairs, against 123108 (13% less). The average move is 2.22 pairs, against 2.56.
* 26 draws reach the walking lower bound and are proven best on walking (see the scoring section of the main README).

Nobody stays on a pair, or comes straight back to it after one block, more
often than in the old draw. Of the nine draws with two or more blocks that were
movement rules ("move d pairs", wrapping from one end of the centre to the
other), 7 are now tables that walk less; the rule is still listed beside
the table, with its own draw, and scores the same on all ten fields. The other
2 (M3_K3_B2, M3_K5_B5) remain rules: on three pairs no table walked less.

**Dropped:** some old draws were the first blocks of a longer draw, although
the README did not say so: 6×3 with 7 blocks was the start of 8 blocks, 9×3
with 10 and 11 blocks the start of 12, and 10×3 with 9 blocks the start of 10.
The new draws are chosen separately and no longer nest. The documented nesting
is kept: 32 bowlers (10, 11 and 12 blocks, with two five-block sessions, two
blocks before any return and the side pattern), 40 bowlers (eleven blocks start
with the ten-block draw) and 50 bowlers (seven blocks are the first seven of
eight). The groups of the documented constructions are unchanged, except the
30-bowler twelve-block draw of 1 December, which has new groups.

Draws whose ten-field score improved: M8_K3_B10 (pos_spread 7 to 1); M8_K3_B11 (side_spread 2 to 1, pos_spread 8 to 1); M9_K3_B10 (side_spread 10 to 1, pos_spread 10 to 1); M9_K3_B11 (side_spread 11 to 1, pos_spread 11 to 1); M9_K3_B12 (side_spread 12 to 0, pos_spread 12 to 0); M7_K4_B8 (side_spread 2 to 0, pos_spread 2 to 0); M8_K4_B9 (side_spread 9 to 1, pos_spread 9 to 1); M10_K4_B12 (side_spread 2 to 0, pos_spread 2 to 0).

## Scheme by scheme

Each cell gives worst bowler's total / longest single move / total walking, in
lane pairs. The bound is the lower bound for each field on its own. "Proven"
means the draw reaches the lower bound on (worst + longest, worst, total), the
order in which draws are compared.

| M×K | B | old | new | bound | proven |
|---|---|---|---|---|---|
| 3×2 | 2 | 2 / 2 / 8 | 2 / 2 / 8 | 2 / 2 / 8 | yes |
| 3×2 | 3 | 3 / 2 / 16 | 3 / 2 / 16 | 3 / 2 / 16 | yes |
| 3×2 | 4 | 5 / 2 / 20 | 4 / 2 / 22 | 4 / 2 / 20 |  |
| 3×2 | 5 | 6 / 2 / 28 | 5 / 2 / 26 | 4 / 2 / 24 |  |
| 3×2 | 6 | 5 / 2 / 26 | 5 / 2 / 26 | 4 / 1 / 20 |  |
| 3×2 | 7 | 7 / 2 / 36 | 6 / 2 / 32 | 5 / 2 / 30 |  |
| 3×2 | 8 | 10 / 2 / 46 | 7 / 2 / 38 | 7 / 2 / 38 | yes |
| 3×2 | 9 | 11 / 2 / 56 | 9 / 2 / 50 | 8 / 2 / 46 |  |
| 3×2 | 10 | 11 / 2 / 52 | 8 / 2 / 42 | 7 / 2 / 42 |  |
| 3×2 | 11 | 13 / 2 / 60 | 9 / 2 / 48 | 8 / 2 / 48 |  |
| 3×2 | 12 | 14 / 2 / 68 | 11 / 2 / 62 | 10 / 2 / 58 |  |
| 4×2 | 2 | 3 / 3 / 14 | 2 / 2 / 12 | 2 / 2 / 12 | yes |
| 4×2 | 3 | 5 / 3 / 28 | 4 / 3 / 24 | 3 / 2 / 24 |  |
| 4×2 | 4 | 5 / 3 / 36 | 5 / 3 / 36 | 5 / 2 / 36 |  |
| 4×2 | 5 | 8 / 3 / 48 | 6 / 3 / 44 | 6 / 2 / 42 |  |
| 4×2 | 6 | 10 / 3 / 50 | 5 / 2 / 40 | 5 / 2 / 36 |  |
| 4×2 | 7 | 13 / 3 / 74 | 9 / 2 / 56 | 7 / 2 / 54 |  |
| 4×2 | 8 | 11 / 3 / 76 | 10 / 3 / 70 | 7 / 2 / 54 |  |
| 4×2 | 9 | 13 / 3 / 86 | 9 / 3 / 70 | 7 / 1 / 52 |  |
| 4×2 | 10 | 14 / 3 / 96 | 10 / 2 / 78 | 8 / 1 / 58 |  |
| 4×2 | 11 | 18 / 3 / 114 | 13 / 3 / 92 | 9 / 1 / 68 |  |
| 4×2 | 12 | 17 / 3 / 118 | 14 / 3 / 96 | 10 / 1 / 74 |  |
| 5×2 | 2 | 4 / 4 / 16 | 2 / 2 / 16 | 2 / 2 / 16 | yes |
| 5×2 | 3 | 5 / 4 / 32 | 4 / 2 / 32 | 4 / 2 / 32 | yes |
| 5×2 | 4 | 6 / 4 / 48 | 5 / 2 / 48 | 5 / 2 / 48 | yes |
| 5×2 | 5 | 7 / 4 / 64 | 7 / 2 / 64 | 7 / 2 / 64 | yes |
| 5×2 | 6 | 13 / 4 / 94 | 8 / 2 / 74 | 8 / 2 / 72 |  |
| 5×2 | 7 | 13 / 4 / 96 | 7 / 3 / 64 | 7 / 2 / 64 |  |
| 5×2 | 8 | 16 / 4 / 134 | 11 / 3 / 92 | 9 / 2 / 84 |  |
| 5×2 | 9 | 16 / 4 / 130 | 13 / 4 / 116 | 7 / 1 / 64 |  |
| 5×2 | 10 | 19 / 4 / 156 | 15 / 3 / 136 | 11 / 2 / 102 |  |
| 5×2 | 11 | 20 / 4 / 166 | 15 / 4 / 132 | 10 / 2 / 100 |  |
| 5×2 | 12 | 26 / 4 / 202 | 17 / 4 / 156 | 12 / 2 / 112 |  |
| 6×2 | 2 | 5 / 5 / 26 | 2 / 2 / 16 | 2 / 2 / 16 | yes |
| 6×2 | 3 | 6 / 5 / 52 | 3 / 2 / 32 | 3 / 2 / 32 | yes |
| 6×2 | 4 | 9 / 5 / 64 | 6 / 3 / 60 | 4 / 2 / 48 |  |
| 6×2 | 5 | 14 / 5 / 112 | 7 / 3 / 80 | 6 / 2 / 64 |  |
| 6×2 | 6 | 17 / 5 / 154 | 11 / 5 / 112 | 7 / 2 / 80 |  |
| 6×2 | 7 | 19 / 5 / 170 | 11 / 3 / 116 | 8 / 2 / 94 |  |
| 6×2 | 8 | 19 / 5 / 198 | 11 / 4 / 122 | 9 / 2 / 100 |  |
| 6×2 | 9 | 23 / 5 / 208 | 12 / 4 / 132 | 9 / 2 / 104 |  |
| 6×2 | 10 | 26 / 5 / 222 | 16 / 3 / 166 | 10 / 2 / 118 |  |
| 6×2 | 11 | 29 / 5 / 286 | 22 / 5 / 242 | 13 / 2 / 154 |  |
| 6×2 | 12 | 31 / 5 / 280 | 21 / 4 / 226 | 12 / 2 / 134 |  |
| 7×2 | 2 | 6 / 6 / 24 | 2 / 2 / 20 | 2 / 2 / 20 | yes |
| 7×2 | 3 | 7 / 6 / 48 | 3 / 2 / 40 | 3 / 2 / 40 | yes |
| 7×2 | 4 | 8 / 6 / 72 | 6 / 2 / 72 | 5 / 2 / 60 |  |
| 7×2 | 5 | 9 / 6 / 96 | 7 / 2 / 96 | 6 / 2 / 80 |  |
| 7×2 | 6 | 10 / 6 / 120 | 9 / 2 / 120 | 8 / 2 / 100 |  |
| 7×2 | 7 | 11 / 6 / 144 | 11 / 2 / 144 | 9 / 2 / 120 |  |
| 7×2 | 8 | 21 / 6 / 208 | 12 / 3 / 156 | 9 / 2 / 124 |  |
| 7×2 | 9 | 25 / 6 / 276 | 14 / 3 / 168 | 11 / 2 / 144 |  |
| 7×2 | 10 | 31 / 6 / 328 | 16 / 3 / 190 | 12 / 2 / 164 |  |
| 7×2 | 11 | 30 / 6 / 342 | 18 / 5 / 226 | 12 / 2 / 160 |  |
| 7×2 | 12 | 29 / 6 / 358 | 22 / 5 / 262 | 12 / 2 / 168 |  |
| 8×2 | 2 | 7 / 7 / 38 | 2 / 2 / 22 | 2 / 2 / 22 | yes |
| 8×2 | 3 | 8 / 7 / 76 | 3 / 2 / 44 | 3 / 2 / 44 | yes |
| 8×2 | 4 | 10 / 7 / 114 | 5 / 3 / 72 | 5 / 2 / 66 |  |
| 8×2 | 5 | 16 / 7 / 190 | 8 / 3 / 108 | 6 / 2 / 88 |  |
| 8×2 | 6 | 21 / 7 / 220 | 9 / 3 / 140 | 7 / 2 / 110 |  |
| 8×2 | 7 | 23 / 7 / 260 | 12 / 3 / 168 | 9 / 2 / 132 |  |
| 8×2 | 8 | 28 / 7 / 336 | 19 / 6 / 266 | 10 / 2 / 154 |  |
| 8×2 | 9 | 34 / 7 / 404 | 16 / 3 / 216 | 11 / 2 / 168 |  |
| 8×2 | 10 | 38 / 7 / 408 | 15 / 5 / 212 | 11 / 2 / 170 |  |
| 8×2 | 11 | 43 / 7 / 482 | 19 / 5 / 264 | 14 / 2 / 212 |  |
| 8×2 | 12 | 41 / 7 / 500 | 19 / 5 / 286 | 13 / 2 / 202 |  |
| 9×2 | 2 | 8 / 8 / 32 | 2 / 2 / 24 | 2 / 2 / 24 | yes |
| 9×2 | 3 | 9 / 8 / 64 | 3 / 2 / 48 | 3 / 2 / 48 | yes |
| 9×2 | 4 | 10 / 8 / 96 | 5 / 3 / 84 | 4 / 2 / 72 |  |
| 9×2 | 5 | 11 / 8 / 128 | 8 / 2 / 128 | 6 / 2 / 96 |  |
| 9×2 | 6 | 12 / 8 / 160 | 9 / 2 / 160 | 7 / 2 / 120 |  |
| 9×2 | 7 | 13 / 8 / 192 | 11 / 2 / 192 | 8 / 2 / 144 |  |
| 9×2 | 8 | 14 / 8 / 224 | 13 / 2 / 224 | 10 / 2 / 168 |  |
| 9×2 | 9 | 15 / 8 / 256 | 15 / 2 / 256 | 11 / 2 / 192 |  |
| 9×2 | 10 | 37 / 8 / 504 | 16 / 5 / 264 | 11 / 2 / 192 |  |
| 9×2 | 11 | 42 / 8 / 586 | 16 / 5 / 264 | 12 / 2 / 200 |  |
| 9×2 | 12 | 46 / 8 / 608 | 19 / 7 / 296 | 13 / 2 / 220 |  |
| 10×2 | 2 | 9 / 9 / 50 | 2 / 2 / 26 | 2 / 2 / 26 | yes |
| 10×2 | 3 | 10 / 9 / 100 | 3 / 2 / 52 | 3 / 2 / 52 | yes |
| 10×2 | 4 | 12 / 9 / 150 | 5 / 2 / 96 | 4 / 2 / 78 |  |
| 10×2 | 5 | 14 / 9 / 200 | 7 / 2 / 128 | 6 / 2 / 104 |  |
| 10×2 | 6 | 28 / 9 / 364 | 10 / 3 / 176 | 7 / 2 / 130 |  |
| 10×2 | 7 | 29 / 9 / 358 | 12 / 3 / 216 | 8 / 2 / 156 |  |
| 10×2 | 8 | 33 / 9 / 506 | 16 / 4 / 264 | 10 / 2 / 182 |  |
| 10×2 | 9 | 45 / 9 / 592 | 17 / 6 / 312 | 11 / 2 / 208 |  |
| 10×2 | 10 | 47 / 9 / 698 | 29 / 9 / 508 | 12 / 2 / 234 |  |
| 10×2 | 11 | 51 / 9 / 696 | 20 / 8 / 356 | 12 / 2 / 232 |  |
| 10×2 | 12 | 49 / 9 / 752 | 22 / 4 / 386 | 13 / 2 / 242 |  |
| 3×3 | 2 | 2 / 2 / 12 | 2 / 2 / 12 | 2 / 2 / 12 | yes |
| 3×3 | 3 | 3 / 2 / 24 | 3 / 2 / 24 | 3 / 2 / 24 | yes |
| 3×3 | 4 | 5 / 2 / 32 | 4 / 2 / 32 | 4 / 2 / 32 | yes |
| 3×3 | 5 | 6 / 2 / 40 | 5 / 2 / 36 | 4 / 2 / 32 |  |
| 3×3 | 6 | 6 / 2 / 40 | 6 / 2 / 40 | 4 / 1 / 30 |  |
| 3×3 | 7 | 7 / 2 / 54 | 7 / 2 / 50 | 5 / 2 / 44 |  |
| 3×3 | 8 | 10 / 2 / 60 | 7 / 2 / 56 | 6 / 2 / 50 |  |
| 3×3 | 9 | 11 / 2 / 74 | 8 / 2 / 66 | 7 / 2 / 62 |  |
| 3×3 | 10 | 11 / 2 / 80 | 9 / 2 / 74 | 8 / 2 / 72 |  |
| 3×3 | 11 | 12 / 2 / 76 | 9 / 2 / 72 | 7 / 1 / 60 |  |
| 3×3 | 12 | 12 / 2 / 92 | 11 / 2 / 86 | 9 / 2 / 80 |  |
| 4×3 | 2 | 3 / 3 / 20 | 3 / 3 / 20 | 2 / 3 / 20 |  |
| 4×3 | 3 | 5 / 3 / 40 | 5 / 3 / 40 | 4 / 3 / 40 |  |
| 4×3 | 4 | 6 / 3 / 60 | 6 / 3 / 60 | 5 / 3 / 60 |  |
| 4×3 | 5 | 8 / 3 / 68 | 7 / 3 / 68 | 6 / 3 / 62 |  |
| 4×3 | 6 | 10 / 3 / 82 | 8 / 3 / 78 | 6 / 2 / 66 |  |
| 4×3 | 7 | 11 / 3 / 110 | 10 / 3 / 102 | 7 / 2 / 84 |  |
| 4×3 | 8 | 13 / 3 / 112 | 9 / 3 / 96 | 6 / 1 / 66 |  |
| 4×3 | 9 | 13 / 3 / 134 | 11 / 3 / 120 | 7 / 1 / 80 |  |
| 4×3 | 10 | 16 / 3 / 166 | 13 / 3 / 142 | 8 / 2 / 96 |  |
| 4×3 | 11 | 17 / 3 / 178 | 15 / 3 / 162 | 9 / 1 / 106 |  |
| 4×3 | 12 | 17 / 3 / 170 | 14 / 3 / 144 | 9 / 1 / 104 |  |
| 5×3 | 2 | 4 / 4 / 28 | 3 / 3 / 28 | 2 / 3 / 28 |  |
| 5×3 | 3 | 5 / 4 / 56 | 5 / 4 / 56 | 4 / 3 / 56 |  |
| 5×3 | 4 | 8 / 4 / 84 | 7 / 4 / 86 | 6 / 3 / 84 |  |
| 5×3 | 5 | 10 / 4 / 112 | 9 / 4 / 120 | 8 / 3 / 112 |  |
| 5×3 | 6 | 13 / 4 / 138 | 10 / 4 / 134 | 9 / 3 / 122 |  |
| 5×3 | 7 | 15 / 4 / 164 | 12 / 4 / 154 | 10 / 3 / 142 |  |
| 5×3 | 8 | 17 / 4 / 198 | 13 / 4 / 174 | 9 / 2 / 134 |  |
| 5×3 | 9 | 18 / 4 / 214 | 15 / 4 / 184 | 8 / 2 / 120 |  |
| 5×3 | 10 | 20 / 4 / 244 | 16 / 4 / 214 | 10 / 2 / 136 |  |
| 5×3 | 11 | 25 / 4 / 282 | 18 / 4 / 250 | 11 / 2 / 152 |  |
| 5×3 | 12 | 24 / 4 / 294 | 19 / 4 / 244 | 11 / 2 / 164 |  |
| 6×3 | 2 | 5 / 5 / 44 | 3 / 3 / 34 | 2 / 3 / 34 |  |
| 6×3 | 3 | 8 / 5 / 88 | 5 / 3 / 68 | 4 / 3 / 68 |  |
| 6×3 | 4 | 12 / 5 / 128 | 7 / 4 / 104 | 6 / 3 / 102 |  |
| 6×3 | 5 | 13 / 5 / 176 | 10 / 5 / 154 | 8 / 3 / 136 |  |
| 6×3 | 6 | 15 / 5 / 210 | 13 / 5 / 200 | 10 / 3 / 170 |  |
| 6×3 | 7 | 18 / 5 / 246 | 14 / 5 / 222 | 11 / 3 / 190 |  |
| 6×3 | 8 | 22 / 5 / 280 | 16 / 5 / 242 | 11 / 3 / 194 |  |
| 6×3 | 9 | 25 / 5 / 322 | 17 / 5 / 278 | 11 / 3 / 196 |  |
| 6×3 | 10 | 23 / 5 / 324 | 19 / 5 / 286 | 10 / 2 / 176 |  |
| 6×3 | 11 | 31 / 5 / 414 | 21 / 5 / 332 | 11 / 2 / 186 |  |
| 6×3 | 12 | 33 / 5 / 464 | 27 / 5 / 444 | 13 / 2 / 222 |  |
| 7×3 | 2 | 6 / 6 / 44 | 3 / 3 / 40 | 2 / 3 / 40 |  |
| 7×3 | 3 | 7 / 6 / 88 | 5 / 4 / 80 | 4 / 3 / 80 |  |
| 7×3 | 4 | 9 / 6 / 132 | 7 / 3 / 122 | 6 / 3 / 120 |  |
| 7×3 | 5 | 14 / 6 / 176 | 10 / 4 / 172 | 8 / 3 / 160 |  |
| 7×3 | 6 | 16 / 6 / 220 | 13 / 6 / 248 | 10 / 3 / 200 |  |
| 7×3 | 7 | 18 / 6 / 264 | 15 / 5 / 288 | 12 / 3 / 240 |  |
| 7×3 | 8 | 23 / 6 / 376 | 19 / 6 / 334 | 12 / 3 / 244 |  |
| 7×3 | 9 | 30 / 6 / 398 | 21 / 6 / 356 | 12 / 3 / 248 |  |
| 7×3 | 10 | 29 / 6 / 462 | 23 / 6 / 408 | 14 / 3 / 294 |  |
| 7×3 | 11 | 35 / 6 / 512 | 25 / 6 / 446 | 12 / 2 / 252 |  |
| 7×3 | 12 | 37 / 6 / 574 | 30 / 6 / 516 | 13 / 2 / 262 |  |
| 8×3 | 2 | 7 / 7 / 52 | 3 / 3 / 40 | 2 / 3 / 40 |  |
| 8×3 | 3 | 8 / 7 / 104 | 5 / 3 / 80 | 4 / 3 / 80 |  |
| 8×3 | 4 | 10 / 7 / 156 | 6 / 3 / 120 | 5 / 3 / 120 |  |
| 8×3 | 5 | 21 / 7 / 304 | 9 / 5 / 190 | 7 / 3 / 160 |  |
| 8×3 | 6 | 23 / 7 / 360 | 12 / 5 / 260 | 9 / 3 / 200 |  |
| 8×3 | 7 | 22 / 7 / 432 | 18 / 7 / 372 | 10 / 3 / 240 |  |
| 8×3 | 8 | 21 / 7 / 400 | 17 / 6 / 392 | 12 / 3 / 280 |  |
| 8×3 | 9 | 36 / 7 / 570 | 23 / 7 / 444 | 13 / 3 / 290 |  |
| 8×3 | 10 | 36 / 7 / 648 | 30 / 7 / 554 | 15 / 3 / 350 |  |
| 8×3 | 11 | 36 / 7 / 668 | 28 / 7 / 608 | 16 / 3 / 376 |  |
| 8×3 | 12 | 41 / 7 / 720 | 31 / 7 / 618 | 14 / 2 / 330 |  |
| 9×3 | 2 | 8 / 8 / 68 | 3 / 3 / 46 | 2 / 3 / 46 |  |
| 9×3 | 3 | 9 / 8 / 136 | 5 / 3 / 92 | 4 / 3 / 92 |  |
| 9×3 | 4 | 18 / 8 / 266 | 6 / 3 / 138 | 6 / 3 / 138 | yes |
| 9×3 | 5 | 21 / 8 / 388 | 9 / 4 / 210 | 7 / 3 / 184 |  |
| 9×3 | 6 | 30 / 8 / 430 | 13 / 5 / 284 | 9 / 3 / 230 |  |
| 9×3 | 7 | 27 / 8 / 540 | 16 / 7 / 364 | 11 / 3 / 276 |  |
| 9×3 | 8 | 34 / 8 / 708 | 25 / 8 / 588 | 12 / 3 / 322 |  |
| 9×3 | 9 | 35 / 8 / 816 | 28 / 8 / 672 | 14 / 3 / 368 |  |
| 9×3 | 10 | 38 / 8 / 660 | 27 / 6 / 608 | 16 / 3 / 414 |  |
| 9×3 | 11 | 44 / 8 / 768 | 29 / 7 / 682 | 18 / 3 / 460 |  |
| 9×3 | 12 | 48 / 8 / 876 | 35 / 8 / 800 | 19 / 3 / 506 |  |
| 10×3 | 2 | 9 / 9 / 68 | 3 / 3 / 50 | 2 / 3 / 50 |  |
| 10×3 | 3 | 10 / 9 / 136 | 5 / 3 / 100 | 4 / 3 / 100 |  |
| 10×3 | 4 | 12 / 9 / 204 | 6 / 3 / 152 | 5 / 3 / 150 |  |
| 10×3 | 5 | 14 / 9 / 272 | 9 / 4 / 224 | 7 / 3 / 200 |  |
| 10×3 | 6 | 28 / 9 / 552 | 13 / 4 / 308 | 9 / 3 / 250 |  |
| 10×3 | 7 | 35 / 9 / 642 | 17 / 7 / 418 | 10 / 3 / 300 |  |
| 10×3 | 8 | 35 / 9 / 790 | 23 / 8 / 546 | 12 / 3 / 350 |  |
| 10×3 | 9 | 39 / 9 / 882 | 30 / 9 / 782 | 14 / 3 / 400 |  |
| 10×3 | 10 | 43 / 9 / 992 | 33 / 9 / 870 | 15 / 3 / 450 |  |
| 10×3 | 11 | 45 / 9 / 1020 | 39 / 9 / 978 | 17 / 3 / 500 |  |
| 10×3 | 12 | 54 / 9 / 1224 | 37 / 9 / 948 | 18 / 3 / 516 |  |
| 3×4 | 2 | 2 / 2 / 16 | 2 / 2 / 16 | 2 / 2 / 16 | yes |
| 3×4 | 3 | 3 / 2 / 32 | 3 / 2 / 32 | 3 / 2 / 32 | yes |
| 3×4 | 4 | 5 / 2 / 40 | 5 / 2 / 40 | 3 / 2 / 36 |  |
| 3×4 | 5 | 6 / 2 / 48 | 5 / 2 / 48 | 4 / 2 / 40 |  |
| 3×4 | 6 | 7 / 2 / 72 | 7 / 2 / 72 | 6 / 2 / 68 |  |
| 3×4 | 7 | 9 / 2 / 74 | 7 / 2 / 76 | 6 / 2 / 64 |  |
| 3×4 | 8 | 9 / 2 / 80 | 8 / 2 / 78 | 6 / 2 / 68 |  |
| 3×4 | 9 | 12 / 2 / 104 | 10 / 2 / 96 | 8 / 2 / 92 |  |
| 3×4 | 10 | 11 / 2 / 98 | 9 / 2 / 94 | 7 / 2 / 78 |  |
| 3×4 | 11 | 15 / 2 / 118 | 10 / 2 / 106 | 8 / 2 / 94 |  |
| 3×4 | 12 | 13 / 2 / 132 | 11 / 2 / 122 | 10 / 2 / 114 |  |
| 4×4 | 2 | 3 / 3 / 28 | 3 / 3 / 24 | 2 / 3 / 24 |  |
| 4×4 | 3 | 5 / 3 / 52 | 4 / 3 / 52 | 3 / 3 / 46 |  |
| 4×4 | 4 | 7 / 3 / 84 | 6 / 3 / 76 | 5 / 2 / 66 |  |
| 4×4 | 5 | 9 / 3 / 104 | 7 / 3 / 100 | 6 / 3 / 84 |  |
| 4×4 | 6 | 10 / 3 / 110 | 8 / 3 / 108 | 5 / 2 / 80 |  |
| 4×4 | 7 | 12 / 3 / 136 | 10 / 3 / 130 | 6 / 2 / 92 |  |
| 4×4 | 8 | 13 / 3 / 156 | 11 / 3 / 152 | 7 / 2 / 102 |  |
| 4×4 | 9 | 15 / 3 / 170 | 11 / 3 / 156 | 7 / 1 / 100 |  |
| 4×4 | 10 | 16 / 3 / 182 | 13 / 3 / 176 | 7 / 1 / 110 |  |
| 4×4 | 11 | 17 / 3 / 222 | 15 / 3 / 202 | 9 / 1 / 134 |  |
| 4×4 | 12 | 18 / 3 / 240 | 16 / 3 / 218 | 10 / 1 / 148 |  |
| 5×4 | 2 | 4 / 4 / 40 | 4 / 4 / 40 | 2 / 4 / 40 |  |
| 5×4 | 3 | 5 / 4 / 80 | 5 / 4 / 80 | 4 / 4 / 80 |  |
| 5×4 | 4 | 8 / 4 / 120 | 7 / 4 / 120 | 6 / 4 / 120 |  |
| 5×4 | 5 | 10 / 4 / 160 | 9 / 4 / 160 | 8 / 4 / 160 |  |
| 5×4 | 6 | 12 / 4 / 180 | 10 / 4 / 174 | 8 / 3 / 152 |  |
| 5×4 | 7 | 18 / 4 / 212 | 12 / 4 / 198 | 8 / 3 / 160 |  |
| 5×4 | 8 | 17 / 4 / 238 | 13 / 4 / 244 | 8 / 2 / 152 |  |
| 5×4 | 9 | 18 / 4 / 260 | 15 / 4 / 244 | 8 / 2 / 142 |  |
| 5×4 | 10 | 22 / 4 / 324 | 16 / 4 / 298 | 9 / 2 / 178 |  |
| 5×4 | 11 | 25 / 4 / 386 | 20 / 4 / 382 | 12 / 2 / 230 |  |
| 5×4 | 12 | 24 / 4 / 366 | 19 / 4 / 332 | 11 / 2 / 204 |  |
| 6×4 | 2 | 5 / 5 / 52 | 4 / 4 / 52 | 3 / 4 / 52 |  |
| 6×4 | 3 | 9 / 5 / 108 | 6 / 4 / 104 | 5 / 4 / 104 |  |
| 6×4 | 4 | 12 / 5 / 166 | 8 / 5 / 162 | 7 / 4 / 156 |  |
| 6×4 | 5 | 13 / 5 / 226 | 11 / 5 / 216 | 9 / 4 / 208 |  |
| 6×4 | 6 | 15 / 5 / 272 | 13 / 5 / 266 | 9 / 4 / 210 |  |
| 6×4 | 7 | 17 / 5 / 304 | 15 / 5 / 288 | 9 / 3 / 216 |  |
| 6×4 | 8 | 20 / 5 / 362 | 17 / 5 / 342 | 10 / 3 / 226 |  |
| 6×4 | 9 | 24 / 5 / 408 | 19 / 5 / 364 | 9 / 2 / 210 |  |
| 6×4 | 10 | 27 / 5 / 464 | 20 / 5 / 398 | 10 / 2 / 222 |  |
| 6×4 | 11 | 32 / 5 / 508 | 22 / 5 / 446 | 10 / 2 / 238 |  |
| 6×4 | 12 | 33 / 5 / 592 | 27 / 5 / 572 | 13 / 2 / 302 |  |
| 7×4 | 2 | 6 / 6 / 64 | 4 / 4 / 64 | 3 / 4 / 64 |  |
| 7×4 | 3 | 7 / 6 / 128 | 6 / 4 / 128 | 5 / 4 / 128 |  |
| 7×4 | 4 | 9 / 6 / 192 | 9 / 4 / 200 | 7 / 4 / 192 |  |
| 7×4 | 5 | 14 / 6 / 256 | 11 / 5 / 256 | 10 / 4 / 256 |  |
| 7×4 | 6 | 16 / 6 / 320 | 13 / 6 / 336 | 12 / 4 / 320 |  |
| 7×4 | 7 | 18 / 6 / 384 | 15 / 5 / 384 | 14 / 4 / 384 |  |
| 7×4 | 8 | 22 / 6 / 490 | 20 / 6 / 468 | 15 / 4 / 406 |  |
| 7×4 | 9 | 27 / 6 / 548 | 22 / 6 / 524 | 16 / 4 / 446 |  |
| 7×4 | 10 | 31 / 6 / 620 | 24 / 6 / 560 | 12 / 2 / 322 |  |
| 7×4 | 11 | 32 / 6 / 700 | 26 / 6 / 614 | 12 / 2 / 314 |  |
| 7×4 | 12 | 36 / 6 / 752 | 27 / 6 / 656 | 12 / 2 / 312 |  |
| 8×4 | 2 | 7 / 7 / 76 | 4 / 4 / 72 | 3 / 4 / 72 |  |
| 8×4 | 3 | 10 / 7 / 164 | 6 / 4 / 144 | 5 / 4 / 144 |  |
| 8×4 | 4 | 15 / 7 / 228 | 8 / 5 / 222 | 7 / 4 / 216 |  |
| 8×4 | 5 | 21 / 7 / 402 | 12 / 6 / 306 | 9 / 4 / 288 |  |
| 8×4 | 6 | 23 / 7 / 560 | 16 / 6 / 456 | 12 / 4 / 360 |  |
| 8×4 | 7 | 27 / 7 / 648 | 19 / 7 / 528 | 14 / 4 / 432 |  |
| 8×4 | 8 | 30 / 7 / 776 | 22 / 7 / 616 | 16 / 4 / 504 |  |
| 8×4 | 9 | 33 / 7 / 684 | 22 / 6 / 602 | 18 / 4 / 548 |  |
| 8×4 | 10 | 34 / 7 / 800 | 31 / 7 / 804 | 21 / 4 / 648 |  |
| 8×4 | 11 | 39 / 7 / 900 | 35 / 7 / 894 | 18 / 4 / 560 |  |
| 8×4 | 12 | 45 / 7 / 998 | 37 / 7 / 980 | 17 / 3 / 514 |  |
| 9×4 | 2 | 8 / 8 / 96 | 4 / 4 / 80 | 3 / 4 / 80 |  |
| 9×4 | 3 | 9 / 8 / 192 | 6 / 4 / 160 | 5 / 4 / 160 |  |
| 9×4 | 4 | 17 / 8 / 264 | 8 / 4 / 240 | 7 / 4 / 240 |  |
| 9×4 | 5 | 20 / 8 / 486 | 12 / 6 / 336 | 9 / 4 / 320 |  |
| 9×4 | 6 | 29 / 8 / 596 | 16 / 8 / 466 | 12 / 4 / 400 |  |
| 9×4 | 7 | 30 / 8 / 720 | 23 / 8 / 720 | 14 / 4 / 480 |  |
| 9×4 | 8 | 34 / 8 / 840 | 26 / 8 / 840 | 16 / 4 / 560 |  |
| 9×4 | 9 | 35 / 8 / 960 | 30 / 8 / 960 | 18 / 4 / 640 |  |
| 9×4 | 10 | 41 / 8 / 1080 | 30 / 8 / 940 | 20 / 4 / 688 |  |
| 9×4 | 11 | 42 / 8 / 1102 | 33 / 8 / 1010 | 14 / 3 / 494 |  |
| 9×4 | 12 | 52 / 8 / 1258 | 38 / 8 / 1150 | 15 / 3 / 538 |  |
| 10×4 | 2 | 9 / 9 / 124 | 4 / 4 / 80 | 2 / 4 / 80 |  |
| 10×4 | 3 | 10 / 9 / 200 | 5 / 4 / 160 | 4 / 4 / 160 |  |
| 10×4 | 4 | 12 / 9 / 300 | 7 / 4 / 240 | 6 / 4 / 240 |  |
| 10×4 | 5 | 14 / 9 / 400 | 10 / 4 / 326 | 8 / 4 / 320 |  |
| 10×4 | 6 | 30 / 9 / 766 | 16 / 7 / 510 | 10 / 4 / 400 |  |
| 10×4 | 7 | 35 / 9 / 914 | 22 / 9 / 652 | 12 / 4 / 480 |  |
| 10×4 | 8 | 39 / 9 / 1010 | 24 / 9 / 834 | 14 / 4 / 560 |  |
| 10×4 | 9 | 43 / 9 / 1210 | 29 / 9 / 1006 | 16 / 4 / 640 |  |
| 10×4 | 10 | 47 / 9 / 1290 | 35 / 9 / 1162 | 18 / 4 / 720 |  |
| 10×4 | 11 | 48 / 9 / 1406 | 38 / 9 / 1284 | 19 / 4 / 750 |  |
| 10×4 | 12 | 57 / 9 / 1566 | 41 / 9 / 1358 | 21 / 4 / 832 |  |
| 3×5 | 2 | 2 / 2 / 20 | 2 / 2 / 20 | 2 / 2 / 20 | yes |
| 3×5 | 3 | 3 / 2 / 40 | 3 / 2 / 40 | 3 / 2 / 40 | yes |
| 3×5 | 4 | 4 / 2 / 48 | 4 / 2 / 48 | 3 / 2 / 42 |  |
| 3×5 | 5 | 6 / 2 / 64 | 6 / 2 / 64 | 4 / 2 / 56 |  |
| 3×5 | 6 | 8 / 2 / 80 | 7 / 2 / 80 | 5 / 2 / 70 |  |
| 3×5 | 7 | 9 / 2 / 94 | 7 / 2 / 92 | 6 / 2 / 80 |  |
| 3×5 | 8 | 9 / 2 / 102 | 8 / 2 / 102 | 6 / 2 / 86 |  |
| 3×5 | 9 | 11 / 2 / 118 | 9 / 2 / 108 | 7 / 2 / 96 |  |
| 3×5 | 10 | 13 / 2 / 136 | 10 / 2 / 130 | 8 / 2 / 116 |  |
| 3×5 | 11 | 11 / 2 / 136 | 10 / 2 / 126 | 7 / 2 / 102 |  |
| 3×5 | 12 | 14 / 2 / 158 | 11 / 2 / 150 | 9 / 2 / 132 |  |
| 4×5 | 2 | 3 / 3 / 32 | 3 / 3 / 32 | 2 / 3 / 32 |  |
| 4×5 | 3 | 5 / 3 / 68 | 5 / 3 / 64 | 3 / 3 / 56 |  |
| 4×5 | 4 | 7 / 3 / 102 | 6 / 3 / 100 | 4 / 2 / 80 |  |
| 4×5 | 5 | 9 / 3 / 122 | 8 / 3 / 114 | 5 / 2 / 88 |  |
| 4×5 | 6 | 13 / 3 / 144 | 9 / 3 / 136 | 5 / 2 / 92 |  |
| 4×5 | 7 | 10 / 3 / 158 | 9 / 3 / 158 | 5 / 1 / 96 |  |
| 4×5 | 8 | 12 / 3 / 184 | 11 / 3 / 184 | 6 / 1 / 112 |  |
| 4×5 | 9 | 17 / 3 / 228 | 12 / 3 / 214 | 7 / 1 / 138 |  |
| 4×5 | 10 | 17 / 3 / 236 | 13 / 3 / 218 | 8 / 1 / 144 |  |
| 4×5 | 11 | 19 / 3 / 270 | 15 / 3 / 248 | 9 / 1 / 166 |  |
| 4×5 | 12 | 18 / 3 / 282 | 17 / 3 / 284 | 9 / 1 / 180 |  |
| 5×5 | 2 | 4 / 4 / 48 | 4 / 4 / 48 | 2 / 4 / 46 |  |
| 5×5 | 3 | 7 / 4 / 102 | 5 / 4 / 94 | 4 / 4 / 86 |  |
| 5×5 | 4 | 10 / 4 / 152 | 7 / 4 / 144 | 5 / 3 / 120 |  |
| 5×5 | 5 | 11 / 4 / 208 | 9 / 4 / 188 | 5 / 2 / 122 |  |
| 5×5 | 6 | 15 / 4 / 244 | 11 / 4 / 226 | 7 / 3 / 170 |  |
| 5×5 | 7 | 15 / 4 / 272 | 13 / 4 / 258 | 8 / 2 / 176 |  |
| 5×5 | 8 | 17 / 4 / 326 | 15 / 4 / 298 | 8 / 2 / 188 |  |
| 5×5 | 9 | 20 / 4 / 328 | 15 / 4 / 326 | 7 / 2 / 168 |  |
| 5×5 | 10 | 23 / 4 / 372 | 17 / 4 / 362 | 8 / 2 / 188 |  |
| 5×5 | 11 | 25 / 4 / 408 | 17 / 4 / 372 | 9 / 2 / 210 |  |
| 5×5 | 12 | 29 / 4 / 448 | 19 / 4 / 402 | 10 / 2 / 240 |  |
| 6×5 | 2 | 5 / 5 / 70 | 5 / 5 / 70 | 3 / 5 / 70 |  |
| 6×5 | 3 | 8 / 5 / 140 | 7 / 5 / 140 | 5 / 5 / 140 |  |
| 6×5 | 4 | 13 / 5 / 204 | 9 / 5 / 204 | 7 / 5 / 192 |  |
| 6×5 | 5 | 15 / 5 / 278 | 11 / 5 / 268 | 8 / 4 / 224 |  |
| 6×5 | 6 | 15 / 5 / 360 | 14 / 5 / 328 | 9 / 3 / 260 |  |
| 6×5 | 7 | 19 / 5 / 402 | 15 / 5 / 378 | 9 / 3 / 266 |  |
| 6×5 | 8 | 22 / 5 / 464 | 17 / 5 / 416 | 9 / 2 / 262 |  |
| 6×5 | 9 | 27 / 5 / 506 | 19 / 5 / 464 | 9 / 2 / 260 |  |
| 6×5 | 10 | 27 / 5 / 564 | 21 / 5 / 524 | 10 / 2 / 272 |  |
| 6×5 | 11 | 29 / 5 / 638 | 22 / 5 / 562 | 10 / 2 / 290 |  |
| 6×5 | 12 | 29 / 5 / 674 | 25 / 5 / 614 | 11 / 2 / 306 |  |
| 7×5 | 2 | 6 / 6 / 88 | 5 / 5 / 88 | 3 / 5 / 88 |  |
| 7×5 | 3 | 7 / 6 / 176 | 7 / 5 / 176 | 6 / 5 / 176 |  |
| 7×5 | 4 | 11 / 6 / 264 | 10 / 6 / 268 | 8 / 5 / 264 |  |
| 7×5 | 5 | 14 / 6 / 352 | 13 / 6 / 368 | 11 / 5 / 352 |  |
| 7×5 | 6 | 18 / 6 / 440 | 15 / 6 / 460 | 13 / 5 / 440 |  |
| 7×5 | 7 | 21 / 6 / 528 | 18 / 6 / 548 | 16 / 5 / 528 |  |
| 7×5 | 8 | 23 / 6 / 600 | 20 / 6 / 608 | 15 / 4 / 516 |  |
| 7×5 | 9 | 27 / 6 / 670 | 21 / 6 / 656 | 14 / 4 / 472 |  |
| 7×5 | 10 | 33 / 6 / 802 | 25 / 6 / 714 | 11 / 2 / 372 |  |
| 7×5 | 11 | 35 / 6 / 880 | 28 / 6 / 924 | 12 / 2 / 416 |  |
| 7×5 | 12 | 38 / 6 / 968 | 31 / 6 / 1020 | 13 / 2 / 440 |  |
| 8×5 | 2 | 7 / 7 / 106 | 5 / 5 / 104 | 3 / 5 / 104 |  |
| 8×5 | 3 | 13 / 7 / 216 | 7 / 5 / 208 | 6 / 5 / 208 |  |
| 8×5 | 4 | 17 / 7 / 342 | 10 / 6 / 316 | 8 / 5 / 312 |  |
| 8×5 | 5 | 17 / 7 / 496 | 13 / 5 / 416 | 11 / 5 / 416 |  |
| 8×5 | 6 | 23 / 7 / 632 | 16 / 7 / 536 | 13 / 5 / 520 |  |
| 8×5 | 7 | 27 / 7 / 736 | 19 / 7 / 656 | 16 / 5 / 624 |  |
| 8×5 | 8 | 30 / 7 / 872 | 22 / 7 / 744 | 19 / 5 / 728 |  |
| 8×5 | 9 | 32 / 7 / 956 | 26 / 7 / 850 | 12 / 3 / 460 |  |
| 8×5 | 10 | 35 / 7 / 1046 | 28 / 7 / 942 | 13 / 3 / 502 |  |
| 8×5 | 11 | 40 / 7 / 1148 | 29 / 7 / 1004 | 13 / 2 / 488 |  |
| 8×5 | 12 | 44 / 7 / 1248 | 34 / 7 / 1110 | 13 / 2 / 492 |  |
| 9×5 | 2 | 8 / 8 / 124 | 5 / 5 / 120 | 3 / 5 / 120 |  |
| 9×5 | 3 | 9 / 8 / 248 | 7 / 5 / 240 | 6 / 5 / 240 |  |
| 9×5 | 4 | 19 / 8 / 384 | 10 / 7 / 360 | 8 / 5 / 360 |  |
| 9×5 | 5 | 25 / 8 / 544 | 15 / 7 / 512 | 11 / 5 / 480 |  |
| 9×5 | 6 | 27 / 8 / 684 | 19 / 8 / 744 | 14 / 5 / 600 |  |
| 9×5 | 7 | 30 / 8 / 840 | 24 / 8 / 864 | 16 / 5 / 720 |  |
| 9×5 | 8 | 34 / 8 / 972 | 27 / 8 / 1044 | 19 / 5 / 840 |  |
| 9×5 | 9 | 35 / 8 / 1104 | 31 / 8 / 1188 | 22 / 5 / 960 |  |
| 9×5 | 10 | 38 / 8 / 1346 | 32 / 8 / 1192 | 14 / 3 / 596 |  |
| 9×5 | 11 | 45 / 8 / 1494 | 36 / 8 / 1326 | 15 / 3 / 638 |  |
| 9×5 | 12 | 53 / 8 / 1608 | 40 / 8 / 1442 | 15 / 2 / 656 |  |
| 10×5 | 2 | 9 / 9 / 142 | 5 / 5 / 130 | 3 / 5 / 130 |  |
| 10×5 | 3 | 12 / 9 / 284 | 7 / 6 / 260 | 6 / 5 / 260 |  |
| 10×5 | 4 | 24 / 9 / 426 | 10 / 5 / 402 | 8 / 5 / 390 |  |
| 10×5 | 5 | 21 / 9 / 688 | 14 / 8 / 544 | 11 / 5 / 520 |  |
| 10×5 | 6 | 32 / 9 / 892 | 22 / 9 / 838 | 13 / 5 / 650 |  |
| 10×5 | 7 | 35 / 9 / 1150 | 23 / 9 / 978 | 16 / 5 / 780 |  |
| 10×5 | 8 | 38 / 9 / 1356 | 30 / 9 / 1164 | 19 / 5 / 910 |  |
| 10×5 | 9 | 42 / 9 / 1500 | 32 / 9 / 1328 | 14 / 3 / 658 |  |
| 10×5 | 10 | 46 / 9 / 1652 | 36 / 9 / 1492 | 14 / 3 / 672 |  |
| 10×5 | 11 | 48 / 9 / 1792 | 39 / 9 / 1612 | 15 / 3 / 724 |  |
| 10×5 | 12 | 56 / 9 / 1928 | 42 / 9 / 1730 | 15 / 2 / 738 |  |

On 22 December 2026, 3×4 at 10 blocks was replaced by a draw with no repeated follow ([method](../../contrib/issues-2026-12-22/39-qual-12x10/README.md)).

The same day, 24 draws at two to four blocks were replaced by ones with better takeovers, sharing, connectivity or walking ([field by field](../../contrib/issues-2026-12-22/44-links/README.md)).

Later on 22 December 2026, 166 draws at five to twelve blocks were replaced by ones with better links, takeovers or sharing ([field by field](../../contrib/issues-2026-12-22/41-takeovers/table.md)). `schemes-2026-12-22.json` is the library just before that. The 8×4 draw at 6 blocks stays the recommended one, and the new one is offered beside it (`options.json`): one more linking bowler costs a worst gap of 3 instead of 2 and a takeover total of 448 instead of 320.
