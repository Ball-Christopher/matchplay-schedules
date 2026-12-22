# long.sh list moves restarts seed : long annealing on chosen arrangements
while read f; do o=${f%.txt}.L$4; echo "$f $(nice -n 10 ./lan $f $4 $3 $2 0.52 0.40 5 450 2>&1 >$o.out)"; done < $1
