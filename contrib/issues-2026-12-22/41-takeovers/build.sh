#!/bin/zsh
# all programs (macOS, arm64). fast.c is one program; the scripts call it under several names
cd "$(dirname "$0")"; C="clang -O3 -march=native"
${=C} -framework Accelerate -o sa sa.c; ${=C} -framework Accelerate -o fast fast.c; for n in fast2 fast3 fast4 seat; do cp fast $n; done
for p in order relay six six2 symex; do ${=C} -o $p $p.c; done
mkdir -p work; python3 groups.py > /dev/null
