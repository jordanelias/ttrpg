# Generated tables — do not edit; `python -I suite.py --tables > 01_suite_tables.md`

## Weapon families (derived from the record by `family()`; capabilities by `capabilities()`)

| family | weapons (n) | members |
|---|---|---|
| sword | 18 | arming, changdao, falchion, flamberge, greatsword, jian, katana, longsword, nandao, odachi, paired_short, pulwar, sabre, scimitar, shamshir, szabla, tachi, tsurugi |
| fencing | 2 | estoc, rapier |
| spear | 4 | bear_spear, dangpa, spear, yari |
| polearm | 13 | bardiche, fauchard, glaive, guandao, guisarme, ji, kama_yari, naginata, podao, ranseur, sparr_axe, spetum, voulge |
| hammer_mace | 5 | bec_de_corbin, goedendag, lucerne_hammer, mace, poleaxe |
| other | 9 | cinquedea, dagger, hook_sword, main_gauche, misericorde, rondel, staff, stiletto, unarmed |

| weapon | family | capabilities |
|---|---|---|
| arming | sword | bladed, cut, edges, one_hand, reach_mid |
| bardiche | polearm | choke, cut, hafted, long, reach_long, spine, two_hand |
| bear_spear | spear | choke, cut, edges, hafted, long, reach_long, thrust, two_hand |
| bec_de_corbin | hammer_mace | choke, hafted, multi_mode, percuss, reach_mid, thrust, two_hand |
| changdao | sword | bladed, choke, cut, edges, long, reach_long, spine, two_hand |
| cinquedea | other | bladed, cut, edges, one_hand, reach_close, short |
| dagger | other | bladed, cut, edges, one_hand, reach_close, short |
| dangpa | spear | choke, cut, edges, hafted, long, reach_long, spine, thrust, two_hand |
| estoc | fencing | bladed, halfsword, reach_mid, thrust, two_hand |
| falchion | sword | bladed, cut, edges, one_hand, reach_mid, spine, thrust |
| fauchard | polearm | choke, cut, hafted, long, multi_mode, reach_long, spine, thrust, two_hand |
| flamberge | sword | bladed, cut, edges, halfsword, reach_mid, two_hand |
| glaive | polearm | choke, cut, hafted, long, reach_long, spine, thrust, two_hand |
| goedendag | hammer_mace | hafted, multi_mode, percuss, reach_mid, thrust, two_hand |
| greatsword | sword | bladed, cut, edges, halfsword, reach_mid, thrust, two_hand |
| guandao | polearm | choke, cut, hafted, long, multi_mode, reach_long, spine, thrust, two_hand |
| guisarme | polearm | choke, cut, hafted, long, multi_mode, reach_long, spine, thrust, two_hand |
| hook_sword | other | bladed, cut, multi_mode, one_hand, reach_close, spine, thrust |
| ji | polearm | choke, cut, edges, hafted, long, multi_mode, reach_long, spine, thrust, two_hand |
| jian | sword | bladed, cut, edges, one_hand, reach_mid |
| kama_yari | polearm | choke, cut, edges, hafted, long, multi_mode, reach_long, spine, thrust, two_hand |
| katana | sword | bladed, cut, edges, reach_mid, spine, thrust, two_hand |
| longsword | sword | bladed, cut, edges, halfsword, reach_mid, two_hand |
| lucerne_hammer | hammer_mace | choke, hafted, multi_mode, percuss, reach_mid, thrust, two_hand |
| mace | hammer_mace | hafted, one_hand, percuss, reach_mid |
| main_gauche | other | bladed, cut, edges, one_hand, reach_close, short, thrust |
| misericorde | other | bladed, one_hand, reach_close, short, thrust |
| naginata | polearm | choke, cut, edges, hafted, long, reach_long, spine, two_hand |
| nandao | sword | bladed, cut, reach_mid, spine, thrust, two_hand |
| odachi | sword | bladed, cut, edges, reach_mid, spine, two_hand |
| paired_short | sword | bladed, cut, edges, one_hand, reach_close |
| podao | polearm | choke, cut, hafted, long, reach_long, spine, thrust, two_hand |
| poleaxe | hammer_mace | choke, hafted, multi_mode, percuss, reach_mid, thrust, two_hand |
| pulwar | sword | bladed, cut, one_hand, reach_mid, spine |
| ranseur | polearm | choke, cut, edges, hafted, long, reach_long, two_hand |
| rapier | fencing | bladed, cut, edges, one_hand, reach_mid, thrust |
| rondel | other | bladed, one_hand, reach_close, short, thrust |
| sabre | sword | bladed, cut, edges, one_hand, reach_mid, spine, thrust |
| scimitar | sword | bladed, cut, edges, one_hand, reach_mid, spine, thrust |
| shamshir | sword | bladed, cut, one_hand, reach_mid, spine |
| sparr_axe | polearm | choke, cut, hafted, reach_mid, spine, two_hand |
| spear | spear | choke, cut, edges, hafted, long, reach_long, thrust, two_hand |
| spetum | polearm | choke, cut, edges, hafted, long, reach_long, spine, two_hand |
| staff | other | choke, hafted, percuss, reach_mid, two_hand |
| stiletto | other | bladed, one_hand, reach_close, short, thrust |
| szabla | sword | bladed, cut, edges, one_hand, reach_mid, spine |
| tachi | sword | bladed, cut, edges, reach_mid, spine, thrust, two_hand |
| tsurugi | sword | bladed, cut, edges, one_hand, reach_mid |
| unarmed | other | one_hand, percuss, reach_close, short |
| voulge | polearm | choke, cut, hafted, long, multi_mode, reach_long, spine, thrust, two_hand |
| yari | spear | choke, cut, edges, hafted, long, reach_long, thrust, two_hand |

