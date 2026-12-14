# Settings, switches and data tables: I/O trace (read-only, 2026-12-14)

Tree: `8447ae159`. Plane: `Fixtures` settings and the data tables the season loop loads. No repo edits.

## 1. Method and census numbers

- **Universe:** `DEFAULT_FIXTURES` 317 settings. Off-valued (False/None/0) = 50; never read in `fx_0_2.json` (seed 0 x 2 seasons) = 71; overlap 12; union = **109** settings traced (24 are `fold_*`).
- **Shipped realm differs by one:** `REALM_FIXTURES = DEFAULT_FIXTURES.sweep("field_provisioning", True)` (data/fixtures.py:2232; used by uncapped `build_realm`). So 49 settings are off in the shipped realm, not 50; `field_provisioning` is ON and read (mass_battle.py:415, driver.py:192).
- **Control runs (new, `harness.populated.run`, `Fixtures.reads`):** seed 1 x 4 seasons (1889 acts) and seed 2 x 6 seasons (2671 acts), beside seed 0 x 2 (975 acts). Never read in ALL THREE: **68** (of 71). Three were read elsewhere: `famine_loss`, `knower_hears_true`, `provisional_term` (seed 1 x 4 only). Three more are seed-dependent in the other direction (`field_morale_loyalty_gain`, `field_units`, `field_walls_dr` unread at seed 1 x 4, read at seed 0). So "never read at 2 seasons" over-counts by 3 and under-counts by 3; field-battle settings depend on whether a field is fought.
- **Reader census:** every setting name grepped as a quoted literal in non-test `engine/` and `modules/` (`fx.get`, `.get(`, `row.gain`, `band.at` indirections opened by hand); each read site opened and its guard read. Indirect readers found: `row.gain` (choose.py:556,939; person_q.py:2147,3210; sigma.py:252) and `band.at` (rosters.py:3106,3118). A name with no literal is classed only after the indirection was checked (`competence_gain`, `nerve_gain`, `attribute_level`, `ci_*`, `turmoil_*`).
- **Class rule:** NO-READER = no code path or shipped data row reads it; GATED-OFF = read only behind an off switch/arm/None; ZERO-WEIGHT = read and multiplied by, or early-returned at, 0; LIVE-ON-OTHER-PATH = read site is on a verb/path the three runs did not reach (shipped reach unverified); LIVE = value is a chosen arm or an encoding, not a disable.

## 2. Counts by class (109 settings; `fold_*` 24 shown as 23 NO-READER + 1 LIVE-ON-OTHER-PATH)

| class | all 109 | of the 71 never-read (seed0x2) | of the 50 off-valued | never read in all 3 runs (68) |
|---|---|---|---|---|
| NO-READER | 27 (23 fold + 4) | 27 | 2 | 27 |
| GATED-OFF | 39 | 26 | 20 | 26 |
| ZERO-WEIGHT | 24 | 4 | 23 | 3 |
| LIVE-ON-OTHER-PATH | 14 | 14 | 0 | 12 |
| LIVE (not inert) | 4 | 0 | 4 | 0 |
| JUSTIFIED-CONTROL | 1 | 0 | 1 | 0 |

Verdicts: **KEEP-ON (a flip owed) 41; WAITING 36 (23 `fold_*` + 13); KEEP, live 18; DELETE-CANDIDATE 14.** Only 11 of the 12 never-read-and-off settings are never read in all three runs (`famine_loss` is read at seed 1).

Note: the 50 count is type-based. 10 more settings are off by another encoding (see section 5) and are read.

## 3. Non-LIVE settings

`fold_*` (24 rows, H-915..H-938): 23 are NO-READER (their own comment says "nothing reads it"; value 0.03..1.0, none off-valued); `fold_rig_price` is read at decision/options.py:730 (`rig_offer`, needs a proceeding with a power tilt; LIVE-ON-OTHER-PATH). Holder of the 23: B27.28 (regard/pursuit fade; control arm "every `fold_*` at 0", v12 part31_cont:54) and B33.51 (standing, legitimacy, strife; part38_cont:587-590), both in open batches B27 and B33; their third promised reader B24p.24 has no position in `workplans/` (B24p is not in the open list). Verdict WAITING:B27.28 / B33.51. Not in B98 (they ship non-zero).

