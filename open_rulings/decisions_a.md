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
