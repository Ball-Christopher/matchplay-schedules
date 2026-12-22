#!/bin/zsh
# Complete searches of symmetric draws (see README). Build symex first; python3 groups.py writes work/g.
cd "$(dirname "$0")"; X="nice -n 10 ./symex"; L=400000000
echo "== controls: must find draws"; ${=X} 9 1 work/g/9_c9x1 $L | tail -1; ${=X} 9 1 work/g/9_c3x3 $L 0 work/g/N9_c3x3 2>/dev/null | tail -1; ${=X} 6 3 work/g/6_r6x1 $L 60 | tail -1
echo "== 8 pairs, gap 1: every symmetry of order two"; for q in c2x1 c2x2; do ${=X} 8 1 work/g/8_$q $L | tail -1; done
for q in c2x3 c2x4 r2x1 r2x2 r2x3 r2x4; do ${=X} 8 1 work/g/8_$q $L 0 work/g/N8_$q 2>/dev/null | tail -1; done; ONE=1 ${=X} 8 1 work/g/8_R $L 0 work/g/8_id 2>/dev/null | tail -1
echo "== 10 pairs, gap 1"; for q in c10x1 d5 d5r z10r r10x1 f20 f20r; do ${=X} 10 1 work/g/10_$q $L | tail -1; done
for q in c5x1 c5x2 c4x2 r4x2 c2x3; do ${=X} 10 1 work/g/10_$q $L 0 work/g/N10_$q 2>/dev/null | tail -1; done
echo "== 6 pairs, gap 2, at most 17 repeats"; for q in c3x1 c3x2 c4x1 c6x1 r4x1 r6x1 c2x2R c2x3R; do ${=X} 6 2 work/g/6_$q $L 17 | tail -1; done
echo "== 6 pairs, gap 3: control on the same limits"; ${=X} 6 3 work/g/6_c2x3 3000000 17 work/g/N6_c2x3 2>/dev/null | tail -1; ${=X} 6 3 work/g/6_r2x3 3000000 17 work/g/N6_r2x3 2>/dev/null | tail -1
