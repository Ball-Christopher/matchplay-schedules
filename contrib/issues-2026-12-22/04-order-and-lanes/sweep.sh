#!/bin/zsh
./gen1.sh 3w36L H 1 400 4e5 3e6 1.5 .35 1.5
./gen1.sh 3w30L H 1 700 5e5 3e6 .6 .25 1.2
./gen1.sh 3w24L H 1 500 3e5 3e6 1 .35 1
for p in 0 12 24; do ./gen1.sh 3w36_vacant_Lp$p H 2 130 4e5 3e6 1.5 .35 1; done
for p in 0 5 10 15 20 25; do ./gen1.sh 3w30_vacant_Lp$p H 2 130 5e5 3e6 .6 .25 1.2; done
for p in 0 8 16; do ./gen1.sh 3w24_vacant_s8p$p H 2 200 3e5 3e6 1 .35 1; done
