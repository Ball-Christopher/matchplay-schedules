"""For each 16_4 configuration: write its groups (16 fours, 24 unmet couples) and run joint.py on them. usage: j16.py K TIME [ids]"""
import json, sys, itertools, subprocess
C = json.load(open('tmp/conf16.json')); K, T = sys.argv[1], sys.argv[2]
for i, B in enumerate(C):
    if len(sys.argv) > 3 and str(i) not in sys.argv[3].split(','): continue
    met = {p for b in B for p in itertools.combinations(sorted(b), 2)}
    P = [p for p in itertools.combinations(range(16), 2) if p not in met]; assert len(P) == 24
    g = [[x + 1 for x in b] for b in B] + [[a + 1, b + 1] for a, b in P]
    json.dump({'players': 16, 'weeks': [g] + [[] for _ in range(6)]}, open(f'tmp/g16_{i}.json', 'w'))
    a = ['--atmost', K] if K != '-' else []
    r = subprocess.run(['nice', '-n', '10', sys.executable, '../../mixed-weeks-2026-12-13/e-lanes/joint.py', f'tmp/g16_{i}.json', f'tmp/o16_{i}.json', '4', T, '1', '1'] + a, capture_output=True, text=True)
    print(i, r.stdout.strip().replace('\n', ' | ')[-200:], r.stderr[-300:], flush=True)
