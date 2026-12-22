#!/bin/sh
# Rebuild the three seasons into out/ (about 5 CPU minutes). Leaves the kept files alone.
set -e; cd "$(dirname "$0")"; mkdir -p tmp out; H=../../../hybrid
for x in match22 match29 fast exact14 class14 lanesonly; do c++ -O3 -march=native -std=c++17 -w $x.cpp -o tmp/$x; done
python3 prep.py $H/files/v29_4-6-4_mixed.json > tmp/r29.txt; python3 prep.py $H/files/v22_3-0-6_mixed.json > tmp/r22.txt
nice -n 10 tmp/match29 tmp/r29.txt 7 3000 > tmp/m29.txt
RM=1 nice -n 10 tmp/fast tmp/r29.txt tmp/r29.txt tmp/m29.txt 3 20 1000000 12 4 5 2 .2 > tmp/k29; python3 write.py tmp/r29.txt tmp/r29.txt tmp/k29 out/v29.json x a b
nice -n 10 tmp/match22 tmp/r22.txt 1 ${LAYOUTS:-100000} > tmp/m22.txt
RM=0 nice -n 10 tmp/fast tmp/r22.txt tmp/r22.txt tmp/m22.txt 5 700 300000 12 3 6 2 .2 > tmp/k22; python3 write.py tmp/r22.txt tmp/r22.txt tmp/k22 out/v22.json x a b
python3 season_in.py $H/seasons/v14_11w_2-3-6.json tmp/p14
tmp/class14 5 2 1 0 4 0 2 3 tmp/round1.sol; tmp/class14 5 0 0 0 0 1 0 4; tmp/class14 6 2 1 3 2 2 1 3 tmp/round2.sol; python3 same_rounds14.py
tmp/exact14 tmp/p14_1.txt tmp/p14_2.txt 25 25 | tee tmp/e14.txt | cut -d'|' -f1
for q in 22 23; do grep "BEST 0 $q" tmp/e14.txt > tmp/k14; python3 write.py tmp/p14_1.txt tmp/p14_2.txt tmp/k14 out/v14_$q.json x a b; done
python3 measure.py out/*.json
