# est.sh CASE JOBS HOWMANY DIVES : size of the search for jobs spread evenly over the list, one at a time, memory guarded
export MEMGB=1.5
for i in $(seq 1 $3); do j=$(( ($2 * (2*i-1)) / (2*$3) )); EST=${4:-20} SEED=$i nice -n 10 ./route $j < j_$1.txt > tmp_$1 || { echo "job $j not finished"; continue; }; awk -v j=$j '/^job/{r=$5;f=$7;t=$9} /couples/{s+=$4; k=$1; if($4>m){m=$4;mk=$1}} END{printf "job %d routes %s first %s total %.2e peak at %d deepest %d sec %s\n",j,r,f,s,mk,k,t}' tmp_$1; done; rm -f tmp_$1
