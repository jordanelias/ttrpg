### 2026-12-26T03:04:22.794Z
PART 3 wave1: 1 failed, 1318 passed (844bc2d9, 957s)
    FAILED engine/season/tests/test_strife_credit.py::test_the_realm_reaches_commensurate_at_the_value_given_and_never_at_the_control
    It fails at line 191: build_realm(0).content_hash() is 9ce8df08d110...54b167d823bd3, but BUILD[0] is pinned at 3f30ee6e7134...f7588464b81bd.

### 2026-12-26T03:38:12.685Z
PART 3of6 wave2: 2 failed, 862 passed (04b52afb, 912s)
    FAILED engine/season/tests/test_scene_sequence.py::test_one_interaction_per_scene_hash_equals_today
    FAILED engine/season/tests/test_cr81_realm_acquaintances.py::test_control_the_step_off_is_the_parent_realm_and_no_base_claim_is_pushed_out
    Both are hash-pin mismatches. scene_sequence.py:247: got 5c5121595db2…, pinned 39576a4d35db…. cr81_realm_acquaintances.py:160: got 9ce8df08d110…, pinned 3f30ee6e7134… (the same pair as the wave1 strife_credit failure).
    Note: the first launch ran no tests because pytest-xdist was missing from the container; these numbers are from the re-run after provisioning.

### 2026-12-26T06:15:24.088Z
PART 3of6 wave3: 8 failed, 1131 passed (9aedf448, 1292s)
    tests/valoria/test_mass_battle_partition.py::test_partition_same_cells_inside_sampling_band[attacker] — :102 split rows outside the sampling band: [('6x2', 0.56, 0.02, 0.140), ('12x1', 0.58, 0.03, 0.140), ('9x2', 0.51, 0.99, 0.141)]
    tests/valoria/test_mass_battle_partition.py::test_partition_same_cells_inside_sampling_band[defender] — :102 split rows outside the sampling band: [('6x2', 0.46, 0.03, 0.141), ('12x1', 0.54, 0.04, 0.141), ('9x2', 0.48, 0.83, 0.141)]
    tests/valoria/test_mass_battle_partition.py::test_shape_one_rank_loses_more_than_wins — :115 line against block: line won 0, lost 100 of 100
    tests/valoria/test_mass_battle_partition.py::test_size_two_to_one_smaller_wins_some — :126 2:1: the smaller side won 0 of 100
    tests/valoria/test_mass_battle_partition.py::test_no_certain_matchup_through_resolve_field — :191 3,000 spearmen against 300 levy behind walls: the attacker won 100 of 100
    engine/season/tests/test_scene_sequence.py::test_one_interaction_per_scene_hash_equals_today — :247 got 6dcc635dd2ef…, pinned 39576a4d35db…
    engine/season/tests/test_season_shape.py::test_w15_report_py_reproduces_every_committed_artifact_byte_for_byte — :1219 committed results.json does not match what report.py produces (first diff at byte 544614)
    engine/season/tests/test_cr81_realm_acquaintances.py::test_control_the_step_off_is_the_parent_realm_and_no_base_claim_is_pushed_out — :160 got 9ce8df08d110…, pinned 3f30ee6e7134…

### 2026-12-26T08:09:50.635Z
PART 3of6 wave4: 7 failed, 1133 passed (0b5081a2, 1231s). Part 6 is starting now.
    tests/valoria/test_mass_battle_partition.py::test_partition_same_cells_inside_sampling_band[attacker] — :102 split rows outside the sampling band: [('6x2', 0.45, 0.03, 0.141), ('12x1', 0.48, 0.03, 0.141), ('9x2', 0.44, 1.0, 0.140)]
    tests/valoria/test_mass_battle_partition.py::test_partition_same_cells_inside_sampling_band[defender] — :102 split rows outside the sampling band: [('6x2', 0.51, 0.0, 0.141), ('12x1', 0.51, 0.04, 0.141), ('9x2', 0.52, 0.87, 0.141)]
    tests/valoria/test_mass_battle_partition.py::test_shape_one_rank_loses_more_than_wins — :115 line against block: line won 0, lost 100 of 100
    tests/valoria/test_mass_battle_partition.py::test_size_two_to_one_smaller_wins_some — :126 2:1: the smaller side won 0 of 100
    tests/valoria/test_mass_battle_partition.py::test_no_certain_matchup_through_resolve_field — :191 3,000 spearmen against 300 levy behind walls: the attacker won 100 of 100
    engine/season/tests/test_scene_sequence.py::test_one_interaction_per_scene_hash_equals_today — :247 got 6dcc635dd2ef…, pinned 39576a4d35db…
    engine/season/tests/test_cr81_realm_acquaintances.py::test_control_the_step_off_is_the_parent_realm_and_no_base_claim_is_pushed_out — :160 got 9ce8df08d110…, pinned 3f30ee6e7134…

