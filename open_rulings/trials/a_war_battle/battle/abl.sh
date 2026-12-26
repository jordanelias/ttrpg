cd @WORK@
for f in "$@"; do for i in 0 1; do echo "$f $((i*16))"; done; done | xargs -P 4 -I{} bash -c 'set -- {}; echo "$1 $(env PYTHONHASHSEED=0 ROOT=@WORK@/order FLIP=$1 timeout 110 python3 ord.py $2 16 2>&1 | tail -1)"' | awk '{a[$1]+=$3;b[$1]+=$4;c[$1]+=$5+$6} !/OUT/{print} END{for(k in a) print k": first "a[k]" second "b[k]" other "c[k]}'
