# Personal combat: a character sheet, a strategy-RPG battle simulator, and weapon and ability designers

## Status: PROPOSED — design reference with runnable models, nothing built in the game. Lane PC. No ID allocated. No file outside this directory is edited. **Merging this directory ratifies NOTHING** (the ED-1094 default is held back for every part; see "Held back"). Every character, scenario number, designed weapon and designed ability is `INV` and `[ASSUMPTION; low]`: content is Jordan's.

**What it changes in `engine/season/`:** nothing. The season hands no tradition to a fight (#679's head records PC-21 as the carrier), and nothing here is reached by the season loop. The sheet and the map layer *call* `modules/combat/` (`fight_round`, the fight record, `combat_kit`, the descriptors) and edit none of it. The designers lay their records into the engine's process-wide tables for the length of a `with` block and restore them on exit.

Built on `c821e30` (the merge of #679). Direction, Jordan, 2026-12-14, in order: (1) design a character sheet complete with abilities and skills, and a Fire Emblem–style simulator where opponents fight out an exchange, round or turn; (2) make it like a strategy RPG; (3) add a weapon designer; (4) add an ability designer; (5) build the weapon designer from primitives; (6) build the ability designer from primitives too, and let a user define the primitives of a weapon or ability and see its performance as output (the interactive page, below).

## Verdict

**All four fit the engine as it stands, with one caveat that bears on every figure: the map is a layer over `fight_round`, not a new rules engine, so it can carry the engine's behaviour and nothing the engine lacks.** What was shown to run:

- **The sheet** (`sheet.py`, `01_sheets.md`): eight characters (four players, four enemies) with attributes, skills, kit, wounds, stamina, concentration, reach, movement, and every one of the suite's 52 abilities shown in one of four states: *engine* (reaches the fight), *paper* (the lever or gate does not exist yet), *inert* (learned but its weapon or skill gate is unmet) and *unlearned*. `--check` builds each sheet's combatant through the fight's own record (`ENTRY._combatants(FR.record_of(...))`) and compares health, wound interval, wounds, stamina, concentration, equipped kit, attributes and axes; it fails if any of the four states is unobserved in the roster.
- **The battle simulator** (`battle.py`, `02_replay.html`, scenario in `scenario.json`): a 12×9 grid, eight units, player phase then enemy phase for eight turns. Every clash is one call to `fight_round`, with the cumulative damage, stamina, concentration, poise and form carried between clashes in the unit. Before each attack a Monte Carlo forecast (the same entry on 150 other keyed draws) is shown as a Fire Emblem–style panel. `--check`: legality of every move, same seed gives the same log, a unit that duels alone through the loop produces exactly the trace `fight.fight` gives (60 of 60: five pairs, twelve seeds), and a forecast control (see "What was falsified").
- **The weapon designer** (`designs.py`, `designs.json`): a design is written from primitives, as the engine's own record is: located parts (striking elements, guards, a haft, a pommel or butt; each with position, extent and mass), the five geometry primitives, the grip count and a head token. Head length, grip length, mass, bladed-or-hafted and hand-protection are taken from the parts by one rule each, and each rule was run on all 51 roster records (see below). The record is then checked against the schema and build assertions of `weapons.py`, baked, installed, and fought against six reference weapons. Two of three designed weapons pass; one is refused.
- **The ability designer** (same files): a spec is the ability grammar's own primitives (lever, operation, value, gates opened, capability tokens needed, skill tier, prerequisites). Tradition, role and skill axis are not stated; they are taken from the prerequisites and the lever by one rule each, and each rule was run on the suite's 52 abilities (52 of 52, 52 of 52, 52 of 52). The suite's own `check()` is run on the suite with the swap, and the ability is fought against six reference weapons at n = 200. One of two passes; one is refused.
- **The interactive designer** (`designer.html.tmpl`, `designer_api.py`, `designer_build.py`): a page in which parts, geometry, lever and value are typed in, the refusals show as the spec is edited, and a fight or measure returns the performance table. It runs this directory's Python on the repository's engine in the browser (see below), not a re-implementation.

## Vocabulary (fixed here, because the engine's "turn" is a round index)

| term | meaning | engine counterpart |
|---|---|---|
| exchange | one blow and its answer | one `outcome` trace event |
| round | one unit's action: move, then if it attacks, one engagement | one `fight_round` call |
| phase | one side's whole action | none: the strategy layer's |
| turn | both phases | none |

The replay steps by any of the four.

## The sheet (`sheet.py`; data `characters.json`; generated `01_sheets.md`)

| block | source (one owner each) |
|---|---|
| attributes, 1–7 | the registry's ten, `engine.substrate.descriptors.ATTRIBUTES`; `SPEC` and `AXES` of `modules/combat/attributes.py` for the seven the fight reads |
| skills, 0–7 | the descriptors' `CAPABILITIES` (`arms` is the fight's skill score); axis scores (balance, parry, dodge, bind, grab) from the character data |
| convictions, traits | the descriptors' `PURSUITS` and `TRAITS` |
| kit: weapon, armour | the fight's weapon and armour records |
| derived: health, wound interval, wounds, stamina, concentration, lean, pool, reach, family, capabilities, carry | the fight's own functions (`CORE.resolution_pool`, `CK.short_pair`, the combatant built through the fight record) |
| abilities, 52 | `suite.ABILITIES`, with state by weapon capability, skill tier and prerequisite |
| movement, range | `scenario.json` rules (see below) |

Ability gating on the sheet is #679's grammar and its skill tiers, which are #679's proposal and are *not* built; the sheet applies them to the kit it hands the engine. Unit levels are all 1, because the suite is calibrated at level 1.

## The battle simulator (`battle.py`; data `scenario.json`)

- **Map.** Grid, tile cost 1 (open) or 2 (`f`, rough), walls `#` blocked. A unit moves 4, plus one per two points of agility above 4 (minus one per two below), less the carry-shortfall cost (`combat_kit.short_pair`), with a floor of 2. Attack range is 1, or 2 for a weapon with the `reach_long` capability.
- **Orders.** A unit moves up to its movement and may attack one enemy in range. All numbers are `[ASSUMPTION; low] [SIM-CALIBRATE]`.
- **The clash.** `ENTRY.fight_round` with the round-keyed draw `W.round_draw(fkey, n)`, where `n` counts the clashes of that pair. Poise, stamina and wounds persist between clashes in the unit's `DuelState`; the engine's docstring licenses a caller's own loop of this kind.
- **The forecast.** Monte Carlo, 150 draws on keys `forecast:<tag>:i`: each side's chance to fell, to yield, to land a hit, damage per round. It is the same entry the clash uses, not a second model.
- **The AI.** Score a target by (chance the defender falls minus the attacker's chance) plus (damage dealt per round minus damage taken per round, each over full health); attack if the best score is at least −0.25, otherwise advance on the nearest enemy. There is no retreat and no human input.
- **The replay** (`02_replay.html`, single file, no dependencies): SVG map, tokens with health bars, forecast panel, a unit card with ability-state chips, log; Back/Forward, a "Step by" selector (exchange, round, phase, turn), Play, a scrubber and arrow keys. Checked in headless Chromium: no console or page errors; the step counter advances by exchange, round, phase and turn, and Back works.
- **Outcome of the scenario as authored** (seed `hollin-1`): 404 steps, 25 clashes, 42 exchanges, no side routed in eight turns. This is a property of the AI and the numbers, not a balance result.

## The designers (`designs.py`; data `designs.json`; generated `03_designs.md`)

**Weapon designer.** The input is parts and geometry, not a template: nothing is chosen as "blade build" or "pole build". Three checks follow: schema and build assertions (the same ones `weapons.py` makes at import, plus the parts' shape), the engine's derived figures (mass, reach, spine, edge lines, afforded heads), and a fight against six reference weapons (arming, longsword, rapier, spear, glaive, mace) at 40 seeds, reported as a rank among the 52 existing weapons.

**What the parts fix, and what they do not** (`python -I designs.py --derive`; each rule run on the 51 roster records): mass 51 of 51; hand-protection 51 of 51; head length 49 (not `mace`, `poleaxe`); grip length and hafted-or-bladed 50 (not `unarmed`); a blunt head is hafted, and without `mode_elements` a head is blunt exactly when no element has an edges row, 51 of 51 each. The exceptions are hand-authored roster records and are pinned in `designs.json`, so a rule that stops matching fails the check. **Not derivable:** the head token (a greatsword is `straight_cut` and a longsword `cut_thrust` on near-equal geometry; the engine's own docstring calls it an authoring judgment), the hafted class (`hafted_tip` against `hafted_block`: `staff` and `mace` are one blunt element on one haft), the hand count, and the five geometry values. These stay stated, and each report cross-checks the stated head against the three roster weapons nearest in geometry. The derivation thresholds (the dagger-length limit 0.3 m, the guard types that make a hilt compound) are `[ASSUMPTION; low] [SIM-CALIBRATE]`, fitted to the roster.

The three designs were converted from the earlier template form and the new builder gives records identical to the old one's for all three, so no fight figure moved.

| design | verdict | figures |
|---|---|---|
| `back_sword` | passes | mass 1.24 kg, reach 5.74, spine 0.9; unlocks `bh_ridge`, which a longsword does not; mean −0.167, rank 30 of 52 (roster span −0.983 to +0.879) |
| `boar_spear` | passes | reach 7.51, range 2; nearest existing weapon is the spear; mean +0.650, rank 13 of 52 |
| `edged_hammer` | refused | a blunt head carries no edges row; a weapon with an edged and a blunt element needs `mode_elements`, which is not designable (a control: the designer must be able to say no) |

**Ability designer.** The input is the grammar's primitives: `lever`, `op` (`*` or `+`), `value`, `opens`, `needs`, `skill`, `tier`, `req`, and the slot it takes (`replaces`). **What the primitives fix** (`designs.py --derive`; each rule run on the suite's 52 abilities, 52 of 52 each): the tradition is the one its prerequisites belong to; the role is F, D or K by requirement-chain depth 1, 2, 3; the skill axis is the lever's axis (a gate-only ability states it). **Not derivable:** the lever, value and gates themselves; the role rule is fitted to the suite and is `[ASSUMPTION; low]` for any future ability. An ability replaces one of its tradition's four so that the roster's structure holds (four per tradition, one ability per lever, lineage kept). It is installed as a *variant* of the replaced ability and the suite's own `suite.check()` is run on the swapped suite. The measure is a fight of a holder against an untrained mirror, n = 200, on six weapons, as a difference in points against the one-technique band of 2. Noise on a difference is about ±4 points at n = 200; the measure key includes the ability's id, so an ability given another id draws different seeds and moves by noise.

| design | verdict | figures |
|---|---|---|
| `rs_second_cut` (replaces `rs_follow`, precommit ×1.08) | passes the suite check | mean +2.1 points (glaive −3.0, arming +3.5, longsword +5.0, rapier +3.0): inside the noise at n = 200, so a fight cannot tell it from nothing |
| `cr_force_counter` (replaces `cr_answer`, tempo ×1.4) | refused | `cr_answer` is a lineage target of `indes`; ×1.4 is outside the placement range; measured +18 points, above the band, which independently agrees with the range rule |

## The interactive designer (`designer.html.tmpl`; `designer_api.py`; `designer_build.py`)

The page has two tabs. **Weapon:** start blank or from any roster weapon; edit parts (kind, position, extent, mass, orientation, material, type, edges), the five geometry sliders, hands and head token; refusals and the figures taken from the parts update as typed; "Fight it" runs it against the six references (10, 20 or 40 seeds) and ranks the mean against the roster's own scores. **Ability:** start blank or from a suite ability; choose requirements, lever, operation and value (the permitted band is shown), gates, needs and skill tier; refusals and the derived tradition, role and axis update as typed; "Measure it" runs the holder against the untrained mirror on a chosen weapon and states whether the result is inside the noise or the one-technique band; a further button runs the suite's whole check (about 50 s).

How it runs: the repository's Python tree (about 31 files) is shipped as `tree.json` and executed by Pyodide 0.27.7 in a web worker, so the figures come from the same `fight_round` as everything above. `designer_build.py OUT_DIR` writes `index.html`, `tree.json` (stamped with the commit it was built from) and `roster_scores.json` (the 51 roster weapons measured at 40 seeds, about 50 s). The Pyodide runtime files are not in the repository; they are placed beside `index.html` under `pyodide/` when the page is published, because the artifact viewer refuses requests to other hosts.

**Shown to work:** page against native engine on identical specs: weapon fights vs six references at 10 seeds identical (six of six means), ability measure on four weapons at 25 seeds identical; both refusal cases show; the suite check in the page returns "passes". In the artifact viewer the engine boots and a weapon fight returns a table with a rank; the ability tab and the suite-check button were not exercised there.

## What was falsified

- **Duel equivalence:** the loop's round-by-round duel equals `fight.fight`'s trace, 60 of 60. A loop that dropped a state would fail it.
- **Forecast control:** a control that cannot fail is not one. At 22 damage the right-state and fresh-state forecasts both read about 0, so the first control was void; it now uses Konrad at 44 cumulative damage (6 of 50 health left), stamina ×0.6, against Hakon: forecast fell probability 0.46, observed 0.427, fresh-state forecast 0.0. The check fails if the wrong-state forecast is as close to the observed rate as the right-state one.
- **States:** the roster first failed "a state is never observed" for *inert*; `bh_ridge` (Konrad, longsword has no spine, needs bind 2, has 0) and `rs_sweep` (Odalys, same cause) were added so the state is observed.
- **Designers:** each carries a design that must be refused, and each has a measured figure that the rule must agree with (`cr_force_counter`). The weapon derivation has its own falsifiers: moving the pommel must move the grip, dropping the guard must change the hilt, a haft past the grip must make the weapon hafted, and a pinned exception that a rule now reproduces fails as stale.

## Engine behaviour the map inherits (stated so no reader mistakes them for choices here)

1. **The first move of a round is a 50% keyed coin, not the attacker's.** An attacker has no initiative advantage. A player might expect one.
2. **"Felled" is incapacitation.** The mortal-wound draw is not run, so no unit dies.
3. **Terrain has no combat effect.** The fight has no input for it; terrain costs movement only.
4. **Map distance is not fed to the engine.** A clash starts at the engine's own open measure and approach, whatever the tiles say.
5. **A yield is rolled under any terms.**
6. **The exchange's `degree` is the striker's roll, not the defender's.** The defence enters that roll as a sigma term and the obstacle. A *read* (`read_win`) only chooses which defence the defender uses (`chosen_by: read` against `random`); it does not win the exchange. So "reads it and winds" can still take a blow, and "does not read it and dodges" can still hold. The log now names whose roll it is and whether the defence held (a reader's first reading of the earlier wording was the reverse).
7. **There is no switch-weapon, retreat, objective or human-order action**; the only end conditions are a routed side or the turn limit.

## Decisions for Jordan, ranked

1. **Does the attacker open?** Today the engine's coin decides (1 above). A strategy RPG normally gives the attacker the first blow, or a stat does. It needs an engine input, owned by PC, not a map rule. *Recommended: hold until someone owns it; the sim is honest about the coin.*
2. **Do felled units die?** The mortal-wound draw exists in the fight and is not run in `fight_round`. Deciding it decides whether this is a campaign of losses or of recoveries.
3. **Does terrain count in a fight?** If yes, a new engine input; the grid already carries the terrain.
4. **How a designed ability enters the roster.** A variant that *replaces* (as here) keeps the suite's shape; a fifth ability would change it. *Recommended: replace.*
5. **Human control, weapon switching, objectives.** These make the sim a game rather than a viewer. Scope and priority are Jordan's.
6. **Move and range rules, and the skill tiers.** The numbers in `scenario.json` and #679's tiers (1, 2, 3) are `[SIM-CALIBRATE]` and not set by any ruling.
7. **Content.** The eight characters, the scenario and both designed weapons and abilities are `INV`.

**Answered without escalation:** the vocabulary (the engine's "turn" is a round index, so the map layer's terms are fixed here); the structure of an ability replacement (precedent: #679's four-per-tradition, one-ability-per-lever); the tolerance of the forecast (a Monte Carlo of the same entry, ±0.05 at n = 150).

## Held back (nothing here is ratified by merging)

Every character, scenario number, movement and range rule, the AI, the forecast panel's form, both designers' acceptance rules, every designed weapon and ability, and #679's skill tiers as applied on the sheet. No `CURRENT.md` or ledger row is added.

## Owed consolidation (named, not done)

`designs.ability_problems` and `value_bands` restate `suite.check`'s per-ability rules (placement bands, shape rules) in this directory; `suite.py` should expose a pure per-ability check and this copy go. `designs.bake` is a one-record copy of the module-level loops in `weapons.py` (a second owner of the bake order); the loops there should call a shared function. `suite.py` keeps its own inline install of abilities and weapons next to `designs.installed`; they should become one. Neither was done: the first edits `modules/combat/`, and the second edits #679's files, both outside this request.

## Check and regenerate

```
python -I sheet.py --check          # 0 failures; 01_sheets.md equals --md
python -I battle.py --check         # about 20 s; 02_replay.html equals --html
python -I designs.py --check        # about 2.5 min; 03_designs.md equals --md
python -I designs.py --derive       # each derivation rule against the roster (weapons and abilities)
python -I designer_build.py OUT_DIR # builds the interactive page's files; pyodide/ is added by hand
python -I sheet.py --md > 01_sheets.md
python -I battle.py --html > 02_replay.html
python -I designs.py --md > 03_designs.md
python -I battle.py --text          # the log as prose
python -I battle.py --forecast ID ID
python -I sheet.py --show ID
python -I designs.py --weapon ID    # or --ability ID
```

## Reading status

**Read:** `modules/combat/fight.py`'s `fight_round` contract and `DuelState`; #679's head and `suite.py`; `attributes.py`; the descriptors' rosters (read earlier in this work, before the session's context was summarised; not re-read in full since). **Read in part:** `weapons.py` (the bake loops), `wrapper.py` (the draw functions), `combat_kit.py` (`short_pair`). **Not read:** `canon/` P-01..P-15 (no canon-guard pass); the ledger rows for ED-PC-0023, ED-PC-0026, ED-PC-0059; PC-21 and PC-22 rows; `workplans/` (whether it schedules any of this). **Not tested:** the interactive page's ability tab and suite-check button inside the artifact viewer (both run in a local headless browser). **Not run:** `tests/valoria` (no code under `modules/`, `engine/`, `systems/`, `tools/` or `tests/` was changed); any season hash. **Not verified:** that a human would find the replay clear (no user test); the AI beyond its stated rule; any designed weapon outside the three named; the forecast beyond the one control. **No independent critic pass was run** (this was not requested; CLAUDE.md §0 makes it scope growth).
