"""Results table of the season files in this folder, from check_multi.py, against the library entries in tabulate.py."""
import glob, os, io, contextlib, re, json
import check_multi
with contextlib.redirect_stdout(io.StringIO()): import tabulate as T
H = T.HERE; rows = []
for f in glob.glob(H + '/v*.json'):
    r = check_multi.check(f); assert r['valid'], (f, r['errors'])
    if r['lambda'] == 1: continue
    v, L, w, p = r['v'], r['lambda'], r['weeks'], len(r['blocks']); lib = T.lib[v, L]
    old = min((x for x in T.one[v] if x[2] != 'asym'), default=None); olda = min(T.one[v], default=None)
    rows.append((L, v, w, os.path.basename(f)[:-5], '+'.join(map(str, r['blocks'])), '/'.join(map(str, r['mix_1_2_3'][0])), 'yes' if '_asym' in f else '', r['lane_pairs'],
                 r['lanes_off'] or 'exact', r['wrapped'] or '', sum(r['repeated_groups'].values()) or '', '' if all(r['round_fair']) else 'season only',
                 '; '.join(f'{a}/{b}' for a, b in sorted({(a, b) for a, b, _ in lib if not any(c <= a and d <= b and (c, d) != (a, b) for c, d, _ in lib)})) or 'none',
                 T.verdict(w, p, lib) if lib else f'none; repeating the shortest library round takes {L * olda[0]}' if olda else 'none'))
for L in (2, 3):
    print(f'\n### {L} meetings per couple\n\n| v | weeks | file | patterns | season mix | asym | lane pairs | bowlers off | wrapped | repeated groups | equal mix | library weeks/patterns | against it |\n|--:|--:|---|---|---|---|--:|---|--:|--:|---|---|---|')
    for r in sorted(r for r in rows if r[0] == L): print('| ' + ' | '.join(map(str, (r[1], r[2], f'`{r[3]}`') + r[4:])) + ' |')
