#!/bin/bash
# Every complete search for 50 bowlers, nine blocks. Two at a time; about ten minutes each on a quiet core for the largest.
clang++ -std=c++20 -O3 -march=native -o z10 z10.cpp
a () { for p in 0 1; do nice -n 10 ./z10 5 0 2 1 $p 2 2>/dev/null; done > r1.txt; nice -n 10 ./z10 5 4 0 1 0 1 2>/dev/null > r2.txt; nice -n 10 ./z10 5 2 1 1 0 4 2>/dev/null > r3.txt; }
b () { for p in 1 2 3; do nice -n 10 ./z10 5 2 1 1 $p 4 2>/dev/null; done > r4.txt; for s in "9 0 0" "7 1 0" "5 2 0" "3 3 0" "1 4 0"; do nice -n 10 ./z10 5 $s 0 1 2>/dev/null; done > r5.txt; }
a & b & wait
cat r1.txt r2.txt r3.txt r4.txt r5.txt > search.log; rm r?.txt; echo done >> search.log
