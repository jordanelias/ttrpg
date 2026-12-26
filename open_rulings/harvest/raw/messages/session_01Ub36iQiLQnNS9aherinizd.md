### 2026-12-26T03:16:28.069Z
PART 2 wave1: 4 failed, 1415 passed (844bc2d9391e438d4cf45d5f8dccab6df9e0c39b, shard 2 of 4, PYTHONHASHSEED=0, 1283.64s). Not checked against a base tree; no files changed, nothing pushed.
    FAILED engine/season/tests/test_season_shape.py::test_w15_report_py_reproduces_every_committed_artifact_byte_for_byte
    FAILED engine/season/tests/test_claim_fade_as_read.py::test_season_one_log_holds_no_fade_events
    FAILED engine/season/tests/test_sc02_typed_ids_and_loader.py::test_the_wrapper_leaves_the_content_hash_where_it_was
    FAILED engine/season/tests/test_task_draw.py::test_task_draw_arm_off_reproduces_the_pinned_hash

### 2026-12-26T03:36:35.243Z
PART 2of6 wave2: 2 failed, 1117 passed (04b52afb0bd65781f551101cb55762876fe4ed3a, PYTHONHASHSEED=0, 840.31s). Not checked against a base tree; no files changed, nothing pushed.
    FAILED engine/season/tests/test_governance_build.py::test_24d_i_a_dwelling_is_silent_again_at_b0921
    FAILED engine/season/tests/test_regard_unit.py::test_a_strong_loyalty_makes_acting_against_rare_not_impossible

### 2026-12-26T06:12:21.690Z
PART 2of6 wave3: 2 failed, 897 passed (9aedf448ef8879556743a03ac718ba33da9cfcf6, PYTHONHASHSEED=0, 1109.17s).
    FAILED engine/season/tests/test_governance_build.py::test_24d_i_a_dwelling_is_silent_again_at_b0921 — AssertionError: the two arms' act counts are (280, 283), expected (304, 305) (test_governance_build.py:3157)
    FAILED engine/season/tests/test_regard_unit.py::test_a_strong_loyalty_makes_acting_against_rare_not_impossible — AssertionError: at 0.2 196 of 200: the relationship no longer restrains (assert 196 &lt; 100; test_regard_unit.py:68)
    Note: a first launch exited 4 before collecting any test (pytest did not recognise -n/--dist); I ran tools/session_provision.py and relaunched, so the suite itself ran once. Not investigated; no files changed, nothing pushed.

### 2026-12-26T07:01:33.465Z
PART 6of6 wave3: 3 failed, 821 passed, 2 xfailed (19ecc3c571d67c34a415806b308fdaa3f4a1439f, PYTHONHASHSEED=0, 412.93s).
    FAILED engine/season/tests/test_claim_fade_as_read.py::test_season_one_log_holds_no_fade_events — assert 5186 == (7151 - 0) (test_claim_fade_as_read.py:159)
    FAILED engine/season/tests/test_staged_goals.py::test_arc47_on_arm_off_arm_and_lie_arm — engine.season.gaps.Forbidden: case 'ARC-47': the fold refused prehistory act 0 (carry by p_npc_031 on 'rec_arc47_heir_petition'): carry.refused (harness/corpus_run.py:1114)
    FAILED engine/season/tests/test_strife_credit.py::test_the_realm_reaches_commensurate_at_the_value_given_and_never_at_the_control — assert '9ce8df08d110...54b167d823bd3' == '3f30ee6e7134...f7588464b81bd' (test_strife_credit.py:191)
    Not investigated; no files changed, nothing pushed.

### 2026-12-26T08:09:38.059Z
PART 2of6 wave4: 2 failed, 897 passed (0b5081a267b69648e0022324039ddf24b50c6029, PYTHONHASHSEED=0, 1227.19s).
    FAILED engine/season/tests/test_governance_build.py::test_24d_i_a_dwelling_is_silent_again_at_b0921 — AssertionError: the two arms' act counts are (280, 283), expected (304, 305) (test_governance_build.py:3157)
    FAILED engine/season/tests/test_regard_unit.py::test_a_strong_loyalty_makes_acting_against_rare_not_impossible — AssertionError: at 0.2 196 of 200: the relationship no longer restrains (assert 196 &lt; 100; test_regard_unit.py:68)
    Part 5 starting now. Not investigated; no files changed, nothing pushed.

