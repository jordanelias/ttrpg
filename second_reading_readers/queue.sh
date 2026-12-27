cd "$(dirname "$0")/.."
printf '%s\n' "before 0" "after 0" "before 1" "after 1" "before 2" "after 2" | xargs -P 4 -L 1 sh -c 'timeout 1700 /usr/bin/python3.11 tools/base.py $PWD/$0 $0 $1 2 > out/base_$0_$1.log 2>&1'
