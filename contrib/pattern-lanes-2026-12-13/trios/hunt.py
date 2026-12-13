"""Make many gen_rot designs and keep those whose three patterns can each be laned with
zero excess (CP-SAT feasibility per pattern, time-limited).
usage: hunt.py L n1 n2 n3 seed_from seed_to seconds_per_block tag"""
import sys, subprocess, os
from lanelib import *
L, n1, n2, n3, s0, s1, tl, tag = *map(int, sys.argv[1:7]), float(sys.argv[7]), sys.argv[8]
here = os.path.dirname(os.path.abspath(__file__))
for seed in range(s0, s1):
    f = f'{here}/work/{tag}_{seed}.json'
    r = subprocess.run([sys.executable, f'{here}/gen_rot.py', str(L), str(n1), str(n2), str(n3), str(seed), '300', f], capture_output=True, text=True)
    if r.returncode: print(seed, 'no design', r.stdout.strip()[-60:], flush=True); continue
    v, L_, blocks, weeks = load(f); res = []; a = blocks[0]
    for b in blocks[1:]:
        st, _, _, _ = lane_block(v, L, weeks[a:a + b], tl, workers=1, target=0); res.append(st); a += b
        if st != 'OPTIMAL': break
    if all(x == 'OPTIMAL' for x in res):
        st, _, _, _ = lane_block(v, L, weeks[:blocks[0]], 3 * tl, workers=1, target=0); res.insert(0, st)
    print(seed, res, flush=True)
    if not (len(res) == 3 and all(x == 'OPTIMAL' for x in res)): os.remove(f)
