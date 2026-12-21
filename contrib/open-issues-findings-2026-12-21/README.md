# Findings on the open issues · 21 December 2026

From a folder of findings another model wrote from OPEN_ISSUES.md alone, without the repository. This keeps what was new and held up. The repeat-meeting bound below is a sharper version made here.

## A better 8×3 draw for 4 blocks

[`qual_8x3_b4_sh3.json`](qual_8x3_b4_sh3.json) is the draw as received, built from a rotation of the eight pairs. Its groups and pairs are used as they are. The bowling order on each pair was rearranged, because positions and sides weren't balanced. It matches the previous draw on all ten fields and ranks above it on links.

| | Previous | New |
|---|---|---|
| Bowlers linking two pairs, fewest–most | 4–6 | 5–6 |
| Takeover gap, worst / total | 3 / 224 | 2 / 200 |
| Sharing, worst / over the even share | 3 / 27 | 3 / 24 |
| Walking, worst + longest move / total | 22 / 210 | 22 / 224 |

## Fewest repeated meetings when there are few pairs

`model.overlap_repeats`. Take two blocks and one lane pair. Of the K bowlers there in the earlier block, d are back on that pair in the later one, and the other K − d are spread over the other M − 1 pairs. Everyone who lands together meets again: C(d,2) couples, plus the fewest that K − d bowlers on M − 1 pairs can make.

Balanced visits fix the total of d. A bowler with v visits to a pair adds C(v,2). Sharing that total out as cheaply as possible over every pair and every two blocks gives a floor on the sum of C(meetings,2) over couples. That gives a floor on repeats, among draws where no couple meets more often than in the published one.

- The bound rises in 32 draws: 3×3 at 2–5 blocks, and draws with at least as many bowlers per pair as pairs. **25 published draws meet it**, so their repeats are the fewest possible given their (proven) most meetings. 12 more draws are now optimal on all ten fields.
- The other seven are 4×4 at 6 blocks (29, bound 28), 3×5 at 4 (34, 28), 4×5 at 7 and 8 (120, 108 and 160, 144), and 5×5 at 5, 6 and 7 (89, 50; 52, 50; 73, 55).
- **3×4 and 3×5 at 6 blocks are settled on sharing.** Everyone visits each pair twice, so a couple's sharing is 12 less their meetings, against an even share of 11. The couples above it are those who never meet: at least 12 and 15, which the published draws attain. The findings gave at least 3 and 15.
- Checks: no published draw is below the bound. A separate solver model ([`check_repeats.py`](check_repeats.py)) finds one repeat fewer impossible, and the bound itself possible, for 3×3 at 4 and 5 blocks and 3×4 at 4. The other cases rest on the proof.

## Same lane pair two weeks running, 15 and 16 bowlers

When 16 bowlers meet once each in 5 weeks of four foursomes, any foursome from one week and any from another share exactly one bowler. So however lanes are assigned, 4 of the 16 stay on their pair every week. With 15 bowlers (one short, or 0/1/4), one of the 16 overlaps is empty, so at least 3 stay.

| Schedule | Moves on the same pair | Fewest possible |
|---|---|---|
| `4w16` | 16 of 64 | 16 |
| `4w16-vacant`, `hy15-0-1-4` | 12 of 60 | 12 |
| `4w16-x2` | 32 of 144 | 32, for two clash-free rounds |
| `hy16-0-0-15-x3` | 50 of 224 | 48, for three clash-free rounds |

[`check_stays.py`](check_stays.py) counts the files.

## 16 bowlers in 6 weeks on 4 lane pairs, exact lanes

Still open. Two limits on any draw with nobody missed:
- Exact lanes mean each bowler visits two pairs twice, which is 32 returns in all. Counting overlaps as above, (couples who never meet) + (sum over couples of C(meetings − 1, 2)) is at least 4. So with nobody missed, some couples meet three times or more.
- It can't contain three weeks with no repeated couple. Three such weeks are one of the two Latin squares of order 4, and the solver finds neither can be extended ([`check_as16_3w_exclusions.py`](check_as16_3w_exclusions.py), their script, rerun here but not checked by a separate program).

## Not used

- 4×4 at 6 blocks with a worst takeover gap of 3: some bowlers visit a pair three times, which breaks lane-pair balance.
- 12 bowlers in fours with 16 same-pair moves (the library has 27): couples meeting in consecutive weeks rise from 33 to 60, prefix spread from 2 to 3, and bowlers off balance from one to three.
- Searches for 26 in 12 weeks and for 34 on 3/3/8, 3/6/6 and 3/9/4 found nothing. They weren't rerun.
