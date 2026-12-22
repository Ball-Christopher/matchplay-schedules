#!/bin/bash
# six.sh V MOVES SEEDS... : every order of the three patterns
export pat=20 fin=40 rep=20 rain=12 stay=6 opp=5 ssp=2 walk=0.05 gap=15 EVEN=1
v=$1;M=$2;shift 2
for o in 012 021 102 120 201 210; do python3 six.py $v tmp/n${v}_$o $o; for s in "$@"; do echo "$v $o $s $(nice -n 10 ./sa tmp/n${v}_$o $s $M 15 0.5 tmp/N${v}_${o}_$s | tail -1)"; done; done > tmp/six$v.txt
