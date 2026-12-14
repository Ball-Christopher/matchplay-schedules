import json, subprocess
from pathlib import Path

Q = Path(__file__).resolve().parents[2] / "qualifying"
for s in json.load(open(Q / "schemes.json"))["schemes"]:
    m = s["M"]
    if s["K"] != 4 or s["B"] != 6 or m > 7:
        continue
    print(m, flush=True)
    args = [m, 10, 9999, s["walk"]["stays"], s["walk"]["quick_returns"]]
    args.extend(
        next(i for i, p in enumerate(b) if x in p)
        for x in range(1, 4 * m + 1)
        for b in s["draw"]
    )
    subprocess.run(["./fixed"], input=" ".join(map(str, args)), text=True, check=True)
