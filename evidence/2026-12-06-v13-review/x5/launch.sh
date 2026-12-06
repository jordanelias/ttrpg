#!/bin/bash
# usage: launch.sh MAXPAR "arm seed seasons" ...   runs jobs niced, at most MAXPAR at once
cd /tmp/claude-0/s/820534643000/scratchpad/x5
MAX=$1; shift
for job in "$@"; do
  set -- $job
  while [ $(pgrep -fc "x5/run.py") -ge $MAX ]; do sleep 5; done
  out=r_$1_$2_$3.json
  if [ -s $out ]; then continue; fi
  python /tmp/claude-0/s/820534643000/scratchpad/x5/run.py $1 $2 $3 $out >> log.txt 2>&1 &
  sleep 2
done
wait
echo ALLDONE >> log.txt
