cd @WORK@; R="X_SPENT=1 X_CELLARC=1 ROOT=@WORK@/rule"
{ echo "TAG=two $R X_LINE=2|eqs.py pike 3 1000 12"; echo "TAG=two $R X_LINE=2|eqs.py spearmen 3 1000 20"; echo "TAG=two $R X_LINE=2|eqs.py heavy_infantry 3 1000 20"
for r in 3 40; do echo "$R X_LINE=2 X_ROWS=$r|bars.py cannae 8"; done; echo "$R X_LINE=2|bars.py deep4 10"; echo "$R X_LINE=2|bars.py two 10"; echo "$R X_LINE=2|bars.py horse 20"; } | xargs -P 4 -I{} bash -c 'IFS="|" read e a <<< "{}"; echo "[$(echo $e | grep -o "ROWS=.*")] $(env PYTHONHASHSEED=0 $e timeout 90 python3 $a 2>&1 | tail -1)"'
