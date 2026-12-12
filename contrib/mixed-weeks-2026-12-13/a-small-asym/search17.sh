#!/bin/zsh
# search17.sh COVER_BIN PYTHON workdir first_seed last_seed: 17 bowlers, 7 weeks, 0/5/2, until lanes are exact
H=${0:A:h}
for s in {$4..$5}; do
  nice -n 10 $1 17 44333,44333,44333,44333,44333,44333,44333 $s 1500000000 .24 > $3/$s.txt 2>> $3/log || { rm -f $3/$s.txt; continue }
  $2 $H/finish_cover.py $3/$s.txt 5 0-5-2 $3/$s.json "Simulated annealing (cover.c, seed $s, constant temperature 0.24, weeks 4 4 3 3 3) until every couple shares a lane pair; CP-SAT chose the scored night of each couple and exact lanes; tools/positions.py ordered the groups." 120 >> $3/log 2>&1
  grep -q '"lane_bowlers_off": 0' $3/$s.json 2>/dev/null && { echo EXACT $s >> $3/log; exit }
done
