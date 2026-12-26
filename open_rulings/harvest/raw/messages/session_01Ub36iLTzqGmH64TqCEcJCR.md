### 2026-12-26T03:16:28.069Z
PART 1 wave1: 11 failed, 1499 passed (also 2 xfailed; commit 844bc2d9, 1384s)
    FAILED:
    engine/season/tests/test_scene_store.py::test_the_realm_two_season_hash_is_the_shipped_pin_and_the_run_stores_scenes
    engine/season/tests/test_staged_goals.py::test_arc47_on_arm_off_arm_and_lie_arm
    engine/season/tests/test_in62_decision_spread.py::test_in62_decisions_cast_stratum_pursuit_share_falls_under_control
    engine/season/tests/test_cp_t03_08_tend_on_the_wounded.py::test_rem52s_fall_is_tended_by_31_of_37_while_the_seat_news_floods_oblige
    engine/season/tests/test_cr17_odds_weighting.py::test_tau_is_the_largest_grid_value_above_one_half_strict_top_decided_and_zero_is_the_argmax[0]
    engine/season/tests/test_cr17_odds_weighting.py::test_tau_is_the_largest_grid_value_above_one_half_strict_top_decided_and_zero_is_the_argmax[1]
    engine/season/tests/test_cr17_odds_weighting.py::test_tau_is_the_largest_grid_value_above_one_half_strict_top_decided_and_zero_is_the_argmax[2]
    engine/season/tests/test_cr81_realm_acquaintances.py::test_control_the_step_off_is_the_parent_realm_and_no_base_claim_is_pushed_out
    engine/season/tests/test_go07_canonical_digest.py::test_go07_control_the_build_world_old_digest_is_unmoved
    engine/season/tests/test_go07_canonical_digest.py::test_go07_control_the_world_did_not_move_only_its_digest
    engine/season/tests/test_regard_unit.py::test_a_strong_loyalty_makes_acting_against_rare_not_impossible

### 2026-12-26T03:34:50.782Z
PART 1of6 wave2: 5 failed, 852 passed (commit 04b52afb, 736s)
    FAILED:
    tests/valoria/test_mass_battle_partition.py::test_no_certain_matchup_through_resolve_field
    tests/valoria/test_mass_battle_partition.py::test_partition_same_cells_inside_sampling_band[attacker]
    tests/valoria/test_mass_battle_partition.py::test_partition_same_cells_inside_sampling_band[defender]
    tests/valoria/test_mass_battle_partition.py::test_shape_one_rank_loses_more_than_wins
    tests/valoria/test_mass_battle_partition.py::test_size_two_to_one_smaller_wins_some

### 2026-12-26T06:11:33.726Z
PART 1of6 wave3 (commit 9aedf448): 6 failed, 939 passed, 1056s. (A first launch ran no tests: xdist was missing from the container; reprovisioned, then ran once.)
    All in tests/valoria/test_oracle_pins.py:
    ::test_the_committed_pins_check_current — assert ['registries.engine/engine_params/season_registries.json'] == []
    ::test_check_reds_on_an_edited_slice_pin — AssertionError: ['registries.engine/engine_params/season_registries.json'] (assert any(...) is False)
    ::test_check_reds_when_the_game_moves_and_the_pins_do_not — AssertionError: ['registries.engine/engine_params/season_registries.json'] (assert any(...) is False)
    ::test_check_reds_on_a_registry_row_changed_without_a_rebuild — assert ['registries.engine/engine_params/season_registries.json'] == []
    ::test_the_surface_block_content_hash_equals_slice_two — AssertionError: ['registries.engine/engine_params/season_registries.json'] (assert any(...) is False)
    ::test_the_slice_one_pin_of_seed_zero_is_what_the_game_computes — AssertionError: build_hash: '9ce8df08d110...54b167d823bd3' == '3f30ee6e7134...f7588464b81bd'

