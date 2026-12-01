#!/bin/sh
# Reproduce everything (run from this directory).
R=/Users/chris/Documents/projects/League/schedules
python3 claim12.py $R/qualifying/schemes.json                       # claims 1-2
python3 -I dump.py $R/qualifying/schemes.json $R/4way/tools/ext40/fable40/pg33_z5.jsonl
g++ -O2 -std=c++17 -o keep8 keep8.cpp && ./keep8 M10_K4_B10.txt > keep8.out && tail -1 keep8.out   # claim 3
g++ -O2 -std=c++17 -o lanes lanes.cpp
./lanes M10_K4_B11.txt                                             # positive control
python3 -c "D=open('M10_K4_B12.txt').read().split('\n')[:12]; open('case_b12.txt','w').write(''.join('\n'.join(D[:d]+D[d+1:])+'\n' for d in range(12)))"
./lanes case_b12.txt                                               # claim 4, B12
python3 mkpg.py && ./lanes case_pg.txt > pg_results.txt            # claim 4, PG(3,3) (~3 min single core)
python3 colcheck.py case_b12.txt                                   # independent Python column recount
