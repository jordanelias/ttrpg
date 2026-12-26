# Decisions A: war, armies and battle

Working file on a kept branch, never merged to `main`. Decided on 26 December 2026 on Jordan's delegation ("For open rulings, have
Opus run premise check, refer to precedents and research, and scan overall videogame trajectory and previous rulings in order to
decide best approach"). Each decision is Jordan's to reverse. None overturns something Jordan has ruled.

**How to read it.** "Today" means the game on `main` at `303638db`, which I ran: whole seasons at three starting worlds (seeds 0, 1
and 2), and hand-built marches and battles. My scripts were scratch and are not kept; the figures say what was run. Codes such as
A-68 are rows of Jordan's answers in `proposals/2026-11-12-subsystem-audit-suite/unified/DECISIONS_ANSWERED.md`; codes such as
ED-WR-0079 are rows of the ledgers `registers/editorial_ledger*.jsonl`. "A person of name" is one of the 46 written characters. A
"crowd" is the game's record for the ordinary people of a town.

## The decisions in one table

| # | question | decision | how sure |
|---|---|---|---|
| 1 | what a person of name is worth beside soldiers; does a town defend itself | One fighter, bringing only the men who follow them. Every held town is defended by its own people on its own walls; taking one needs an army | high, high |
| 2 | how long a wound lasts, what it stops, may a battle kill | One step better each whole season (near death, badly hurt, hurt, sound). Near death keeps you in bed. A battle never kills someone of name (Jordan, ED-898); the beaten may be taken prisoner. At most one lasting mark, from a fight to the death | certain on death; high on mending; medium on capture |

---

## 1. What a named person is worth beside soldiers, and whether a town defends itself

**The question.** When soldiers are on the field, how much does one named character count for; and when an enemy comes to a town
where nobody of name is present, does anyone resist?

**Today.** Two worlds in one. If both sides are people of name only, they fight one another as individuals. If a single guard or
army is present, every person of name there counts as a thousand soldiers. And only a faction's named members, or an army whose
commander is present, ever defend a town: the town's own people never do.

| what I ran | result |
|---|---|
| seeds 0 to 2, two seasons each: the 37 marches that arrived and were not turned back | 29 met nobody, 7 were fights between people of name only, 1 had soldiers in it |
| the 37 held towns at the start of a game | 26 have no defender; every one of the 26 has walls in full repair and a crowd that could put 2,000 to 4,000 men on them |
| Altonia's three nobles, no soldiers, marching by hand on three towns, 14 times each | the two with named defenders were taken 14 times in 14, the third entered 14 in 14 |

