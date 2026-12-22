# Walking in the qualifying draws · 22–23 December 2026

**52 of 346 draws walk less, with nothing ranked above walking any worse. The gains are small: total walking falls 0.4%.**
The draws are in [`draws/`](draws/), in the `results/links` format. [`improved.md`](improved.md) lists the 52, and [`table.md`](table.md) has all 352 draws of two or more blocks. Nothing in the library was changed.

| Added over all 352 draws | Before | After |
|---|---|---|
| Worst bowler's walk | 5,837 | 5,795 |
| Longest move | 1,892 | 1,884 |
| Total walk | 122,890 | 122,440 |
| Draws where someone crosses the whole centre | 327 | 322 |
| Draws at the walking lower bound | 9 | 9 |

- 37 of the 52 lower worst walk + longest move. The other 15 only lower the total.
- The biggest gains: 8 × 4 at 3 blocks (worst walk 10 → 7, longest move 7 → 5), 8 × 2 at 12 (worst 31 → 28, total 452 → 384), 6 × 5 at 12, 7 × 4 at 4, 8 × 2 at 10 and 9 × 2 at 7 (worst walk 2 lower).
- 24 of the 52 have two bowlers a pair.

## What is proved

- **Every draw, new or kept, is the best over all orders of its lane pairs and all its block orders** that keep takeovers, stays and quick returns no worse. All 346 searches were complete (`orders.cpp`).
- Only two published draws could be improved by renumbering the pairs alone (8 × 4 at 3 blocks, 10 × 3 at 4). Changing the block order as well gave 35.
- Nine draws meet the walking lower bound, so no draw at all can beat them. They were already published.
- **The other 337 are not proved best against different groups.** Three annealing passes moved bowlers and whole groups. The second pass improved 8 draws and the third 3, so little is left for this method. That is evidence, not proof.
- Most draws are far above the bound, which ignores takeovers, sharing and links. The gap says little about the room left.

## What got worse

- Total walk rises in 9 of the 52 draws, by 2 to 12 pairs, each time for a shorter worst walk or longest move. The most is 12, at 6 × 5 with 12 blocks (worst walk 29 → 27, total 718 → 730) and 10 × 5 with 9 (34 → 33, 1,424 → 1,436).
- Worst walk and longest move rise in none. None of the ten fields changes. Some draws also gain on λ₂ (10), takeover total (2), sharing over the even share (1), stays (4) and quick returns (13).
- No described rule is lost: none of the 52 is a rule draw or has a rule listed beside it.

## Method

1. **Renumbering and block order, complete** (`orders.cpp`, `run_orders.py`). Renumbering the pairs changes nothing ranked above walking. Reversing the blocks changes nothing either. Sharing, links, λ₂ and the ten fields don't depend on the block order, so only takeovers, stays and quick returns limit it. A depth-first search lists the allowed orders, and each is tried with all M!/2 renumberings using byte vectors, about 40–55 million a second at nine pairs and nine blocks. The largest case, 9 × 2 at 9 blocks, has 65,610 orders and took 222 seconds.
2. **Annealing** (`walk.c`, `run_walk.py`), built from 42-sharing's `fast.c`. It swaps two bowlers, swaps two whole groups, reorders blocks, renumbers pairs and changes bowling order. It is charged only for breaking a limit or missing a walking target just below the current best. Three passes of 10, 14 and 14 seconds a draw, at different temperatures.
3. **Step 1 again** on every new draw (`finish.py`). It found nothing more.

## Checks

- [`check.py`](check.py) imports nothing from the library or the searches; its counting function is 42-sharing's. It reproduces the stored numbers of all 352 published draws and accepts all 52 new ones, requiring each measure above walking to be no worse on its own. It also repeats the renumbering claim in Python for the 261 draws with up to 8 pairs (`logs/check.log`).
- [`brute.py`](brute.py) repeats the block-order claim the slow way for 64 published draws of up to 6 pairs and 5 blocks (`logs/brute.log`).
- `build_schemes.py` on a full copy of `qualifying/`: a control run gave the published file byte for byte, then with these draws it picked all 52 and changed no other. `verify.py` (0 mismatches in 384), `check_walk.py` and `test_walk.py` passed.
- The published file was the one from commit 4580bf0, with its six new draws.

**Not checked:** the block-order claim beyond 6 pairs or 5 blocks, and renumbering for 9 and 10 pairs, rest on `orders.cpp` alone. The six nested draws were not touched. Orders that trade a larger takeover total for something else were not looked at, since those rank lower.

## To use these

Copy `draws/*.json` over `qualifying/results/links/`, then run `build_schemes.py` and `verify.py`. The walking table in `qualifying/README.md` and the pages need rebuilding too.

To repeat the search:

```sh
mkdir work; cp ../../../qualifying/schemes.json work/base.json
clang++ -std=c++17 -O3 -march=native -include array orders.cpp -o work/walk43orders
clang -O3 -march=native -framework Accelerate walk.c -o work/walk43
uv run --with numpy python run_orders.py 60000000000
uv run --with numpy python run_walk.py 10 100 .4 2     # then 14 200 1.5 5 and 14 300 .25 1
uv run --with numpy python finish.py && uv run --with numpy python check.py && uv run --with numpy python improved.py
```

## What is left

Not worth more time. Walking ranks last, and the measures above it now fix most of each draw. A real drop would mean giving some of them back.
