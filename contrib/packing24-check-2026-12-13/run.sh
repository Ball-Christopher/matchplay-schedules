#!/bin/bash
# Stage A: union of two unavoidable families (234,710 triples). Stages B, C, D: every other triple type.
# Resumable: each shard skips as many triples as its .res file has lines (run repair.py first after a kill).
cd "$(dirname "$0")"
A=000,001,002,003,011,012,022,033,111,112,122,222,333
B=013,023,113
C=123,223
D=133,233
for st in A B C D; do S=${!st}
 for i in 0 1 2; do nice -n 10 ./extend out/triples.txt $i 3 out/$st$i $S 2>>out/$st$i.log & done; wait
 echo "stage $st done $(date)" >> out/stages.log
done
