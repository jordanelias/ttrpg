# usage: ord.sh TAG n4 env...   (runs 4 x n4 seeds)
cd @WORK@; T=$1; n=$2; shift 2
for i in 0 1 2 3; do env PYTHONHASHSEED=0 "$@" timeout 110 python3 ord.py $((i*n)) $n 2>&1 | tail -1 & done | awk -v t="$T" '/OUT/{a+=$2;b+=$3;c+=$4;d+=$5;k=k" "$6} !/OUT/{print} END{printf "%-34s first wins %d second wins %d both %d none %d | steps%s\n",t,a,b,c,d,k}'
