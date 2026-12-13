#!/bin/zsh
# 12 bowlers: other designs with a clash-free 4+3+4 split (CP-SAT, groups only), each then laned
# for exact season balance and least pattern excess (lanes_joint.py).
cd "$(dirname "$0")"
for sd in 1 2 3 4 5 6 7 8; do
  SEED=$sd uv run --with ortools==9.15.6755 python v12_sat.py none 120 1 work/d12_$sd.json || continue
  [ -f work/d12_$sd.json ] && NOSTAY=0 uv run --with ortools==9.15.6755 python lanes_joint.py work/d12_$sd.json work/d12l_$sd.json 60 1
done
