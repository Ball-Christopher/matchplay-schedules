"""Random arrangements of a season's groups into weeks that fit G lane pairs (CP-SAT, one worker). usage: gen.py season.json G outprefix N seed [D]   (D = keep all 2-way matches in one week)"""
import json, sys, random, time
from ortools.sat.python import cp_model
src, G, out, N, seed = sys.argv[1], int(sys.argv[2]), sys.argv[3], int(sys.argv[4]), int(sys.argv[5])
d = json.load(open(src)); v = d['players']; R = len(d['weeks'])
B = [[p - 1 for p in x] for w in d['weeks'] for e in w if e for x in (e['wrapped'] if isinstance(e, dict) else [e])]; rng = random.Random(seed)
for n in range(N):
    t = time.time(); rng.shuffle(B); m = cp_model.CpModel(); x = [[m.NewBoolVar('') for _ in range(R)] for _ in B]
    for r in x: m.AddExactlyOne(r)
    for p in range(v):
        at = [i for i, b in enumerate(B) if p in b]
        for w in range(R): m.AddExactlyOne(x[i][w] for i in at)
        if p == 0:
            for j, i in enumerate(at): m.Add(x[i][j] == 1)
    two = [i for i, b in enumerate(B) if len(b) == 2]
    for w in range(R): m.Add(sum((1 if len(b) == 2 else 2) * x[i][w] for i, b in enumerate(B)) <= 2 * G)
    if len(sys.argv) > 6:
        i0 = [i for i in two if 0 in B[i]][0]
        for i in two:
            for w in range(R): m.Add(x[i][w] == x[i0][w])
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = 60; s.parameters.num_workers = 1; s.parameters.random_seed = rng.randrange(10**6); s.parameters.randomize_search = True
    st = s.Solve(m)
    if st not in (2, 4): print(n, s.StatusName(st), f'{time.time()-t:.0f}s', flush=True); continue
    W = [[b for i, b in enumerate(B) if s.Value(x[i][w])] for w in range(R)]
    open(f'{out}{seed}_{n}.txt', 'w').write(f'{v} {G} {R}\n' + '\n'.join(f'{len(w)} ' + ' '.join(f'{len(b)} ' + ' '.join(map(str, b)) for b in w) for w in W) + '\n')
    print(n, sorted((sum(len(b) == 2 for b in w), sum(len(b) == 3 for b in w), sum(len(b) == 4 for b in w)) for w in W), f'{time.time()-t:.0f}s', flush=True)
