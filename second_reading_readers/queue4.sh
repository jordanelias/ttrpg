cd /tmp/claude-0/s/442496415335/scratchpad; export PYTHONHASHSEED=0
printf '%s\n' "0 2 run" "1 2 run" "2 2 run" "0 1 -" "1 1 -" "2 1 -" "0 2 surface" "1 2 surface" "2 2 surface" | xargs -P 4 -L 1 sh -c 'cd after; p=""; [ "$2" != "-" ] && p="--part $2"; /usr/bin/python3.11 -m engine.season.harness.port_oracle --slice $1 --seed $0 $p --json > ../out/blk_$0_$1_$2.json 2>../out/blk_err_$0_$1_$2.txt'
echo done > out/blk_done
cd after; timeout 6900 /usr/bin/python3.11 -m pytest engine/season/tests tests/valoria engine/tests -m "season_loop or shipped_pin or mass_battle" -q -n 4 -p no:cacheprovider > ../out/lane.txt 2>&1; echo LANE DONE >> ../out/lane.txt
