"""Short table: per size and meetings, the fewest-week season file here, regular and (if shorter) asymmetric."""
import glob, os, io, contextlib
import check_multi
with contextlib.redirect_stdout(io.StringIO()): import tabulate as T
R = [(check_multi.check(f), '_asym' in f) for f in glob.glob(T.HERE + '/v*.json')]
def cell(r, a): return f"**{r['weeks']}** ({'/'.join(map(str, r['mix_1_2_3'][0]))}, {r['lane_pairs']} lanes, {str(r['lanes_off']) + ' off' if r['lanes_off'] else 'exact'}{'' if all(r['round_fair']) else ', season-fair'})"
for L in (2, 3):
    print(f'\n**{L} meetings, {L} patterns: weeks** (mix of nights scoring 1/2/3 opponents)\n\n| v | library weeks/patterns | regular groups | asymmetric, where shorter |\n|--:|---|---|---|')
    for v in range(11, 41):
        c = [[r for r, a in R if r['v'] == v and r['lambda'] == L and a == k] for k in (False, True)]; key = lambda r: (r['weeks'], r['lanes_off'], r['mix_1_2_3'][0][0])
        reg, asy = (min(x, key=key, default=None) for x in c); lib = T.lib[v, L]
        if asy and reg and asy['weeks'] >= reg['weeks'] and not (asy['weeks'] == reg['weeks'] and asy['lanes_off'] < reg['lanes_off']): asy = None
        if not reg and not asy: continue
        best = sorted({(w, p) for w, p, _ in lib if not any(a <= w and b <= p and (a, b) != (w, p) for a, b, _ in lib)})
        print(f"| {v} | {'; '.join(f'{w}/{p}' for w, p in best) or '-'} | {cell(reg, 0) if reg else '-'} | {cell(asy, 1) if asy else ''} |")
