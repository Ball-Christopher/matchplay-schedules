# watched.sh COMMAND... : runs it and reports the largest footprint seen (footprint -p, not ps), in MB
exec 3<&0; "$@" <&3 & P=$!; mx=0
while kill -0 $P 2>/dev/null; do m=$(footprint -p $P 2>/dev/null | sed -n 's/.*Footprint: \([0-9.]*\) \([KMG]\)B.*/\1 \2/p' | awk '{print int($1*($2=="K"?1/1024:$2=="G"?1024:1))}'); [ "${m:-0}" -gt $mx ] && mx=$m; sleep 0.5; done
wait $P; echo "exit $? largest footprint ${mx} MB" >&2
