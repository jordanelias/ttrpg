#!/bin/bash
# usage: launch.sh NAME SEED SEASONS [act.py args...]
name=$1; shift
cd /tmp/claude-0/s/820534643000/scratchpad/x2
( PYTHONHASHSEED=0 timeout 7000 python -u act.py "$1" "$2" "$name.json" "${@:3}" > "$name.log" 2>&1; echo "EXIT $?" >> "$name.log" ) &
echo "$name pid $!"
