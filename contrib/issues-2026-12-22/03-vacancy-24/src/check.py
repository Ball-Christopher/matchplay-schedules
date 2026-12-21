"""Independent check: shares no code with the search, the writers or measure.py. Reads JSON and TOML, counts from the seats."""
import json, sys, tomllib
from pathlib import Path
R = Path(__file__).resolve().parents[4]; F = Path(__file__).resolve().parent.parent / "files"
even = json.loads((R / "4way/v24_even.json").read_text())["weeks"]; ok = True
for f in [Path(a) for a in sys.argv[1:]] or sorted(F.glob("*.json")):
    d = json.loads(f.read_text()); w = d["weeks"]; vac = d.get("vacant", 0); e = []
    if tomllib.loads(f.with_suffix(".toml").read_text())["schedule"]["weeks"] != w: e.append("toml differs")
    T = len(w); B = [b for b in range(1, 25) if b != vac]
    if any(len(x) != 24 or set(x) != set(range(1, 25)) for x in w): e.append("not a permutation")
    where = [[x.index(b) for b in range(25) if b] for x in w]          # seat 0..23 of each bowler
    M = [[0]*25 for _ in range(25)]; peak = gap = pgap = stay = opp = 0
    lanes = {b: [0]*6 for b in range(1, 25)}; seats = {b: [0]*4 for b in range(1, 25)}
    for t, s in enumerate(where):
        for b in range(1, 25):
            lanes[b][s[b-1] // 4] += 1; seats[b][s[b-1] % 4] += 1
            for c in range(1, b):
                if s[b-1] // 4 == s[c-1] // 4:
                    M[b][c] += 1
                    if t and vac not in (b, c) and where[t-1][b-1] // 4 == where[t-1][c-1] // 4: opp += 1
        v = [M[b][c] for b in B for c in B if c < b]; peak = max(peak, max(v) - min(v))
        gap = max(gap, *(max(lanes[b]) - min(lanes[b]) for b in B)); pgap = max(pgap, *(max(seats[b]) - min(seats[b]) for b in B))
        if t: stay += sum(s[b-1] // 4 == where[t-1][b-1] // 4 for b in B)
    if set(v) != {3 * T // 23}: e.append(f"meetings {set(v)}")
    if any(not T // 6 <= x <= T // 6 + 1 for b in range(1, 25) for x in lanes[b]): e.append("lanes")   # empty slot too
    if any(not T // 4 <= x <= T // 4 + 1 for b in B for x in seats[b]): e.append("positions")
    if T == 46 and w[:23] != even: e.append("round 1 is not v24_even")
    pat = d.get("blocks"); rep = 0
    if pat:
        a = 0
        for n in pat:
            m = {}
            for x in w[a:a+n]:
                for i in range(24):
                    for j in range(i // 4 * 4, i): m[frozenset((x[i], x[j]))] = m.get(frozenset((x[i], x[j])), 0) + 1
            rep += sum(k - 1 for k in m.values()); a += n
        if a != T or rep: e.append("patterns")
    foes = [frozenset(x[i:i+4]) - {vac} for x in w for i in range(0, 24, 4)]
    print(f.name, "OK" if not e else e, dict(peak_spread=peak, lane_gap=gap, position_gap=pgap, same_lane=stay, same_opponent=opp,
          repeated_groups=len(foes) - len(set(foes)), across_rounds=len(set(foes[:138]) & set(foes[138:])), patterns=len(pat or [])))
    ok &= not e
sys.exit(not ok)