## Traditions

| tradition | home | needs | can practise (n) | lever signature | opens |
|---|---|---|---|---|---|
| The Binding Hand (`binding_hand`) | sword | bladed, cut | 23 | leverage, spine_press, tactile | steal_window |
| The Commit Reader (`commit_reader`) | sword | bladed | 27 | anti_overcommit, counter_select, counter_success, visual | counter_window |
| Armoured Close Work (`armoured_close`) | sword | halfsword | 4 | balance, grapple_control, handling | grab_open, halfsword |
| Tempo Fencing (`tempo_fencing`) | fencing | bladed, thrust | 14 | measure, precommit, stophit, tempo | steal_window |
| Blade and Dagger (`blade_and_dagger`) | fencing | one_hand, thrust | 9 | close, edge_read, facing_regime, guard_prior_parry | counter_window |
| Point and Distance (`point_and_distance`) | spear | hafted, long, thrust | 12 | balance, disengage, guard_prior_dodge, pursuit | disengage_open |
| Shaft and Bind (`shaft_and_bind`) | spear | choke, hafted | 21 | choke_control, facing_regime, guard_prior_wind, leverage | counter_window, gather |
| Reach and Sweep (`reach_and_sweep`) | polearm | cut, hafted, long | 16 | anti_overcommit, leverage, measure, tempo | steal_window |
| Inside the Head (`inside_the_head`) | polearm | choke, hafted | 21 | choke_control, close, grapple_control | gather, grab_open |
| Weight and Timing (`weight_and_timing`) | hammer_mace | percuss | 7 | anti_overcommit, balance, counter_success, handling | counter_window |
| Breaking Armour (`breaking_armour`) | hammer_mace | percuss | 7 | armour_work, close, grapple_control, tactile | steal_window |
| Close Grappling (`close_grappling`) | other | short | 7 | balance, close, edge_grab, grapple_control | grab_open |
| Staff and Pole (`staff_and_pole`) | other | choke, hafted, percuss | 4 | choke_control, guard_prior_parry, leverage, measure | disengage_open, gather |

## Abilities

### The Binding Hand (`binding_hand`, home sword; practised on: arming, changdao, cinquedea, dagger, falchion, flamberge, greatsword, hook_sword, jian, katana, longsword, main_gauche, nandao, odachi, paired_short, pulwar, rapier, sabre, scimitar, shamshir, szabla, tachi, tsurugi)

| id | role | lever effect | opens | needs | skill gate | requires | acts on (n) | what it does |
|---|---|---|---|---|---|---|---|---|
| `bh_feel` | F | tactile *1.2 (LIVE) | - | - | bind 1 | - | 23 | feels the other blade's pressure and intent through the bind |
| `bh_wrest` | D | leverage *1.2 (LIVE) | - | - | bind 2 | bh_feel | 23 | turns a held bind to their disadvantage with the strong part of the blade |
| `bh_ridge` | D | spine_press *1.5 (LIVE) | - | spine | bind 2 | bh_feel | 12 | presses along the back of a single-edged blade |
| `bh_take_the_lead` | K | - | steal_window | - | bind 3 | bh_wrest | 23 | a won bind takes the initiative even from a shallow commit |