### 2026-12-26T07:13:17.060Z
PART 5of6 wave3 (commit 19ecc3c5): 9 failed, 938 passed, 1116s.
    engine/season/tests/test_cp_t03_08_tend_on_the_wounded.py::test_rem52s_fall_is_tended_by_31_of_37_while_the_seat_news_floods_oblige — assert ['p_npc_001','p_npc_075'] == ['p_npc_001', 'p_npc_073', 'p_npc_075']-shaped list (index 1 diff 'p_npc_075' != 'p_npc_073')
    engine/season/tests/test_cr17_odds_weighting.py::test_tau_is_the_largest_grid_value_above_one_half_strict_top_decided_and_zero_is_the_argmax[0] — tau 0.25, above the shipped 0.1, also reads above one half (159/276)
    ...[1] — same, 167/276
    ...[2] — same, 158/276
    engine/season/tests/test_go07_canonical_digest.py::test_go07_control_the_build_world_old_digest_is_unmoved — '9ce8df08d110...' == '3f30ee6e7134...'
    engine/season/tests/test_go07_canonical_digest.py::test_go07_control_the_world_did_not_move_only_its_digest — seed 0: acts 193 != 259, log 5324 != 7418, census differs
    engine/season/tests/test_in62_decision_spread.py::test_in62_decisions_cast_stratum_pursuit_share_falls_under_control — (119, 146, 276): assert (119 - 146) &gt;= (276 // 20)
    engine/season/tests/test_sc02_typed_ids_and_loader.py::test_the_wrapper_leaves_the_content_hash_where_it_was — the wrapper moved the corpus hash: '9ce8df08d110...' == '3f30ee6e7134...'
    engine/season/tests/test_task_draw.py::test_task_draw_arm_off_reproduces_the_pinned_hash — (0, 1): 'e2c4d9fb2160...' == '3c126b4e9020...'

### 2026-12-26T08:07:26.349Z
PART 1of6 wave4 (commit 0b5081a2): 6 failed, 939 passed, 1073s. Part 4 starting now.
    All in tests/valoria/test_oracle_pins.py:
    ::test_the_committed_pins_check_current — assert ['registries.engine/engine_params/season_registries.json'] == []
    ::test_check_reds_on_an_edited_slice_pin — ['registries.engine/engine_params/season_registries.json'] (assert any(...) is False)
    ::test_check_reds_when_the_game_moves_and_the_pins_do_not — ['registries.engine/engine_params/season_registries.json'] (assert any(...) is False)
    ::test_check_reds_on_a_registry_row_changed_without_a_rebuild — assert ['registries.engine/engine_params/season_registries.json'] == []
    ::test_the_surface_block_content_hash_equals_slice_two — ['registries.engine/engine_params/season_registries.json'] (assert any(...) is False)
    ::test_the_slice_one_pin_of_seed_zero_is_what_the_game_computes — build_hash: '9ce8df08d110...54b167d823bd3' == '3f30ee6e7134...f7588464b81bd'

### 2026-12-26T08:25:06.352Z
PART 4of6 wave4 (commit 0b5081a2): 1 failed, 882 passed, 1077s.
    engine/season/tests/test_scene_store.py::test_the_realm_two_season_hash_is_the_shipped_pin_and_the_run_stores_scenes — AssertionError: '0f75c9cf23d9...384bc1b4b6494' == '3650d46f67dd...89a4047169509'

### 2026-12-26T09:44:37.534Z
PART 1of6 wave5 (commit 8a51de87): 3 failed, 904 passed, 0 errors, 2718s. Part 4 starting now. (I added -vv to the command.)
    FAILED:
    engine/season/tests/test_staged_goals.py::test_arc47_on_arm_off_arm_and_lie_arm — gaps.Forbidden: case 'ARC-47': the fold refused prehistory act 0 (carry by p_npc_031 on 'rec_arc47_heir_petition'): carry.refused
    engine/season/tests/test_strife_credit.py::test_the_realm_reaches_commensurate_at_the_value_given_and_never_at_the_control — (:191) content_hash 'cdc42683fa41...f57d42866800e' == '3f30ee6e7134...f7588464b81bd'
    engine/season/tests/test_regard_unit.py::test_a_strong_loyalty_makes_acting_against_rare_not_impossible — at 0.2 196 of 200: the relationship no longer restrains (assert 196 &lt; 100)
    SLOWEST 15:
    1933.44s test_rumour.py::test_tell_refused_per_admitted_telling_falls
    1065.70s test_rumour.py::test_control_reads_no_two_hop_chain
    971.61s test_rumour.py::test_told_claims_per_news_told_at_least_one
    634.07s test_rumour.py::test_two_persons_with_the_same_claims_tell_different_claims
    356.57s test_in27_endings.py::test_in27_two_seasons_of_the_built_realm_run_the_step_and_report_no_ending
    302.66s test_in36_foreign.py::test_the_witness_seed_reaches_the_seam_in_a_full_one_season_run_too
    284.06s tests/valoria/test_mass_battle_contact_draw.py::test_heavier_armour_loses_fewer_men
    157.99s test_cp_t09_conspire.py::test_an_invitee_sworn_to_the_target_seat_refuses_more_often
    121.02s test_information_cluster.py::test_20iii_every_sheet_the_populated_realm_makes_says_what_its_holder_holds
    115.59s test_in36_foreign.py::test_the_unrestricted_chooser_picks_the_march_at_a_witness_seed_and_the_fold_reaches_the_seam
    113.50s test_temper.py::test_the_development_sheet_shows_the_readers_decisiveness
    96.28s test_in61_succession.py::test_a_throne_released_by_its_holder_reaches_the_heir_and_he_forms_the_claim
    92.72s test_cp_t02_06_continuations.py::test_the_rebound_callback_plays_the_successor_through_a_real_season
    65.80s test_in48_delegation.py::test_in48_exit_seeded_season
    36.66s test_b23_land.py::test_a_move_of_an_armed_man_into_held_land_takes_the_entry_draw

### 2026-12-26T10:47:37.737Z
PART 4of6 wave5 (commit 8a51de87): 1 failed, 939 passed, 0 errors, 3773s. Within the time limit.
    FAILED:
    engine/season/tests/test_sc02_typed_ids_and_loader.py::test_the_wrapper_leaves_the_content_hash_where_it_was — (:102) the wrapper moved the corpus hash: 'cdc42683fa41...f57d42866800e' == '3f30ee6e7134...f7588464b81bd'
    SLOWEST 15 (engine/season/tests unless noted):
    2682.50s test_cr87_violence_contexts.py::test_realm_band_between_zero_and_one_attempt_per_seed_season
    1345.79s test_choose_watch.py::test_a_recording_watcher_leaves_the_hash_equal
    655.33s test_choose_watch.py::test_a_reordering_watcher_changes_no_act
    542.90s test_choose_watch.py::test_decision_spread_counts_equal_through_hook_and_wrapper
    310.80s test_vm_s2_a_formation.py::test_s2a_refusals_and_executions
    294.49s test_fi03_trail.py::test_the_realm_seed_twice_in_one_process_gives_one_hash
    219.67s test_endowment.py::test_ground_reaches_produce_the_settlements_do_not_share_one_band
    131.91s test_mass_battle_module.py::test_no_unit_exceeds_the_per_unit_ceiling
    128.68s tests/valoria/test_army_menu_presets.py::test_a_preset_army_with_sites_beats_a_town_s_levy_and_the_sites_are_why
    119.89s test_mass_battle_module.py::test_a_bout_1_decision_equals_the_one_bout_run
    115.26s test_mass_battle_module.py::test_max_bouts_lowers_the_drawn_share
    110.93s test_cr87_violence_contexts.py::test_the_cardinal_inquisitor_and_spymaster_king_cases_do_not_form_on_seeds_0_to_2[1]
    103.15s ...same test [2]
    101.50s test_in57_attention_tiers.py::test_witness_stamps_doer_exactly_on_the_holders_own_acts
    99.91s test_storybar.py::test_removal_changes_another_persons_later_act

### 2026-12-26T15:44:56.303Z
PART 1of6 final (commit 9c1cf3dd): 3 failed, 904 passed, 0 errors, 2456s. Same three ids and reasons as wave5 part 1. Part 4 starting now.
    FAILED:
    engine/season/tests/test_staged_goals.py::test_arc47_on_arm_off_arm_and_lie_arm — gaps.Forbidden: case 'ARC-47': the fold refused prehistory act 0 (carry by p_npc_031 on 'rec_arc47_heir_petition'): carry.refused
    engine/season/tests/test_strife_credit.py::test_the_realm_reaches_commensurate_at_the_value_given_and_never_at_the_control — (:191) 'cdc42683fa41...f57d42866800e' == '3f30ee6e7134...f7588464b81bd'
    engine/season/tests/test_regard_unit.py::test_a_strong_loyalty_makes_acting_against_rare_not_impossible — (:68) at 0.2 196 of 200: the relationship no longer restrains (196 &lt; 100)
    SLOWEST 15:
    1871.19s test_rumour.py::test_tell_refused_per_admitted_telling_falls
    957.76s test_rumour.py::test_control_reads_no_two_hop_chain
    907.39s test_rumour.py::test_told_claims_per_news_told_at_least_one
    642.86s test_rumour.py::test_two_persons_with_the_same_claims_tell_different_claims
    287.74s test_in27_endings.py::test_in27_two_seasons_of_the_built_realm_run_the_step_and_report_no_ending
    267.21s test_in36_foreign.py::test_the_witness_seed_reaches_the_seam_in_a_full_one_season_run_too
    195.77s tests/valoria/test_mass_battle_contact_draw.py::test_heavier_armour_loses_fewer_men
    102.16s test_information_cluster.py::test_20iii_every_sheet_the_populated_realm_makes_says_what_its_holder_holds
    99.59s test_cp_t09_conspire.py::test_an_invitee_sworn_to_the_target_seat_refuses_more_often
    94.78s test_in61_succession.py::test_a_throne_released_by_its_holder_reaches_the_heir_and_he_forms_the_claim
    93.32s test_temper.py::test_the_development_sheet_shows_the_readers_decisiveness
    76.83s test_in36_foreign.py::test_the_unrestricted_chooser_picks_the_march_at_a_witness_seed_and_the_fold_reaches_the_seam
    69.04s test_cp_t02_06_continuations.py::test_the_rebound_callback_plays_the_successor_through_a_real_season
    58.49s test_in48_delegation.py::test_in48_exit_seeded_season
    33.89s test_b23_land.py::test_a_move_of_an_armed_man_into_held_land_takes_the_entry_draw

### 2026-12-26T16:46:53.357Z
PART 4of6 final (commit 9c1cf3dd): 1 failed, 939 passed, 0 errors, 3707s. Within the limit. Same failure as wave5.
    FAILED:
    engine/season/tests/test_sc02_typed_ids_and_loader.py::test_the_wrapper_leaves_the_content_hash_where_it_was — (:102) the wrapper moved the corpus hash: 'cdc42683fa41...f57d42866800e' == '3f30ee6e7134...f7588464b81bd'
    SLOWEST 15 (engine/season/tests unless noted):
    2622.77s test_cr87_violence_contexts.py::test_realm_band_between_zero_and_one_attempt_per_seed_season
    1404.07s test_choose_watch.py::test_a_recording_watcher_leaves_the_hash_equal
    622.09s test_choose_watch.py::test_a_reordering_watcher_changes_no_act
    472.65s test_choose_watch.py::test_decision_spread_counts_equal_through_hook_and_wrapper
    322.25s test_vm_s2_a_formation.py::test_s2a_refusals_and_executions
    306.90s test_fi03_trail.py::test_the_realm_seed_twice_in_one_process_gives_one_hash
    231.55s test_endowment.py::test_ground_reaches_produce_the_settlements_do_not_share_one_band
    125.07s test_mass_battle_module.py::test_no_unit_exceeds_the_per_unit_ceiling
    117.10s test_mass_battle_module.py::test_a_bout_1_decision_equals_the_one_bout_run
    115.31s test_mass_battle_module.py::test_max_bouts_lowers_the_drawn_share
    114.08s test_cr87_violence_contexts.py::test_the_cardinal_inquisitor_and_spymaster_king_cases_do_not_form_on_seeds_0_to_2[1]
    113.49s tests/valoria/test_army_menu_presets.py::test_a_preset_army_with_sites_beats_a_town_s_levy_and_the_sites_are_why
    110.89s test_cr87_violence_contexts.py::...seeds_0_to_2[2]
    109.78s test_storybar.py::test_removal_changes_another_persons_later_act
    103.37s test_cr87_violence_contexts.py::test_seed_0_season_1_no_same_faction_fight_forms_at_stance_at_or_above_minus_3