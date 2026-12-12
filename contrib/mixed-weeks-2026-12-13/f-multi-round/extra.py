"""Seasons from the rounds found in the neighbouring folders of this search (a- to e-)."""
import glob, os, sys, re
from build_season import build, dump, HERE
import check_multi      # usage: extra.py [regex on the file path]
pat = sys.argv[1] if len(sys.argv) > 1 else ''
files = [f for d in ('a-small-asym', 'b-hybrid-12-24', 'c-hybrid-25-32', 'd-hybrid-34-38', 'e-lanes') for f in sorted(glob.glob(f'{HERE}/../{d}/v*w_*.json')) if re.search(pat, f)]
for f in files:
    asym = 'asym' in '/'.join(f.split('/')[-2:])
    for L in (2, 3):
        d = build([os.path.abspath(f)] * L, sec=25); how = d.pop('lanes_by'); d['rounds'] = ['contrib/mixed-weeks-2026-12-13/' + '/'.join(f.split('/')[-2:])] * L
        d['method'] = f'One-meeting rounds (`rounds`) joined by build_season.py (lane pairs {how}).'
        t = os.environ['TMP_OUT'] + '/extra.json'; dump(d, t); r = check_multi.check(t); name = f"v{r['v']}_{r['weeks']}w_{'-'.join(map(str, r['mix_1_2_3'][0]))}{'_asym' if asym else ''}.json"
        old = check_multi.check(HERE + '/' + name) if os.path.exists(HERE + '/' + name) else None
        key = lambda r: (not r['valid'], r['lanes_off'], sum(r['repeated_groups'].values()))
        if old is None or key(r) < key(old): os.replace(t, HERE + '/' + name)
        print(how, name, {k: r[k] for k in ('valid', 'errors', 'blocks', 'lanes_off', 'lane_visits_min_max', 'lane_pairs', 'pos_spread', 'prefix_spread', 'repeated_groups')}, flush=True)
