# Premise-check, MASS BATTLE slice (read-only; seeds, n and fixtures stated; scratch scripts in pc_massbattle/)

**The premise holds at EXECUTES to link 10, then breaks at "the loser retreats", and is INERT at FORMS/FIRES for everything the module adds beyond a headcount line (armies, orders, commanders); verdicts at two scales: module (hand-built `MassBattleInput`, `resolve_field`) and season (`march` folded on the shipped realm via `_dispatch_realm`, plus one 4-season FIRES run, seed 0).**

Premise [ASSUMPTION, from CURRENT.md "Mass battle"]: "An army marches, meets another army and fights a battle: the result follows from numbers, ground, leadership and morale; the loser retreats or breaks; and the deaths and losses are felt in the realm afterwards." Scope SLICE; entry `march` (+ `marshal`, `requisition`, `recruit`, `form_unit`, `assign_troops`, `order_unit`); exit field Event + persons/stocks. O was written first (appendix). Disclosure: I glimpsed two `module_contracts.yaml` lines naming `mass_battle.resolve_field` before writing O.

## Chain A, module scale (`modules/mass_battle/massbattle.py::resolve_field`, headcount line, flat ground unless stated; "win" = other side routed or conceded)
| # | link | O predicted | N says | C observed (n) | verdict | where |
|---|---|---|---|---|---|---|
| 6 | numbers | bigger side wins more, mirror even, swap flips | size law holds with `stand.arm` off (HANDOFF_MB) | 2v2 weights: att1 v def2 att routed 9/16 (def routed 3); att4 v def2: att rout 0, routed def 2, shares .963 v .935. Mirror 1v1 n=60: 8 v 9 (an earlier n=30 read 7 v 0: chance) | FOLLOWS (EXECUTES) | massbattle.py:866 |
| 7 | ground | defender on hill/walls better | terrain row `terrain_row_for_territory` | 2v2 def-minus-att share: flat -.001, forest +.008, uphill +.037, walls +.059 (n=16 each); 1v1 uphill def won 12, att 0 (n=30) | FOLLOWS, ordered | terrain.py:128 |
| 8 | leadership | better commander helps | commander acts only through orders; obedience off (H-943 (2),(3)) | 1v1 n=30: att score 0: 4-3, score 6: 4-4, def score 6: 1-2, none: 8-9 per 17 | INERT (no effect observed on a headcount line), cause BEHAVIOUR; WAITING B20 (in progress) / B98 | seam/wrappers/mass_battle.py:306 |
| 9 | morale | low morale loses | stance sets morale-start, clamp 1..7 | 1v1 n=30: att stance -3: def won 30-0; +3: 9-5 (mirror 8-9) | FOLLOWS; upside clamped at 7 (+2 effective) | massbattle.py:68 |
| 10 | breaks | a side that breaks ends the field | `Drawn` when neither/both | 43/60 mirror fields end `time`, nobody out (Drawn) | FOLLOWS (DELIBERATE, A-81) | seam/ladder.py:179 |
Controls: P (every row), M mirror (above), N not applicable at module. Module has no Event log; trace not read (E10 unverified).

