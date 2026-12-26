cd @WORK@; R="X_SPENT=1 X_LINE=1 X_CELLARC=1 ROOT=@WORK@/rule"
G0=$(grep -o "'X_GAP','[0-9]*'" mbu/modules/mass_battle/armies.py | grep -o "[0-9]*'" | tr -d "'")
{ for a in "spearmen*6*500 spearmen*3*1000 12" "heavy_infantry*6*500 heavy_infantry*3*1000 12"; do
echo "TAG=base $R|$a"; echo "TAG=cells X_GONE=0.99 X_ARMYCELL=1 $R|$a"; echo "TAG=nogap X_GAP=0 $R|$a"; echo "TAG=both X_GAP=0 X_GONE=0.99 X_ARMYCELL=1 $R|$a"; done; } | xargs -P 4 -I{} bash -c 'IFS="|" read e a <<< "{}"; env PYTHONHASHSEED=0 $e timeout 110 python3 grp.py $a 2>&1 | tail -1'
