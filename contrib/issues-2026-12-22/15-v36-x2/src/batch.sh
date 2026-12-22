#!/bin/bash
# batch.sh MOVES T0 T1 FILES... : order each season, two at a time
M=$1; A=$2; B=$3; shift 3; printf '%s\n' "$@" | xargs -P 2 -I{} sh -c 'f={}; nice -n 10 ./order $f 1 '"$M $A $B"' o$f | tail -1 | sed "s/^/$f /"'
