#!/bin/bash
# sweep.sh SECONDS SEED < case list; one line of output per case
while read -r c; do echo "case $c | $(python3 gens.py $c | nice -n 10 ./sag $2 $1 ${T0:-0.35} ${T1:-0.22} ${N:-1e7} 2>&1 | tr '\n' ' ')"; done
