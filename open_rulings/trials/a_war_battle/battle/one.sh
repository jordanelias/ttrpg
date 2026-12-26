cd @WORK@; tag=$1; shift; n=$1; shift
for a in "equal $n" "two $n" "levy 6" "horse $n" "cannae 6"; do echo "$a"; done | xargs -P 4 -I{} sh -c 'set -- {}; env '"$*"' PYTHONHASHSEED=0 timeout 600 python3 bars.py $1 $2 >> b_'$tag'.log 2>&1'
