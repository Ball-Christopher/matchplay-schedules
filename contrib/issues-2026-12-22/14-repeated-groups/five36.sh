# five36.sh PATWEIGHT SEED MOVES T0 T1 : season lanes first for the five-pattern 36 (names, groups and weeks fixed)
FIXN=1 pat=$1 fin=${6:-30} stay=0.5 opp=0.5 ssp=0.2 walk=0 gap=5 rain=0 spr=60 nice -n 10 ./sa tmp/D36t_0 $2 $3 $4 $5 tmp/M36_$2 > tmp/M36_$2.log