## Chain B, season scale (`march` fold via `_fold_one`; realm seed 0; 3 hand-built fields + 48-field sweep, 8 per cell; FIRES seed 0 x 4 seasons)
| # | link | O | C observed | verdict | file:line / reproduce |
|---|---|---|---|---|---|
| 1 | army exists | levied, named, raised from people | **0 `army` Records at build and after 4 seasons**; sides fight as Σ weight of mustered persons; `recruit/form_unit/assign_troops/order_unit/marshal/surrender` withheld, 0 acts at FIRES | INERT at FORMS; WAITING B22.33 (`armies_at_build`, not yet in tree: grep `engine/` empty), B22.34 (un-withhold) | fixtures.py:1383; part33 l.54, l.119 |
| 2 | standing | only a dispatch seat | clerk seat: `march.refused`, bodies untouched; Spymaster seated with `dispatch`: `march.declared` | FOLLOWS (EXECUTES) | season_exec.py N-arm |
| 3 | marches | takes time, costs supply | unopposed: army at target at once, origin emptied, `army.arrived`; grain debited from treasury | FOLLOWS arrival; travel time unverified | effects_combat.py:795 |
| 4 | meets | the holder's people at the place | defenders = target holder's mustered persons; own-faction target = `field.unopposed` | FOLLOWS | loop/sides.py:68 |
| 5 | battle | one logged event | `field.lost`/`field.won`/`field.drawn` after `march.declared`; `causes[]` not read | FOLLOWS (E10 partial) | field_scene seeds 0 (Drawn), 1 (Won) |
| 6 | numbers | more men, more strength | fielded troops are capped by the treasury: att Σ weight 20 v def 18 fields 8 v 8; 60 v 180 fields 8 v 8; 3v3 and 3v10 give identical results | DEPARTS, COMPOSITION; documented (v9 IN-52 LF-3), no holder named, so Σ weight above ~8 is inert | wrappers/mass_battle.py:426 `_fed`; prov.py |
| 6b | | | attacker lost 46 of 48 sweep fields, including fielded 8 v 6; its only 2 wins came at fielded 2 v 6 (a third of the force). Walls on the target probably confound; cause unverified | NOT A BALANCE VERDICT | season_sweep.py |
| 10 | loser retreats | beaten defender leaves | attacker Lost: stays at origin (R-7, DELIBERATE). Defender after `Won`: 6 of 6 stay at the target (n=2 Won fields); `field_aftermath: withdraw` re-homes only defenders `may_muster` admits (committed to the marcher's faction or sworn), so in cross-faction war it never fires | INERT; no waiting batch found (grep `may_muster`, `B20.14` in workplans); DELETE-CANDIDATE unless widened | effects_combat.py:~826; gate.py:1249-1256 |
| 11 | deaths | people die | **no death**: `person.died` 0 in 3 fields + FIRES; body cut by share, floor 1; winners also bleed (0.4-2% v loser 3-11%) | DEPARTS on the word "deaths"; DELIBERATE (`wound_harm_model` precedent) | effects_combat.py `max(1, ...)` |
| 12 | felt | smaller labour, grudge | barracks labour 4.0 -> 3.838 after a Lost field; stance rows to loser (winning faction -1.0 x1; own faction -1.0 x1); grain debit | FOLLOWS | labour.py; season_exec.py |
Controls: P, N (clerk; unopposed), C (labour before/after, null arm in labour.py). Not run: season-scale mirror (module mirror stands in), `causes[]` trace.

## Reach of the module at season scale
Of ~20k lines, the shipped season reaches `resolve_field` (headcount path) and `terrain_type_at`. `mass_battle.army_preset` and `army_options` have no caller outside `harness/` (grep), `mass_battle.army` is reached only by withheld verbs, and `army_order` only when an `army` Record exists (0). So order-of-battle units (`hierarchy/units.py` 2853 lines), standing orders, doctrine presets, windows and `decide`/`duel` hooks (`duel` "read by nothing yet", B30) run at EXECUTES via `harness/field_scene.py` only (ran `--policy storm` seeds 0, 1: Drawn, Won; hashes 3b3902bf..., 43c24bda...). FIRES, seed 0, 4 seasons: 4 `march` acts, 3 declared, 2 refused, 1 `field.lost`, 1 `field.unopposed`, 0 army-verb acts.

## Play-back (control P)
The Crown's Spymaster sends two household men against the Church's town. Six defenders stand; the field ends `Lost`. The two marchers go back to their barracks with a tenth or less of their condition gone, a grudge against the Church and a sour mark against their own banner; the barracks work a little less. The Church's defenders, bruised too, stand where they stood. Nobody dies, nobody retreats, and the town is the Church's still. A player would ask why a "battle" has no dead and why the winner never chases anyone.

## Proposed fixes (not made)
1. Link 10: either let `_eff_march` re-home a routed cross-faction defender (admit it under the `muster`/`rehomed` basis in `gate.py`), or delete `field_aftermath`, `_withdrawal` and the `retreat` code (`effects_combat.py`), since it reaches nothing in war.
2. Link 6: one line in the field Event naming fielded troops v Σ weight so the cap is legible; otherwise leave (ruled LF-3, [ASSUMPTION]).
3. H-354's hole text still says the field has only Won/Lost/Unopposed and both-rout reads as an attacker loss; `field_degree` now returns `Drawn` (ladder.py:179-209): STALE-PROSE, edit the row.
4. Known and confirmed: `tools/export_mb_contact.py --check` REFUSED (fingerprint 32c4cee2531c v e3394cacb70c): WAITING B19.71.

## inert / waiting / delete
- WAITING: army Records and all six army verbs (B22.33/B22.34); commander leadership, orders, windows, doctrine (B20 in progress, B98 dials); mb_contact table (B19.71); `duel` hook (B30).
- INERT, no holder: `field_aftermath: withdraw` for cross-faction defenders; Σ weight above the treasury cap.
- DELETE-CANDIDATE: `_withdrawal` and the `retreat` branch of `_eff_march`, unless fix 1 widens the gate.

---
## Appendix: STEP 0-2 as written BEFORE reading notes or code

PREMISE [ASSUMPTION, rendered by orchestrator from CURRENT.md name "Mass battle"]: "An army marches, meets another army and fights a battle: the result follows from numbers, ground, leadership and morale; the loser retreats or breaks; and the deaths and losses are felt in the realm afterwards."
SCOPE: SLICE (named by orchestrator). Boundary: entry = person orders/raises/marches an army (verbs named in verb_table.yaml: march, marshal, requisition, recruit, form_unit, assign_troops, order_unit, declare, fight, surrender); exit = battle outcome in Event log + casualties in persons/stocks.
HEAD: CURRENT.md row "Mass battle" -> modules/mass_battle/. Disclosure: while listing names I glimpsed module_contracts.yaml lines naming `mass_battle.resolve_field` and a seam wrapper `engine/season/seam/wrappers/mass_battle.py`; nothing else of N read before O.

## Links (STEP 1)
1 an army exists (people under arms, with a commander)  
2 a person with standing orders/raises it  
3 it marches (moves to a place, takes time, costs supply)  
4 it meets another army (same place, hostile, at same time)  
5 they fight a battle (a single event, author and time)  
6 result follows from numbers (larger side wins more often)  
7 ... from ground (terrain advantage matters)  
8 ... from leadership (a better commander helps)  
9 ... from morale (broken morale loses)  
10 loser retreats or breaks (leaves the field / army disperses)  
11 deaths happen (people die, wounded)  
12 losses felt in the realm after (population, stocks, grief, standing, later decisions)  
Dependencies: 3->4->5->{6,7,8,9 independent branches}->10,11->12.

## O table (expectations; [GENRE] where premise does not promise)
| # | link | E-classes: expectation |
|---|---|---|
| 1 | army exists | E9: empty army cannot march or fight; E8: troops come from people/levy/stocks, not from nothing |
| 2 | ordering | E1: only a holder of command/office may order; stranger refused with a visible reason. E2: single event with author+time |
| 3 | march | E6: takes time proportional to distance/terrain; E8: supply consumed; E9: zero troops refused; E4: ends where ordered |
| 4 | meets | E3: meeting = same place AND hostile (allies do not fight; a neutral passes); E11: march vs. merely moving |
| 5 | fight | E2: one logged event naming both sides; E10: outcome label means it ("won" moved something); E12: same seed same result |
| 6 | numbers | E4 proportion: more troops -> more wins; zero advantage -> ~even (M mirror, swap flips); monotone in size ratio |
| 7 | ground | E4: favourable terrain raises the holder's odds; terrain changes the result between otherwise equal armies |
| 8 | leadership | E4: better leader -> better result; no leader / dead leader worse; [GENRE] leader can die |
| 9 | morale | E4: lower morale -> loses/breaks sooner; morale changed by the battle itself (loser's falls) |
| 10 | loser retreats/breaks | E4: the loser changes position or is dissolved; E11: retreat differs from rout; E7: a broken army cannot immediately fight again |
| 11 | deaths | E8: dead come out of the people/army ledger (conservation); both sides lose, loser more; winners not at zero loss [GENRE] |
| 12 | felt afterwards | E10: persons dead are marked dead in the world; stocks/population fall; kin/faction state reacts [GENRE]; later seasons show a smaller army/levy |

## Falsifiers I intend to run
Mirror (identical sides ~50%, swap flips); size sweep (monotone); terrain sweep; leader sweep; morale sweep; negative: unauthorized order, zero-troop army; counterfactual: same seed with and without march; persons after the battle; Event log trace via causes[].
