"""Last step: keep groups, patterns and each week's lanes; choose the order of the patterns
and of the weeks inside each pattern (and rename lane pairs for the whole round) so that
nobody stays on a lane pair in consecutive weeks, the couple-meeting spread never exceeds 2,
few couples meet in consecutive weeks, and the walk between lane pairs is short.
usage: finalize.py raw.json out.json [seconds_per_order] [seeds]"""
import sys, json, os, subprocess, itertools, re, tempfile
here = os.path.dirname(os.path.abspath(__file__))
src, dst = sys.argv[1], sys.argv[2]; secs = sys.argv[3] if len(sys.argv) > 3 else '10'; seeds = int(sys.argv[4]) if len(sys.argv) > 4 else 2
d = json.load(open(src)); B = d['blocks']; st = [sum(B[:i]) for i in range(len(B))]
best = None
for order in sorted(set(itertools.permutations(range(len(B)))), key=lambda o: [-B[i] for i in o]):
    if os.environ.get('KEEPORDER') and list(order) != list(range(len(B))): continue
    e = dict(d); e['blocks'] = [B[i] for i in order]; e['weeks'] = [w for i in order for w in d['weeks'][st[i]:st[i] + B[i]]]
    for seed in range(seeds):
        with tempfile.TemporaryDirectory() as tmp:
            json.dump(e, open(tmp + '/in.json', 'w'))
            r = subprocess.run([here + '/anneal', tmp + '/in.json', tmp + '/out.json', secs, str(seed + 1), os.environ.get('WALKW', '0.3')], capture_output=True, text=True, env=dict(os.environ, FIXLANES='1', T0='30'))
            mm = re.search(r'season (\d+) pattern-excess (\d+) stay (\d+) over2 (\d+) consec (\d+) spread (\d+) walk ([\d.]+)', r.stdout)
            key = (int(mm[3]), int(mm[4]), int(mm[5]), float(mm[7]), [-b for b in e['blocks']])
            print(e['blocks'], 'seed', seed + 1, 'stay %s over2 %s consec %s walk %s' % (mm[3], mm[4], mm[5], mm[7]), flush=True)
            if best is None or key < best[0]: best = (key, json.load(open(tmp + '/out.json')))
out = best[1]; out['method'] = d.get('method', '') + ' Then finalize.py: order of patterns and of weeks within patterns, and lane names, by annealing (same-lane repeats, prefix spread, consecutive-week couples, walk).'
json.dump(out, open(dst, 'w'), indent=1)