### The Commit Reader (`commit_reader`, home sword; practised on: arming, changdao, cinquedea, dagger, estoc, falchion, flamberge, greatsword, hook_sword, jian, katana, longsword, main_gauche, misericorde, nandao, odachi, paired_short, pulwar, rapier, rondel, sabre, scimitar, shamshir, stiletto, szabla, tachi, tsurugi)

| id | role | lever effect | opens | needs | skill gate | requires | acts on (n) | what it does |
|---|---|---|---|---|---|---|---|---|
| `cr_whole_body` | F | visual *1.05 (LIVE) | - | - | - | - | 27 | watches the whole body, not the blade, so the coming action is seen earlier |
| `cr_wait` | D | counter_select *1.3 (LIVE) | - | - | parry 1 | cr_whole_body | 27 | reaches for the in-tempo counter more readily |
| `cr_answer` | D | counter_success +0.12 (LIVE) | - | - | parry 2 | cr_whole_body | 27 | lands the counter more often |
| `cr_early_door` | K | anti_overcommit +0.2 (LIVE) | counter_window | - | parry 3 | cr_wait, cr_answer | 27 | counters off a shallower commit, and does not overextend doing it |

### Armoured Close Work (`armoured_close`, home sword; practised on: estoc, flamberge, greatsword, longsword)

| id | role | lever effect | opens | needs | skill gate | requires | acts on (n) | what it does |
|---|---|---|---|---|---|---|---|---|
| `ac_shorten` | F | balance *1.12 (LIVE) | halfsword | halfsword | balance 1 | - | 4 | takes the half-sword grip by choice and keeps a stable base inside |
| `ac_gap_thrust` | D | handling *0.8 (NEW) | - | halfsword | balance 2 | ac_shorten | 4 | the shortened grip costs less weapon handling |
| `ac_wrestle` | D | grapple_control *1.25 (NEW) | - | - | grab 1 | ac_shorten | 4 | controls the other fighter once in contact |
| `ac_close_throw` | K | - | grab_open | - | grab 2 | ac_gap_thrust, ac_wrestle | 4 | takes hold from a closed exchange with no opening made first |

### Tempo Fencing (`tempo_fencing`, home fencing; practised on: estoc, falchion, greatsword, hook_sword, katana, main_gauche, misericorde, nandao, rapier, rondel, sabre, scimitar, stiletto, tachi)

| id | role | lever effect | opens | needs | skill gate | requires | acts on (n) | what it does |
|---|---|---|---|---|---|---|---|---|
| `tf_time` | F | tempo *1.05 (LIVE) | - | - | balance 1 | - | 14 | acts in the other's slow moments and keeps the initiative once taken |
| `tf_measure` | D | measure *1.05 (LIVE) | - | - | balance 2 | tf_time | 14 | holds the distance at which the point threatens and the other cannot |
| `tf_intent` | D | precommit *1.08 (LIVE) | - | - | - | tf_time | 14 | reads the attack in its preparation, before it is committed |
| `tf_stop` | K | stophit *1.25 (NEW) | steal_window | thrust | balance 2 | tf_measure, tf_intent | 14 | meets the approach with the point and takes the initiative |

### Blade and Dagger (`blade_and_dagger`, home fencing; practised on: falchion, hook_sword, main_gauche, misericorde, rapier, rondel, sabre, scimitar, stiletto)

| id | role | lever effect | opens | needs | skill gate | requires | acts on (n) | what it does |
|---|---|---|---|---|---|---|---|---|
| `bd_guard` | F | guard_prior_parry *1.3 (NEW) | - | - | parry 1 | - | 9 | a habitual parry when the read is lost |
| `bd_profile` | D | facing_regime *1.25 (LIVE) | - | - | - | bd_guard | 9 | presents a narrow profile |
| `bd_hidden` | D | edge_read *1.25 (LIVE) | - | edges | - | bd_guard | 5 | hides the line of the return with a double edge |
| `bd_riposte_hand` | K | close *1.25 (NEW) | counter_window | one_hand | parry 2 | bd_guard, bd_hidden | 9 | the off-hand parry opens a counter from a shallower commit, and the closing step follows |

### Point and Distance (`point_and_distance`, home spear; practised on: bear_spear, dangpa, fauchard, glaive, guandao, guisarme, ji, kama_yari, podao, spear, voulge, yari)

