#!/bin/bash
# Every order-2 symmetry (up to renaming layers) of the nine-week part, run to the end. Log: runsym.log (one line per case, exit code).
cd "$(dirname "$0")"; : > runsym.log
one(){ nice -n 10 ./base9 $1 > "sym_${1// /_}.txt" 2> "sym_${1// /_}.err"; echo "exit $? $(cat "sym_${1// /_}.err")" >> runsym.log; rm "sym_${1// /_}.err"; }
export -f one
for g in "z9 0" "z9 1" "z33 0" "z33 1" "z33 2"; do for p in "0 1 2 3" "2 1 0 3" "2 3 0 1"; do [ "$g $p" = "z9 0 0 1 2 3" ] || [ "$g $p" = "z33 0 0 1 2 3" ] || echo "$g $p 100000000"; done; done | xargs -P 1 -I{} bash -c 'one "{}"'
echo done >> runsym.log
