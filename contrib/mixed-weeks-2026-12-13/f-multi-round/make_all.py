"""Build the season files from library rounds. python3 make_all.py [matched|annealed] [name filter]"""
import sys, os, json
from build_season import build, dump, HERE
import check_multi
h = lambda v, m: f'hybrid/files/v{v}_{m}.json'
a = lambda v, w, m: f'hybrid/asymmetric/draws/v{v}_{w}w_{m}.json'
JOBS = []        # (rounds, kind, seconds if annealed)
for L in (2, 3):
    for v, m in [(12, '0-4-1'), (18, '1-8-0'), (20, '4-0-5'), (21, '0-4-4_mixed'), (22, '3-0-6_mixed'), (23, '4-3-4_mixed'), (32, '1-0-10')]: JOBS.append(([h(v, m)] * L, ''))
    JOBS.append(([a(30, 11, '1-2-8')] * L, ''))
    for v, w, m in [(20, 7, '1-0-6'), (22, 8, '0-3-5'), (25, 10, '1-4-5'), (26, 10, '1-3-6'), (29, 11, '1-3-7'), (31, 12, '0-6-6'), (35, 12, '0-2-10'), (36, 12, '0-1-11'), (37, 14, '1-4-9'), (38, 14, '1-3-10')]:
        JOBS.append(([a(v, w, m)] * L, '_asym'))
JOBS += [([h(24, '0-10-1')] * 2, ''), ([h(24, '0-4-5')] * 2, ''), ([h(24, '0-10-1'), h(24, '0-4-5')], ''), ([h(36, '0-4-9')] * 2, ''), ([h(36, '2-0-11')] * 2, ''), ([h(35, '4-3-8_mixed')] * 2, ''), ([h(29, '4-6-4_mixed')] * 2, ''),
         (['4way/v28.json'] * 3, ''), (['4way/v40.json'] * 3, ''), (['4way/v28_vacant.json'] * 3, ''), (['4way/v40_vacant.json'] * 3, '')]
HARD = [([h(24, '0-1-7')] * 2, ''), ([h(36, '0-1-11')] * 2, ''), ([h(33, '0-4-8_mixed')] * 2, ''), ([h(24, '0-1-7'), h(24, '0-4-5')], ''), ([h(36, '0-1-11'), h(36, '0-4-9')], ''),
        ([h(24, '0-1-7')] * 3, ''), ([h(36, '0-1-11')] * 3, ''), ([h(33, '0-4-8_mixed')] * 3, ''), (['4way/v16.json'] * 3, ''), (['4way/v16_vacant.json'] * 3, ''),
        ([a(24, 8, '0-1-7')] * 2, '_asym'), ([a(24, 8, '0-1-7')] * 3, '_asym'), ([a(23, 8, '0-2-6')] * 2, '_asym'), ([a(23, 8, '0-2-6')] * 3, '_asym'), ([a(34, 12, '0-3-9')] * 2, '_asym'), ([a(34, 12, '0-3-9')] * 3, '_asym')]
which = sys.argv[1] if len(sys.argv) > 1 else 'matched'; flt = sys.argv[2] if len(sys.argv) > 2 else ''; sec = float(sys.argv[3]) if len(sys.argv) > 3 else 60; seed = int(sys.argv[4]) if len(sys.argv) > 4 else 1
for rounds, suf in (JOBS if which == 'matched' else HARD):
    tmp = os.environ['TMP_OUT'] + f'/{os.getpid()}.json'
    d = build(rounds, sec=sec if which != 'matched' else 12, seed=seed, how='auto' if which == 'matched' else 'anneal'); how = d.pop('lanes_by')
    d['rounds'] = rounds; d['method'] = 'One-meeting rounds (`rounds`) joined by build_season.py: ' + ('rounds 2.. relabelled by bipartite matching under a lane-pair permutation, weekly groups otherwise unchanged' if how == 'matched' else 'rounds 2.. relabelled and lane pairs reassigned by annealing over the whole season (season.cpp)') + '; positions by equitable edge-colouring (tools/positions.py).'
    dump(d, tmp); r = check_multi.check(tmp); name = f"v{r['v']}_{r['weeks']}w_{'-'.join(map(str, r['mix_1_2_3'][0]))}{suf}.json"
    if flt and flt not in name: os.remove(tmp); continue
    key = lambda r: (not r['valid'], r['lanes_off'], sum(r['repeated_groups'].values()))
    old = check_multi.check(HERE + '/' + name) if os.path.exists(HERE + '/' + name) else None
    if old is None or key(r) < key(old): os.replace(tmp, HERE + '/' + name)
    print(how, name, {k: r[k] for k in ('valid', 'errors', 'blocks', 'lanes_off', 'lanes_off_after_blocks', 'lane_visits_min_max', 'lane_pairs', 'pos_spread', 'wrapped', 'prefix_spread', 'repeated_groups')}, flush=True)
