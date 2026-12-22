"""Input for ../../13-round-lanes/rounds.cpp: rounds_in.py R L maxwraps (13-week round R times); and back: rounds_in.py R L sol.txt out (join.cpp's format, last SOL line)"""
import json, sys
W = json.load(open('weeks_b.json')); R, L = int(sys.argv[1]), int(sys.argv[2]); S = [sorted(range(len(w)), key=lambda i: -len(w[i])) for w in W]
if len(sys.argv) == 4:
    print(38, L, R); print(*[13] * R); print(0, 0, sys.argv[3])
    for r in range(R):
        for w, s in zip(W, S): print(len(w), *[' '.join(map(str, [min(i, L - 1), len(w[g])] + [p - 1 for p in w[g]])) for i, g in enumerate(s)])
    for r in range(R): print(*[0] * 38)
else:
    x = [l for l in open(sys.argv[3]) if l.startswith('SOL')][-1].split('|'); o, l, n = [list(map(int, y.split())) for y in x[1:4]]; it = iter(l); lane = []
    for r in range(R):
        for s in S:
            d = {g: next(it) for g in s}; lane.append([d[g] for g in range(len(s))])
    with open(sys.argv[4], 'w') as f:
        for w in o: print(w // 13, w % 13, *lane[w], file=f)
        for r in range(R): print(*[p + 1 for p in n[38 * r:38 * r + 38]], file=f)
