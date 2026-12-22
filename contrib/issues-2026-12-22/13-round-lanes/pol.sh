best () {
	grep -h SOL $(ls tmp/$1.* | grep -vE 'txt|json|err|sb') | grep -E "^SOL [0-9 ]+\|" | sort -k2n -k3n -k4n -k5n -k6n -k7n -k8n | head -1
}
pol () {
	best $1 > tmp/st.$1
	SOL=tmp/st.$1 WO=$3 WS=$4 WR=$5 WX=6 T0=$6 T1=.2 timeout $7 nice -n 10 tmp/rounds tmp/$1.txt $2 ${8:-30} 1 1 3000000 1 > tmp/$1.p$2 2> tmp/$1.p$2.err
	echo $1 `cut -d'|' -f1 tmp/st.$1` '->' `tail -1 tmp/$1.p$2 | cut -d'|' -f1`
}
