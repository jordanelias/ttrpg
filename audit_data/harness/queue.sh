#!/bin/bash
# Starts the jobs in logs/queue.txt one by one whenever fewer than $MAX simulations of mine are running. Each line: name|command
cd "$(dirname "$0")/.."
MAX=${MAX:-4}
running() { local n=0; for f in logs/*.pid; do p=$(cat "$f" 2>/dev/null); [ -n "$p" ] && kill -0 "$p" 2>/dev/null && n=$((n+1)); done; echo $n; }
while [ -s logs/queue.txt ]; do
  if [ "$(running)" -lt "$MAX" ]; then
    line=$(head -n1 logs/queue.txt); sed -i 1d logs/queue.txt
    name=${line%%|*}; cmd=${line#*|}
    echo "$(date +%T) start $name: $cmd" >> logs/queue.log
    nohup bash -c "exec $cmd" > "logs/$name.log" 2>&1 &
    echo $! > "logs/$name.pid"
  fi
  sleep 30
done
echo "$(date +%T) queue empty" >> logs/queue.log