| id | role | lever effect | opens | needs | skill gate | requires | acts on (n) | what it does |
|---|---|---|---|---|---|---|---|---|
| `pd_footing` | F | balance *1.12 (LIVE) | - | - | balance 1 | - | 12 | keeps a stable, mobile base |
| `pd_break` | D | disengage *1.25 (NEW) | - | - | balance 2 | pd_footing | 12 | breaks away cleanly from a lost bind |
| `pd_run_down` | D | pursuit *1.2 (NEW) | - | - | balance 2 | pd_footing | 12 | catches a withdrawing fighter |
| `pd_keep_away` | K | guard_prior_dodge *1.25 (NEW) | disengage_open | - | balance 3 | pd_break | 12 | withdraws and re-presents the point without first being out-levered |

### Shaft and Bind (`shaft_and_bind`, home spear; practised on: bardiche, bear_spear, bec_de_corbin, dangpa, fauchard, glaive, guandao, guisarme, ji, kama_yari, lucerne_hammer, naginata, podao, poleaxe, ranseur, sparr_axe, spear, spetum, staff, voulge, yari)

| id | role | lever effect | opens | needs | skill gate | requires | acts on (n) | what it does |
|---|---|---|---|---|---|---|---|---|
| `sb_gather` | F | choke_control *0.75 (LIVE) | gather | choke | - | - | 21 | gathers a long shaft in without telegraphing it |
| `sb_leverage` | D | leverage *1.2 (LIVE) | - | - | bind 1 | sb_gather | 21 | levers along the shaft |
| `sb_wind_habit` | D | guard_prior_wind *1.3 (NEW) | - | - | bind 2 | sb_gather | 21 | a habitual bind when the read is lost |
| `sb_beat_aside` | K | facing_regime *1.25 (LIVE) | counter_window | - | bind 3 | sb_leverage, sb_wind_habit | 21 | beats a deep thrust aside and answers it from a shallower commit |

### Reach and Sweep (`reach_and_sweep`, home polearm; practised on: bardiche, bear_spear, dangpa, fauchard, glaive, guandao, guisarme, ji, kama_yari, naginata, podao, ranseur, spear, spetum, voulge, yari)

| id | role | lever effect | opens | needs | skill gate | requires | acts on (n) | what it does |
|---|---|---|---|---|---|---|---|---|
| `rs_reach` | F | measure *1.05 (LIVE) | - | - | balance 1 | - | 16 | uses the length: stays where only the head threatens |
| `rs_weight` | D | anti_overcommit +0.25 (LIVE) | - | - | balance 1 | rs_reach | 16 | recovers a heavy head after a swing |
| `rs_follow` | D | tempo *1.05 (LIVE) | - | - | balance 2 | rs_reach | 16 | follows one swing with the next before the other can answer |
| `rs_sweep` | K | leverage *1.2 (LIVE) | steal_window | - | bind 2 | rs_weight, rs_follow | 16 | a sweep that takes the initiative from a shallower commit |

### Inside the Head (`inside_the_head`, home polearm; practised on: bardiche, bear_spear, bec_de_corbin, dangpa, fauchard, glaive, guandao, guisarme, ji, kama_yari, lucerne_hammer, naginata, podao, poleaxe, ranseur, sparr_axe, spear, spetum, staff, voulge, yari)

| id | role | lever effect | opens | needs | skill gate | requires | acts on (n) | what it does |
|---|---|---|---|---|---|---|---|---|
| `ih_gather` | F | choke_control *0.75 (LIVE) | gather | choke | - | - | 21 | gathers the shaft in to fight when closed upon |
| `ih_step_in` | D | close *1.25 (NEW) | - | - | balance 1 | ih_gather | 21 | closes the shorter weapon's gap quickly |
| `ih_butt` | D | grapple_control *1.2 (NEW) | - | - | grab 1 | ih_gather | 21 | uses the butt and shaft in contact |
| `ih_press` | K | - | grab_open | - | grab 2 | ih_step_in, ih_butt | 21 | takes hold from a closed exchange with no opening made first |

### Weight and Timing (`weight_and_timing`, home hammer_mace; practised on: bec_de_corbin, goedendag, lucerne_hammer, mace, poleaxe, staff, unarmed)

