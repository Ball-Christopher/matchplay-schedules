# screen.sh dir restarts moves : short lane annealing of every arrangement in dir; one summary line each
for f in $1/*.txt; do [ -s ${f%.txt}.out ] || echo "$f $(nice -n 10 ./lan $f 7 $2 $3 0.55 0.4 5 450 2>&1 >${f%.txt}.out)"; done
