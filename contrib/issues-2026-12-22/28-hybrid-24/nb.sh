# usage: nb.sh layout secs seed keep...   random partial completions of the season in cfgs/<layout>.near, classified into seasons/
n=$1; t=$2; sd=$3; shift 3; r=$(python3 -c "import json;print(len(json.load(open('cfgs/$n.json'))['reps']))"); rm -f nb_$n
for k in $*; do NEAR=cfgs/$n.near KEEP=$k CAP=${CAP:-1000000} SEED=$sd MORE=1 ./exact6 cfgs/$n.txt $t nb_$n; done
[ -f nb_$n ] || exit; awk -v n=$r '{a=a $0 "\n"} NR%n==0{if(!(a in s)){s[a]=1;printf "%s",a} a=""}' nb_$n > t_$n; mv t_$n nb_$n
uv run -q --with pynauty python classes.py $n nb_$n; rm nb_$n