### 2026-12-26T08:18:12.724Z
PART 6of6 wave4: 3 failed, 823 passed, 1 xfailed (0b5081a2, 495s)
    engine/season/tests/test_claim_fade_as_read.py::test_season_one_log_holds_no_fade_events — :159 assert 5186 == (7151 - 0)
    engine/season/tests/test_staged_goals.py::test_arc47_on_arm_off_arm_and_lie_arm — engine.season.gaps.Forbidden: case 'ARC-47': the fold refused prehistory act 0 (carry by p_npc_031 on 'rec_arc47_heir_petition'): carry.refused
    engine/season/tests/test_strife_credit.py::test_the_realm_reaches_commensurate_at_the_value_given_and_never_at_the_control — :191 got 9ce8df08d110…, pinned 3f30ee6e7134…

### 2026-12-26T09:52:44.313Z
PART 3of6 wave5: 3 failed, 1239 passed, 0 errors (8a51de87, 3207s; finished, under the limit). Command had an added -vv. Part 6 is starting now.
    FAILED engine/season/tests/test_season_shape.py::test_w15_report_py_reproduces_every_committed_artifact_byte_for_byte — :1216 committed results.json does not match report.py output (first diff at byte 419393)
    FAILED engine/season/tests/test_scene_store.py::test_the_realm_two_season_hash_is_the_shipped_pin_and_the_run_stores_scenes — :146 got ca06bcb94ab8…, pinned 3650d46f67dd…
    FAILED engine/season/tests/test_play_surface.py::test_a_scripted_seat_reads_what_became_of_all_three_picks — :813 assert 'refused' == 'waited' (verb found, works_hearth_auerheim)
    15 slowest (s), all 'call':
    1297.6 test_told_by_channel.py::test_r07_realm_regard_differs_between_hearers_by_claim_not_stance_alone
    948.5 test_hunger.py::test_shipped_arm_reads_below_fed_after_season_one
    526.8 test_play_surface.py::test_a_reached_victory_stops_the_transcript_for_every_seat
    520.7 tests/valoria/test_m1_acceptance_probe.py::test_check_exit_code_tracks_a_real_measured_failure
    324.8 test_play_surface.py::test_an_ending_that_is_no_victory_is_recorded_and_plays_on
    322.2 test_play_surface.py::test_a_killed_seat_continues_under_the_heir
    306.3 test_scene_store.py::test_the_realm_two_season_hash_is_the_shipped_pin_and_the_run_stores_scenes
    305.3 tests/valoria/test_season_invariant_sweep.py::test_the_engine_is_clean_under_the_sweep_on_a_played_realm
    301.7 test_vm_mat_d_paper.py::test_survey_forms_only_where_the_surveyors_own_claims_name_one_faction
    260.4 tests/valoria/test_m1_acceptance_probe.py::test_collect_reports_every_row_measured_or_partial
    224.7 test_play_surface.py::test_transcript_hash_equals_plain_run[1]
    224.1 test_season_shape.py::test_n3_an_act_cites_what_occasioned_it_and_a_telling_is_about_what_was_told
    215.5 test_realm_requirements.py::test_r08_some_chosen_acts_were_not_the_top_candidate_and_none_at_zero_temperature[1]
    214.7 test_season_shape.py::test_u2_two_acts_by_one_person_on_one_subject_in_two_rounds_have_distinct_ids
    212.7 test_realm_requirements.py::test_r08_some_chosen_acts_were_not_the_top_candidate_and_none_at_zero_temperature[0]
    (paths without a prefix are under engine/season/tests/)

