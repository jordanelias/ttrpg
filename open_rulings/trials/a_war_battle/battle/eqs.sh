cd @WORK@; R="X_SPENT=1 X_LINE=1 X_CELLARC=1"
for a in "spearmen 3 1000 20" "heavy_infantry 5 400 20" "spearmen 5 400 20" "levy 3 1000 20" "light_infantry 3 1000 20" "pike 3 1000 12"; do
 echo "TAG=main ROOT=@WORK@/main|$a"; echo "TAG=held ROOT=@WORK@/held|$a"; echo "TAG=rule $R ROOT=@WORK@/rule|$a"; done | xargs -P 4 -I{} bash -c 'IFS="|" read e a <<< "{}"; env PYTHONHASHSEED=0 $e timeout 60 python3 eqs.py $a 2>&1 | tail -1'
