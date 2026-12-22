# usage: bash z2.sh CAP mode args... < list of "f r"   (order two, f fixed bowlers, r fixed weeks)
while read f r; do
P=$(python3 -c "print(','.join(['0']*((20-$f)//2)+['1']*$f))"); W=$(python3 -c "print(','.join(['0']*((8-$r)//2)+['1']*$r))")
echo "f$f r$r $(python3 G.py Z2 $P $W | nice -n 10 ./grpb $1 $2 $3 $4 $5 $6 < /dev/stdin)"
done
