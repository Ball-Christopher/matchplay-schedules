"""Delete each matched pair of the 32-bowler 1/0/10 draw and re-resolve with at most MAXG groups a week."""
import json, sys, os, subprocess
out = sys.argv[1]; d = json.load(open('../../../hybrid/files/v32_1-0-10.json')); W = []
for wk in d['weeks']: W.append([g for e in wk if e for g in (e['wrapped'] if isinstance(e, dict) else [e])])
pairs = [g for w in W for g in w if len(g) == 2]; assert len(pairs) == 16
for pr in pairs:
    keep = [p for p in range(1, 33) if p not in pr]; m = {p: i + 1 for i, p in enumerate(keep)}
    X = [[[m[p] for p in g if p in m] for g in w if set(g) != set(pr)] for w in W]
    json.dump({'weeks': X}, open(out + '.in', 'w'))
    r = subprocess.run([sys.executable, 'reres.py', out + '.in', out, '40'], capture_output=True, text=True).stdout.split()[-1]
    print(pr, r, flush=True)
    if r == 'FOUND': break
