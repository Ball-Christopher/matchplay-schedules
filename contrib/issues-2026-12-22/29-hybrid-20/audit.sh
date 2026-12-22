# cheap runs again, each with its exit code
run(){ echo "[$1]"; shift; bash -c "set -o pipefail; $*"; echo "exit $?"; }
run resort './resort < seed.txt 2>&1 >out/res2.txt | sort | uniq -c; cmp out/res.txt out/res2.txt'
run lanes7_0w_7 './lanes7 4 0 < ten.txt | cut -d/ -f1'
run lanes7_wraps_7 './lanes7 0 2 < ten.txt | sed "s,lanes /[^|]*,,g"'
run lanes7_wraps_6 './lanes7 0 2 6 < ten.txt | sed "s,lanes /[^|]*,,g"'
run lanes7_8pairs './lanes7 0 0 8 < ten.txt | grep -c "more than 0 off"'
for k in "Z2 0,0,0,0,0,0,0,0,0,1,1 0,1,1,1,1,1,1" "Z2 0,0,0,0,0,0,0,0,1,1,1,1 0,0,0,1,1" "Z2 0,0,0,0,0,0,0,0,1,1,1,1 0,1,1,1,1,1,1" "Z2 0,0,0,0,0,0,0,1,1,1,1,1,1 0,0,0,1,1" "Z2 0,0,0,0,0,0,0,1,1,1,1,1,1 0,0,1,1,1,1" "Z2 0,0,0,0,0,0,0,1,1,1,1,1,1 0,1,1,1,1,1,1" "Z7 0,0,1,1,1,1,1,1 0,1" "Z7 0,1,1,1,1,1,1,1,1,1,1,1,1,1 0,1" "Z7 0,0,1,1,1,1,1,1 1,1,1,1,1,1,1,1"; do set -- $k; run "$k" "python3 G.py $1 $2 $3 | nice ./grpb 100000 run 0 1 200 out/small.txt 2>/dev/null"; done