### 2026-12-26T10:18:16.603Z
PART 6of6 wave5: 9 failed, 911 passed, 0 errors (8a51de87, 1515s; finished, under the limit). Command had an added -vv.
    1 test_cr81_realm_acquaintances.py::test_control_the_step_off_is_the_parent_realm_and_no_base_claim_is_pushed_out — :160 got cdc42683fa41…, pinned 3f30ee6e7134…
    2 tests/valoria/test_oracle_pins.py::test_the_committed_pins_check_current — :43 drift in registries engine/engine_params/composition.json and season_registries.json
    3 tests/valoria/test_oracle_pins.py::test_check_reds_on_an_edited_slice_pin — :72 reports only those same 2 registry drifts
    4 tests/valoria/test_oracle_pins.py::test_check_reds_when_the_game_moves_and_the_pins_do_not — :90 same 2 registry drifts
    5 tests/valoria/test_oracle_pins.py::test_check_reds_on_a_registry_row_changed_without_a_rebuild — :108 same 2 registry drifts
    6 tests/valoria/test_oracle_pins.py::test_the_surface_block_content_hash_equals_slice_two — :124 same 2 registry drifts
    7 tests/valoria/test_oracle_pins.py::test_the_slice_one_pin_of_seed_zero_is_what_the_game_computes — :164 build_hash: got cdc42683fa41…, pinned 3f30ee6e7134…
    8 test_territorial_subsistence.py::test_rem52_the_shipped_arm_falls_every_short_cohort_by_step_times_its_shortfall_in_season_zero — :417 cohort_set_s_010_southern: 970, not below the hunger's fall (assert 970 &lt; 970)
    9 test_task_draw.py::test_task_draw_arm_off_reproduces_the_pinned_hash — :96 (0, 1): got 107104751a04…, pinned 3c126b4e9020…
    15 slowest (s), all 'call':
    960.0 test_task_draw.py::test_converted_verb_resolves_in_at_least_two_bands
    305.6 test_governance_spine_play.py::test_world_realm_reproduces_populated_run_hash
    257.9 test_squad_field.py::test_the_squad_scenario_ends_and_two_sheets_hurt_different_persons
    216.8 test_scenarios_runner.py::test_a_scripted_pick_moves_the_realm_hash
    209.4 test_rem31_grid_suspension.py::test_the_deliberation_order_does_not_move_the_scene_set_or_the_hash_playable_on
    200.1 test_scenarios_runner.py::test_life_with_take_ranked_reproduces_the_realm_hash
    164.2 test_in61_heir_hears_vacancy.py::test_planted_release_of_the_throne_reaches_the_heir_as_a_classed_office_referent
    151.4 test_scenarios_runner.py::test_a_dead_seat_is_offered_its_ties_and_an_empty_offer_ends_the_line
    125.4 test_territorial_subsistence.py::test_rem52_the_shipped_arm_falls_every_short_cohort_by_step_times_its_shortfall_in_season_zero
    124.5 test_in61_heir_hears_vacancy.py::test_planted_death_of_the_throne_holder_reaches_the_heir_as_a_classed_office_referent
    109.8 tests/valoria/test_module_registrar.py::test_a_host_declared_entry_row_deleted_stripped_or_rekinded_in_a_fresh_process_refuses_naming_it
    108.1 test_task_draw.py::test_task_draw_arm_off_reproduces_the_pinned_hash
    103.2 test_cp_t03_05_fight_estimate.py::test_the_displayed_shares_equal_the_realised_shares_within_sampling_over_held_out_seeds
    99.9 test_event_kind_roster.py::test_every_shipped_matter_kind_is_accepted
    99.8 test_prompted.py::test_in_a_season_no_prompt_names_a_later_event_and_standing_wants_name_none
    (paths without a prefix are under engine/season/tests/)

### 2026-12-26T15:51:53.403Z
PART 3of6 final: 1 failed, 1241 passed, 0 errors (9c1cf3dd, 2870s; finished, under the limit). Command had an added -vv. Part 6 is starting now.
    FAILED engine/season/tests/test_scene_store.py::test_the_realm_two_season_hash_is_the_shipped_pin_and_the_run_stores_scenes — :146 got 01df447747ce…, pinned 3650d46f67dd…
    15 slowest (s), all 'call' (paths without a prefix are under engine/season/tests/):
    1078.6 test_told_by_channel.py::test_r07_realm_regard_differs_between_hearers_by_claim_not_stance_alone
    813.9 test_hunger.py::test_shipped_arm_reads_below_fed_after_season_one
    503.5 test_play_surface.py::test_a_reached_victory_stops_the_transcript_for_every_seat
    467.5 tests/valoria/test_m1_acceptance_probe.py::test_check_exit_code_tracks_a_real_measured_failure
    283.5 tests/valoria/test_season_invariant_sweep.py::test_the_engine_is_clean_under_the_sweep_on_a_played_realm
    281.2 test_play_surface.py::test_an_ending_that_is_no_victory_is_recorded_and_plays_on
    275.0 test_play_surface.py::test_a_killed_seat_continues_under_the_heir
    266.1 test_vm_mat_d_paper.py::test_survey_forms_only_where_the_surveyors_own_claims_name_one_faction
    260.5 test_scene_store.py::test_the_realm_two_season_hash_is_the_shipped_pin_and_the_run_stores_scenes
    224.4 tests/valoria/test_m1_acceptance_probe.py::test_collect_reports_every_row_measured_or_partial
    201.6 test_play_surface.py::test_scene_budget_overlay_gives_three_scenes
    200.2 test_realm_requirements.py::test_r08_some_chosen_acts_were_not_the_top_candidate_and_none_at_zero_temperature[0]
    194.7 test_realm_requirements.py::test_r08_some_chosen_acts_were_not_the_top_candidate_and_none_at_zero_temperature[1]
    192.3 test_season_shape.py::test_n3_an_act_cites_what_occasioned_it_and_a_telling_is_about_what_was_told
    191.0 test_realm_requirements.py::test_r02_control_one_seed_played_twice_is_one_sequence

