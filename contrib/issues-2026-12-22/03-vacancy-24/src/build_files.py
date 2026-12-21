"""Turn the chosen search results into library files in ../files (JSON + TOML), with the library's own writers.
uv run -q --with ortools python build_files.py"""
import json, sys
from pathlib import Path
sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[3]; OUT = HERE.parent / "files"; OUT.mkdir(exist_ok=True)
sys.path[:0] = [str(ROOT / "tools"), str(ROOT / "tools/polish")]
import schedlib, x2write
from positions import assign
from measure import load, cuts

def raw(name):
    L = [l for l in (HERE.parent / "raw" / name).read_text().split("\n")[1:] if l.strip()]
    return [[list(map(int, l.split()))[i:i+4] for i in range(0, 24, 4)] for l in L]

# vacancy: bowler 22 of v24_even is the empty slot, renumbered to 24
p = 22; sw = lambda x: 24 if x == p else p if x == 24 else x
W = assign([[[sw(x) for x in g] for g in w] for w in raw("vacant.txt")], 4)
schedlib.write(str(OUT), "v24_even_vacant", W, 24, 4, 1,
    "v24_even.json with bowler 22 made the empty slot (renumbered to 24), then lanes and week order re-laid by annealing "
    "(contrib/issues-2026-12-22/03-vacancy-24). The slot visits each lane pair 3 or 4 times.",
    "# 23 players, 4 per lane pair (one slot empty each week: player 24), every couple meets 3 time(s);\n"
    "# lane pairs exact; empty slot rotates over the lane pairs; positions balanced. Peak opponent spread two.\n", vacant=24)

old = json.loads((ROOT / "4way/v24_x2.json").read_text()); R1, _ = load(ROOT / "4way/v24_even.json")
for name, src, keep, txt in (("v24_even_x2", "x2.txt", cuts(R1) + [6, 5, 6, 6], "Round 2 is the round 2 of the 13 December v24_x2 (the v24_oil groups)"),
                             ("v24_even_x2_twice", "x2_twice.txt", None, "Round 2 is v24_even again")):
    W = raw(src); assert [[sorted(g) for g in w] for w in W[:23]] == [[sorted(g) for g in w] for w in R1]
    W = R1 + W[23:]
    W, cost = x2write.positions(W, 23, 4, 24, 1)          # never more than one apart, all season
    print(x2write.write("4w24-even-x2", OUT / (name + ".json"), W, 4, 24, 23, old,
        f"Round 1 is v24_even as of 13 December 2026. {txt} with its bowlers renamed and its lanes and week order re-laid by annealing "
        "(contrib/issues-2026-12-22/03-vacancy-24); positions in round 2 by CP-SAT, never more than one apart.",
        ["# Weeks 1-23 are v24_even unchanged."], keep), cost)
