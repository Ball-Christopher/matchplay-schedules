# Main rounds in fours for 24 and 36 bowlers

[24 bowlers · TOML](v24.toml) · [JSON](v24.json) · [36 bowlers · TOML](v36.toml) · [JSON](v36.json)

Both rounds have **opponent spread at most two after every week**, no repeated foursomes and exact final lanes. Every couple meets three times. Everyone visits each lane pair three or four times and the counts of their four playing positions differ by at most one after every week.

* **24 bowlers.** In weeks 1–5 everyone meets 15 different opponents. By week 11 everybody has met all 23. No couple meets twice in weeks 19–23. Each bowler’s most and least visited lane pairs differ by at most two visits throughout. The [packing result](../../hybrid/tools/uniform/check017/packing24/README.md) proves the peak opponent spread is optimal.
* **36 bowlers.** Use weeks 1–9, 10–18, 19–27 and 28–35 for four oil patterns. Nobody meets the same opponent twice within a pattern. Four is optimal since one clash-free block can have at most 11 weeks. The lane gap reaches three for 10 bowler-weeks across four weeks. Whether it can be kept at two remains open.

These are standalone main rounds. The existing library files still supply round one for the published two-round schedules. For 24 bowlers using four patterns, keep the [oil draw](../../4way/v24_oil.toml).

## Comparison

| Round | Weeks | Peak opponent spread | Peak lane gap | Weeks with a lane gap of 3+ | Repeated foursomes | Repeat-free blocks |
|---|---:|---:|---:|---:|---:|---|
| 24, library main | 23 | 3 | 4 | 12 | 0 | 12 |
| 24, library oil | 23 | 2 | 4 | 18 | 3 | 4 (6, 5, 6, 6) |
| **24, new** | 23 | **2** | **2** | **0** | 0 | 15 |
| 36, library main | 35 | 3 | 4 | 29 | 0 | 26 |
| 36, library oil | 35 | 2 | 4 | 21 | 72 | 4 (9, 9, 9, 8) |
| **36, new** | 35 | **2** | **3** | **4** | 0 | 4 (9, 9, 9, 8) |

After each week the opponent spread is the largest meeting count across all couples minus the smallest. A bowler’s lane gap is their largest lane count minus their smallest. Repeat-free blocks are counted by taking the longest clash-free run at each step. Cutting earlier cannot make the remaining suffix shorter. Count each appearance of an unordered foursome after its first as one repeat.

## Construction for 24

Label each bowler by a layer (0 or 1), a row (0–3) and a column (0–2). Add rows by XOR and columns modulo three. The first five weeks use three starters, each with two groups that develop across the three columns. Two of these weeks also have a copy under row XOR 1. The next six weeks come from a single starter with six groups, using both row shifts 0 and 1 and all three column shifts. The central week holds layer and column fixed in each group. The other eleven weeks repeat the first eleven under row XOR 2 with new lanes and a different order.

The search varied starter groups to balance meeting counts under all twelve translations and rejected duplicate foursomes. It then split weeks into two parts around a central week, requiring that neither part contain three meetings of any couple. This suffices because counts are at most two before the centre and at least one after it, including the centre. In this draw the first eleven weeks already cover every couple.

For the lane search, shift lanes within two tracks of three along with the columns. Let each half use its own assignment. The first and last five weeks and central week are fixed in the replay. Enumerate the 720 lane permutations of the six-group starter separately on each side. Check the 720² combinations against the season totals using four representative bowlers. Row XOR 1 preserves lane counts and a change in column just rotates the lanes within each track. Allowing the two halves to differ removed the last bowler-week with lane gap three.

## Construction for 36

Start from [Astra’s four-layer construction](../astra-2026-11-24b/league_methods.md#a-four-pattern-round-for-36-in-fours). Write a coordinate as a + bi over the field of three elements with i² = −1, encoded as a + 3b. For each Hamilton cycle on the four layers, take a group of the four origins. On each directed edge put ±1 with ±(1+i), and ±i with ±(2+i). Apply the same invertible linear map to the four layers, then shift both alternate layers by the same amount. Translate the resulting starter by each of the nine field elements, moving lane labels with it.

Each cycle covers every within-layer pair once. Each edge of the cycle supplies all nine cross-layer differences, since the two signed groups give eight nonzero differences and the origins give zero before the shift. Opposite layers have the same shift, so they meet only at equal coordinates. Every layer pair is an edge twice and opposite once. The last eight weeks use groups with coordinates h + js for layer coefficients j = 0, 1, 2, i and nonzero slopes s. This fills every unequal-coordinate cross-layer pair once. Each couple therefore plays on exactly three of the four patterns.

The starting lane permutation in the code gives one doubled and one missing lane offset per layer per cycle. To cancel them, label the four faces of a tetrahedron by the layers and its opposite vertices by 0, 1, 2, i respectively. Orient the faces consistently. When layers j and k are opposite in the cycle, the oriented edge shared by faces j and k gives the doubled and missing offsets on face j. They are reversed on face k. The linear maps and shifts realise these offsets. Each vertex of a face occurs once at each end of the three arrows, so the first 27 weeks give exactly three visits per lane pair. In the last eight weeks, lane h + (1+i)s gives eight distinct offsets on every layer.

## Reproduce and check

Run with Python 3.11 or later from the repository root.

```sh
python3 contrib/prefix-2026-12-13/build.py
python3 contrib/prefix-2026-12-13/check.py
```

[build.py](build.py) reconstructs the groups from the selected starters, searches the lane permutations above and orders the variable blocks by dynamic programming over subsets. It minimises bowler-weeks at gap three or higher, then affected weeks, then total lane gaps. It assigns positions with the library algorithm and compares every seat to the saved files. Add `--write` to regenerate both formats. This replays the construction from the winning starters, without the exploratory search for those starters.

[check.py](check.py) independently compares JSON with TOML, checks every weekly partition, recounts every couple and foursome, and checks lane and position counts, prefix spreads and block lengths. The comparison table above was also checked separately by Claude.
