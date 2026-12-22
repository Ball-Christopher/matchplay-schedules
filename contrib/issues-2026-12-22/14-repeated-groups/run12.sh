#!/bin/bash
# run12.sh REM : a half of the rounds, all pattern orders
export pat=10 fin=50 rep=40 rain=30 stay=5 opp=4 ssp=1.5 walk=0.03 gap=10 spr=60; unset FIXN EVEN
for t in $(seq $1 2 303); do for o in 012 102 120; do echo "$t $o $(nice -n 10 ./sa tmp/t12_${t}_$o 1 3000000 12 0.6 tmp/o12_${t}_$o | tail -1)"; done; done > tmp/s12_$1.txt