### 2026-12-26T08:27:54.722Z
PART 5of6 wave4: 9 failed, 940 passed (0b5081a267b69648e0022324039ddf24b50c6029, PYTHONHASHSEED=0, 1090.47s). All under engine/season/tests/.
    1. test_task_draw.py::test_task_draw_arm_off_reproduces_the_pinned_hash — (0, 1): got e2c4d9fb…6d26d, pinned 3c126b4e…29288 (:95)
    2. test_cp_t03_08_tend_on_the_wounded.py::test_rem52s_fall_is_tended_by_31_of_37_while_the_seat_news_floods_oblige — assert ['p_npc_001','p_npc_075'] == [list with p_npc_073 at index 1, one item longer] (:174)
    3. test_in62_decision_spread.py::test_in62_decisions_cast_stratum_pursuit_share_falls_under_control — (119, 146, 276): assert (119 - 146) &gt;= (276 // 20) (:334)
    4. test_cr17_odds_weighting.py::test_tau_is_the_largest_grid_value_above_one_half_strict_top_decided_and_zero_is_the_argmax[0] — tau 0.25, above shipped 0.1, also reads above one half (159/276) (:308)
    5. same test [1] — (167/276) (:308)
    6. same test [2] — (158/276) (:308)
    7. test_sc02_typed_ids_and_loader.py::test_the_wrapper_leaves_the_content_hash_where_it_was — the wrapper moved the corpus hash: got 9ce8df08…3bd3, expected 3f30ee6e…81bd (:102)
    8. test_go07_canonical_digest.py::test_go07_control_the_build_world_old_digest_is_unmoved — got 9ce8df08…3bd3, expected 3f30ee6e…81bd (:288)
    9. test_go07_canonical_digest.py::test_go07_control_the_world_did_not_move_only_its_digest — seed 0: acts 193 vs 259, log 5324 vs 7418, census differs (:303)
    Not investigated; no files changed, nothing pushed.

### 2026-12-26T10:18:16.603Z
PART 2 wave5: 956 passed, 14 failed, 0 errors (8a51de87c360676cf7d3df8a560d609728c18e85, PYTHONHASHSEED=0, 3739.26s; -v -v added to your command for per-test logging). Part 5 starting now.
    FAILURES
    tests/valoria/test_mass_battle_partition.py:
    1 ::test_partition_same_cells_inside_sampling_band[attacker] — split rows outside sampling band: ('6x2',0.45,0.03,0.141), ('12x1',0.48,0.03,0.141), ('9x2',0.44,1.0,0.140)
    2 ::test_partition_same_cells_inside_sampling_band[defender] — same: ('6x2',0.51,0.0,0.141), ('12x1',0.51,0.04,0.141), ('9x2',0.52,0.87,0.141)
    3 ::test_shape_one_rank_loses_more_than_wins — line against block: line won 0, lost 100 of 100
    4 ::test_size_two_to_one_smaller_wins_some — 2:1: smaller side won 0 of 100
    5 ::test_no_certain_matchup_through_resolve_field — 3,000 spearmen vs 300 levy behind walls: attacker won 100 of 100
    engine/season/tests/:
    6 test_scene_sequence.py::test_one_interaction_per_scene_hash_equals_today — hash 9d3d7422…58d9 != pinned 39576a4d…d0bb
    7 test_claim_fade_as_read.py::test_season_one_log_holds_no_fade_events — assert 48542 == (7151 - 0)
    8 test_cp_t03_08_tend_on_the_wounded.py::test_rem52s_fall_is_tended_by_31_of_37_while_the_seat_news_floods_oblige — assert (54, 53) == (54, 30)
    9 test_go07_canonical_digest.py::test_go07_control_the_build_world_old_digest_is_unmoved — cdc42683…800e != 3f30ee6e…81bd
    10 test_go07_canonical_digest.py::test_go07_control_the_world_did_not_move_only_its_digest — seed 0: acts 1163 vs 259, log 48439 vs 7418, census differs
    11-13 test_cr17_odds_weighting.py::test_tau_is_the_largest_grid_value_above_one_half_strict_top_decided_and_zero_is_the_argmax[0],[1],[2] — tau 0.25 above shipped 0.1 also reads above one half (159, 167, 158 of 276)
    14 test_in62_decision_spread.py::test_in62_decisions_cast_stratum_pursuit_share_falls_under_control — (119,146,276): (119-146) &gt;= 276//20 false
    SLOWEST 15 (seconds; all engine/season/tests/)
    2394.56 test_seen_why.py::test_share_with_why_inside_binomial_band
    1702.79 test_field_scene.py::test_two_policies_end_in_different_bands
    810.90 test_go07_canonical_digest.py::test_snapshot_round_trip_hash_equal_and_the_decoded_world_runs_the_same_next_season
    663.67 (setup) test_surface_trace.py::test_trace_run_hash_equals_plain_run
    542.22 test_field_scene.py::test_same_seed_twice_is_one_hash
    535.24 test_field_scene.py::test_the_three_field_entries_print_one_hash
    497.48 (setup) test_seen_why.py::test_chronicle_threads_empty_at_control
    466.49 test_in62_decision_spread.py::test_in62_under_control_the_temperature_zero_column_reads_fewer_distinct_multisets_than_the_shipped_arm
    405.43 (setup) test_seen_why.py::test_control_chance_zero_takes_no_draw_and_hash_equal
    395.59 test_vm_mat_c_works.py::test_found_and_build_form_only_on_their_own_works[2]
    354.30 test_vm_mat_c_works.py::test_found_and_build_form_only_on_their_own_works[1]
    321.05 test_surface_trace.py::test_one_seat_one_different_row_moves_the_hash
    314.71 test_vm_mat_c_works.py::test_control_planned_works_empty_forms_no_found_or_build
    295.64 test_tensions.py::test_every_shipped_card_seeds_and_a_committed_person_forms_a_candidate_on_its_goals_object
    294.60 test_vm_mat_c_works.py::test_found_and_build_form_only_on_their_own_works[0]
    Not investigated; no files changed, nothing pushed.

### 2026-12-26T11:59:47.960Z
PART 5 wave5: 867 passed, 4 failed, 0 errors, 1 xfailed (8a51de87c360676cf7d3df8a560d609728c18e85, PYTHONHASHSEED=0, 7074.64s = 1h58m, finished just inside the 7200s limit; -v -v added).
    FAILURES (all engine/season/tests/)
    1 test_vm_mil_a_movement.py::test_move_forms_on_no_arrival_only_rung_and_march_still_forms_on_one — a move to an arrival-only rung reached the effect: 16 entries, expected [] (:78)
    2 test_governance_build.py::test_24d_i_a_dwelling_is_silent_again_at_b0921 — the two arms' act counts are (1199, 1167), expected (304, 305) (:3162)
    3 test_cp_t03_04_arms.py::test_control_with_the_item_off_the_same_holder_rolls_the_fallback — assert (5, 2) == (2, 2) (:259)
    4 test_interactions_log.py::test_the_re_read_table_is_the_choosers — assert 3 == 0 (:122)
    SLOWEST 15 (seconds; all engine/season/tests/)
    5949.58 test_vm_s2_b_word.py::test_oblige_forms_and_admission_is_drawn  (99 min; ran alone at the end and set the run's length)
    1270.04 test_b23_08_09_18_won_fold.py::test_a_real_battle_of_several_bouts_folds_one_end_state
    791.51 test_larder_reach.py::test_at_the_control_arms_the_query_offers_fewer_settlements_than_the_shipped_arms
    754.42 test_vm_mil_a_movement.py::test_moves_go_to_another_rung_and_none_to_the_same
    668.79 test_interactions_log.py::test_observing_changes_nothing_other_seeds[2]
    613.91 test_interactions_log.py::test_observing_changes_nothing_other_seeds[1]
    358.91 test_governance_build.py::test_24d_i_a_dwelling_is_silent_again_at_b0921
    348.03 test_vm_mil_a_movement.py::test_move_forms_on_no_arrival_only_rung_and_march_still_forms_on_one
    334.41 (setup) test_interactions_log.py::test_the_log_names_a_contested_act_between_friends_on_the_shipped_season
    281.52 test_larder_reach.py::test_an_issuing_seat_is_offered_a_larder_in_the_built_realm
    269.44 test_rem30_character_sheet.py::test_rem30_development_space_taking_the_ranking_is_the_automated_chooser
    221.46 test_in34_bodies_clock.py::test_in34_control_the_same_holder_as_old_at_step_0_lives_and_deposits_no_death_claim
    182.96 test_cp_t03_04_arms.py::test_control_a_minted_arms_rank_adds_nothing_to_a_roll_only_an_authored_holders_own_score_does
    160.83 test_cp_t03_04_arms.py::test_season_every_person_holding_arms_2_some_survivor_grows_at_the_encounter_step
    136.59 test_play_surface_stdio.py::test_scripted_client_over_the_pipe_reaches_the_in_process_hash
    Both parts are done. Not investigated; no files changed, nothing pushed.

### 2026-12-26T16:10:35.819Z
FINAL PART 2 wave5: 957 passed, 14 failed, 0 errors (9c1cf3dd90a6127a04e1b9978f054f2044ea800a, PYTHONHASHSEED=0, 3992.04s; -v -v added). Same 14 test ids as at 8a51de87; the only changed value I see in the reasons is the scene_sequence hash. Part 5 starting now.
    FAILURES
    tests/valoria/test_mass_battle_partition.py:
    1 ::test_partition_same_cells_inside_sampling_band[attacker] — ('6x2',0.45,0.03,0.141), ('12x1',0.48,0.03,0.141), ('9x2',0.44,1.0,0.140) outside band
    2 ::test_partition_same_cells_inside_sampling_band[defender] — ('6x2',0.51,0.0,0.141), ('12x1',0.51,0.04,0.141), ('9x2',0.52,0.87,0.141) outside band
    3 ::test_shape_one_rank_loses_more_than_wins — line won 0, lost 100 of 100
    4 ::test_size_two_to_one_smaller_wins_some — 2:1: smaller side won 0 of 100
    5 ::test_no_certain_matchup_through_resolve_field — attacker won 100 of 100
    engine/season/tests/:
    6 test_scene_sequence.py::test_one_interaction_per_scene_hash_equals_today — af4a7793…1ef2 != 39576a4d…d0bb
    7 test_go07_canonical_digest.py::test_go07_control_the_build_world_old_digest_is_unmoved — cdc42683…800e != 3f30ee6e…81bd
    8 test_go07_canonical_digest.py::test_go07_control_the_world_did_not_move_only_its_digest — seed 0: acts 1163 vs 259, log 48439 vs 7418
    9 test_claim_fade_as_read.py::test_season_one_log_holds_no_fade_events — 48542 == (7151 - 0)
    10 test_cp_t03_08_tend_on_the_wounded.py::test_rem52s_fall_is_tended_by_31_of_37_while_the_seat_news_floods_oblige — (54, 53) == (54, 30)
    11-13 test_cr17_odds_weighting.py::test_tau_is_the_largest_grid_value_above_one_half_strict_top_decided_and_zero_is_the_argmax[0],[1],[2] — tau 0.25 also above one half (159, 167, 158 of 276)
    14 test_in62_decision_spread.py::test_in62_decisions_cast_stratum_pursuit_share_falls_under_control — (119,146,276)
    SLOWEST 15 (s; engine/season/tests/)
    2774.55 test_seen_why.py::test_share_with_why_inside_binomial_band
    1848.42 test_field_scene.py::test_two_policies_end_in_different_bands
    978.84 test_go07_canonical_digest.py::test_snapshot_round_trip_hash_equal_and_the_decoded_world_runs_the_same_next_season
    646.05 (setup) test_surface_trace.py::test_trace_run_hash_equals_plain_run
    540.17 (setup) test_seen_why.py::test_chronicle_threads_empty_at_control
    533.76 test_field_scene.py::test_the_three_field_entries_print_one_hash
    507.17 test_in62_decision_spread.py::test_in62_under_control_the_temperature_zero_column_reads_fewer_distinct_multisets_than_the_shipped_arm
    473.73 test_field_scene.py::test_same_seed_twice_is_one_hash
    390.30 test_vm_mat_c_works.py::test_found_and_build_form_only_on_their_own_works[0]
    359.79 test_vm_mat_c_works.py::test_found_and_build_form_only_on_their_own_works[1]
    352.02 test_claim_fade_as_read.py::test_no_claim_decayed_in_a_two_season_log[2]
    349.97 (setup) test_seen_why.py::test_control_chance_zero_takes_no_draw_and_hash_equal
    338.96 test_surface_trace.py::test_one_seat_one_different_row_moves_the_hash
    338.81 test_surface_trace.py::test_a_cut_pick_changes_the_digest_of_the_same_offer_and_is_the_seats_own_choice
    331.69 test_tensions.py::test_every_shipped_card_seeds_and_a_committed_person_forms_a_candidate_on_its_goals_object

### 2026-12-26T16:57:04.062Z
FINAL PART 5 wave5: 870 passed, 1 failed, 0 errors, 1 xfailed (9c1cf3dd90a6127a04e1b9978f054f2044ea800a, PYTHONHASHSEED=0, 2779.10s = 46m; -v -v added). The other three part-5 failures at 8a51de87 (vm_mil_a_movement, cp_t03_04_arms control, interactions_log re_read_table) do not fail here.
    FAILURE
    engine/season/tests/test_governance_build.py::test_24d_i_a_dwelling_is_silent_again_at_b0921 — the two arms' act counts are (1199, 1167), expected (304, 305) (:3159)
    SLOWEST 15 (s; engine/season/tests/)
    1348.70 test_b23_08_09_18_won_fold.py::test_a_real_battle_of_several_bouts_folds_one_end_state
    796.20 test_interactions_log.py::test_observing_changes_nothing_other_seeds[2]
    773.89 test_vm_mil_a_movement.py::test_moves_go_to_another_rung_and_none_to_the_same
    757.28 test_larder_reach.py::test_at_the_control_arms_the_query_offers_fewer_settlements_than_the_shipped_arms
    686.06 test_interactions_log.py::test_observing_changes_nothing_other_seeds[1]
    410.72 test_larder_reach.py::test_an_issuing_seat_is_offered_a_larder_in_the_built_realm
    388.02 test_vm_mil_a_movement.py::test_move_forms_on_no_arrival_only_rung_and_march_still_forms_on_one
    375.89 (setup) test_interactions_log.py::test_the_log_names_a_contested_act_between_friends_on_the_shipped_season
    339.34 test_governance_build.py::test_24d_i_a_dwelling_is_silent_again_at_b0921
    261.35 test_rem30_character_sheet.py::test_rem30_development_space_taking_the_ranking_is_the_automated_chooser
    245.39 test_in34_bodies_clock.py::test_in34_control_the_same_holder_as_old_at_step_0_lives_and_deposits_no_death_claim
    230.65 test_vm_s2_b_word.py::test_oblige_forms_and_admission_is_drawn
    209.79 test_cp_t03_04_arms.py::test_control_a_minted_arms_rank_adds_nothing_to_a_roll_only_an_authored_holders_own_score_does
    183.08 test_cp_t03_04_arms.py::test_season_every_person_holding_arms_2_some_survivor_grows_at_the_encounter_step
    148.08 test_span_report.py::test_the_report_places_every_act_by_the_games_own_eras_and_strands_and_changes_nothing
    Both parts are done: 15 failures across parts 2 and 5. Not investigated; no files changed, nothing pushed.