| id | role | lever effect | opens | needs | skill gate | requires | acts on (n) | what it does |
|---|---|---|---|---|---|---|---|---|
| `wt_heft` | F | handling *0.8 (NEW) | - | - | balance 1 | - | 7 | a heavy head demands less of the hands |
| `wt_recover` | D | anti_overcommit +0.2 (LIVE) | - | - | balance 1 | wt_heft | 7 | recovers a heavy head after a swing |
| `wt_poise` | D | balance *1.12 (LIVE) | - | - | balance 2 | wt_heft | 7 | swings from a stable base |
| `wt_rebound` | K | counter_success +0.1 (LIVE) | counter_window | - | parry 2 | wt_recover, wt_poise | 7 | lets the rebound of a blocked blow answer from a shallower commit |

### Breaking Armour (`breaking_armour`, home hammer_mace; practised on: bec_de_corbin, goedendag, lucerne_hammer, mace, poleaxe, staff, unarmed)

| id | role | lever effect | opens | needs | skill gate | requires | acts on (n) | what it does |
|---|---|---|---|---|---|---|---|---|
| `ba_work` | F | armour_work *1.2 (NEW) | - | - | balance 1 | - | 7 | places the blow where the harness gives |
| `ba_feel` | D | tactile *1.2 (LIVE) | - | - | bind 1 | ba_work | 7 | feels where the plate gives under the head |
| `ba_close` | D | close *1.25 (NEW) | - | - | balance 2 | ba_work | 7 | closes on an armoured fighter |
| `ba_shock` | K | grapple_control *1.2 (NEW) | steal_window | - | grab 2 | ba_feel, ba_close | 7 | a crushing blow takes the initiative, and the grip holds him there |

### Close Grappling (`close_grappling`, home other; practised on: cinquedea, dagger, main_gauche, misericorde, rondel, stiletto, unarmed)

| id | role | lever effect | opens | needs | skill gate | requires | acts on (n) | what it does |
|---|---|---|---|---|---|---|---|---|
| `cg_grip` | F | edge_grab *0.5 (LIVE) | - | - | grab 1 | - | 7 | seizes a live blade with less hurt |
| `cg_inside` | D | close *1.25 (NEW) | - | - | balance 1 | cg_grip | 7 | gets inside the longer weapon |
| `cg_hold` | D | grapple_control *1.25 (NEW) | - | - | grab 2 | cg_grip | 7 | controls what it holds |
| `cg_throw` | K | balance *1.12 (LIVE) | grab_open | - | grab 3 | cg_inside, cg_hold | 7 | takes hold and puts the other down from a closed exchange, no opening first |

### Staff and Pole (`staff_and_pole`, home other; practised on: bec_de_corbin, lucerne_hammer, poleaxe, staff)

| id | role | lever effect | opens | needs | skill gate | requires | acts on (n) | what it does |
|---|---|---|---|---|---|---|---|---|
| `sp_gather` | F | choke_control *0.75 (LIVE) | gather | choke | - | - | 4 | gathers a long shaft in without telegraphing it |
| `sp_measure` | D | measure *1.05 (LIVE) | - | - | balance 1 | sp_gather | 4 | keeps the other at the length of the staff |
| `sp_lever` | D | leverage *1.2 (LIVE) | - | - | bind 1 | sp_gather | 4 | levers with both hands along the shaft |
| `sp_keep_off` | K | guard_prior_parry *1.25 (NEW) | disengage_open | - | balance 2 | sp_measure, sp_lever | 4 | parries by habit and breaks away to the staff's length |

## What each part needs from the module

