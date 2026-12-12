"""Re-resolve the blocks of a found draw into weeks of at most MAXG groups. usage: MAXG=8 reres.py in out secs"""
import json, sys
src, out, T = sys.argv[1:4]; W = json.load(open(src))['weeks']; bl = [tuple(p - 1 for p in g) for w in W for g in w]
v = max(map(max, bl)) + 1; mix = [sum(0 in b and len(b) == s for b in bl) for s in (2, 3, 4)]
sys.argv = ['cyc.py', str(v), f'Z{v}', *map(str, mix), '0', '1', out, T]
import multiprocessing as mp; mp.set_start_method('fork')
_e = sys.exit; sys.exit = lambda *a: None
try: import cyc
except Exception as e: raise
cl, x = cyc.resolve(bl); r = cyc.solve(cl)
if isinstance(r, (str, bool)): print(r)
else:
    Q = set(r); json.dump({'weeks': [[[p + 1 for p in bl[b]] for b in range(len(bl)) if x(b, w) in Q] for w in range(len(W))]}, open(out, 'w')); print('FOUND')
