"""Run the library's verify.py on every draw here, in a temporary copy (nothing in the library is touched), and compare prefix spreads week by week."""
import json, os, shutil, subprocess, sys, tempfile
from itertools import combinations
from collections import Counter
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(H, "../../..")
def spreads(d):
    real = [p for p in range(1, 13) if p != d.get("vacant")]; m = Counter(); out = []
    for w in d["weeks"]:
        for i in (0, 4, 8): m.update(combinations(sorted(w[i:i+4]), 2))
        v = [m[c] for c in combinations(real, 2)]; out.append(max(v)-min(v))
    return out
norm = lambda d, a, b: {tuple(sorted(w[i:i+4])) for w in d["weeks"][a:b] for i in (0, 4, 8)}
with tempfile.TemporaryDirectory() as t:
    shutil.copy(f"{R}/verify.py", t); os.makedirs(f"{t}/3way"); os.makedirs(f"{t}/4way")
    for f in sorted(os.listdir(f"{H}/draws")):
        d = json.load(open(f"{H}/draws/{f}")); json.dump(d, open(f"{t}/4way/{f}", "w"))
        open(f"{t}/4way/{f[:-5]}.toml", "w").write("[schedule]\nweeks = [\n" + "".join(f"  {json.dumps(w)},\n" for w in d["weeks"]) + "]\n")
        old = json.load(open(f"{R}/4way/" + ("v12_oil" if "oil" in f else "v12_vacant" if "vacant" in f else "v12_x2" if "x2" in f else "v12") + ".json"))
        same = norm(d, 0, 11) == norm(old, 0, 11)
        extra = ""
        if "oil" in f:
            def pats(d):
                i, s = 0, set()
                for b in d["blocks"]: s.add(frozenset(norm(d, i, i+b))); i += b
                return s
            old["blocks"] = [2, 3, 3, 3]; extra = f" same patterns {pats(d) == pats(old)}, blocks {d['blocks']}"
        if "x2" in f: extra = f" round 1 identical to 4way/v12: {d['weeks'][:11] == old['weeks'][:11]}"
        print(f, "same groups" if same else "OTHER GROUPS", extra, "\n   prefix", spreads(d), "\n   was   ", spreads(old))
    print(subprocess.run([sys.executable, "verify.py"], cwd=t, capture_output=True, text=True).stdout)
