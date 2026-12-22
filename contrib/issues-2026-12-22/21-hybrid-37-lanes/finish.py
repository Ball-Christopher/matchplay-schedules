"""usage: ./order g37.txt < sols.txt | paste -d# - sols.txt | python3 finish.py g37.txt out.json
Takes the solution with the fewest same-lane moves (then least walking), puts the weeks in that order and balances positions."""
import sys, json, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../../../tools'); from positions import assign
t = iter(open(sys.argv[1]).read().split()); v, n, R = (int(next(t)) for _ in range(3))
G = [[[int(next(t)) for _ in range(int(next(t)))] for _ in range(n)] for _ in range(R)]
best = min((l for l in sys.stdin if 'SOL' in l), key=lambda l: tuple(map(int, l.split('|')[0].split())))
o, s = best.split('#'); print('stays, walk', o.split('|')[0])
at = [list(map(int, x.split())) for x in s.split('|')[1:]]
W = [[G[w][b] or None for b in at[w]] for w in map(int, o.split('|')[1].split())]
for k in (3, 4):
    q = assign([[g for g in w if g and len(g) == k] for w in W], k)
    for w, a in zip(W, q):
        it = iter(a)
        for i, g in enumerate(w):
            if g and len(g) == k: w[i] = next(it)
json.dump({'players': v, 'lane_pairs': n, 'mix_2_3_4': [0, 6, 8],
           'method': 'Points Z_6 x 6 + 1 fixed, weeks 3 + 3 + 2 + 2 + 2 + 2; base weeks by orbit annealing (contrib/mixed-weeks-2026-12-13/d-hybrid-34-38). Lanes: parallel tempering aimed at the wrong visits (contrib/issues-2026-12-22/21-hybrid-37-lanes/ptf.c). Week order: exact dynamic program. Positions: edge colouring (tools/positions.py).',
           'weeks': W}, open(sys.argv[2], 'w'), indent=1)
