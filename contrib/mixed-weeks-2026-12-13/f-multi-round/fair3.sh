#!/bin/bash
# three-round season-fair seasons: new last rounds, joined by tri_match.py; keeps the file with fewest bowlers off
# needs PY (python with ortools), TMP_OUT, SEASON_BIN. usage: fair3.sh passes seconds
X=$PWD/rounds
for i in $(seq 1 $1); do for a in 26:9:10 25:9:10 38:13:14 37:13:14; do IFS=: read v u w <<< "$a"
  SEED0=$((i * 1000)) ROUNDS_ONLY=1 nice -n 10 $PY season_fair.py $v 3 auto 20 | tail -1
  R="$X/v${v}_${u}w_unfair_class1of2.json $X/v${v}_${u}w_unfair_class2of2.json $X/v${v}_${w}w_compensating_for2.json"
  rm -f $TMP_OUT/f3.json; NEAR=1 nice -n 10 $PY tri_match.py $TMP_OUT/f3.json $R $2 $i | tail -1
  [ -f $TMP_OUT/f3.json ] && nice -n 10 $PY - <<P
import json, os, shutil, check_multi as c
f = os.environ['TMP_OUT'] + '/f3.json'; r = c.check(f); n = f"v{r['v']}_{r['weeks']}w_{'-'.join(map(str, r['mix_1_2_3'][0]))}_asym.json"
old = c.check(n)['lanes_off'] if os.path.exists(n) else 99
print(n, 'off', r['lanes_off'], 'kept', old, r['valid'], flush=True)
if r['valid'] and r['lanes_off'] < old:
    shutil.copy(f, n); g = f"rounds/v{r['v']}_{r['blocks'][2]}w_compensating_for2"; shutil.copy(g + '.json', g + '_used.json')
P
done; done; echo DONE
