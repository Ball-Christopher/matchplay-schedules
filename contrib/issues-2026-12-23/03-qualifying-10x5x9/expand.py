"""BASE lines of z10 -> SOL lines (lane of each bowler, block by block). usage: expand.py K fixed swapped five < file"""
import sys
K, NF, NS, NV = map(int, sys.argv[1:5]); N = 10*K; B = NF+2*NS+5*NV
for line in sys.stdin:
    if not line.startswith('BASE'): continue
    g = [list(map(int, s.split())) for s in line.split('|')[1:]]
    # order in which z10 prints: with swapped couples, the first two couples, fixed blocks, other couples, five-cycle; else fixed, five
    kinds = (['s']*min(NS, 2)+['f']*NF+['s']*(NS-2) if NS else ['f']*NF)+['v']*NV
    L = [[None]*N for _ in range(B)]; b = i = 0
    def put(blk, s, grp):
        for x in grp:
            p = 10*(x//10)+(s-x) % 10; assert L[blk][p] is None; L[blk][p] = s
    for k in kinds:
        if k == 'f':
            for s in range(10): put(b, s, g[i])
            b += 1; i += 1
        elif k == 's':
            for s in range(10): put(b+s % 2, s, g[i]); put(b+(s+1) % 2, s, g[i+1])
            b += 2; i += 2
        else:
            for j in range(5):
                for s in range(10): put(b+(j+s) % 5, s, g[i+j])
            b += 5; i += 5
    print('SOL', f'{NF}+2x{NS}+5x{NV}', *[l for r in L for l in r])
