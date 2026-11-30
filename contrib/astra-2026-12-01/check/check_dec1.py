"""Independent check of Astra's 1 December 2026 changes (written without model.py)."""
import json, re, subprocess, sys
from collections import Counter, defaultdict
from itertools import combinations
from math import ceil

ROOT = sys.argv[1]

def cyc(K):
    return list(range(0, K, 2)) + list(range(1, K, 2))   # 0-based positions

def score(draw):
    B, M, K = len(draw), len(draw[0]), len(draw[0][0])
    n = M * K
    meet, fol = Counter(), Counter()
    vis = defaultdict(Counter); pos = defaultdict(Counter)
    c = cyc(K)
    for blk in draw:
        assert sorted(x for g in blk for x in g) == list(range(1, n + 1))
        for p, g in enumerate(blk):
            for a, b in combinations(sorted(g), 2):
                meet[a, b] += 1
            for i, a in enumerate(g):
                vis[a][p] += 1; pos[a][i] += 1
            for j in range(K):
                fol[g[c[j]], g[c[j - 1]]] += 1   # (follower, followed)
    spread = max(max(vis[a][p] for p in range(M)) - min(vis[a][p] for p in range(M)) for a in range(1, n + 1))
    mm = max(meet.values())
    mf = max(v for (a, b), v in fol.items() if a != b)
    minmeet = min(meet[a, b] for a, b in combinations(range(1, n + 1), 2))
    pspread = max(max(pos[a][i] for i in range(K)) - min(pos[a][i] for i in range(K)) for a in range(1, n + 1))
    return dict(spread=spread, mm=mm, mf=mf, minmeet=minmeet, pspread=pspread,
                lb_spread=0 if B % M == 0 else 1,
                lb_mm=ceil(B * (K - 1) / (n - 1)), lb_mf=ceil(B / (n - 1)))

new = {s['id']: s for s in json.load(open(f'{ROOT}/qualifying/schemes.json'))['schemes']}
old_txt = subprocess.run(['git', '-C', ROOT, 'show', 'HEAD:qualifying/schemes.json'], capture_output=True, text=True).stdout
old = {s['id']: s for s in json.loads(old_txt)['schemes']}

print('== schemes changed vs HEAD ==')
changed = [i for i in new if i not in old or new[i]['draw'] != old[i]['draw']]
for i in changed:
    s = score(new[i]['draw']); o = score(old[i]['draw']) if i in old else None
    flag = 'OK' if (s['spread'] == s['lb_spread'] and s['mm'] == s['lb_mm'] and s['mf'] == s['lb_mf']) else 'NOT AT BOUND'
    print(f"{i:12} spread {s['spread']} meet {o and o['mm']}->{s['mm']} (lb {s['lb_mm']}) follow {o and o['mf']}->{s['mf']} (lb {s['lb_mf']}) minmeet {s['minmeet']} pos {s['pspread']}  {flag}")
    st = new[i]['score']
    assert (st['pair_spread'], st['max_meet'], st['max_follow'], -st['neg_min_meet'], st['pos_spread']) == (s['spread'], s['mm'], s['mf'], s['minmeet'], s['pspread']), i

print('== markdown tables vs schemes.json ==')
def md_tables(path):
    out, cur, head = {}, None, None
    for line in open(path):
        m = re.match(r'#+ (\d+) lane pairs of (\d+), (\d+) blocks', line) or \
            re.match(r'#+ (Eight|Nine|Eleven)-block draw for (\d+) bowlers', line)
        if m:
            if m.lastindex == 3:
                M, K, B = map(int, m.groups())
            else:
                B = {'Eight': 8, 'Nine': 9, 'Eleven': 11}[m.group(1)]; n = int(m.group(2)); K = 3; M = n // 3
            cur = f'M{M}_K{K}_B{B}'; out[cur] = []; continue
        if cur and re.match(r'\| \d+ \|', line):
            cells = [c.strip() for c in line.strip().strip('|').split('|')][1:]
            out[cur].append([list(map(int, c.split())) for c in cells])
        elif cur and out[cur] and not line.startswith('|'):
            cur = None
    return out
tabs = md_tables(f'{ROOT}/qualifying/qualifying-draws-2026-12-01.md')
tabs.update(md_tables(f'{ROOT}/qualifying/README.md'))
for k, d in tabs.items():
    print(k, 'matches' if new[k]['draw'] == d else 'DIFFERS', '' if k in changed else '(unchanged id)')
print('changed but no table:', [i for i in changed if i not in tabs])

print('== balanced positions 448 / 640 ==')
lines = open(f'{ROOT}/contrib/astra-2026-11-24/large_schedules.md').read().split('## 640 bowlers')
for n, sec in ((448, lines[0]), (640, lines[1])):
    orig = [[list(map(int, g.split())) for g in l.split('. ', 1)[1].split('|')]
            for l in sec.splitlines() if re.match(r'\d+\. ', l)]
    d = json.load(open(f'{ROOT}/contrib/balanced-positions/index1_{n}.json'))
    W = [[w[i:i + 4] for i in range(0, len(w), 4)] for w in d['weeks']]
    assert len(W) == len(orig), (len(W), len(orig))
    same = all(sorted(a) == sorted(b) for wa, wb in zip(W, orig) for a, b in zip(wa, wb))
    meet = Counter(p for w in W for g in w for p in combinations(sorted(g), 2))
    lanes = defaultdict(Counter); pos = defaultdict(Counter); worst = 0
    for w in W:
        for L, g in enumerate(w):
            for i, a in enumerate(g):
                lanes[a][L] += 1; pos[a][i] += 1
        worst = max(worst, max(max(pos[a][i] for i in range(4)) - min(pos[a][i] for i in range(4)) for a in pos))
    final = Counter(pos[a][i] for a in pos for i in range(4))
    nl = len(W[0])
    lr = Counter(lanes[a][L] for a in range(1, n + 1) for L in range(nl))
    print(n, f'weeks {len(W)}, same groups on same lanes: {same}, couples {len(meet)} of {n*(n-1)//2} max {max(meet.values())}, '
          f'lane visits {dict(lr)}, worst prefix position spread {worst}, final position counts {dict(final)}')
