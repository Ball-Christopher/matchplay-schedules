"""usage: rename.py in.json out.json seconds reorder(0/1): applies the best lane renaming (and week order) walk.c finds. Groups, playing order and lane totals are kept."""
import sys, json, subprocess, os
d = json.load(open(sys.argv[1])); W = d['weeks']; n = d['lane_pairs']; v = d['players']
at = [{p: l for l, g in enumerate(w) if g for p in g} for w in W]
t = f"{v} {n} {len(W)}\n" + '\n'.join(' '.join(str(a[p]) for p in range(1, v + 1)) for a in at)
o = subprocess.run([os.path.join(os.path.dirname(os.path.abspath(__file__)), 'walk'), sys.argv[3], '1', sys.argv[4]], input=t, capture_output=True, text=True).stdout.strip().split('\n')[-1]
print(o); q, e = ([int(x) for x in y.split()[1:]] for y in o.split('|')[1:]); X = []
for i in e:
    r = [None] * n
    for l, g in enumerate(W[i]): r[q[l]] = g
    X.append(r)
d['weeks'] = X; json.dump(d, open(sys.argv[2], 'w'), indent=1)