**Rulings that bear on it.**
- Jordan expects "armies to be a minimum of 1000 troops" and battles "typically" of 5,000 to 10,000 (ED-MB-0101). The thousand men a
  person stands for was an agent's guess at that floor. The same ledger row's later note says what went wrong: "no realm field is an
  assembled army (every realm side is one person's levy)".
- Recruitable troops are bounded by a place's population (ED-IN-0306). A town's strength is the state of its walls (ED-IN-0279).
- A peaceful entry onto another's land is tolerated and disliked; with "enough tension or strife" it is aggression (A-68, A-85).
- Losing a battle must cost something and scenes must move the world (A-81).
- The current plan already holds "a march needs men", unbuilt (`workplans/valoria_workplan_v17_part3.md`, card WAR/4).

**The options.**
- *Keep a thousand men a head.* Best case: battles happen even though nobody raises troops. Against it: the three nobles above are a
  better army than the King's, a guard's presence turns one swordsman into a regiment, and nothing on screen says which kind of fight
  is coming. Soldiers are worthless, so nobody has a reason to raise them.
- *One fighter each, towns still undefended.* Armies matter, but only against other armies; three nobles still take any empty town.
- *One fighter each, and a town's people hold its walls.* Best case: numbers and walls decide, with nothing tuned (below). Against it:
  a faction with too few men can take nothing, so war may freeze.
- *A paid garrison as a new thing with its own numbers.* More exact, but a new record to raise, feed and lose. Jordan chose the walls'
  condition over a body of garrison troops (ED-IN-0279), and the crowd already exists.

**What the third option does, measured.** I patched it into my own runner and marched on the same towns, 14 times each.

| attacker | target | today | one fighter each, town defends | the same, and every man on the army's paper is in a unit |
|---|---|---|---|---|
| three Altonian nobles, no soldiers | any of three towns | 42 of 42 entered or won | 0 of 42 | 0 of 42 |
| the King, 1,750 fielded of 3,950 | 2,000 townsmen | walks in | 0 of 14 | 11 won, 2 drawn |
| the same | 4,000 townsmen | walks in | 2 won, 7 drawn | 0 won, 6 drawn |
| Duchess of Hafenmark, 1,000 fielded of 2,225 | 2,000 townsmen | walks in | 0 of 14 | 0 of 14 |
| Duke of Varfell, none fielded of 3,750, all raw levies | 2,000 townsmen | walks in | 0 of 14 | 1 won, 6 drawn |

In plain battles of one kind of soldier (20 each), 2,000 behind walls beat 2,000 attackers 20 times in 20, lost to 4,000 12 times,
and to 6,000 16 times. That is the old rule of thumb that a storm wants two or three times the defender's numbers, and it comes out
of the engine as it stands.

**Precedent and history.**
- Late medieval towns defended themselves. In Germany "every burgher in the guilds has an armoury in his house" (Pius II, 1444);
  citizens owed equipment by wealth and night watch on the walls; and they balked at being marched away, preferring to pay for
  substitutes (David Eltis, "Towns and Defence in Later Medieval Germany", 1989, on [De Re Militari](https://deremilitari.org/?p=1753), read in
  part). Defending at home and refusing to march is exactly the difference this rule makes between a crowd and an army.
- Eltis also records how towns did fall to a few: Mainz in 1462, to conspirators who let the attacker in. That is the road left open
  for a small band (below).
- *Bannerlord* gives every settlement a militia that costs nothing and grows by itself, beside a paid garrison: "Garrisons provide
  quality. Militia provides quantity" ([Seven Swords guide](https://sevenswords.uk/how-sieges-work-bannerlord/), read).

> **DECISION.** A person of name is one fighter: they lead, and they bring only the men who really follow them, which is the soldiers
> on their army's paper and their own guard. Every held town is defended by its own people on its own walls, whether or not anyone of
> name is at home, so taking one needs an army.

Four consequences follow and are part of the decision.
1. **The entry is judged first.** The draw that already reads an unopposed entry as a tolerated visit or an aggression (A-68) is taken
   before anyone fights. Tolerated: the visitors come in, as Jordan ruled. Aggression: the town fights.
2. **A town that has turned on its lord opens its gates.** Its people do not fight for a ruler they have risen against. This rests on
   question B2 (what a riot takes from a ruler). If B2 gives a riot no lasting effect, the town's regard for its holder should set how
   steadily it stands instead.
3. **A march needs men.** Someone with neither soldiers nor guard is not offered one; they travel, plot, or serve another's army as an
   officer. Conspiracy inside the walls stays the way a few people take a town.
4. **Two groups of people of name and nobody else** still fight person against person, as today. That becomes the rare street fight.

**What it changes, in the least code.** All on owners that exist.
- `loop/sides.py` and `seam/wrappers/mass_battle.py::resolve`: the defending side at a town is the crowd living there (less any men of
  it away under arms), the holder's people and guard, and the holder's army if its commander is there. The guard then counts at home
  as it does abroad, which the audit lists as a plain fault.
- `field_input`: where either side has soldiers, people of name add no troops; they are commander and officers. The unit made for each
  person of name, sized at a thousand men, is deleted from that road.
- `fields_in_reach` and `sides_of`: no march without men (the plan's WAR/4).
- Needs, from the audit's plain faults: men on an army's paper who are in no unit must be formed into units. Without that the King
  fields 1,750 of 3,950 and takes nothing. It also needs starting armies written into the world and not diced (the plan's ARMY/4). The
  Löwenritter, whom the cast file calls "the Crown's army" and canon gives the realm's highest military strength, begin with none.
- [ASSUMPTION: a town puts one in ten of its people on the walls, the share the game already uses for a levy; to be checked against how
  often towns fall.]

**What would show it is wrong.** Over three worlds and four seasons with written starting armies: no town changes hands by force in any
of them; or a march by people without soldiers still takes one; or an army three times the defenders' number loses more storms than
it wins.

**How sure.** High that a person is one fighter and that towns resist: the odds above come out sensibly without a single tuned number.
Medium that war stays lively; the trial below is the evidence, and question 3's aims and question 7's supplies pull on it too.

---

## 2. How long a bad wound lasts, what it stops, and whether a battle may kill someone of name

**The question.** When a character is badly hurt, how soon are they well, what can they not do meanwhile, how lasting is the damage,
and can a battle kill them?

**Today.** Health runs from 1 to 1,000. A beaten duellist is commonly left at 1. A person of name gets back 50 a season whatever the
hurt, so 1 to 1,000 takes twenty seasons, five years. Health falls into four steps already used by the game (sound from 800, then
500, then 100, then below). Each step costs one of the five meetings a season and nothing else: someone at 1 of 1,000 still rides,
marches and fights. A survivor may also be marked for life: their best possible health drops to 799, 499 or 99, and a second bad fight
drops it again.

| what I ran | seed 0 | seed 1 | seed 2 |
|---|---|---|---|
| seasons played | 2 | 3 | 2 |
| people of name below 100, of 46 | 11 | 9 | 8 |
| marked for life / of them at 99 for ever | 6 / 1 | 6 / 1 | 4 / 2 |
| hurts taken in accepted duels / from sickness or bad roads | 13 / 12 | 22 / 4 | 11 / 1 |

Two or three seasons in, about one character in five is at death's door, nearly always from a duel, and it changes little about them.
In the audit's sixteen-season run 19 of 40 were at 99 for life.

**Rulings that bear on it.**
- **"No mass-battle mechanic kills a player or named character. The worst battlefield outcome for a general or officer is incapacitation
  and, if their side loses the field, capture"** (ED-898, "Jordan directive 2026-06-01", still the row's last word; the text stands in
  `.designs/systems/mass_battle/reference/mass_battle_v30.md`, section A.5, and the battle code cites it at
  `modules/mass_battle/battle_loop.py:434`). The audit's recommendation that a battle may rarely kill would overturn this. It did not
  know of the row.
- A duel's victor "is not to kill or severely wound the other", unless it is to the death (A-125).
- A wound is a handicap on a roll (A-8). A learned skill is never lost to wounds (A-106). Hurt soldiers partly return after a battle
  (A-69, A-78). A captive ruler is already one of the four ways the game reads a reign (`era_rule_standings`, ED-WR-0066).
- Rulers may pardon prisoners (ED-FA-0080); peace terms are to settle what becomes of them (R31, ED-IN-0560).

**The options.**
- *On death.* Best case for letting battles kill: about 30% of noble men who died before 1550 died in battle, under 5% after (Neil
  Cummins, "Lifespans of the European Elite, 800–1800", *Journal of Economic History*, 2017, peer-reviewed; abstract and results
  [read](https://www.cambridge.org/core/product/BE252C4B25C4AAC29ED62D591A1675AC/core-reader)), and a throne could fall empty by war.
  Against: Jordan has ruled it out, and capture does the same work with the person still in the story. It is also good history. At
  Poitiers in 1356 the King of France, his young son and 2,000 to 3,000 men-at-arms were taken alive ([Wikipedia](https://en.wikipedia.org/wiki/Battle_of_Poitiers),
  read). At Towton, the bloodiest day of its war, 5 of the 27 peers who can be placed there died, all on the losing side
  ([History of Parliament](https://historyofparliament.com/2020/03/29/was-the-battle-of-towton-bloody/), read).
- *On mending.* The story reviewer wanted wounds to weigh more, the play reviewer wanted them shorter. Both are right: today a wound is
  long and weightless. Keep it long: the cast wears out. Make it quick and harmless: fights stop mattering. Short and heavy serves both.
- *On the pace.* A bigger number than 50 is one more tuned figure. The four steps already exist and can be named on a screen.
- *On marks.* None: a fight to the death leaves no trace. Stacking, as now: it ends at 99 for ever, which under the rule below would be a
  life sentence in bed. One, once: a visible scar that costs something and never ends a career. Götz von Berlichingen lost a hand and
  went on fighting for decades.

*Total War: Three Kingdoms* does the same thing: a general who falls is wounded, misses battles while recovering, and returns (known to me from a
search summary only).

> **DECISION.** A wound is counted in steps: near death, badly hurt, hurt, sound. Each whole season without a new hurt brings a person up one
> step, so even someone near death is well within a year; while near death they keep to their bed, and can receive callers, write
> and give orders, but not travel, march, fight or duel. A battle never kills someone of name, as Jordan ruled: the beaten may be struck
> down and taken prisoner by the winner instead.

The rest of the rule:
1. **Marks.** Only a fight to the death can mark a person for life, and only once: they are never quite sound again, one meeting fewer a
   season. No second or third mark.
2. **A duel that is not to the death cannot leave anyone near death** (A-125 says no severe wound). The worst it does is "badly hurt". C7
   decides duels; I expect the same answer there.
3. **After a lost battle each person of name on the beaten side makes one roll to get away.** Well done: away unhurt. Half done: away, one step
   worse. Failed: one step worse and a prisoner, held by the seat of the winner's commander. In a stormed town, where there is no way out,
   the roll is harder. The winning side's people are not harmed.
4. An army whose commander is in bed does not march under them. Someone else must be given it.

**What it changes, in the least code.**
- `loop/matter.py`'s body pass: the season's gain becomes "up to the next step, unless hurt this season", read off `band_floors`. The
  figure `recovery_step` (50) is deleted.
- One question, "can this person leave where they are", asked where the code now asks "are they in custody" (`restrained`): a prisoner or
  someone near death does not march, travel, fight or duel.
- `marked_ceiling` stops at the first step and the walk down to 99 is deleted; the mark is asked only of fights on terms of death.
- `_eff_march`: leaders no longer lose the same share of health as their troops. The escape roll uses the one shared roller, and a failure opens the
  same custody `capture` opens. Today the men a battle "captures" are written nowhere, and this road must be allowed by the rule that says
  who may hold someone (`write_matrix.yaml` and the gate).
- [ASSUMPTION: how hard the escape is. Start at the ordinary even roll, one step harder in a stormed town, and measure.]

**What it rests on.** Question 1 (few brawls between people of name), C7 (duels), and prisoners leading somewhere: the audit found a held
prisoner could not be questioned, and ransom or release must be a term of peace (question 3).

**What would show it is wrong.** After eight seasons at three seeds more than one person of name in ten is near death at a season's end; or
no one is taken prisoner in any lost battle, or most are; or a captured ruler's realm carries on as if nothing had happened.

**How sure.** Certain on death, which is a ruling. High that near death should mean bed and that mending should take seasons and not years:
replaying the same hurts with one step a season cuts those near death from 11, 9 and 8 to 6, 2 and 1. Medium on the escape roll, which
nothing has tested.
