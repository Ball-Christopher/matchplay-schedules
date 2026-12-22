# usage: sweep.sh seconds group...   complete search of every layout, two at a time
t=$1; shift
for g in $*; do sed 's/ .*//' l_$g.txt; done | nice -n 10 xargs -P 2 -I{} ./exact cfgs/{}.txt $t sol_{}
