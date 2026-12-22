#!/bin/bash
# sw.sh "M K B LAM LO" orders secs moves seed outfile [filter]
python3 cyc.py $(echo $1 | cut -d' ' -f1-4) $2 | nice -n 10 ./orb $1 $3 ${T0:-0.4} ${T1:-0.2} $4 $5 ${W:-1} > $6
