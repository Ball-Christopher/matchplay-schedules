# sweep.sh python outdir "v a2 a3 a4" seconds symmetry...   tries gdes.py for each symmetry, one summary line each
P=$1; D=$2; M=$3; T=$4; shift 4
for s in "$@"; do r=$(timeout $((T+25)) nice -n 10 $P gdes.py $M $s $T 1 "$D/sw_$(echo $M | tr ' ' '-')_$(echo $s | tr ':+' '__').json" 20 2>&1 | grep -v "^[0-9]" | tail -2 | tr '\n' '|'); echo "$M $s | $r"; done
