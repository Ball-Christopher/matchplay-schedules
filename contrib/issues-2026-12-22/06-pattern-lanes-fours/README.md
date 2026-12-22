# Lane balance within each pattern, rounds in fours · 22 December 2026

"Visits off even" is the measure in `tools/polish/metrics.py`: visits to a lane pair above ⌈b/n⌉ or below ⌊b/n⌋ in a pattern of b weeks on n lane pairs, summed over bowlers, lane pairs and patterns.

## Result

Better files for 24, 32 and 36, with exact season lanes, four patterns and no couple meeting twice in a pattern. 20 is unchanged. No new lower bound was proved.

| Size | Was | Now | By pattern | Best proved lower bound |
|---|---|---|---|---|
| 20 | 120 | 120 | 36 + 32 + 16 + 36 | more than 0: at most one pattern can be perfect (earlier proof) |
| 24 | 306 | **246** | 78 + 78 + 78 + 12 | 36 (earlier) |
| 32 | 539 | **252** | 84 + 84 + 0 + 84 | 0 |
| 36 | 216 | **198** | 54 + 54 + 54 + 36 | 0 |

Every measure the library scores (old → new):

| | `v24_oil` | `v32_oil` | `v36_oil` |
|---|---|---|---|
| Visits off even within patterns | 306 → 246 | 539 → 252 | 216 → 198 |
| Bowlers off even, summed over patterns | 90 → 84 of 96 | 112 → 84 of 128 | 108 → 108 of 144 |
| Same lane pair next week | 32 → **38 (worse)** | 61 → 31 | 5 → 4 |
| Couples meeting in consecutive weeks | 4 → 2 | 7 → 4 | 9 → 8 |
| Mean walk, lane pairs | 2.18 → 2.11 | 2.69 → **2.78 (worse)** | 3.05 → **3.22 (worse)** |
| Prefix spread | 2 → 2 | 2 → 2 | 2 → 2 |
| Repeated foursomes | 3 → 3 | 2 → 2 | 0 → 0 |
| Largest running lane gap | 4 → 4 | 4 → 4 | 3 → 3 |
| Patterns, season lanes, positions | 4, exact, within one | 4, exact, within one | 4, exact, within one |

- **24** keeps the published groups; only lanes and week order changed.
- **32 and 36** have new groups. The 36 loses its perfect 8-week pattern (0 → 36) in exchange for 72 → 54 in each long one.
- The 32 beats the present `v32_oil_lanes` (350, with 31 bowlers a visit off) while keeping season lanes exact.
- The two-round files built on these round 1s (`v24_oil_x2`, `v32_oil_x2`, `v36_oil_x2`), and main `v36` with its `_vacant` and `_x2` files, would need rebuilding if these are adopted. Not attempted.

**Extra: `v36_oil_lanes`**, a version of 36 with season lanes one off, which the library lacks: 108 within patterns (36 + 36 + 0 + 36), with 18 of 36 bowlers one visit off over the season (18 visits, none more than one). Spread 2, no repeated foursome, same lane next week 2, consecutive couples 11, walk 3.14. It doesn't answer this issue, because its season lanes aren't exact. `data/36_oneoff_120.txt` has 120 with 12 bowlers off.

## What made the difference

Annealing one group's lane at a time with exact season lanes gets stuck: changing one visit breaks the season totals. Lanes that move with the symmetry of the design keep the season exact in whole orbits, so the search is much smaller.

**24** (`eqv.cpp`). The published design has an order-3 symmetry. Lanes were restricted to those that follow it, with lane pairs moving 1→2→3→1 and 4→5→6→4. Exact seasons are rare: most runs end 3 to 12 visits off. Hits were 246, 264, 288 and 318.

**32** (`f21dfs.cpp`, `lanes32.cpp`).
- With lanes that move with Z_7, the published groups already drop from 539 to 294.
- For new groups the published design's scheme (group of order 21) was kept. The invariant short week and the transversals are sampled, and the remaining base week is found by exact cover with bitmasks (about 0.7 million nodes a second, roughly one design every few CPU seconds).
- 248 designs were each given 60 lane anneals. About 45% gave no exact season. The best values were 252 (two designs) and 294; about 20 later designs, given a partial run, gave nothing below 336. The two designs differ in same-lane weeks, and the better one is published here.

