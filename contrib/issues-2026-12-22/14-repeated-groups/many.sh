#!/bin/bash
# many.sh PREFIX MOVES T0 T1 SEED FILES... : relane each start, anneal, keep the last line and the weeks
P=$1;M=$2;T0=$3;T1=$4;S=$5;shift 5
for f in "$@"; do b=$(basename $f); [ -f $f.l ] || uv run -q --with scipy --with numpy python relane.py $f $f.l >/dev/null; echo "$b $(FIXN=1 nice -n 10 ./sa $f.l $S $M $T0 $T1 tmp/${P}_$b | tail -1)"; done
