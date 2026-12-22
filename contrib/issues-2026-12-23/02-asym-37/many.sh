# many.sh CASE JOBS : entropy.cpp on six jobs of a case, spread evenly
for i in 1 2 3 4 5 6; do j=$(( ($2 * (2*i-1)) / 12 )); nice -n 10 ./entropy $i 6 0.55 $j < j_$1.txt | awk '/^job/{n=$2} /1\/T 1.80/{e=$5;s=$7; print "job",n,"mean cost",e,"entropy",s,"ln(draws) at decay 1.0, 1.15, 1.3:",s-1.8*e-e,s-1.8*e-e/1.15,s-1.8*e-e/1.3}'; done > m_$1.txt
