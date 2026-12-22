#!/bin/bash
# Controls for the shapes without a five-cycle: the same program on eight blocks (50 bowlers), and nine blocks for 40 bowlers.
for s in "5 6 1 0" "5 4 2 0" "5 2 3 0" "5 0 4 0" "4 9 0 0" "4 7 1 0" "4 5 2 0" "4 3 3 0" "4 1 4 0"; do
  set -- $s; f=ctl_$1$2$3$4.txt; timeout 120 nice -n 10 ./z10 $s 0 1 2>/dev/null > $f
  echo "K $1 shape $2 $3 $4: $(python3 expand.py $s < $f | python3 gen8.py $1 $(($2+2*$3+5*$4))) $(grep -o 'END.*' $f | cut -c1-150)"; rm $f
done
