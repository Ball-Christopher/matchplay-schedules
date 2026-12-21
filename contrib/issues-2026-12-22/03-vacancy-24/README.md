# Vacancy and two-round files for 24 bowlers at spread 2 · 22 December 2026

**Solved.** Both files the issue asks for exist, reach opponent spread 2, and are no worse than the current 24-bowler files on any measure the library publishes for them.

| File | What it is | Suggested use |
|---|---|---|
| [files/v24_even_vacant](files/v24_even_vacant.toml) | 23 bowlers, one empty slot | replaces `4way/v24_vacant` |
| [files/v24_even_x2](files/v24_even_x2.toml) | Round 1 is `v24_even`, seat for seat. Round 2 has the oil round's groups | replaces `4way/v24_x2` |
| [files/v24_even_x2_twice](files/v24_even_x2_twice.toml) | Round 1 is `v24_even`. Round 2 is `v24_even` with the bowlers renamed | optional; a trade, not an improvement |

No new oil-pattern two-round file is needed. `4way/v24_oil_x2` already has spread 2 with 8 patterns. The weeks of `v24_even` need at least 15 patterns for one round in any order: only two sets of five weeks are clash-free, and the other 13 weeks each clash with every other week.

## Comparison

Lower is better in every row. Bold marks a figure worse than the current file.

| Measure | v24_vacant (now) | v24_even_vacant | v24_x2 (now) | v24_even_x2 | v24_even_x2_twice |
|---|---:|---:|---:|---:|---:|
| Bowlers off exact lanes / positions | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| Worst opponent spread | 3 | 2 | 3 | 2 | 2 |
| Weeks at spread 3 | 12 | 0 | 9 | 0 | 0 |
| Spread, summed over weeks | 51 | 37 | 79 | 69 | 75 |
| Worst lane gap during the season | 4 | 2 | 5 | 4 | 2 |
| Bowler-weeks with a lane gap of 3 or more | 35 | 0 | 270 | 158 | 0 |
| Same lane pair next week | 12 | 8 | 47 | 46 | 23 |
| Couples meeting in consecutive weeks | 36 | 26 | 44 | 41 | **56** |
| Repeated foursomes (all inside the oil round) | 0 | 0 | 3 | 3 | 0 |
| Foursomes from round 1 again in round 2 | – | – | 0 | 0 | 0 |
| Walking, total lane pairs moved | 1154 | 1119 | 2374 | 2354 | **2390** |
| Worst position gap during the season | 1 | 1 | 2 | 1 | 1 |
| Fewest oil patterns in this order | 18 | 14 | 22 | 20 | **31** |
| Lane excess per pattern (each file's own patterns) | 8 | **25** | 299 | 299 | 33 |
| Empty slot's visits per lane pair | 3 or 4 | 3 or 4 | – | – | – |

The one bold figure for the vacancy file is not published: the library gives lane excess only for files with oil patterns, and vacancy files have none. It rises because the file has two clash-free runs of five weeks where the old one had many single weeks, which count as nearly even by definition. For the same reason the 33 in the last column is not comparable with 299.

## Recommendation

- **Vacancy:** replace `v24_vacant`. It stands alone, so nothing else has to change.
- **Two rounds:** use `v24_even_x2` as the new `v24_x2`. The library's rule is that round 1 of `v24_x2` is `v24`, so this goes with making `v24_even` the main `v24`, as was done for 20 and 36. `v24_even` already beats `v24` on spread (2 against 3), lane gap (2 against 4), same lane next week (10 against 14), couples in consecutive weeks (31 against 42), walking (1180 against 1186) and fewest patterns (16 against 18), with lanes and positions equally exact and no repeated foursome in either. `4w24-even` would then be a duplicate.
- **If `v24` stays as it is**, add the two-round file alongside as `v24_even_x2`. `tools/build_pages.py` has no kind for `_even_x2` or `_even_vacant`, so it would need one.
- **`v24_even_x2_twice`** suits a league that never changes oil pattern: half the same-lane weeks and lanes within two all season, for 12 more couples meeting in consecutive weeks. I would leave it here unless someone wants it.

## Method

- **Vacancy.** Emptying any bowler of `v24_even` already beats the published measures of `v24_vacant`. `src/relay.cpp` then anneals lanes and week order with one bowler empty, keeping lanes exact and both spread and lane gap at 2. Four bowlers were tried, six 25-second runs each. Bowler 22 was best, and five of its six runs reached the same figures (8 same-lane, 26 consecutive, 14 patterns). It is renumbered to 24.
- **Two rounds.** Round 1 is pinned. In round 2 the bowlers are renamed, lanes swapped within weeks, and weeks moved within their oil pattern (anywhere, for the `twice` file). Round 2 starts from round 2 of the current `v24_x2`. The search also makes week 24 give each foursome four different missing seats, so CP-SAT can keep positions within one all season; the current file reaches two in one week.
- `build_files.py` writes the files with the library's `positions.assign`, `schedlib.write` and `x2write.write`.

## Checks

- The library's `verify.py`, run on a copy holding only these files: all OK.
- `src/check.py`, which shares no code with the search or writers, recounts everything from the seats: all OK. It also confirms that TOML equals JSON and that round 1 is `v24_even` seat for seat. As a control it rejects the current `v24_x2`, whose round 1 is `v24`.
- `src/measure.py` reproduces the library's figures for the current files (same-lane 12 and 47, excess 299).
- `build_pages.py` was not run on the new files.

## Tried, and limits

- **20 patterns is the fewest for this kind of two-round file.** Round 1 in its order needs 16 and the oil round 4. They could share one only if some oil pattern had a further clash-free week, and `src/join.py` shows by exhaustion that none of the four has.
- **Lane excess of 299 is a tie, not a gain.** The 22 runs that ended with exact lanes gave 299 to 366. Results with fewer same-lane weeks (40 to 45) had either excess above 299 or walking above 2374. The nearest had 43 same-lane, 36 consecutive and 2370 walking, with excess 302. Nothing here is proven optimal.
- Starting round 2 from random lanes did badly: lanes were not exact after 45 seconds.
- The three repeated foursomes are in the oil round's groups, so renaming cannot remove them.

## Rerun

From `src/`, with `SC` set to a scratch folder: `c++ -std=c++17 -O3 relay.cpp -o $SC/relay`, then `python3 vac_run.py 25 2 $SC/vac`, and for two rounds

    ALT="WP=16,WT=15,WF=140,WO=3,WB=90,T0=8,WR=20,WS=5,WG=0.5,WK=0.6" python3 x2_run.py 150 3 $SC/x2 lib
    ALT="WT=15,WF=80,WO=5,WS=6,WB=6,WK=0.05,WG=20,T0=12" python3 x2_run.py 300 3 $SC/x2 even

Results depend on machine load. The ones used are in `raw/`; `uv run -q --with ortools python build_files.py` rebuilds the files from them.
