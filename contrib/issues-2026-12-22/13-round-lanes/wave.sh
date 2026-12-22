# sh wave.sh NAME NA RS seed [iC]   pool of NA restarts per round, RS joins; settings from the environment override these
A0=${A0:-.4} A1=${A1:-.15} WO=${WO:-1} T0=${T0:-.45} T1=${T1:-.15} DQ=${DQ:-0} NB=${NB:-1} NA=$2 nice -n 10 tmp/${BIN:-rounds} tmp/$1.txt $4 $3 1500000 1000000 ${5:-3000000} > tmp/$1.c$4 2> tmp/$1.c$4.err
