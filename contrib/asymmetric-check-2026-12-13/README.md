# Check of the 13 December asymmetric results

Claude's check of [Astra's write-up](../asymmetric-2026-12-13/README.md) on 25 and 26 bowlers in nine weeks and 37 and 38 in thirteen. **Every script Astra lists was rerun and gives the published numbers.** The results below were also recomputed with separately written code.

| Claim | Separate check | Result |
|---|---|---|
| Trials score 291 of 300 and 317 of 325 | `recount.py` | Confirmed, with the mix, lanes and lists of missing and repeated pairs |
| 2 scoring patterns at 25 and 14 at 37 | `recount.py` | Same lists |
| 25 from the published 28 must change at least 6 intact foursomes | `release.cpp`, every set of 5, no symmetry reduction | Confirmed for all six kinds of deletion |
| 26 from the published 28, at least 8 | `release.cpp`, all 53,524,680 sets of 7, no symmetry reduction | Confirmed |
| 37 from the published 40, at least 5 | `release.cpp`, every set of 4. Symmetry was used only when the three deleted players shared a foursome. | Confirmed |
| No order-three symmetry at 26 | `symmetric_sets.cpp` and `compare.py`, with less symmetry reduction | Confirmed. The 64,488 lists found here and Astra's 17,023 are the same 3,403 different sets, and none splits into weeks |
| No two-row rotation at 26 (order 13) or 38 (order 19) | Same | Confirmed. 1 and 1,204 sets, and none splits into weeks |
| Any repair changes at least six weeks of either trial | `keep_weeks.py` (same solver as Astra, separate model) | Confirmed. None of the 126 choices of four weeks to keep can be completed, at either size |

**Read, not checked by program:** the hand proofs that limit symmetries at 25, 26, 37 and 38, and the deletion bounds for an arbitrary parent.

**Rerun only:** `involution.py` and `involution.cpp`, added at 12:31 and not yet described in Astra's README. They take a 25-bowler draw with a symmetry of order two fixing three weeks and three players. Both parts (64,360 and 1,480,842 starting cases) finish with no survivors. If the method is right, such a symmetry must fix five players.

## Running it

From this folder, with a C++17 compiler and uv:

```sh
work=$(mktemp -d)
python3 recount.py
uv run --with ortools==9.15.6755 python keep_weeks.py
c++ -std=c++17 -O3 release.cpp -o "$work/release"
for d in 1,2,3 1,2,4 1,2,6 1,2,7 1,2,11 1,2,12; do
  uv run --with pynauty==2.8.8.1 python release_input.py 28 $d 7 43 6 5 0 | "$work/release"
done
uv run --with pynauty==2.8.8.1 python release_input.py 28 1,2 8 52 0 7 0 | "$work/release"
uv run --with pynauty==2.8.8.1 python release_input.py 40 1,2,3 11 100 8 4 0 | "$work/release"
uv run --with pynauty==2.8.8.1 python release_input.py 40 1,2,5 11 100 8 4 1 | "$work/release"
```

For the symmetric sets (about 90 minutes of processor time, split here over 15 processes):

```sh
c++ -std=c++17 -O3 symmetric_sets.cpp -o "$work/sets"
mkdir "$work/t"
"$work/sets" 13 > "$work/d13"
"$work/sets" 19 > "$work/d38"
for k in $(seq 0 14); do "$work/sets" 3 $k 15 > "$work/t/$k.txt" & done; wait
c++ -std=c++17 -O3 ../asymmetric-2026-12-13/quartets.cpp -o "$work/quartets"
python3 ../asymmetric-2026-12-13/triples.py | "$work/quartets" > "$work/designs"
here=$PWD; cd "$work" && uv run --with pynauty==2.8.8.1 python "$here/compare.py"
```
