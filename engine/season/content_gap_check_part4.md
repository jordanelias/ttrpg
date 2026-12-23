# Missing content in the season loop, part 4: systems, and the limits of this check

## Status: COMPLETE. Reference only. Head: `content_gap_check.md`.

## Systems, worst first (courts are in the head file)

| system | what is missing | where it goes |
|---|---|---|
| **Mass battle** | In four seasons there were 19 marches and 9 fields fought, all between named persons as squads. No army ever fought one, so troop types, formations, officers, terrain and doctrine changed nothing. Why an army's holder was never among a side was not traced. | how a march gathers its force (`seam/wrappers/mass_battle.py`, `decision/options.py`) |
| **Trade and goods** | No good was moved or made. Stores drift: grain halved, ore tripled, nothing carried between settlements. | the choosing weights; the licence route through a council |
| **Works and armies** | Play cannot create either. 9 of 15 troop types need a building that nothing seeds or builds. | a way for `create_record` to declare one, or seeding in `boot/realm.py` |
| **Army upkeep** | zero for every troop type and read by nothing (judgment that upkeep is wanted) | `references/troops.yaml`, `loop/matter.py` |
| **Arms and armour** | exist only as starting stock; nothing makes, spends or moves them; no coin exists | `rosters.yaml: recipes`, a mint |
| **Personal combat** | 92 of 100 carry spear or dagger; longsword and plate sit in stores that reach nobody; fighting traditions and techniques are never filled, so everyone fights the same way | character data, `seam/wrappers/combat.py` |
| **War** | three wars are declared from the start and none can end: no peace, truce, cession or tribute. Two of the three targets have no post that can raise troops. | `covenant` and `declare` terms; `offices.yaml` |
| **Diplomacy** | treaty forms exist with no treaty content | `instruments.yaml` |
| **Religion** | no verb preaches, converts, tithes or consecrates; 41 church sites are used for nothing but upkeep | verb rows; a use for the sites |
| **Influence and turmoil** | nothing reads them (part 3) | a trigger and a reader |
| **Travel** | distance and road danger are built and switched off | `data/fixtures.py` |
| **Threads** | reading is withheld, knots cannot resolve, the old simulation code is reached by nothing. Held by ruling. | held |
| **Investigation** | the module turns a dice result into a find; no depth, case board or risk of exposure (H-326) | `modules/fieldwork/` |
| **Faction actions** | blockade, embargo, censure, spreading piety and outlawry have no route (my mapping onto the 75 verbs; a judgment) | verb rows, if wanted |

## What held up

- All six game modules (combat, mass battle, social contest, settlements, bodies, fieldwork) are reached
  in play.
- All 75 verb rows load; every power the rows ask for is held by at least five posts.
- All 46 design-roster characters are built; all 34 posts are filled at the start; all 46 have
  temperament, allegiance and conviction.
- People move, information spreads and is forged, food is grown and eaten, war is declared and territory
  is taken, a king's death leads to a succession claim.
- Court moves, faults, proof standards and verdict grading work when set up by hand.
- The `law` skill looks unused but is what ranks speakers at a hearing.

## Other branches and sessions consulted

| source | what it gave |
|---|---|
| `claude/verb-premise-check` (PR #770) and the session that wrote it | the verb-by-verb behaviour findings cited here |
| the session checking why the nine requirements are unmet | leads on courts, orders, army commanders and investigation; only those re-checked are used |
| `claude/quirky-davinci-5ti0g2`, `claude/bold-gauss-sswsdx` (PR #768, #769) | a proposed model of time in a season (which verbs need a sitting or a letter); no content rows |
| `claude/s-r05-verb-proposal` | proposed deleting 25 verb rows, the court verbs among them; Jordan kept them (`ED-IN-0515`) |
| `proposals/2026-12-07-strife-triggers-and-context-inputs/02_computed_case.md` (on `main`) | an unbuilt design for choosing a court, and for turning a refused order into a case |

## Not checked

- Seeds other than 0 for most figures, and anything past about seven seasons.
- The many `wip/` and `worktree-agent-` branches from 2026-12-16 and 17 (working copies of merged work)
  were screened only by searching their changes for court words, not read.
- Older design branches from before the season loop.
- Why several verbs are offered and never taken up.
- Playing as a person: no shipped host lets a player take a seat, so player-facing content (onboarding,
  choices, endings) was not judged.
- The test suite was not run; no code changed.

## How this was checked

Four read-only passes (verbs; characters; events; systems) each ran the built world and read the code.
The court chain was traced separately, with a hand-built tribunal. The strongest claims from the four
passes were then re-checked: who can judge, skills held, family ties, how orders and warrants match,
the era readers, the army figures and the court-choosing design. Other rows in parts 2 to 4 rest on one
pass. The probe scripts were run once and are not kept.