### 2026-12-26T16:11:17.089Z
PART 6of6 final: 8 failed, 912 passed, 0 errors (9c1cf3dd, 1158s; finished, under the limit). Command had an added -vv.
    1 test_cr81_realm_acquaintances.py::test_control_the_step_off_is_the_parent_realm_and_no_base_claim_is_pushed_out — :160 got cdc42683fa41…, pinned 3f30ee6e7134…
    2 tests/valoria/test_oracle_pins.py::test_the_committed_pins_check_current — :43 drift in registries engine/engine_params/composition.json and season_registries.json
    3 tests/valoria/test_oracle_pins.py::test_check_reds_on_an_edited_slice_pin — :72 same 2 registry drifts
    4 tests/valoria/test_oracle_pins.py::test_check_reds_when_the_game_moves_and_the_pins_do_not — :90 same 2 registry drifts
    5 tests/valoria/test_oracle_pins.py::test_check_reds_on_a_registry_row_changed_without_a_rebuild — :108 same 2 registry drifts
    6 tests/valoria/test_oracle_pins.py::test_the_surface_block_content_hash_equals_slice_two — :124 same 2 registry drifts
    7 tests/valoria/test_oracle_pins.py::test_the_slice_one_pin_of_seed_zero_is_what_the_game_computes — :164 build_hash: got cdc42683fa41…, pinned 3f30ee6e7134…
    8 test_task_draw.py::test_task_draw_arm_off_reproduces_the_pinned_hash — :96 (0, 1): got 7aae993b2a17…, pinned 3c126b4e9020…
    The test_rem52 failure from the 8a51de87 run did not recur.
    15 slowest (s), all 'call' (paths without a prefix are under engine/season/tests/):
    724.2 test_task_draw.py::test_converted_verb_resolves_in_at_least_two_bands
    248.1 test_governance_spine_play.py::test_world_realm_reproduces_populated_run_hash
    204.2 test_squad_field.py::test_the_squad_scenario_ends_and_two_sheets_hurt_different_persons
    180.3 test_rem31_grid_suspension.py::test_the_deliberation_order_does_not_move_the_scene_set_or_the_hash_playable_on
    172.6 test_scenarios_runner.py::test_a_scripted_pick_moves_the_realm_hash
    159.3 test_scenarios_runner.py::test_life_with_take_ranked_reproduces_the_realm_hash
    136.4 test_in61_heir_hears_vacancy.py::test_planted_release_of_the_throne_reaches_the_heir_as_a_classed_office_referent
    124.2 test_scenarios_runner.py::test_a_dead_seat_is_offered_its_ties_and_an_empty_offer_ends_the_line
    106.6 test_territorial_subsistence.py::test_rem52_the_shipped_arm_falls_every_short_cohort_by_step_times_its_shortfall_in_season_zero
    96.7 test_in61_heir_hears_vacancy.py::test_planted_death_of_the_throne_holder_reaches_the_heir_as_a_classed_office_referent
    88.4 tests/valoria/test_module_registrar.py::test_a_host_declared_entry_row_deleted_stripped_or_rekinded_in_a_fresh_process_refuses_naming_it
    83.8 test_cp_t03_05_fight_estimate.py::test_the_displayed_shares_equal_the_realised_shares_within_sampling_over_held_out_seeds
    82.8 test_task_draw.py::test_task_draw_arm_off_reproduces_the_pinned_hash
    80.3 test_event_kind_roster.py::test_every_shipped_matter_kind_is_accepted
    78.0 test_prompted.py::test_in_a_season_no_prompt_names_a_later_event_and_standing_wants_name_none