"""Control: every draw found by annealing must be in the complete list. usage: member.py K BASEFILE SOLFILE (nine blocks)"""
import sys
from itertools import permutations
K = int(sys.argv[1]); P = list(permutations(range(K)))
def canon(g):          # g: set of nine base groups of (type, offset); block assembly ignored
    miss = [(set(range(10))-{o for q in g for t, o in q if t == u}).pop() for u in range(K)]
    return min(tuple(sorted(tuple(sorted((pi[t], a*(o-miss[t]) % 10) for t, o in q)) for q in g)) for a in (1, 3, 7, 9) for pi in P)
full = set(); n = 0
for l in open(sys.argv[2]):
    if l.startswith('BASE'): n += 1; full.add(canon([[(int(x)//10, int(x) % 10) for x in s.split()] for s in l.split('|')[1:]]))
hit = tot = 0; an = set()
for l in open(sys.argv[3]):
    if not l.startswith('SOL'): continue
    v = list(map(int, l.split()[2:])); N = 10*K; L = [v[N*b:N*b+N] for b in range(9)]
    c = canon({frozenset((p//10, (m-p % 10) % 10) for p in range(N) if L[b][p] == m) for b in range(9) for m in range(10)})
    tot += 1; hit += c in full; an.add(c)
print(sys.argv[2], 'ended' if 'END' in open(sys.argv[2]).read() else 'NOT ENDED', 'lines', n, 'classes', len(full), '| annealed draws', tot, 'classes', len(an), 'in the list', hit)
