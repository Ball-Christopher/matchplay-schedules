#!/bin/bash
# all prime-order templates: t<v>_<p>/
for v in 20 24; do R=$((v/3+(v%3>0))); [ $v = 24 ] && R=8; [ $v = 20 ] && R=7
 for p in 2 3 5 7 11; do mkdir -p t${v}_$p; for f in $(seq 0 14); do if [ $(( (v-f)%p )) = 0 ]; then python3 cfgp.py t${v}_$p $v $R $p $f; fi; done; done; done
