cd "$(dirname "$0")/.."
export PYTHONHASHSEED=0
while pgrep -f tools/queue.sh >/dev/null; do sleep 3; done
( for t in aims rev agree occ own forms court; do for s in 0 1 2; do echo "c_$t $s 1"; done; done; echo "c_speed 0 2"; echo "c_speed 1 1"; echo "c_speed 2 1"; for t in hunger head heirs; do for s in 0 1 2; do echo "c_$t $s 1"; done; done ) | xargs -P 4 -L 1 sh -c 'timeout 1700 /usr/bin/python3.11 tools/base.py $PWD/$0 $0 $1 $2 > out/base_$0_$1.log 2>&1'
