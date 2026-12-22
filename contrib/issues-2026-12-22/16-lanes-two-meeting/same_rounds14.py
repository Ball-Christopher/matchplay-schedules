"""Are class14's rounds all renamings of the published ones? Uses same_groups.py's explicit backtracking."""
import sys; from itertools import combinations; from collections import Counter
sys.argv = ['x', 'v14_11w_2-3-6.json', '../../../hybrid/seasons/v14_11w_2-3-6.json']; sys.dont_write_bytecode = True
import same_groups as s
pub = [r for _, r in s.rounds(sys.argv[2])]
for i in (1, 2):
    for l in open(f'tmp/round{i}.sol'):
        R = [[frozenset(map(int, g.split())) for g in w.split(',') if g.strip()] for w in l.strip().split(';') if w]
        assert all(sum(map(len, w)) == 14 for w in R) and len({frozenset(c) for w in R for g in w for c in combinations(g, 2)}) == 91
        print('round', i, 'renaming of the published one:', s.iso(14, R, pub[i - 1]))
