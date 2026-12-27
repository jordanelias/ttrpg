#!/bin/sh
# The fourth processor: the crowds-only controls first, then the requirement commands.
# usage: queue.sh REPO SCRATCH
for s in 0 1 2; do
  PYTHONHASHSEED=0 /usr/bin/python3.11 "$2/readers/long_run.py" --repo "$1" --who crowd --seed $s --seasons 12 --out "$2/crowd/w$s" > "$2/crowd_w$s.log" 2>&1
done
sh "$2/readers/requirements_runs.sh" "$1" "$2/reqs"
