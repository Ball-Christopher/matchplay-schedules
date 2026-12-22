#!/bin/zsh
# sweep.sh group seconds binary : every layout of one group
for l in $(awk '{print $1}' l_$1.txt | grep "^13_$1_"); do nice -n 10 ./$3 cfgs/$l.txt $2 sol_$l; done > r_$1.txt
echo $1 $(awk '{print $4}' r_$1.txt | sort | uniq -c)
