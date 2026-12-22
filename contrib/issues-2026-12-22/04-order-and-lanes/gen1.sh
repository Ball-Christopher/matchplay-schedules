#!/bin/zsh
# gen1.sh NAME TAG seed restarts orderMoves GEN GT0 GT1 wStay : random exact symmetric lanes, week order annealed on each
x=$1; export SYM=in/$x.sym GEN=$6 GT0=$7 GT1=$8 PX=${PX:-0.7}
nice -n 10 ./joint5 in/$x.txt $3 $4 $5 3 .12 3 .1 $9 .35 .003 1 0 > out/${2}_$x 2>/dev/null
echo "== $x $2 exact $(grep -c END out/${2}_$x)/$4"; grep END out/${2}_$x | sort -k2n | head -3 | cut -c1-50; grep BEST out/${2}_$x | tail -1 | cut -c1-50
