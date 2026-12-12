"""Run cycl.py over every week-shape spec for given symmetry; stop at the first exact-lane solution.
usage: batch.py TAG v a2 a3 a4 G CYCLES LANECYCLES WEEKORBITS(e.g. 1,3,3) TIME WORKERS [--wrap] [--max N] [--shuffle S] [--seed S] [--all]"""
import sys, itertools, subprocess, os, random
H = os.path.dirname(os.path.abspath(__file__)); a = sys.argv
tag, v, A, G, cyc, lcyc, wo, tl, nw = a[1], int(a[2]), list(map(int, a[3:6])), int(a[6]), a[7], a[8], list(map(int, a[9].split(','))), a[10], a[11]
wrap = '--wrap' in a; opt = lambda k, d: int(a[a.index(k) + 1]) if k in a else d
tot = [v * A[0] // 2, v * A[1] // 3, v * A[2] // 4]
shapes = [(p, t, f) for p in range(v // 2 + 1) for t in range(v // 3 + 1) for f in range(v // 4 + 1)
          if 2 * p + 3 * t + 4 * f == v and (((p + 1) // 2 if wrap else p) + t + f) <= G]
res = set()
def rec(i, left, cur):
    if i == len(wo):
        if not any(left):
            k = {}; [k.setdefault(L, []).append(s) for L, s in zip(wo, cur)]
            res.add(tuple((L, tuple(sorted(x))) for L, x in sorted(k.items())))
        return
    for s in shapes:
        n = [x - wo[i] * y for x, y in zip(left, s)]
        if min(n) >= 0: rec(i + 1, n, cur + [s])
rec(0, tot, [])
res = sorted(res, key=lambda r: len({s for _, x in r for s in x})); print(len(res), 'specs', flush=True)
if '--shuffle' in a: random.Random(opt('--shuffle', 0)).shuffle(res)
env = dict(os.environ); env.update({'WRAP': '1'} if wrap else {})
for i, r in enumerate(res[:opt('--max', 10**9)]):
    sp = [f"{L}:{','.join(map(str, s))}" for L, x in r for s in x]; out = f'{H}/runs/{tag}_{i}.json'
    q = subprocess.run([sys.executable, H + '/cycl.py', out, cyc, lcyc, *map(str, A), tl, nw, str(opt('--seed', 1)), *sp], env=env, capture_output=True, text=True)
    print(q.stdout.strip() or q.stderr.strip().split('\n')[-1], flush=True)
    if os.path.exists(out) and 'wrote' in q.stdout and '--all' not in a: break
