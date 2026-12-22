#!/bin/zsh
# pipe.sh list : for each season (labelled designs), every class of symmetry of order 3 that keeps three weeks: how many bowlers can be exact
mkdir -p tmp/el tmp/L2
for f in $(awk '{print $1}' $1); do b=$(basename $f .txt); uv run -q --with pynauty python elems.py $f tmp/el/$b > tmp/el/$b.info
 grep "fixed weeks 3$" tmp/el/$b.info | while read _ k _ _ fb _ _ kt rest; do F=$kt
  for m in "8 0" "7 1" "7 0"; do set -- ${=m}; [ $2 -gt $fb ] && continue; r=$(MAXV=4 tmp/sex3 $f tmp/el/$b.$k.txt $F $1 $2 tmp/x_$b tmp/L2/${b}_$k.$1$2 | tail -2 | tr '\n' ' '); echo "$b class $k F$F $r"; [[ $r == *" 0 possible"* ]] || break; done; done; done
