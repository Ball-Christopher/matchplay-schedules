"""Controls for xcover.cpp: rounds that exist must be found, with and without the relabelling group; a case that can't exist must be refused."""
import subprocess, itertools
from xprob import prob, swap
def star(v, S, budget, sym=True, caps=None):
    R = len(S); n = v + R; X = v - 1; g = []
    for i, s in enumerate(S):
        for a, c in itertools.combinations(s, 2): g.append(swap(n, (a, c)))
        for j in range(i):
            if len(S[j]) == len(s): g.append(swap(n, (v + j, v + i), *zip(S[j], s)))
    t = prob(v, R, [list(range(v))], [list(range(R))], g if sym else [], budget, [(w, s + (X,)) for w, s in enumerate(S)])
    return t + ('\n'.join('%d %d' % caps.get(x, caps['rest']) for x in range(v)) + '\n' if caps else '')
def groups(*ks):
    o = []; s = 0
    for k in ks: o.append(tuple(range(s, s + k))); s += k
    return o
def run(name, t, slow=False):
    open('tmp/ctl.txt', 'w').write(t); e = {'SLOW': '1'} if slow else {}
    o = subprocess.run(['nice', '-n', '10', 'tmp/xc2', 'tmp/ctl.txt', '60'], capture_output=True, text=True, env=e).stdout.strip().split('\n')[-1]; print(name, '| slow' if slow else '| fast', '|', o, flush=True)
for slow in (0, 1):
    for sym in (1, 0):
        s = 'relabelling' if sym else 'no relabelling'
        run(f'16 in 5 weeks, all fours (exists), {s}', star(16, groups(3, 3, 3, 3, 3), (0, 0, 20), sym), slow)
        run(f'14 in 5 weeks, 1 double 8 trios 11 fours (exists), {s}', star(14, groups(2, 2, 3, 3, 3), (1, 8, 11), sym), slow)
        run(f'14 in 5 weeks, X and its partner have the double (exists), {s}', star(14, groups(1, 3, 3, 3, 3), (1, 8, 11), sym, {13: (1, 0), 0: (1, 0), 'rest': (0, 2)}), slow)
        run(f'14 in 5 weeks, 1/0/4 for all (ruled out in hybrid/README), {s}', star(14, groups(1, 3, 3, 3, 3), (7, 0, 14), sym), slow)
    run('15 in 7 weeks, all trios (Kirkman, exists)', star(15, groups(*[2] * 7), (0, 35, 0)), slow)
# splitting into parts must lose nothing: solutions over the parts add up to the unsplit count
import re
def split(name, t, parts, depth):
    open('tmp/ctl.txt', 'w').write(t); f = lambda *a: int(re.search(r'solutions (\d+)', subprocess.run(['nice', '-n', '10', 'tmp/xc2', 'tmp/ctl.txt', '200', *map(str, a)], capture_output=True, text=True).stdout.strip().split('\n')[-1]).group(1))
    print(name, '| unsplit', f(), '| parts', [f(i, parts, depth) for i in range(parts)], flush=True)
split('14 in 5 weeks, no relabelling', star(14, groups(2, 2, 3, 3, 3), (1, 8, 11), False), 6, 4)
split('15 in 7 weeks, relabelling', star(15, groups(*[2] * 7), (0, 35, 0)), 6, 7)