| setting | value | class | read-site (file:line) | holder | verdict |
|---|---|---|---|---|---|
| `attribute_level` | `'minor'` | NO-READER | none (a roster `level:` row would resolve it; none ships: rosters.yaml:5274) | H-422 (stale: says B05.10 reads it) | DELETE-CANDIDATE — the roster rows say `minor` literally |
| `effect_rate_gain` | `0` | NO-READER | seam/wrappers/pool.py:209 in `rate()`, which nothing calls | B98.37 BLOCKED ("no live reader"); H-562 | DELETE-CANDIDATE — B98.37 itself says nothing reads it |
| `entrenchment_seasons` | `60` | NO-READER | harness/probes.py:1571 only (probe); `person_q.entrenchment` has no game caller | none (H-row absent) | DELETE-CANDIDATE — a function and a setting no game path calls |
| `nerve_gain` | `0.0` | NO-READER | decision/choose.py:556 via `row.gain`; no `choice_exposure` row ships (rosters.yaml:1939) | B98.15 ("stays 0"); H-480 | DELETE-CANDIDATE — reader code exists, no data row selects it |
| `body_mend` | `False` | GATED-OFF | loop/matter.py:833 | B37p.05 sets True (v12 part34_cont:261); H-211 | WAITING:B37p |
| `breakdown_sittings` | `2` | GATED-OFF | queries/person_q.py:1167 `believed_breakdown`, read only under turmoil_vassal_war_on | B98.42; H-634 | KEEP-ON: flip owed B98.42 |
| `breakdown_window` | `3` | GATED-OFF | queries/person_q.py:1167 `believed_breakdown`, read only under turmoil_vassal_war_on | B98.42; H-634 | KEEP-ON: flip owed B98.42 |
| `ci_ascendant` | `80` | GATED-OFF | data/rosters.py:3106 `band_reached`, only through the 4 ci_*_on switches (band row rosters.yaml:6520-6524) | B98.42 BUILD (horizon log, after B49); H-633 | KEEP-ON: flip owed B98.42 |
| `ci_assertive` | `40` | GATED-OFF | data/rosters.py:3106 `band_reached`, only through the 4 ci_*_on switches (band row rosters.yaml:6520-6524) | B98.42 BUILD (horizon log, after B49); H-633 | KEEP-ON: flip owed B98.42 |
| `ci_church_decline_on` | `False` | GATED-OFF | choose.py:209 (the switch is read; off = no band read) | B98.42 BUILD (each switch on its own rule); H-636 | KEEP-ON: flip owed B98.42 |
| `ci_dominant` | `65` | GATED-OFF | data/rosters.py:3106 `band_reached`, only through the 4 ci_*_on switches (band row rosters.yaml:6520-6524) | B98.42 BUILD (horizon log, after B49); H-633 | KEEP-ON: flip owed B98.42 |
| `ci_mass_seizure` | `60` | GATED-OFF | data/rosters.py:3106 `band_reached`, only through the 4 ci_*_on switches (band row rosters.yaml:6520-6524) | B98.42 BUILD (horizon log, after B49); H-633 | KEEP-ON: flip owed B98.42 |
| `ci_mu_shift_on` | `False` | GATED-OFF | seam/wrappers/sigma.py:409 (the switch is read; off = no band read) | B98.42 BUILD (each switch on its own rule); H-636 | KEEP-ON: flip owed B98.42 |
| `ci_pursuit_gain_on` | `False` | GATED-OFF | decision/choose.py:190 (the switch is read; off = no band read) | B98.42 BUILD (each switch on its own rule); H-636 | KEEP-ON: flip owed B98.42 |
| `ci_reach` | `55` | GATED-OFF | data/rosters.py:3106 `band_reached`, only through the 4 ci_*_on switches (band row rosters.yaml:6520-6524) | B98.42 BUILD (horizon log, after B49); H-633 | KEEP-ON: flip owed B98.42 |
| `ci_theocratic_occasion_on` | `False` | GATED-OFF | queries/world_q.py:4817 (the switch is read; off = no band read) | B98.42 BUILD (each switch on its own rule); H-636 | KEEP-ON: flip owed B98.42 |
| `crisis_obstacle` | `None` | GATED-OFF | loop/resolve.py:1257,1287 (crisis_arm `drawn` only; ships `rule`) | B98.12 BUILD; H-473 | KEEP-ON: flip owed B98.12 |
| `ending_draw` | `False` | GATED-OFF | queries/world_q.py:3850 | B98.24 BUILD (flip, planted world); H-524 | KEEP-ON: flip owed B98.24 |
| `ending_draw_ob` | `None` | GATED-OFF | world_q.py:3852 (only under ending_draw) | B98.24; H-524 | KEEP-ON: flip owed B98.24 |
| `ending_draw_pool_step` | `None` | GATED-OFF | world_q.py:3852 (only under ending_draw) | B98.24; H-524 | KEEP-ON: flip owed B98.24 |
| `fault_step` | `None` | GATED-OFF | modules/social_contest/proceeding.py:298,316; sigma.py:1914 | B98.90 BLOCKED (design: no target reading); H-662 | DELETE-CANDIDATE unless B98.90 gets a reading |
| `leg_unit` | `2.0` | GATED-OFF | decision/choose.py:1490 (only when route_pricing `on`; ships `off`); queries/world_q.py:3358,3405 | B98.27 BUILD (conditional: journeys exist); B12b.02 | KEEP-ON: flip owed B98.27 |
| `mark_ob` | `2.4` | GATED-OFF | loop/effects_combat.py:607 (only under body_mark_model `drawn`) | B98.04 BUILD; H-567 | KEEP-ON: flip owed B98.04 |
| `nation_functions_on` | `False` | GATED-OFF | goals.yaml:515 `switch:`, data/goals.py::switched (seeds the `nation_functions` goal row at build only while on) | B98.42; H-636 | KEEP-ON: flip owed B98.42 |
| `notice_ob` | `'routine'` | GATED-OFF | epistemic.py:907 (only under notice_arm `on`; ships `off`) | B98.18/B98.19 (19 BLOCKED: no target); H-496 | KEEP-ON: B98.18 flips the arm; B98.19 sets the value |
| `record_concluders` | `0` | GATED-OFF | queries/person_q.py:3372 | B98.19 BLOCKED (design: no target reading); B11.75 | WAITING:CR-83 design (IS-B2-FI-05) to name a target |
| `refusal_axis` | `None` | GATED-OFF | decision/choose.py:1238; harness/interactions.py:250 | B98.88 BUILD; H-146 | KEEP-ON: flip owed B98.88 |
| `road_base` | `'routine'` | GATED-OFF | queries/world_q.py:3405 `road_input` (only under road_hazard `on`; ships `off`) | B98.95 BLOCKED (no cross-border journey completes; H-545); H-542 | WAITING:a completing cross-border journey (B12b; H-545) |
| `road_step_ob` | `1` | GATED-OFF | world_q.py:3405 (same) | B98.95 BLOCKED; H-543 | WAITING:a completing cross-border journey (B12b; H-545) |
| `rupture_band` | `100` | GATED-OFF | loop/matter.py:322 (only if lattice_coupling != 0) | B98.21 (with lattice_coupling); H-533..535 | WAITING:B35 then B98.21 |
| `rupture_base` | `2` | GATED-OFF | loop/matter.py:334 (only if lattice_coupling != 0) | B98.21 (with lattice_coupling); H-533..535 | WAITING:B35 then B98.21 |
| `rupture_pool_cap` | `6` | GATED-OFF | loop/matter.py:334 (only if lattice_coupling != 0) | B98.21 (with lattice_coupling); H-533..535 | WAITING:B35 then B98.21 |
| `scruple_temperature` | `0.0` | GATED-OFF | decision/choose.py:1218 (only when refusal_axis is armed) | B98.88 BUILD; H-475 | KEEP-ON: flip owed B98.88 |
| `site_band_pool_scale` | `1.0` | GATED-OFF | world_q.py:3900 (the ending draw's pool; reached only under ending_draw) | B98.24 (not named); B12b.05 | KEEP-ON: flip owed B98.24 |
| `turmoil_collapse` | `9` | GATED-OFF | data/rosters.py:3106, only through turmoil_violence_relief_on / turmoil_vassal_war_on (band row rosters.yaml:6544-6546) | B98.42; H-633 | KEEP-ON: flip owed B98.42 |
| `turmoil_crisis` | `7` | GATED-OFF | data/rosters.py:3106, only through turmoil_violence_relief_on / turmoil_vassal_war_on (band row rosters.yaml:6544-6546) | B98.42; H-633 | KEEP-ON: flip owed B98.42 |
| `turmoil_tension` | `3` | GATED-OFF | data/rosters.py:3106, only through turmoil_violence_relief_on / turmoil_vassal_war_on (band row rosters.yaml:6544-6546) | B98.42; H-633 | KEEP-ON: flip owed B98.42 |
| `turmoil_vassal_war_on` | `False` | GATED-OFF | world_q.py:4817 (the switch is read; off = no band read) | B98.42 BUILD (each switch on its own rule); H-636 | KEEP-ON: flip owed B98.42 |
| `turmoil_violence_relief_on` | `False` | GATED-OFF | choose.py:206 (the switch is read; off = no band read) | B98.42 BUILD (each switch on its own rule); H-636 | KEEP-ON: flip owed B98.42 |
| `upkeep_lead` | `None` | GATED-OFF | epistemic.py:598; queries/world_q.py:6350 (None = source off) | B98.36 BUILD; H-559 | KEEP-ON: flip owed B98.36 |
| `wear_draw` | `False` | GATED-OFF | loop/matter.py:295 | B98.23 BUILD (on HZ-B log); H-523 | KEEP-ON: flip owed B98.23 |
| `wear_draw_ob_step` | `None` | GATED-OFF | matter.py:297 (only under wear_draw) | B98.23; H-523 | KEEP-ON: flip owed B98.23 |
| `wear_draw_pool` | `None` | GATED-OFF | matter.py:297 (only under wear_draw) | B98.23; H-523 | KEEP-ON: flip owed B98.23 |
| `age_at_build` | `0` | ZERO-WEIGHT | loop/census.py:101 (individuation); state/carriers.py:915 | H-208; B37 (A-15: 46 ages authored; v14:833 "+1 in B37") | WAITING:B37 — age is read only by body_hazard, whose rates age_step and illness_rate are 0 |
| `age_step` | `0.0` | ZERO-WEIGHT | queries/world_q.py:1961; loop/matter.py:887 | H-208; B37 (A-15, v14:368: "no longer wait") | WAITING:B37 |
| `aim_gain` | `0.0` | ZERO-WEIGHT | decision/choose.py:474 | B98.14 BUILD (after B49, HZ-A log); H-477 | KEEP-ON: flip owed B98.14 |
| `competence_gain` | `0.0` | ZERO-WEIGHT | queries/person_q.py:3210 via roster row `gain:` (rosters.yaml:5244); loop/witness.py:653 | H-200 only; no B98 position | DELETE-CANDIDATE (no flip scheduled) |
| `confliction_weight` | `0` | ZERO-WEIGHT | decision/choose.py:299 | H-188; v12 part40:68 "stays damped"; no B98 position | DELETE-CANDIDATE (no flip scheduled) |
| `connection_chance` | `0.0` | ZERO-WEIGHT | epistemic.py:1079 | B98.06 BUILD (proposed 0.6); H-458 | KEEP-ON: flip owed B98.06 |
| `distance_step` | `0.0` | ZERO-WEIGHT | seam/wrappers/sigma.py:1308 | H-555 (B12c.12); no B98 position | DELETE-CANDIDATE (no flip scheduled) |
| `famine_loss` | `0` | ZERO-WEIGHT | loop/matter.py:812 (read in 1 of 3 runs; `loss and ...` skips at 0) | B98.31 BLOCKED (design: no target reading); H-49 | DELETE-CANDIDATE unless B98.31 is given a reading |
| `field_morale_loyalty_gain` | `0` | ZERO-WEIGHT | seam/wrappers/mass_battle.py:363 (read when a field fights: 2 of 3 runs) | H-148; none in B98/plan | DELETE-CANDIDATE (no flip scheduled) |
| `illness_rate` | `0.0` | ZERO-WEIGHT | world_q.py:1962; matter.py:887 | H-208; B37.10 wires `season_term` into body_hazard | WAITING:B37 |
| `intent_disclosure` | `0.0` | ZERO-WEIGHT | decision/choose.py:1400 | H-190/H-191; v13 part4:228 "no B98 position"; B44.08 only annotates H-191 | DELETE-CANDIDATE (no flip scheduled) |
| `kin_bond` | `0.0` | ZERO-WEIGHT | person_q.py:282,979; sigma.py:509; world_q.py:7782 | B42.12 (v14: kin take up the quarrel, drafted); H-942 | WAITING:B42 |
| `lattice_coupling` | `0` | ZERO-WEIGHT | loop/matter.py:268,332; effects_economy.py:216 (weight 0 returns `{}` before reading a Site) | B98.21 BUILD (needs `wound=True` + B35 Mend); H-235 | WAITING:B35 then B98.21 |
| `regrow_seasons` | `0` | ZERO-WEIGHT | loop/matter.py:854 | B98.31 BUILD rows 38-39, read on HZ-B log; H-49 | KEEP-ON: flip owed B98.31 |
| `risk_gain` | `0.0` | ZERO-WEIGHT | decision/choose.py:584 | B98.15 (held at 0.0 by B49.06 until (b) lands); H-478 | WAITING:B49.06(b) then B98.15 |
| `risk_unknown_chance` | `0.5` | ZERO-WEIGHT | decision/choose.py:594 (only when risk_gain > 0) | B98.15 LIVE; H-479 | KEEP-ON: follows risk_gain B98.15 |
| `rival_gain` | `0.0` | ZERO-WEIGHT | queries/person_q.py:3456 | B98.16 BLOCKED (design: no target reading); H-180 | DELETE-CANDIDATE unless B98.16 gets a target |
| `scar_lean_floor` | `0.0` | ZERO-WEIGHT | loop/resolve.py:1075 | B98.08 BUILD (v14: 0.2 on HZ-A log); H-467 | KEEP-ON: flip owed B98.08 |
| `scar_season_cap` | `None` | ZERO-WEIGHT | loop/resolve.py:1105 (None = uncapped) | B98.08 BUILD (v14: `element`); H-465 | KEEP-ON: flip owed B98.08 |
| `self_told_floor` | `0.0` | ZERO-WEIGHT | queries/person_q.py:2081 (told claim with a chain only) | B98.94 BUILD (if the realm shows it); H-483 | KEEP-ON: flip owed B98.94 |
| `sentence_gain` | `0.0` | ZERO-WEIGHT | queries/person_q.py:968 | B98.48 BUILD (proposed 1.0); H-694 | KEEP-ON: flip owed B98.48 |
| `sworn_bond` | `0.0` | ZERO-WEIGHT | person_q.py:282,979; sigma.py:508; world_q.py:6419 | B98.93 BUILD (if realm shows it); H-459 | KEEP-ON: flip owed B98.93 |
| `telling_privacy` | `0.0` | ZERO-WEIGHT | loop/witness.py:667 | H-197; no B98 position (B98.17 is said_choices) | DELETE-CANDIDATE (no flip scheduled) |
| `watch_step` | `0.0` | ZERO-WEIGHT | sigma.py:1301 | H-554 (B12c.04/.08); no B98 position | DELETE-CANDIDATE (no flip scheduled) |
| `scar_weight_shift` | `0` | JUSTIFIED-CONTROL | decision/choose.py:303 and 8 more sites | B98.08 row 9: stays 0 until a bound keeps a count of 2 rare (82 of 86 reach it by season 2) | KEEP (justified; WAITING:B49 HZ-A reading) |

## 4. LIVE, LIVE-ON-OTHER-PATH and live-by-encoding (listed so the 109 reconcile)

| setting | value | class | read-site (file:line) | holder | verdict |
|---|---|---|---|---|---|
| `believed_field_samples` | `40` | LIVE-ON-OTHER-PATH | seam/wrappers/_estimate.py:23 <- mass_battle.py:716 (believer holds a defenders-strength claim) | H-568/B20.13 (landed) | KEEP (live path; shipped reach unverified) |
| `bench_quorum` | `1` | LIVE-ON-OTHER-PATH | queries/world_q.py:7839, the `determine` quorum conjunct (verb_table.yaml:487) | H-161 | KEEP (needs a `determine` act) |
| `body_mark_model` | `'deepest_gate'` | LIVE-ON-OTHER-PATH | loop/effects_combat.py:588,619 (a fight leaving a survivor at his limit) | B98.04 BUILD (flip to `drawn`); H-258 | KEEP-ON: flip owed B98.04 (value `deepest_gate` is live) |
| `combat_wounded_above` | `None` | LIVE | seam/ladder.py:245; loop/effects_combat.py:160 (None = the roster value, `combat_band_edges`) | H-184 | KEEP (None is an encoding, not a disable) |
| `default_upkeep` | `1` | LIVE-ON-OTHER-PATH | queries/world_q.py:4036 (`upkeep_of`, upkeep payment path: effects_economy.py:455) | H-158; B98.36 gives the payment its question (`upkeep_lead`) | KEEP (behind B98.36) |
| `estimate_samples` | `400` | LIVE-ON-OTHER-PATH | _estimate.py:23 <- combat.py:450, mass_battle.py:716 (the display estimate) | H-251 | KEEP (live path; shipped reach unverified) |
| `exchange_terms` | `{'Overwhelming': 1500, 'Success': ` | LIVE-ON-OTHER-PATH | loop/effects_economy.py:374 (`exchange` verb) | H-556; B98.34 BLOCKED (no computed `offer`) | KEEP (needs an `exchange` act) |
| `field_provisioning` | `False` | LIVE | seam/wrappers/mass_battle.py:415; loop/driver.py:192 (REALM_FIXTURES sets True) | H-241 | KEEP (ON in the shipped realm) |
| `fold_rig_price` | `0.25` | LIVE-ON-OTHER-PATH | decision/options.py:730 (`rig_offer`, needs a proceeding with a power tilt) | H-933; B24p.24 landed | KEEP (live path) |
| `knower_hears_true` | `True` | LIVE-ON-OTHER-PATH | loop/witness.py:289 (numeric rumour garbling; read in 1 of 3 runs) | H-155 (B11.55, landed) | KEEP |
| `lean_level` | `'minor'` | LIVE-ON-OTHER-PATH | seam/wrappers/sigma.py:2122 (`declared` sitting only) | H-671 | KEEP (needs a declared sitting) |
| `price_horizon` | `1` | LIVE-ON-OTHER-PATH | queries/world_q.py:2878 (`price_of`, reached from `exchange`) | H-558; B98.34 BLOCKED | KEEP (needs an `exchange` act) |
| `proof_admission` | `'on'` | LIVE-ON-OTHER-PATH | queries/world_q.py:520 (docketed hearing) | H-427 | KEEP (needs a docketed matter) |
| `provisional_term` | `2` | LIVE-ON-OTHER-PATH | loop/effects_shared.py:145 (a Partial confer/succeed; read in 1 of 3 runs) | H-611; B21.73 set 2 | KEEP |
| `scar_excludes_actor` | `False` | LIVE | loop/resolve.py:1092 (False = the actor can be scarred: the shipped arm) | H-128 | KEEP (a chosen arm) |
| `season_endurance` | `0` | LIVE | queries/world_q.py:1829 (weather pool base; draw is ON in the realm) | H-26 | KEEP (0 is the base value) |
| `sitting_exchanges` | `1` | LIVE-ON-OTHER-PATH | seam/wrappers/sigma.py:2031 (bench sitting) | H-661; B98.90 BLOCKED (only the decider role) | KEEP (needs a sitting) |
| `works_outlay` | `{'found': {'Overwhelming': 0, 'Suc` | LIVE-ON-OTHER-PATH | loop/effects_founding.py:129 (`found`/`build` bands) | H-560; B12c.21 | KEEP (needs a found/build act) |

## 5. Other switches and tables

**10 settings off by string/empty encoding (not in the 50), all read:** `arrival_report` 'off' (B98.25 BLOCKED, no target), `crisis_arm` 'rule' (B98.12), `notice_arm` 'off' (B98.18), `npc_decider_roles` () (B98.90/.91 BLOCKED, content), `road_hazard` 'off' (B98.95 BLOCKED, carrier), `route_pricing` 'off' (B98.27), `scar_vindication` 'off' (B98.08), `season_spell_draw` () (B98.29), `stance_polarity` 'declared' (B98.16 BLOCKED, no item), `territory_yield_scale` () (B98.28 BLOCKED / B47.08). Verdict KEEP-ON where a BUILD position exists (B98.12/.18/.27/.29/.08), WAITING or DELETE-CANDIDATE where BLOCKED with no target reading (B98.16, .25, .28 as stated; a BLOCKED position without a target is not a justification).

**`withheld_verbs` (a setting that turns off 10 verbs):** `destroy_record, assign_troops, form_unit, disband_unit, order_unit, discharge_troops, recruit, marshal, surrender, craft` are held out of NPC formation (data/fixtures.py:1383; read by `decision/options.py::opening_set`). Holders: `craft` B98.35 / B12c.25; `destroy_record` H-156 (sink arm; no batch); army verbs, marshal, surrender: B20/B22 (unverified which position un-withholds each). Verb-plane agent owns the verbs.

**Realm arms (`build_realm` defaults, 10 rows `engine.season.realm` in sim_params.json):** `wound=False` (B98.21), `tensions=False` (B98.28; `tensions.yaml` 6 cards drawn only when True). Both GATED-OFF.

**rosters.yaml:** 219 `rosters:` + 14 `tables:` = 233 names. Quoted-literal reference in non-test `engine/`+`modules/`: 231 have one; **2 have none**: `witness_channel_predicates` (read only by `engine/season/tests/test_season_shape.py:3733`; the predicates are re-implemented in `epistemic.py` channel functions, so the YAML copy is reference prose: NO-READER, H-33, DELETE-CANDIDATE unless the code is made to read it) and `knowledge_kinds` (its own note: "no code reads this roster"; H-85; B35's W3 item gives it a reader, `part36.md:276`; WAITING:B35). Second-order check (a roster assigned to a constant used 0 other times): 0 found. Unchecked: individual `values:` members.

**verb_table.yaml:** 72 rows, 72 distinct column keys, 1782 cells, **635 are `*_note` prose cells the loader ignores** (data/verbs.py "its `*_note` rule"). Every non-note column has a loader or reader in code (grep of `"col"`/`.col`); none single-valued across all 72 rows except one-row columns (`stock_sourced`, `shortfall_sourced`, `counterparty_class`, `counterparty_may_be_self`, all read by decision/options.py). Row-level reachability is the verb agent's.

**Other YAML:** `ENDINGS_CLASSIFIED.yaml`: path constant `files.py:93` only; no reader in `engine/`, `modules/`, `tools/` or tests; its own header calls it "an agent classification of prose, not an execution": **NO-READER, DELETE-CANDIDATE, holder NONE.** `governance_spine.yaml`, `valley.yaml`: read by `harness/` only (scenario fixtures; justified as test inputs). `goals.yaml`: 1 `switched_goals` row held off by `nation_functions_on` (B98.42).

**sim_params.json:** 584 rows; 293 are `engine.season.settings` (a copy of the literal keywords, regenerated by `--build`; the 24 not exported are None/computed values: `crisis_obstacle`, `fault_step`, `refusal_axis`, `scar_season_cap`, `upkeep_lead`, `wear_draw_*`, `ending_draw_*`, `combat_wounded_above` and others, so a Godot reader cannot see these dials: unverified that the port needs them). The other 291 rows: constant name counted in non-test `engine/ modules/ systems/` code: **7 appear only at their definition** (all in `systems/*/sim/`, oracle scripts, outside the season loop): `characters.SCAR_DESTABILISE`, `characters.SCAR_SEASON_CAP_THREAD`, `fieldwork.COHERENCE_BAND_STRAIN_PACING`, `fieldwork.RUPTURE_WOUND_DISSOLUTION`, `threadwork.KNOT_COMPOSURE_FR_WINNER`, `threadwork.KNOT_DISSOLUTION_WOUND`, `threadwork.DEPTH_TS_MINIMUM`. No holder found (not searched beyond the grep). **No runtime code reads `sim_params.json` or `season_registries.json`** (readers are `tools/export_*.py --check` and, unverified, the port in valoria-game; `godot/` here holds docs only). season_registries.json (9 files) is a lossless copy of the YAML; no separate rows to trace.

## 6. Patterns (<=200 words)

1. **The plan owns the flips, but only partly.** 41 settings have a BUILD position in B98 (or B49/B37p/B42), yet D-22 left 10 NONE-holder dials (`competence_gain`, `confliction_weight`, `telling_privacy`, `intent_disclosure`, `distance_step`, `watch_step`, `field_morale_loyalty_gain`, plus three BLOCKED-with-no-target: `famine_loss`, `rival_gain`, `fault_step`). Those are exactly Jordan's "no justification".
2. **Dead by construction, not by neglect:** `attribute_level`, `effect_rate_gain`, `nerve_gain`, `entrenchment_seasons` have reader code but no path or data row that selects it; their H-rows or B98 rows say so.
3. **Dials nest.** Gating switches hide whole families (`ci_*` 5 + `turmoil_*` 3 + `breakdown_*` 2 behind 7 switches; `wear_draw`, `ending_draw`, `lattice_coupling`, `risk_gain` each hide 2-4 more). Flipping or deleting the parent decides the children.
4. **Read counts under-report the unreached verbs:** 14 live settings sit on `determine`, `exchange`, `found/build`, estimate paths that 3 runs never executed.
5. **Count caveat:** the 50 is type-based; 10 more are string/empty-encoded.
