"""Check all 48 movement caps and produce the before/after table."""

import json
from pathlib import Path

here = Path(__file__).parent
before = json.loads((here / "before.json").read_text())
schemes = json.loads((here.parents[1] / "qualifying/schemes.json").read_text())[
    "schemes"
]
current = {s["id"]: s for s in schemes}
both = {
    (5, 3, 6),
    (4, 3, 6),
    (4, 3, 8),
    (3, 3, 6),
    (3, 3, 8),
    (6, 3, 6),
    (8, 3, 8),
    (3, 4, 6),
}
peak = {
    (3, 3, 10),
    (7, 3, 6),
    (8, 3, 6),
    (10, 3, 8),
    (3, 4, 8),
    (4, 4, 8),
    (5, 4, 6),
    (7, 4, 6),
    (9, 4, 6),
}
print(
    "**Bold** means the peak is proved optimal. A star means the total is also optimal at that peak. Each cell gives peak / total. Arrows mark changes in this pass.\n"
)
for k in (3, 4):
    print(f"### {k} bowlers per pair\n")
    print("| Pairs | 6 blocks | 8 blocks | 10 blocks |\n|---:|---:|---:|---:|")
    for m in range(3, 11):
        row = [str(m)]
        for b in (6, 8, 10):
            key = f"M{m}_K{k}_B{b}"
            old = before[key]
            s = current[key]
            g = s["succession"]
            new = [g["succ_max"], g["succ_sum"]]
            assert new <= old[:2]
            assert all(
                s["walk"][f] <= v for f, v in zip(("stays", "quick_returns"), old[-2:])
            )
            cell = f"{new[0]} / {new[1]}"
            if (m, k, b) in both | peak:
                cell = f"**{cell}**"
            if (m, k, b) in both:
                cell += " ★"
            if new != old[:2]:
                cell = f"{old[0]} / {old[1]} → " + cell
            row.append(cell)
        print("| " + " | ".join(row) + " |")
    print()
