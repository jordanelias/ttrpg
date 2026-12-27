#!/bin/bash
D=/tmp/claude-0/s/129124329607/scratchpad/critic_content
export PYTHONHASHSEED=0 PYTHONDONTWRITEBYTECODE=1
T="engine/season/tests/test_b23_04_seize_place.py engine/season/tests/test_b23_10_12_c4_05_leave.py engine/season/tests/test_field_scene.py engine/season/tests/test_in12_raze.py engine/season/tests/test_in12_seize.py engine/season/tests/test_in36_march_cap.py engine/season/tests/test_march.py engine/season/tests/test_occupation_ends_by_cession.py engine/season/tests/test_squad_field.py engine/season/tests/test_territorial_subsistence.py engine/season/tests/test_v14_march_on_a_field.py engine/season/tests/test_v14_raze_after_occupation.py engine/season/tests/test_vm_mil_c_muster.py engine/season/tests/test_cr107_cohort_identity.py engine/season/tests/test_cohort_moves.py"
for a in arm base; do cd $D/$a; timeout 1500 /usr/bin/python3.11 -m pytest $T -q -n 3 -p no:cacheprovider --timeout 900 > $D/q4_$a.log 2>&1; done