**36** (`sa36.cpp`, `canon36.cpp`, `match36.cpp`, `short36.cpp`). Bowlers are 4 layers × Z_3². A long pattern is one base week moved by the nine translations, lanes included. A layer is perfect when "lane minus bowler" takes nine different values.
- Published base weeks have 4 repeated values each (18 visits off per repeat). Annealing (about 20 million moves a second) found base weeks with 3, never fewer. One repeat is impossible, because the values must sum to zero.
- Up to symmetry only 9 base weeks with 3 repeats turned up. Each was found at least twice in 192 hits, so the list is probably complete, but that is not proved.
- Those 9 combine into full rounds in exactly 3 ways (exhaustive join over the 9). For all 3, a search over all 2,496 transversal designs and every translation-symmetric lane rule gives a best total of 162 + 36 = 198.
- Mixing in base weeks with 4 repeats (159 of the 324 classes later found) gave nothing below 198.

## What was ruled out

- **36, a perfect base week with any symmetry of prime order: none** in this translation family (`sym36.cpp`, 4,597 cases, all completed). For symmetries other than pure translations and layer swaps, none with 3 or fewer repeats either. Control: allowing 6 repeats, the same program finds thousands, and `canon36` accepts the 40 that were fed to it. Perfect base weeks with no symmetry are not excluded.

## What was tried and failed

- **36 with free lanes in the long patterns.** Without the translation rule, some base weeks reach 36 per pattern instead of 54 (15 such classes, `gen36.cpp`). `match36.cpp` joins base weeks into 79,722 rounds with 108 to 170 visits off before the season rule. `screen36.cpp` then renames lane pairs to fit the standard perfect 8-week block. All 79,722 were screened by annealing; the fewest overfilled visits was 10, and 0 is needed. The one-off file comes from here.
- **36, freeing only the 8 transversal weeks** (`short_cp.py`, CP-SAT): 6,932 random models over 25 lane-shift cases. 6,931 were infeasible below 198 and one gave 198 again. This was a sample, not every case.
- **36, relaxing single weeks** from the 198s (`lanesa.cpp`, `joint.cpp`): no exact season below 198.
- **24, new groups with only the order-3 symmetry**, design and lanes annealed together: at best 28 couple-orbit errors, nowhere near a design. A single 6-week pattern annealed from scratch never became clash-free, so that search says nothing about the bound.
- **24, CP-SAT on the symmetric lanes**: no answer in 100 s, bound 24.
- **32, design and lanes annealed together** in the order-21 family: near misses only.

## Checks

- `src/compare.py` recounts every measure from the JSON alone, using the library's `metrics.py` for the pattern measure.
- `contrib/pattern-lanes-2026-12-13/fours/check.py`, written before this work, agrees on couples, clashes, season lanes, pattern totals, spread and repeats. It marks `v36_oil_lanes` as failing exact season lanes, as intended.
- A copy of the library's `verify.py` passes all four files, including `.toml` against `.json` and stored counts.
- `match36.cpp` was rewritten for speed; old and new versions gave the same 883 rounds on the same input.
- Not checked: that any of these totals is the least possible.

## What is left

- 32 is the most open. The 252 is the best of a few hundred designs from a quick generator, so more designs are the obvious next step.
- 24 needs new groups. With lanes free of the season rule, the published groups still gave 144 at best (annealing, not proved).
- 36: below 198 needs a different short pattern or long patterns that don't follow the translations.

## Files

| File | What |
|---|---|
| `v24_oil`, `v32_oil`, `v36_oil` (`.json`, `.toml`) | improved files, library format |
| `v36_oil_lanes` (`.json`, `.toml`) | season lanes one off |
| `src/` | searches, `order.cpp` (week order and lane names), `finish.py` (positions and files), `compare.py` |
| `data/` | the 9 base-week classes, free-lane classes, all 198 solutions kept, the 32 design, the 24 symmetry input |

Compile with `c++ -O3 -march=native -std=c++17`; usage is at the top of each source file. The Python helpers expect to run with their inputs in the current folder.