| item | kind | status | where | does |
|---|---|---|---|---|
| `armour_work` | lever | NEEDS-LEVER | combat_systems.armor_defeat_sigma | signed sigma: + ARMOUR_WORK_K * log(ability_factor(aggressor, "armour_work")); exactly neutral at 1.0 |
| `close` | lever | NEEDS-LEVER | combat_systems.close_rate | own-side product: cr *= ability_factor(shorter, "close") (cr is a non-negative rate) |
| `disengage` | lever | NEEDS-LEVER | combat_systems.disengage_clean_p | logistic argument is a signed difference: logistic(diff/2 + DISENGAGE_LEVER_K * log(f_withdrawer)) |
| `grapple_control` | lever | NEEDS-LEVER | contact.grab_sigma | signed sigma: + GRAB_CONTROL_K * log(ability_factor(actor, "grapple_control")) |
| `guard_prior_dodge` | lever | NEEDS-LEVER | combat_systems.read_contest (lost-read branch) | as guard_prior_parry |
| `guard_prior_parry` | lever | NEEDS-LEVER | combat_systems.read_contest (lost-read branch) | weights w_m = ability_factor(defender, "guard_prior_<m>"); all 1.0 -> keep modes[rng.randrange(3)] (RNG-neutral); else one rng.random() weighted draw. mode_sigma still resolves with the weapon cap. |
| `guard_prior_wind` | lever | NEEDS-LEVER | combat_systems.read_contest (lost-read branch) | as guard_prior_parry |
| `handling` | lever | NEEDS-LEVER | combat_systems.handling_penalty | own-side mitigator on a non-negative deficit: HANDLE_K * deficit * ability_factor(c, "handling") (<1 helps its owner); read by defence_sigma and attack_sigma, so it acts on both halves of the exchange. NO ABILITY AUTHORED: a weapon-competence ability has no treatise technique to cite (see 00_tradition_sets.md 3c). |
| `pursuit` | lever | NEEDS-LEVER | combat_systems.pursuit_sigma | signed sigma: + PURSUIT_LEVER_K * log(ability_factor(pursuer, "pursuit")) |
| `stophit` | lever | NEEDS-LEVER | combat_systems.stophit_sigma | signed sigma: + STOPHIT_LEVER_K * log(ability_factor(longer, "stophit")) |
| `counter_window` | gate | NEEDS-GATE | wrapper.py:397 `if read_win and commit>=S.deep_commit(...)` | the counter attempt is offered at a shallower commit than the engine's deep edge (splits the block from the steal) |
| `disengage_open` | gate | NEEDS-GATE | combat_systems.py:863 `disengage_attempt_p` (`bind_deficit`) | the fighting withdrawal is attempted when not out-levered in the bind |
| `gather` | choice | NEEDS-CHOICE | wrapper.py:230 `grip_position = S.grip_target(...)` (today derived per beat) | the fighter gathers a long shaft in by choice; the weapon must have regrip freedom (`grip_choke_max`) |
| `grab_open` | gate | NEEDS-GATE | contact.py:27-36 `grab_available` | a grab is offered from a closed exchange without a prior opening |
| `halfsword` | choice | NEEDS-CHOICE | combat_systems.py:775 `halfsword_target` (`want_half`, today automatic) | the fighter takes the half-sword grip by choice; the weapon must afford it (`affords_halfsword`) |
| `steal_window` | gate | NEEDS-GATE | wrapper.py:397, the Indes steal inside the same block | the initiative steal is offered at a shallower commit |
| skill tier read | gate | NEEDS-GATE | `ability_primitives._invested` | an ability whose skill axis is below its tier is skipped, as an untaught one is |
| `grab` in `AXES` | slot | NEEDS-SLOT | `attributes.AXES` | the engine reads `skill('grab')` and the slot family withholds it (R-PC-43) |

Abilities: 52; lever effect LIVE 31, NEW 18, gate-only 3; opening an action 17; opening a gate 13.

## Lineage: the nine live authored abilities and the suite ability on the same lever

| live ability | lever | suite ability | tradition |
|---|---|---|---|
| `indes` | counter_success +0.15 | `cr_answer` | commit_reader |
| `staerke_schwaeche` | leverage *1.2 | `bh_wrest` | binding_hand |
| `mezzo_tempo` | counter_select *1.4 | `cr_wait` | commit_reader |
| `misura` | measure *1.15 | `tf_measure` | tempo_fencing |
| `true_times` | anti_overcommit +0.25 | `rs_weight` | reach_and_sweep |
| `atajo` | leverage *1.18 | `sb_leverage` | shaft_and_bind |
| `shinogi` | spine_press *1.6 | `bh_ridge` | binding_hand |
| `zwerchhau` | counter_select *1.4 | `cr_wait` | commit_reader |
| `ringen_am_schwert` | edge_grab *0.4 | `cg_grip` | close_grappling |

## Closest pairs by signature (levers and actions opened; Jaccard)

| pair | overlap | shared |
|---|---|---|
| tempo_fencing / reach_and_sweep | 0.43 | measure, steal_window, tempo |
| inside_the_head / close_grappling | 0.43 | close, grab_open, grapple_control |
| commit_reader / weight_and_timing | 0.43 | anti_overcommit, counter_success, counter_window |
| armoured_close / close_grappling | 0.43 | balance, grab_open, grapple_control |
| shaft_and_bind / staff_and_pole | 0.33 | choke_control, gather, leverage |
| binding_hand / reach_and_sweep | 0.29 | leverage, steal_window |
| binding_hand / breaking_armour | 0.29 | steal_window, tactile |
| inside_the_head / breaking_armour | 0.25 | close, grapple_control |
