cd @WORK@; R="X_SPENT=1 X_LINE=1 X_CELLARC=1 X_GONE=0.99 X_ARMYCELL=1 ROOT=@WORK@/rule"
{ for a in "heavy_infantry*6*500 heavy_infantry*3*1000 12" "spearmen*6*500 spearmen*3*1000 12"; do for g in 1 0; do
echo "TAG=pos$g X_GAP=$g X_POS=1 $R|$a"; echo "TAG=pcp$g X_GAP=$g X_POS=1 X_CPOS=1 $R|$a"; echo "TAG=nos$g X_GAP=$g X_NOSTRAIN=1 $R|$a"; done; done; } | xargs -P 4 -I{} bash -c 'IFS="|" read e a <<< "{}"; env PYTHONHASHSEED=0 $e timeout 110 python3 grp.py $a 2>&1 | tail -1'
