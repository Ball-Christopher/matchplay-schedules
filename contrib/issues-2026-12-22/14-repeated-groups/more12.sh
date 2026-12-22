export pat=10 fin=50 rep=40 rain=30 stay=5 opp=4 ssp=1.5 walk=0.03 gap=10 spr=60; unset FIXN EVEN
for s in $(seq $1 2 60); do for o in 012 102 120; do echo "$s $o $(nice -n 10 ./sa tmp/t12_111_$o $s 4000000 12 0.5 tmp/o12_111_$o.$s | tail -1)"; done; done > tmp/m12_$1.txt
