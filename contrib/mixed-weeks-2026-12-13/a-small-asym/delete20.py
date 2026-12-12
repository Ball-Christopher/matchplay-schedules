"""Delete bowlers from the 7-week 20-bowler asymmetric draws and rescore. usage: delete20.py k outdir [time]"""
import glob, sys, random
from asymlib import *
k, out = int(sys.argv[1]), sys.argv[2]; v = 20 - k; done = set(); random.seed(1)
from itertools import combinations
for f in sorted(glob.glob('../../../hybrid/asymmetric/draws/v20_7w*.json')):
    d = json.load(open(f)); B = [[x['group'] for x in wk] for wk in d['weeks']]
    C = list(combinations(range(1, 21), k)); random.shuffle(C); st = {}
    for dele in C[:60]:
        keep = [p for p in range(1, 21) if p not in dele]; r = {p: i + 1 for i, p in enumerate(keep)}
        W = [[[r[p] for p in g if p in r] for g in wk] for wk in B]
        if any(len(g) == 1 for wk in W for g in wk): continue
        for mix in mixes(v, 7):
            if mix in done: continue
            s = score(W, mix, 30); n = s if isinstance(s, str) else 'SCORED'; st[mix, n] = st.get((mix, n), 0) + 1
            if n != 'SCORED': continue
            nm, off, L = lanes(W, 5, 60); st[mix, 'lanes ' + nm] = st.get((mix, 'lanes ' + nm), 0) + 1
            if L is None:
                open(f'{out}/unlaned_v{v}_7w_{"-".join(map(str,mix))}_del{"_".join(map(str,dele))}_{"B" if "1-0-6" in f else "A"}.txt','w').write('\n'.join('|'.join(' '.join(map(str, g)) for g in wk) for wk in W)+'\n'); continue
            p = f'{out}/v{v}_7w_{"-".join(map(str, mix))}.json'
            write(p, W, s, L, 5, mix, 0, f'{os.path.basename(f)} minus bowlers {dele}, rescored and re-laned with CP-SAT (delete20.py).'); done.add(mix); print('EXACT', p, flush=True)
    print(f, st, flush=True)
