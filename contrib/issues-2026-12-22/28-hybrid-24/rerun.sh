# complete rerun with end markers: every layout must have its own final line, and the batch its exit code
for g in s4 sl23 z6z2 dic3 d6 z12 a4 q8 z8 d4 z4z2 z2_3 s3 z6; do
  sed 's/ .*//' l_$g.txt | xargs -P 1 -I{} ./exactc cfgs/{}.txt 300 rr/{} > rr/$g.txt; e=$?
  echo "$g exit $e layouts $(wc -l < l_$g.txt) lines $(wc -l < rr/$g.txt) $(awk '{print $2}' rr/$g.txt | sort | uniq -c | tr '\n' ' ')" >> rerun.log
done; echo END >> rerun.log
