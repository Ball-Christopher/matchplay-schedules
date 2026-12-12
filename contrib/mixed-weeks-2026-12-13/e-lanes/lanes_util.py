import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'tools'))
from positions import assign
parts = lambda e: [] if not e else e['wrapped'] if isinstance(e, dict) else [e]
flat = lambda w: [list(g) for e in w for g in parts(e)]
def positions(laned):
    for k in (2, 3, 4):
        idx = [[(L, i) for L, e in enumerate(wk) for i, g in enumerate(parts(e)) if len(g) == k] for wk in laned]
        o = assign([[parts(wk[L])[i] for L, i in row] for wk, row in zip(laned, idx)], k)
        for w, (row, orow) in enumerate(zip(idx, o)):
            for (L, i), g in zip(row, orow):
                if isinstance(laned[w][L], dict): laned[w][L] = {'wrapped': [g if j == i else x for j, x in enumerate(laned[w][L]['wrapped'])]}
                else: laned[w][L] = g
    return laned
