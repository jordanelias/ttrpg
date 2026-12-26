cd @WORK@
for f in sym sym,a6; do for i in 0 1 2 3 4 5; do echo "$f $((i*8))"; done; done | xargs -P 4 -I{} bash -c 'set -- {}; echo "$1 $2 $(env PYTHONHASHSEED=0 ROOT=@WORK@/order FLIP=$1 timeout 400 python3 ord.py $2 8 2>&1 | tail -1)" >> q_sym.log'
