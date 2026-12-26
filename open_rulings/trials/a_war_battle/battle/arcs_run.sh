cd @WORK@; B="ROOT=@WORK@/rule X_SPENT=1 X_LINE=1 PYTHONHASHSEED=0"
job(){ env $B $1 timeout 110 python3 $2 > $3 2>&1; }
export -f job; export B
job "X_CELLARC=1" "part.py" ca_part.log & job "X_CELLARC=1" "split.py" ca_split.log & job "X_CELLARC=1" "bars.py equal 20" ca_eq.log & job "X_CELLARC=1" "bars.py horse 20" ca_ho.log & wait
job "X_CELLARC=1" "bars.py two 10" ca_two.log & job "X_CELLARC=1 X_ROWS=40" "bars.py cannae 8" ca_can.log & job "X_CELLARC=1 X_ROWS=40" "bars.py horse 10" ca_ho40.log & wait
cat ca_*.log
