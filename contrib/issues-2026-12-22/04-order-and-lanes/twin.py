"""twin.py DST SRC : files that hold the same weeks as an oil file in the library (4way/v20 = v20_oil, and so on) take the new weeks too."""
import sys, json, re
from finish import NOTE, HERE, LIB
def twin(dst, src):
    a = json.loads((LIB / f'{dst}.json').read_text()); assert a['weeks'] == json.loads((LIB / f'{src}.json').read_text())['weeks']
    s = json.loads((HERE / 'draws' / (src.replace('/', '_') + '.json')).read_text())
    v, k, W = a['players'], a['group'], s['weeks']; R = range(1, v + 1); lc = {str(p): [sum(p in w[l * k:l * k + k] for w in W) for l in range(v // k)] for p in R}
    s.setdefault('lane_counts', lc); s.setdefault('position_counts', {str(p): [sum(w.index(p) % k == q for w in W) for q in range(k)] for p in R})
    for q in ('weeks', 'lane_counts', 'position_counts', 'prefix_spread', 'lane_balance_exact', 'lane_off_bowlers', 'worst_prefix_spread', 'position_prefix_spread', 'prefix_position_spread'):
        if q in a:
            assert q in s, q; a[q] = s[q]
    if 'blocks' in a: assert a['blocks'] == s['blocks']
    a['method'] = a.get('method', '').rstrip() + ' ' + NOTE + '.'; o = HERE / 'draws' / dst.replace('/', '_'); o.with_suffix('.json').write_text(json.dumps(a, indent=1) + '\n')
    h, t = (LIB / f'{dst}.toml').read_text().split('[schedule]', 1); o.with_suffix('.toml').write_text(h.rstrip('\n') + f'\n# {NOTE}.\n[schedule]' + t.split('weeks = [')[0] + 'weeks = [\n' + ''.join(f'  {json.dumps(w)},\n' for w in a['weeks']) + ']\n'); print(dst, '=', src)
twin(*sys.argv[1:3])
