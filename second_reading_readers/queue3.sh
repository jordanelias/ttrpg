cd /tmp/claude-0/s/442496415335/scratchpad; export PYTHONHASHSEED=0
while pgrep -f tools/queue2.sh >/dev/null; do sleep 3; done
for t in after c_hunger before; do for s in 0 1 2; do echo "$t $s"; done; done | xargs -P 4 -L 1 sh -c 'timeout 1700 /usr/bin/python3.11 tools/crowd.py $PWD/$0 $0 $1 16 > out/crowd_$0_$1.txt 2>&1'
(cd after; timeout 1700 /usr/bin/python3.11 -m engine.season.harness.arms --acts 20 --seeds 0 > ../out/acts.txt 2>&1) &
(cd pa; timeout 1700 /usr/bin/python3.11 tools/export_oracle_pins.py --build > ../out/pins_a.txt 2>&1); wait
(cd pb; timeout 1700 /usr/bin/python3.11 tools/export_oracle_pins.py --build > ../out/pins_b.txt 2>&1)
cd after; timeout 7000 /usr/bin/python3.11 -m pytest engine/season/tests tests/valoria engine/tests -m "season_loop or shipped_pin" -q -n 4 -p no:cacheprovider -o console_output_style=count > ../out/lane.txt 2>&1
