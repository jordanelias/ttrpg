# Personal combat: a suite of traditions built from four primitives

## Status: PROPOSED — design reference, nothing built. Lane PC. No ID allocated. No file outside this directory is edited. **Merging this directory ratifies NOTHING** (the ED-1094 default is held back for every part; see "Held back"). Every tradition, ability and value is `INV` (invented to fill a role, no source) and `[ASSUMPTION; low]`: content is Jordan's.

**What it changes in `engine/season/`:** nothing. The season hands no tradition to a fight (PC-21 owns the carrier; #600's head records 0 of 10 records in a seeded season, not re-run here), so the suite is module-scale until PC-21. It reads `modules/combat/` and edits nothing there.

Built on `6a0af85` (the merge of #600). Direction: Jordan, 2026-12-14. Traditions are understood as signatures over primitives, not as nations; several per weapon family; levers adjust probabilities, learned skills gate levers and behaviours, weapons gate possibilities, and an ability may move a lever, open an action, or both.

## Verdict

**Thirteen traditions (two to three per family, 52 abilities) fit the primitives the engine already has, and nine of nine live authored abilities already have a home in them. But the engine cannot yet carry the suite's identity.** Of the 52 abilities, 31 sit on a live lever, 18 on one of ten levers that do not exist, and 3 only open an action; 17 open an action, and all six actions (four gates, two choices) are unbuilt. Measured on `main`, the live part of each tradition moves a mirror result by −0.7 to +9.3 points, and the spread tracks how many of its abilities are live, not how good the tradition is. A tradition built on one live lever (`breaking_armour`, `inside_the_head`, `armoured_close`, `point_and_distance`) is near zero until its new levers and gates exist.

## The grammar (one owner: `suite.py`)

| tier | job | live owner today | state |
|---|---|---|---|
| weapon | gates which abilities can act, so who may practise what | derived from the record: `afforded_heads`, `affords_halfsword`, `weapon_physics.spine`/`edge_lines`/`grip_choke_max`, `reach_base` | live; `capabilities()` computes 17 tokens from the record with no weapon name |
| skill | gates levers and behaviours, in general (not per tradition) | `attributes.AXES` (balance, parry, dodge, bind) and `grab`, which the engine reads and the slot family withholds | skills add a sigma bonus today and gate nothing; a tier T would mean `skill(axis) >= T`, the workbench's +1/+2/+3 |
| lever | moves a probability | `attributes.LEVERS` (15) | live; ten more specified (nine in #600's kit draft, `armour_work` here) |
| ability | one lever effect and/or the actions it opens, with a weapon need, a skill tier and prerequisites | `ABILITIES`: 9 authored, 21 generic, each one multiplier on one lever | the action half is new |
| tradition | a signature: home family, needs, four abilities (foundation, two developments, keystone) | `traditions.py`: seven history-named entries read by nothing as weights | replaced by this suite on adoption |

**Actions** are what an ability opens. A **gate** is an existing `if` an ability widens, closed by default so an empty kit is today's fight: `counter_window` and `steal_window` (`wrapper.py:397`, one block that must be split), `grab_open` (`contact.py:27-36`), `disengage_open` (`combat_systems.py:863`). A **choice** is a member the fighter picks in the round, on B18.09's `switch` precedent (`wrapper.ROUND_CHOICES`): `halfsword` (today automatic, `combat_systems.py:775`) and `gather` (today derived per beat, `wrapper.py:230`). These are #600's four gates and the player-facing access its D-4 said waited for B16; B16's choice set has since landed.

## The suite (`01_suite_tables.md`, generated; `suite.py --tables`)

51 weapon records (50 weapons and `unarmed`; the four half-sword forms are grips) fall into six derived families: sword 18, fencing 2, spear 4, polearm 13, hammer and mace 5, other 9 (dagger-class by `contact.py`'s own `head_len` predicate, the hook sword, the staff, unarmed). A family is a label; what a weapon may practise is decided by capability, so a poleaxe sits in hammer and mace and still practises a polearm tradition.

| family | traditions | what each answers |
|---|---|---|
| sword | Binding Hand · Commit Reader · Armoured Close Work | win the bind · punish the deep commit · fight inside a harness (needs `halfsword`: longsword, greatsword, flamberge, estoc) |
| fencing | Tempo Fencing · Blade and Dagger | own the time and the measure · parry with a habit and answer from the off hand |
| spear | Point and Distance · Shaft and Bind | keep the measure and withdraw fighting · control the shaft (needs `choke`) |
| polearm | Reach and Sweep · Inside the Head | use the length and the weight · gather in and fight when closed upon |
| hammer, mace | Weight and Timing · Breaking Armour | handle and recover a heavy head · place the blow against a harness (needs the new `armour_work`) |
| other | Close Grappling · Staff and Pole | seize, close and put down · hold a staff's length |

**Lineage.** Each of the nine authored abilities in `ability_primitives.ABILITIES` has a suite ability on the same lever and op (`indes` is `cr_answer`, `staerke_schwaeche` is `bh_wrest`, `mezzo_tempo` and `zwerchhau` are one primitive, `cr_wait`, and so on; the table is in `01`, and `--check` fails if one is missing). The historical names are lineage. Nothing of the existing kit is lost by replacing the roster.

## What the engine can carry (measured on `6a0af85`)

**One synthetic level-1 ability on each live lever, held by A against an untrained B, mirror weapon, paired seeds, n = 300, eight weapons (longsword, rapier, spear, glaive, mace, bec de corbin, dagger, unarmed); factor ×1.25, mitigators ×0.75 (`choke_control`) and ×0.4 (`edge_grab`), bonuses +0.15 (`counter_success`) and +0.25 (`anti_overcommit`). About ±4 points on a difference.** "Texture" is the share of seeds whose event trace differs at all, so any lever that moves a sigma reads 100%.

| lever | dScore range (pts) | flip % range | texture % range |
|---|---|---|---|
| visual | +0.3 to +12.0 | 15.7 to 24.0 | 100 |
| precommit | −6.7 to +10.0 | 6.0 to 15.7 | 100 |
| tempo | +7.7 to +12.0 | 9.7 to 21.7 | 100 |
| balance | +3.7 to +9.3 | 5.3 to 10.7 | 100 |
| measure | +12.0 to +18.7 | 10.7 to 18.3 | 100 |
| tactile | −1.3 to +6.7 | 0.0 to 4.7 | 14 to 44 |
| leverage | +1.0 to +8.0 | 1.3 to 6.0 | 20 to 49 |
| counter_select | −2.0 to +2.0 | 0.3 to 3.7 | 2 to 17 |
| counter_success | 0.0 to +6.0 | 0.7 to 4.0 | 2 to 12 |
| anti_overcommit | 0.0 to +2.0 | 0.0 to 2.0 | 67 to 99 |
| edge_read | −0.7 to +2.0 | 0.0 to 1.0 | 0 to 100 |
| spine_press | 0.0 | 0.0 | 0 to 9 |
| edge_grab | 0.0 to +0.7 | 0.0 to 0.3 | 0 to 98 |
| choke_control | 0.0 to +1.3 | 0.0 to 0.7 | 0 to 100 |
| facing_regime | −0.7 to +0.7 | 0.0 to 0.3 | 23 to 57 |

1. **Five levers carry the aggregate** (`visual`, `precommit`, `tempo`, `balance`, `measure`): each acts on every draw and moves a result by up to 9 to 19 points at ×1.25 (the range per lever is in the table). Five others act in a bind, a counter or an overcommit and move a result by 0 to 8 points, rarely. Five physical levers (`edge_read`, `spine_press`, `edge_grab`, `choke_control`, `facing_regime`) move aggregate results by about nothing; their effect is per event, as `ability_primitives.py`'s own honesty note says. `spine_press` was probed on one weapon with a spine (the glaive); `edge_read` only where an edge exists.
2. **The authored values were wrong for the heavy five.** Factors of 1.15 to 1.20 on them are 3 to 8 times outside the 2-point band. A sweep (×1.03, 1.05, 1.08, 1.12; longsword, spear, mace; n = 400; ±5) put these nearest the band, and the suite uses them: `visual` 1.05, `precommit` 1.08, `tempo` 1.05, `balance` 1.12, `measure` 1.05. None meets the band on all three weapons (the spear is high on `visual` and `measure`, the mace on `balance`); they are starting points. Before the change the suite's live parts read +0.7 to +29.3 points; after, −0.7 to +9.3.
3. **The suite's live part, as authored** (`suite.py --measure`, n = 300, the tradition's own live-lever abilities at level 1 against an untrained mirror of the same tradition; abilities on a new lever or opening an action are not in the engine and so not in this figure):

| tradition | weapon | live abilities held | dScore (pts) | flip % |
|---|---|---|---|---|
| binding_hand | longsword | 3 | +5.3 | 4.0 |
| commit_reader | arming | 4 | +9.3 | 6.7 |
| armoured_close | longsword | 1 | +1.3 | 2.7 |
| tempo_fencing | rapier | 3 | +6.0 | 7.7 |
| blade_and_dagger | rapier | 2 | −0.7 | 1.0 |
| point_and_distance | spear | 1 | +2.3 | 2.3 |
| shaft_and_bind | spear | 3 | +4.3 | 2.3 |
| reach_and_sweep | glaive | 4 | +8.7 | 9.7 |
| inside_the_head | glaive | 1 | +1.3 | 0.7 |
| weight_and_timing | bec_de_corbin | 3 | +4.0 | 4.0 |
| breaking_armour | mace | 1 | +0.7 | 0.3 |
| close_grappling | dagger | 2 | +3.3 | 2.3 |
| staff_and_pole | staff | 3 | +4.0 | 4.0 |

**What this means for the design.** With fifteen levers, five of them dead in aggregate and five heavy, aggregate differentiation rests on five levers, so thirteen traditions cannot be kept apart by lever alone. The suite therefore differentiates by the signature of levers *and* actions *and* weapon needs: no two traditions overlap above 0.50 (same family above 0.34); the closest pairs are `tempo_fencing`/`reach_and_sweep`, `inside_the_head`/`close_grappling`, `commit_reader`/`weight_and_timing` and `armoured_close`/`close_grappling`, all at 0.43 (`01`). The grapple family is the thinnest: the contact axis has three hooks (`grab_open`, `grapple_control`, `edge_grab`), so it cannot support more than two or three distinct traditions, and four of the thirteen sit on it. **No gate has been measured: none exists.** The claim that actions carry identity where levers saturate is an inference from #600's finding about the counter door, not a result.

## What the module would need (the full list; `01` has the sites)

M-1 four gates (split `wrapper.py:397` into counter and steal; `grab_open`; `disengage_open`); M-2 two choices (`halfsword`, `gather`) as `ROUND_CHOICES` members; M-3 ten levers, each one `ability_factor` call at a function that already computes the quantity (sign-safe forms are in `kits_draft.LEVERS_NEW`, plus `armour_work` at `armor_defeat_sigma`); M-4 a skill-tier test beside `_invested`'s tradition gate; M-5 `grab` in `attributes.AXES`; M-6 replace `traditions.TRADITIONS` and retire `ability_primitives._generics`, which **raises `ValueError` at import** unless the tradition count equals the lever count (7), so thirteen cannot load until the square is removed (its own stated revert); and `ADJACENT` familiarity, which names seven pairs, needs a rule over thirteen (B18.02 requires a number per party, not a name). Tests pinning the nine authored abilities (`test_combat_tradition_levers.py`, `test_combat_lever_sign_safety.py`) move with M-6; not read here.

## Decisions for Jordan, ranked

1. **Replace the roster or run both.** The direction reads as replace. It costs M-6 and re-pins every test that names the nine abilities or the seven traditions. Lineage shows no ability is lost. *Recommended: replace, in one batch with the generics' retirement.*
2. **Which actions an ability may open** (the principle is answered by the direction; the rows are not). #600's D-4 says the counter and steal windows widen its Class B by two rows, and no ruling has admitted any of the four; a gate may not become a magnitude (ED-PC-0023, ratified). Which of the six, and whether `halfsword` and `gather` become choices or stay automatic.
3. **Skills gate abilities, not existing engine behaviour.** The suite gates only new abilities by skill tier, so today's fights do not change; gating an existing behaviour (the half-sword, a grab) by skill would change every untrained fighter's fight and re-pin. The tier values (1, 2, 3) and putting `grab` into `AXES` are Jordan's. This sits beside the 2026-11-07 ruling that experience does not raise technique: how a skill is earned is not decided here.
4. **What a board is judged by** (#600's D-5). A tradition's four abilities at level 1 are worth up to +9 points on the live levers alone, against a one-technique band of 2. The sweep fixes the heavy five; it does not set a ceiling per stage.
5. **`armour_work`.** Hammers and maces have no lever of their own: every other lever they could use needs an edge or a spine. One new lever at `armor_defeat_sigma`, or two traditions that differ only by gate.
6. **Content.** All 52 abilities and 13 traditions are `INV` under plain names (no period terms, ED-PC-0026, #600's D-6 adopted in the direction, not in a ruling I found). Values are `[SIM-CALIBRATE]`.

**Answered without escalation:** one ability per lever per tradition and chain depth three (precedent: #600's kit draft §3, Fiore's "few plays go past the third"); the weapon partition derived from primitives (the engine's own `head_len` predicate for the dagger class); skills in the domain of the axis the lever's own site reads (`LEVER_SKILL`, verified at `balance_eff`, `mode_sigma`, `bind_sigma`, `grab_sigma`; perceptual levers are skill-free because Perception is the whole of the read, PC-18).

## Held back (nothing here is ratified by merging)

The roster replacement, every tradition, ability, value and tier, the six actions, the ten levers, the skill gate and `grab`'s slot, and the family partition (`reach_base` thresholds 5.0 and 7.0 are `[SIM-CALIBRATE]`).

## Check and regenerate

`python -I suite.py --check` (structure: four abilities per tradition, roles, one ability per lever, chain depth, every lever live or specified, every action named, every ability acts on at least one weapon, family overlap; the lineage of nine; every live-lever ability loaded into a process copy of the engine's tables and fought over 30 seeds per tradition; a control that taught abilities move 10 or more results so the inertness test can fail; an untaught holder's result unchanged over 20 seeds; `01_suite_tables.md` equals what `--tables` prints); `--tables > 01_suite_tables.md`; `--measure` (about two minutes).

## Reading status

**Read in full:** the three #600 heads and the jobs set's decisions (Part 9); `HANDOFF_PC.md`; `ability_primitives.py`, `traditions.py`, `tradition.py`, `attributes.py`; the weapons roster by script. **Read in part:** `wrapper.py` 380–470 and 640–700; `combat_systems.py` at every site cited; `contact.py` 1–60; `kits_draft.py` 1–140; `weapons.py` head. **Not read:** the research sheets; jobs-set Parts 1–8; the esoteric set's parts; `workplans/valoria_master_workplan_v14.md` (whether it schedules any of this); the PC-21 and PC-22 rows; the ledger rows for ED-PC-0023, ED-PC-0026 and ED-PC-0059 (cited as #600 and the code's comments cite them); the tests named under M-6; `canon/` P-01..P-15 (no canon-guard pass). **Not verified:** any season hash (no season was run); behaviour of any gate, choice or new lever (none exists); the skill tiers; the figures above for any weapon outside those named.
