"""Write and verify the two stand-alone perfect patterns kept as evidence:
pattern32_example.json (8 weeks, 32 bowlers, from pattern32_base.json = one line of
v32_parts.py long 0 ...) and pattern36_example.json (9 weeks, 36 bowlers, from
pattern36_base.json = REQUIRE=0 WORKERS=5 v36_parts.py ...).  In each: nobody meets
anybody twice and every bowler is on every lane pair exactly once."""
import json, itertools
from collections import Counter
def verify(weeks, v, L):
    c = Counter()
    for wk in weeks:
        assert sorted(p for g in wk for p in g) == list(range(v))
        for g in wk:
            for a in itertools.combinations(sorted(g), 2): c[a] += 1
    assert max(c.values()) == 1
    for p in range(v):
        assert sorted(l for wk in weeks for l, g in enumerate(wk) if p in g) == list(range(L))[:len(weeks)] or \
               len({l for wk in weeks for l, g in enumerate(wk) if p in g}) == len(weeks)
    same = sum(1 for (a, b), n in c.items() if a // (7 if v == 32 else 9) == b // (7 if v == 32 else 9) and (v == 36 or b < 28))
    return len(c), same
def dump(name, weeks, v, note):
    json.dump({"players": v, "group": 4, "weeks": [[p + 1 for g in wk for p in sorted(g)] for wk in weeks], "note": note}, open(name, "w"))
# 32
r = json.load(open("pattern32_base.json")); N = 7; P = 28; tau, B = r["tau"], r["B"]
sh = lambda g, h: [(p // N) * N + (p % N + h) % N if p < P else p for p in g]
weeks = [[[N * i + (tau[i] + h) % N for i in range(4)] for h in range(N)] + [[28, 29, 30, 31]]]
for h in range(N):
    wk = [None] * 8
    for l in range(N): wk[(l + h) % N] = sh(B[l], h)
    wk[7] = sh(B[7], h); weeks.append(wk)
print("32:", verify(weeks, 32, 8), "couples met, same-layer couples among them")
dump("pattern32_example.json", weeks, 32, "one perfect 8-week pattern (Z_7 x 4 + 4 fixed bowlers); bowler = 1 + 7*layer + x, 29-32 fixed")
# 36
B = json.load(open("pattern36_base.json"))["B"]
def add(p, h): return 9 * (p // 9) + ((p % 9 % 3 + h % 3) % 3) + 3 * ((p % 9 // 3 + h // 3) % 3)
weeks = []
for h in range(9):
    wk = [None] * 9
    for l in range(9): wk[(l % 3 + h % 3) % 3 + 3 * (l // 3)] = [add(p, h) for p in B[l]]
    weeks.append(wk)
print("36:", verify(weeks, 36, 9), "couples met, same-layer couples among them")
dump("pattern36_example.json", weeks, 36, "one perfect 9-week pattern (translate orbit over Z_3 x Z_3, lanes fixed by (0,*)); bowler = 1 + 9*layer + b0 + 3*b1")
