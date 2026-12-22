"""Layouts for the order-three subgroups of a found draw's symmetry: sub.py cfg weeks.json -> cfgs/sub<k>.txt and sub<k>.base"""
import json, sys, layout
d = json.load(open(f'cfgs/{sys.argv[1]}.json')); W = json.load(open(sys.argv[2])); G = layout.close([tuple(g) for g in d['gens']]); seen = set(); k = 0
for g in G[1:]:
    H = frozenset(layout.close([g]))
    if H in seen or len(H) != 3: continue
    seen.add(H); layout.cfg(f'sub{k}', [g[:38]], [[x - 38 for x in g[38:]]], (1, 0, 12)); c = json.load(open(f'cfgs/sub{k}.json')); T = [tuple(h) for h in H]
    with open(f'sub{k}.base', 'w') as f:
        for r in c['reps']:
            S = [h for h in T if h[r] == r]; done = set()
            for b in W[r - 38]:
                b = frozenset(p - 1 for p in b)
                if b in done: continue
                done |= {frozenset(h[p] for p in b) for h in S}; f.write(' '.join(map(str, sorted(b))) + ' | ')
            f.write('\n')
    print(k, 'fixed weeks', sum(g[x] == x for x in range(38, 51)), 'groups', sum(l.count('|') for l in open(f'sub{k}.base'))); k += 1
