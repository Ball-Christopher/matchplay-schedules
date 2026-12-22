#!/bin/zsh
# all programs (macOS, arm64); the scripts call the searches by these names
cd "$(dirname "$0")"; C="clang -O3 -march=native"; mkdir -p work
${=C} -framework Accelerate -o share42fast fast.c; ${=C} -o share42order order.c; ${=C} -o dfs dfs.c; ${=C} -o dfs2 dfs2.c
