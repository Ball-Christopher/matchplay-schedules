#!/bin/sh
# args: v R sizes seed
cd "$(dirname "$0")"
/tmp/sa_cover $1 $2 $3 $4 4000000000 > c$1_$2_$3_s$4.txt 2> c$1_$2_$3_s$4.log || rm -f c$1_$2_$3_s$4.txt
