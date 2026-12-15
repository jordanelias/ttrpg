PREMISE-CHECK, SLICE: PERSONAL COMBAT. Premise [ASSUMPTION, rendered from CURRENT.md "Personal combat"]: "A person fights another person: their skill, weapon and armour decide who is hurt and how badly; a wounded fighter can yield, flee or die; and what happens in the fight changes the world afterwards (wounds that last, a death, a captive)."

**Verdict: the premise holds at EXECUTES on both scales (module and season-by-hand-built-act) for skill, weapon, armour, yield, death, lasting wound and captive; it breaks at FORMS and FIRES (no person chooses to fight in a built realm: 0 fight/accept/capture in 4 seasons, seed 0), "flee" has no season owner (a player-host `withdraw` only), and a wound never heals by itself (`body_mend` off).**

Scope: SLICE. Entry = verb rows `fight`, `capture`, `challenge`, `accept` (verb_table.yaml; `surrender` is a Rung act, not a person's yield). Exit = Event log + persons' state. Fixtures: `probes.tiny_world` (not canon) plus kits seeded as stores (`world_q.kit_of`); one `populated.build_realm` seed 0 x 4 seasons. Scratch: /tmp/claude-0/s/743960779744/scratchpad/pc_combat/.

## Prediction (written first, before notes/code): O
Skill, weapon and armour each move the outcome monotonically; identical fighters ~even and swapping sides flips the result; harm is graded; a loser may yield, flee or die; wounds persist and weaken the next fight; death vacates seats; a captive is held; the log says who and why; a stat that changes nothing is a defect.

## Link table, SEASON scale (hand-built act through `SeasonDriver.resolve`+`encounter`, n=300 per cell, seeds = act ids)
| # | link | O | N (notes) | C observed | verdict | owner `file:line` |
|---|---|---|---|---|---|---|
| 1 | person chooses to fight a person | formed when a person is hostile | ED-IN-0337: fighting is exceptional, only by war/crime/duel/defence context | control (no context) forms no `fight`; defence (struck by B) forms it, even at body 1 (forms.py) | FOLLOWS at FORMS (tiny world) | decision/options.py:836-870, rosters.yaml:3735 |
| 1b | same, in a built realm | someone fights in 4 seasons | H-264: formed 0 | 0 fight, 0 capture, 0 accept resolved; challenge 6 issued; (n=1 seed, 4 seasons) | NOT OBSERVED at FIRES; INERT at FORMS per H-264 (not re-run) | rosters.yaml:3735 |
| 2 | skill matters | up with skill | CR-85 score | A skill 7 v 3: harm to B 876, to A 303; 3 v 7 flips (297/869); skills 1 and 2 collapse to the untrained 2 | FOLLOWS (floor by design) | seam/wrappers/pool.py:184, combat.py:296 |
| 3 | weapon matters | ordered | B18 kits | unarmed v sword: harm 924/56; dagger 894/181; sword 636/626; longsword 379/804; spear 61/986 (spear A dies 0%, B dies 48%) | FOLLOWS, EDGE at spear (known: HANDOFF_PC open row, duel_grid "certain") | world_q.py:5723 |
| 4 | armour matters | B in heavier = B hurt less | | B light 626, mail 456, plate 107; swap flips (A plate: A harm 117) | FOLLOWS | combat.py:386 |
| 5 | hurt, graded | graded harm | scene_fraction | endings seen: prevailed/yielded/spared/left_for_dead; sword v sword 91 dead, 87 yielded, 122 neither (n=300) | FOLLOWS | effects_combat.py:69, 476 |
| 6 | mirror | ~even | | identical swords: A dies .15, B .15; harm 636/626 | FOLLOWS (M control) | |
| 7 | may yield | offered to the beaten | H-263 says plain `fight` has no exit but death (200/200) | plain `fight`: 87 of 300 end `duel.yielded`, loser alive (29%); 91 dead | DEPARTS from H-263 (row is STALE-PROSE) | effects_combat.py:58, 69; fight.py:112 |
| 8 | may flee | a flee act or leaving | H-263: none; `withdraw` is a player option | played host, withdraw at round 2: 12 of 40 `contest.undecided`, 21 `body.changed` only, nobody moves, no pursuit; automated NPC fights never withdraw | ASSERTED at season scale (only a player-host `withdraw` ends the scene undecided) | fight.py:363, _entry.py:38 |
| 9 | may die | at the extreme | mortal draw B15.07 | 91 of 300 dead; 14+10 left_for_dead/spared on felled men | FOLLOWS | fight.py (mortal_wound) |
| 10 | wound lasts | next fight weaker; mark | CP-T03-07 | body 400 going in: A harm 892 v B 489; body 100: A dies 34%; lasting ceiling 799 on 221 of 421 wounded survivors | FOLLOWS | effects_combat.py:593-650, combat.py:136 |
| 11 | wound heals | with rest/care | H-211 | 8 `matter` passes: body unchanged (tiny world); `body_mend=False` shipped; `tend` forms for the wounded himself, not for a person who has not seen him | INERT by switch (WAITING on B37p.05) | fixtures.py:727, matter.py:828 |
| 12 | death changes world | seat vacated | G3 | seat holder felled: `person.died`, `tenure.closed` off_watch; no successor in this fixture | FOLLOWS (to the seat; succession is another slice) | effects_combat.py:176-200 |
| 13 | captive | held after yield | CP-T03-09 | `capture` with a seat: 93 of 200 `person.captured` with exactly 1 live `detain`; 0 elsewhere | FOLLOWS at EXECUTES; FIRES 0 (detain 0 in realm) | effects_combat.py:508 |
| 14 | log says who/why | winner and cause | H-266 | `Event.ending` names prevailed/yielded/spared on each party; weapon, armour not named | FOLLOWS in part | effects_combat.py:476 |
| 15 | secondary weapon | a fighter with two arms uses the better | B18.09 | kit_of: spear+sword gives primary sword, secondary spear; engine switches only on a host answer; spear is 61 v sword's 636 | INERT in automated fights | wrapper.py:678 |

## Link table, MODULE scale (`composition.require("combat.fight")`, hand-built `PersonalCombatInput`, n=400)
| link | C observed | verdict |
|---|---|---|
| mirror, same kit/skill | actor felled .34, subject .36, yielded .30 | FOLLOWS |
| skill 5 v 3 / swap | subject felled .54 / actor felled .54 | FOLLOWS |
| spear v arming / swap | subject felled .97 / actor felled .95 | FOLLOWS, EDGE (reach) |
| heavy armour on B / on A | actor felled .69 / subject felled .67, undecided .04 | FOLLOWS |

At module scale the premise holds whole. The season wrapper does feed skill (`scores`), kit (`kits`), endurance and carried wound (`combat.py:384-409`), so the earlier "never reaches the fight" break no longer reproduces.

## Play-back
Two neighbours quarrel at the hearth. The Watch captain's man strikes at a clerk with a sword; the clerk is badly hurt, gives way and is left standing, wounded for good (his ceiling drops a notch). Had the captain fallen, his seat would stand empty. In an ordinary season of the built realm none of this happens: nobody draws steel, and the 14 persons below full body are hungry, not wounded.

## Findings, worst first
1. FIRES/FORMS (INERT, BEHAVIOUR/COMPOSITION): `fight`, `capture`, `accept` resolve 0 times in 4 seasons (seed 0; n small, NOT OBSERVED not proven nil; `challenge` 6, `accept` 0). Premise "a person fights" has no computed path. WAITING on B37-happenings (own-motive killing, A-16, `workplans/valoria_master_workplan_v12_part32.md`; H-264 closer).
2. ASSERTED: "flee". No verb, no NPC trigger; the only exit is a played `withdraw` ending `contest.undecided` with nobody moved. Holder: none found (`workplans/` grep `flee` finds none for PC) -> DELETE-CANDIDATE or a ruling; H-263 owns the question.
3. STALE-PROSE: H-263 (`hole_register.yaml:5366`) says a plain `fight` always kills the loser (200/200); measured now 91 dead, 87 yielded, 122 neither of 300. H-265's "unarmed cannot be constructed" is also stale: `unarmed` ran (n=300). Fix: edit both rows' hole text (proposal only).
4. INERT at automated play: `secondary` weapon and `switch` (`round_switchers` never fires without a host) and `fight_round(deciders=)` / `DuelRoundInput.plans`, "consulted by no round yet" (`fight.py:270, 284`). Unblocking decider (H-580) is RULED not shipped (menu retired) -> no holder for the NPC path: DELETE-CANDIDATE for `deciders`/`plans`; the player-host `switch`/`withdraw` stays reachable.
5. INERT by switch: wounds do not heal unaided (`body_mend=False`); recovery only through `tend`, which formed 0 times in the realm (tend.refused 1). WAITING on B37p.05.
6. EDGE (known limit): spear v arming 0.97/0.01 (module) and 61 v 636 harm (season). Holder: PC lane, `HANDOFF_PC.md` "duel's measured edges", ED-PC-0064 (needs_jordan).
7. WORD: `kit_of` ranks `arms_sword` (3) above `arms_spear` (2), so a holder of both fights with the weaker; the roster `rank` is not power order. A tuned value is Jordan's; the ordering is a [GENRE] note.

## Proposed fixes (read-only run; none applied)
- Edit H-263 and H-265 text to the current measurement (this run's counts); no code.
- Delete `deciders=` and the `plans` field if B37/B16 leave them unowned, or name their holder in one line.
- Ask for a ruling (needs_jordan survives the ladder only for "does the game want a flee exit": two defensible games).
- Re-run FORMS in the realm after B37 to close H-264; the failing probe is `fires.py`'s 0 count.

## Inert / waiting / delete
- INERT, WAITING: person-chosen `fight` (B37-happenings), passive healing (B37p.05), `tend` formation.
- INERT, no holder (DELETE-CANDIDATE): `fight_round deciders`/`DuelRoundInput.plans`; automated `secondary`/`switch`; any season-scale "flee".
- STALE rows: H-263, H-265 (edit, do not build).
