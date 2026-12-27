#!/bin/bash
# Second run: the first run's list without the 143-story set (corpus), plus the one test it ran by hand.
# Every command `engine/season/requirements.yaml` names for the nine requirements, run once each, JOBS at a time (default 1).
# SKIP='name name' leaves out runs already made or still running elsewhere.
# usage: requirements_runs.sh REPO OUT
cd "$1" || exit 1
OUT="$2"; mkdir -p "$OUT"
export PYTHONHASHSEED=0
PY=/usr/bin/python3.11
T=engine/season/tests
JOBS="${JOBS:-1}"
one() {
    name="$1"; shift
    start=$(date +%s)
    "$PY" "$@" > "$OUT/$name.log" 2>&1
    rc=$?
    echo "$name exit=$rc secs=$(($(date +%s) - start)) :: python $*" >> "$OUT/index.txt"
}
run() {  # run NAME args...
    case " $SKIP " in *" $1 "*) return;; esac
    while [ "$(jobs -rp | wc -l)" -ge "$JOBS" ]; do wait -n; done
    one "$@" &
}
run register      -m engine.season.harness.register --requirements
run t_realm_r01   -m pytest $T/test_realm_requirements.py -q -k r01
run t_realm_r02   -m pytest $T/test_realm_requirements.py -q -k r02
run storybar_rm   -m engine.season.harness.storybar --remove --base-seed 0 1 2 --seasons 2
run t_u2          -m pytest $T -q -k test_u2_
run headless_088  -m engine.season.harness.headless --case NPC-088 --seasons 2 --seed 0
run t_scene_seq   -m pytest $T/test_scene_sequence.py -q
run aperture2     -m engine.season.harness.aperture 2 --seeds 0 1 2
run t_faction_q   -m pytest $T/test_faction_q.py -q
run chronicle     -m engine.season.harness.chronicle --seed 0 --seasons 4
for s in 0 1 2; do
run spine_s$s     -m engine.season.harness.governance_spine play $s 8 --world realm
done
run hearing_a     -m engine.season.harness.headless --world hearing --seed 0 --auto
run hearing_b     -m engine.season.harness.headless --world hearing --seed 0 --auto
run valley        -m engine.season.harness.valley
run t_cases       -m pytest $T/test_shortest_case.py $T/test_playable_inquiry.py -q
for s in 0 1 2; do
run spread_s$s    -m engine.season.harness.decision_spread --decisions --seed $s
run spread_c$s    -m engine.season.harness.decision_spread --decisions --seed $s --control
done
run spread_persons -m engine.season.harness.decision_spread --persons
run t_r07a        -m pytest $T -q -k "a_view_raises or a_view_is_capped or r7_two_persons or wa_a_planted_claim or decision_package_never_names_world or another_modules_prize_and_a_foreign_actor or r07_realm_regard_differs"
run t_r07b        -m pytest $T/test_told_by_channel.py::test_r07_realm_regard_differs_between_hearers_by_claim_not_stance_alone -q
run t_r07d        -m pytest $T/test_realm_requirements.py -q -k r07
run t_u4          -m pytest $T -q -k test_u4_the_choice_is_sampling
run t_r08c        -m pytest $T/test_realm_requirements.py -q -k r08
run t_task_draw   -m pytest $T/test_task_draw.py -q
run aperture_2_0  -m engine.season.harness.aperture 2 0
run t_draw        -m pytest engine/tests/test_draw.py -q
run aperture4     -m engine.season.harness.aperture 4 --seeds 0 1 2
run t_valley      -m pytest $T/test_valley.py $T/test_in37_chronicle.py -q
run t_sheet       -m pytest $T -q -k test_creation_sheet
run t_field_grid  -m pytest $T/test_field_scene.py $T/test_squad_field.py -q
run t_none_dec    -m pytest $T -q -k test_none_decider_equals_no_decider
run t_army        -m pytest tests/valoria/test_army_battle.py -q -k test_none_decider_equals_no_decider
wait
echo DONE >> "$OUT/index.txt"
