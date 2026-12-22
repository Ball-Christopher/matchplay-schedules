# ctl.sh "names" pt_seeds seconds : tempering on each control until cost 0 or the time limit
for n in $1; do for s in $2; do ./ptf $s $3 .38 .47 4 1 1 .96 <$n.txt >c_${n}_$s.out 2>c_${n}_$s.err; echo "$n seed $s: $(grep -c 'cost 0 at' c_${n}_$s.err) zero; $(grep visits c_${n}_$s.err)"; done; done; echo END
