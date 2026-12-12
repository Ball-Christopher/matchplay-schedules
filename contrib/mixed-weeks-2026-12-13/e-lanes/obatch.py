"""Run orb.py (no lanes) over every week-shape spec for given symmetry; stop at the first exact-lane solution.
usage: obatch.py TAG v a2 a3 a4 G CYCLES LANECYCLES(0: none) WEEKORBITS TIME PROCS [--wrap] [--max N] [--shuffle S] [--seed S] [--all]"""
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
wr = lambda r: sum(L * max(0, sum(s) - G) for L, x in r for s in x)
res = sorted(res, key=lambda r: (wr(r), len({s for _, x in r for s in x}))); print(len(res), 'specs', flush=True)
if '--shuffle' in a: random.Random(opt('--shuffle', 0)).shuffle(res)
env = dict(os.environ); env.update({'WRAP': '1'} if wrap else {})
from concurrent.futures import ThreadPoolExecutor
def run(a):
    i, r = a
    sp = [f"{L}:{','.join(map(str, s))}" for L, x in r for s in x]; o = f'{H}/runs/{tag}_{i}.json'
    q = subprocess.run([sys.executable, H + '/orb.py', o, cyc, lcyc, *map(str, A), tl, str(opt('--seed', 1)), *sp], env=env, capture_output=True, text=True)
    print(i, 'wraps', wr(r), q.stdout.strip() or q.stderr.strip().split('\n')[-1], flush=True)
if '--list' in a: [print(i, wr(r), r) for i, r in enumerate(res[:opt('--max', 40)])]; sys.exit()
with ThreadPoolExecutor(int(nw)) as ex: list(ex.map(run, list(enumerate(res))[:opt('--max', 10**9)]))
