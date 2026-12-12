s=$1; PY=$2
nice -n 10 $PY orb.py runs/f16_$s.json 3x5,1x1 0 3 0 4 20 $s 1:0,0,4 3:4,0,2 3:4,0,2 >/dev/null
[ -f runs/f16_$s.json ] && nice -n 10 $PY lanes.py runs/f16_$s.json runs/f16L_$s.json 4 25 3 --split
