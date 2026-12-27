# Decisions A: war, armies and battle

Working file on a kept branch, never merged to `main`. Decided on 26 December 2026 on Jordan's delegation ("For open rulings, have
Opus run premise check, refer to precedents and research, and scan overall videogame trajectory and previous rulings in order to
decide best approach"). Ten questions came first; the eleventh was added the same day. Each decision is Jordan's to reverse. None is meant to overturn something Jordan has ruled. An
independent session checked them (`open_rulings/decisions/verdict.md` on `claude/open-rulings-1798319027`); its corrections to questions 1, 3, 5, 7, 8, 9
and 11 are written in here.

**How to read it.** "Today" means the game on `main` at `303638db`, which I ran: whole seasons at three starting worlds (seeds 0, 1
and 2), and hand-built marches and battles. The scripts, the changed
rules as patches and the raw results are in `open_rulings/trials/a_war_battle/`, with a note on what not to trust. Codes such as
A-68 are rows of Jordan's answers in `proposals/2026-11-12-subsystem-audit-suite/unified/DECISIONS_ANSWERED.md`; codes such as
ED-WR-0079 are rows of the ledgers `registers/editorial_ledger*.jsonl`. ED-MB-0168 is so far only on the branch
`claude/mb-standing`. "A person of name" is one of the 46 written characters. A
"crowd" is the game's record for the ordinary people of a town.

## The decisions in one table

| # | question | decision | how sure |
|---|---|---|---|
| 1 | what a person of name is worth beside soldiers; does a town defend itself | One fighter, bringing only the men who follow them. Every held town is defended by its own people on its own walls; taking one needs an army. Only soldiers who marched in occupy a town; the winner is asked that day whether to keep it, hold it or leave | high |
| 2 | how long a wound lasts, what it stops, may a battle kill | One step better each whole season (near death, badly hurt, hurt, sound). Near death keeps you in bed. A battle never kills someone of name (Jordan, ED-898); the beaten may be taken prisoner. At most one lasting mark, from a fight to the death | certain on death; high on mending; medium on capture |
| 3 | what a war is for | Name what you want: a place, or a person who wronged you. Your enemy is whoever holds it. When it is won, both sides' leaders are pressed to make peace, and decide. A war passes to the declarer's heir. No war on a power without land | high; medium on which places may be named |
| 4 | two enemy armies meet on a road | They fight there, in the open, for no land. Either commander may turn back instead | high |
| 5 | a drawn or beaten army is home the same day | Keep it (ruled for draws, extended to defeats). It comes home tired and does not march again that season | certain for draws, high for defeats |
| 6 | may Altonia conquer | No, by Jordan's ruling: envoys, trade and money, no armies for now. Nor can the realm march on Altonia. No rule names it: a march needs men, and may only aim at land in the realm | certain; high |
| 7 | does an empty store hold an army back | It does not stop an army setting out or shrink it in battle; the switched-off rule is deleted. It stops an army staying: abroad it eats from its lord's stores, and unfed men go home. First, lords must be able to take grain from their towns | high; medium on how much soldiers eat |
| 8 | what breaks a unit and an army; how long a battle lasts | An army holds while it has fresh, steady men to put in front, then breaks once more of its line has given way than still stands. Cutting the same men into more units never makes them hold longer. Equals should fight two to four clashes; a charge or long odds can end it in one. Every block stands or runs for itself. Losses still break a unit between 15 and 30 per cent; tiredness breaks only men with nobody behind them. A reserve holds a broken army only to the next lull | high on the principle; medium to low on the whole: better than today on most counts, and still short of its own bar |
| 9 | the order of building the rest of the movement audit | Question 8 first, with both armies treated alike and a first fitting of how fast men die; then commanders who send in reserves; then room to manoeuvre, one true front and lines that keep in line, men who turn and support one another; wrapping round and relief last | high on what comes first; medium after |
| 10 | may a march carry its lord or a court along | Only those who serve go: soldiers, their officers and people sworn to the one marching. Lords, families and ministers stay unless they choose to go; a player who serves is asked | high |
| 11 | who may declare a war | Only a power's head commits it. Anyone with a post in it may call for war, and the head must answer. That consent is asked once, when the war begins. A lord refused may ride out on their own quarrel with their own men, answers for it, and can end it by a peace | high; medium on how often heads agree |

**How these rest on the other three sessions' answers,** read on 26 December. Question 1 and B2 agree that a risen town does not fight for its lord. Question 2 and C7 agree that a duel on terms does not kill. Question 3 uses D4 (news by riders); question 7 uses B5 (soldiers and the harvest); question 10 and D12 agree; question 11 uses C3 and C5 (plots, and calling a king to account).


---

## 1. What a named person is worth beside soldiers, and whether a town defends itself

**The question.** When soldiers are on the field, how much does one named character count for; and when an enemy comes to a town
where nobody of name is present, does anyone resist?

**Today.** Two worlds in one. If both sides are people of name only, they fight one another as individuals. If a single guard or
army is present, every person of name there counts as a thousand soldiers. And only a faction's named members, or an army whose
commander is present, ever defend a town: the town's own people never do.

| what I ran | result |
|---|---|
| three worlds, three seasons each: the 60 marches that reached their target | 47 met nobody, 12 were fights between people of name only, 1 had soldiers in it |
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

Six consequences follow and are part of the decision.
1. **The entry is judged first.** The draw that already reads an unopposed entry as a tolerated visit or an aggression (A-68) is taken
   before anyone fights. Tolerated: the visitors come in, as Jordan ruled. Aggression: the town fights.
2. **A town that has turned on its lord opens its gates.** Its people do not fight for a ruler they have risen against. Question B2 has
   decided the same: a town whose riot is won "stops answering its lord", soldiers included, until its cause is met.
3. **A march needs men.** Someone with neither soldiers nor guard is not offered one; they travel, plot, or serve another's army as an
   officer. Conspiracy inside the walls stays the way a few people take a town.
4. **Occupying a town takes soldiers who marched in.** A faction occupies a town only when its soldiers have marched in, and an army that wins a town is asked that day whether to keep it, hold it or leave (the three choices of A-66). Today one member of another faction living in a town, or passing through, makes the game read it as
   occupied: the tester counted 16 such pairs at the start of a world with no war anywhere, and towns seized and burned in the first week by it. The town's own people count against an occupier exactly as they count on the walls. (Added from the critic's verdict; the count is theirs.)
5. **The dead are written on both sides,** the town's people included: their number falls by those killed on the walls.
6. **Two groups of people of name and nobody else** still fight person against person, as today. That becomes the rare street fight.

**What it changes, in the least code.** All on owners that exist.
- `loop/sides.py` and `seam/wrappers/mass_battle.py::resolve`: the defending side at a town is the crowd living there (less any men of
  it away under arms), the holder's people and guard, and the holder's army if its commander is there. The guard then counts at home
  as it does abroad, which the audit lists as a plain fault.
- `field_input`: where either side has soldiers, people of name add no troops; they are commander and officers. The unit made for each
  person of name, sized at a thousand men, is deleted from that road.
- `fields_in_reach` and `sides_of`: no march without men (the plan's WAR/4).
- `world_q.occupies` and the readers built on it (`occupying_faction`, `place_seizable_by`, `may_ruin`) count soldiers who arrived by a march, and not members who happen to be there. The choice after a win is put to the winning commander on the day the army arrives.
- Needs, from the audit's plain faults: men on an army's paper who are in no unit must be formed into units. Without that the King
  fields 1,750 of 3,950 and takes nothing. It also needs starting armies written into the world and not diced (the plan's ARMY/4). The
  Löwenritter, whom the cast file calls "the Crown's army" and canon gives the realm's highest military strength, begin with none.
- [ASSUMPTION: a town puts one in ten of its people on the walls, the share the game already uses for a levy; to be checked against how
  often towns fall.]

These battles were fought with the townsmen always handed over second. Question 8 finds that the army handed over first is at a disadvantage when armies are mixed, and that the same men in more units do better. Battles of one kind of soldier are fair, so the plain ones stand. The lords' rows may flatter the town and should be fought again once question 8 is built.

**A trial of whole seasons.** I ran the same three worlds for three seasons with the rule patched in, on today's battle engine.

| three worlds, three seasons | today | with the rule |
|---|---|---|
| marches that reached their target | 60, of which 1 had soldiers in it | 20, every one with soldiers |
| of those, on a walled town with its people on the walls | none | 8: 2 won, 5 lost, 1 drawn |
| towns and lands taken | 17 | 7, none of them after a battle |
| towns Altonia holds at the end | 5, 2 and 5 | 1, 1 and 1: its own |
| wars declared | 10 | 19 |

War turns from strolls into sieges, and it does not stop: the Duke of Varfell loses twice before one town and wins there the next season. Numbers did not settle it tidily: 3,750 raw levies lost to 2,000 townsmen, and 2,654 men later beat 3,934 at the same town. Eight sieges are too few to call the odds right or wrong; the
fourteen-times-each table above is the better guide. One gap must be closed with this rule: **neither winner held the town by the end of the third season**. Their army came in and stood there, and nobody on the winning side went on to claim the place, which today is a separate act. I did not trace why. Rule 4 above is the cure: the winner is asked that day.

**What would show it is wrong.** Over three worlds and four seasons with written starting armies: no town changes hands by force in any
of them; or a march by people without soldiers still takes one; or an army three times the defenders' number loses more storms than
it wins.

**How sure.** High that a person is one fighter and that towns resist: the odds in the first tables come out sensibly without a single tuned number.
Medium that war stays lively: the trial shows sieges but almost no conquest, and question 3's aims and question 7's supplies pull on it too.

---

## 2. How long a bad wound lasts, what it stops, and whether a battle may kill someone of name

**The question.** When a character is badly hurt, how soon are they well, what can they not do meanwhile, how lasting is the damage,
and can a battle kill them?

**Today.** Health runs from 1 to 1,000. A beaten duellist is commonly left at 1. A person of name gets back 50 a season whatever the
hurt, so 1 to 1,000 takes twenty seasons, five years. Health falls into four steps already used by the game (sound from 800, then
500, then 100, then below). Each step costs one of the five meetings a season and nothing else: someone at 1 of 1,000 still rides,
marches and fights. A survivor may also be marked for life: their best possible health drops to 799, 499 or 99, and a second bad fight
drops it again.

| after three seasons | seed 0 | seed 1 | seed 2 |
|---|---|---|---|
| people of name below 100, of 46 | 10 | 9 | 7 |
| marked for life / of them at 99 for ever | 9 / 2 | 6 / 1 | 6 / 3 |
| hurts taken in accepted duels / in any other way | 18 / 16 | 22 / 4 | 17 / 5 |

After three seasons about one character in five is at death's door, mostly from duels, and it changes little about them.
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
   has decided the matching half: a duel on agreed terms never kills.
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
replaying the same hurts with one step a season leaves 4, 2 and 6 near death where there are 10, 9 and 7, and most of those that remain were hurt that very
season in duels, which rule 2 answers. Medium on the escape roll, which
nothing has tested.

---

## 3. What a war is for

**The question.** Must whoever declares a war say what they want from it; what happens when they have it; and can war be declared on a power
that holds no land?

**Today.** The head of a faction may declare war on any rival they read as slightly worse than indifferent. It costs nothing, states nothing
and is never finished. The game's record of a war holds two names and an empty space where its purpose could stand.

| three worlds, three seasons each | |
|---|---|
| wars declared | 10, all in the first season, none later |
| wars ended | 0 (nine still being waged, one, the Church's, never answered by anyone with soldiers) |
| declared on the Guilds, who hold no town | 4 of 10 |
| declared by the Löwenritter, Altonia or the Church, none of which has an army | 7 of 10 |

**Rulings that bear on it.**
- The game is won by "gaining control of the peninsula by domination, treaties or both" and ends in peace (R21, ED-IN-0518). A trouble is over
  when an act ends it, and "going quiet does not" end it (R27). So a war nobody can finish blocks every ending.
- The seats that wage a war end it (A-20). So a war cannot stop by itself when its purpose is met.
- A claim is what makes someone think of marching, never a permission slip (A-103); a march may also come from a grievance (A-74). A march's purpose is
  read from the act and needs "no declaration" (A-58). That is about a march. Nothing has been ruled on what a declaration of war must say.
- After winning, the victor chooses to take the place, hold it, or leave (A-66).
- Whether one's prisoners' sentences stand is settled in the peace terms (R31).

**The options.**
- *As now.* Best case: quick to use, and dislike is a true cause of war. But nothing marks success, so nobody can stop, and all wars look alike.
- *A lawful cause is required.* Closest to history. But at the start of a game almost nobody holds a claim, so there would be no wars, and it would turn
  A-103 upside down.
- *An aim is required, just or not.* Say what you want. A claim or a wrong behind it makes the war look just; without one it is naked conquest,
  still allowed. Success becomes a fact anyone can check.
- *An aim with a score and forced terms*, as in Paradox's games. Clear, but it adds a hidden tally and takes the peace out of the leaders' hands,
  which A-20 forbids.

**Precedent and history.** In the late medieval German feud, the nearest thing to these wars, "a just feud was initiated when a party put
forth a justiciable claim"; the crucial step was a public declaration by letter or herald, "preferably three days in advance"; and it "was
usually concluded when one or both parties felt compelled to negotiate" ("Putting the Violence Back in the Late Medieval German Feud",
*Austrian History Yearbook*, doi 10.1017/S006723782400047X, [read in part](https://www.cambridge.org/core/product/62BB7167CD6B34EAD0B277BE4A7D932E/core-reader)).
*Europa Universalis IV* ties each war to a goal such as a province, lets a war be declared without cause at a price in stability, and
lets the goal's holder press for peace (from a search summary, not read).

> **DECISION.** To declare war you name what you want: a town or land, or a person who has wronged you and is sheltered there; your enemy is
> whoever holds it. When you have it, the leaders on both sides are pressed to make peace on that footing, and it is theirs to agree or fight on.

The rest of the rule:
1. **No war on a power with no land.** There is nothing to take from it. A quarrel with the Guilds is pursued by summons, arrest, duel, trade or plot. A
   landless power that has soldiers may itself declare, on a place it wants.
2. **No war begins without soldiers behind it.** A head who has none, such as the Church's today, can call for one, as the game already has it; it starts when someone
   with soldiers takes it up, and by A-20 nobody is bound to. Question 11 says who else may call. The Church should be able to raise men in its own province, as any lord can; until it can, it may only call.
3. **What may be named.** A place claimed or lost before; a place of the rival's bordering your own land; or the person who did you a named wrong. The first and last
   are remembered as just cause, the middle one as conquest, and people judge the declarer accordingly.
4. **When it is met.** A place: the declarer's side holds it. A person: they are in the declarer's custody, dead, or have been forgiven. If the place passes to a third
   party, the war has lost its object and the same prompt is given.
5. **The war outlives whoever declared it.** When the one who declared dies or loses the seat, the heir takes the war on; and if it was over a wrong done to the dead person, the heir is asked at once whether to make peace. Jordan: "war supersedes the character, typically, but if the casus belli is purely based upon the character running it, then the inheritors of that war will have
   justification in negotiating its end" (`references/design_rulings_2026-09-06.md`). Today a war whose declarer has lost the seat stays open for ever and blocks both endings of the game.
6. The other side may answer a lost aim with a war of its own to get the place back. That is a new war with a stated aim, and a good story.

**What it changes, in the least code.**
- `declare` (`verb_table.yaml`, `_eff_declare`) is formed on the thing wanted and not on the enemy's name, and the enemy is read from it with
  `holder_faction_of`. The aim goes into the war record's empty `predicate`; no new field. This also cures the offers to declare war on a
  rumour (audit: 123 of 177 refusals), and rule 1 needs no check of its own.
- `war_fields` already limits a war fought over a claim to the claimed places (`claimed_rungs`). It reads the aim instead, and `claimed_rungs` is
  deleted.
- One new question, "is the aim met", stamped on the leaders of both sides beside `peace_offered`, and answered by a peace or by leaving the war.
- `gate.may_declare` asks for soldiers and not only for a seat that could raise them.
- **Depends on** the audit's faults 1 and 2: until a ruler offers something other than homage and hands the paper over, being pressed to make
  peace leads nowhere. Depends on question 1 for a town being worth a war, and on D4: riders carry the declaration, and its aim with it, to each town.

**What would show it is wrong.** Over eight seasons at three worlds: no war ends within four seasons of its aim being met; or no war is declared
after the first season; or every war names a neighbour's town and none a claim or a wrong.

**How sure.** High that an aim must be named and that landless powers are out: both follow from needing wars that can end. Medium on "a bordering place" as the
list of what may be coveted; it is there to keep the list short, and could be widened.

---

## 4. Two armies of enemies meet on a road

**The question.** Two armies at war come opposite ways along one road. What happens?

**Today.** The army of the side the war was declared on turns round and goes home; the other marches on and is fought when it arrives. Size is never asked. I put
the King, seven others and an army of 1,750 on the road to Altonia, and three Altonian nobles with no soldiers on the same road the other way.

| who declared the war | who turns back, on day 7 |
|---|---|
| Altonia | the King and his army |
| the Crown | the three nobles |

In nine seasons of play it happened four times.

**Rulings that bear on it.**
- Jordan's own description of the act: a "mass battle is initiated by a verb called 'march' which is about **marching an army out into a geography where they
  would meet an opposition army**" (ED-IN-0279, 27 September 2026).
- A won battle takes land only if the winner marched to take land, "as opposed to battle **in a neutral location**" (A-57). Battles away from a town are therefore
  expected, and move no title.
- After a draw both armies are home at once (A-67, A-68, A-70).

**The options.**
- *The side declared on goes home (built).* Best case: it always gives a battle at a town, where walls matter, and it was simple to build. Against it: a defender can never
  strike back along the same road, and an army runs from three people.
- *The smaller goes home.* Sensible, but it robs the smaller side of the choice, and small armies have won famous meetings.
- *They fight, always.* Closest to Jordan's words. But most commanders in history who were badly outnumbered did not accept battle.
- *They fight, unless one commander chooses to turn back.* A real decision at the right moment for a player, and the same rule for everyone.

> **DECISION.** They meet and fight where they meet, in open country with no walls, and nobody gains land by it. Either commander may choose instead to turn
> back and go home; the other then marches on.

The rest of the rule:
1. The winner continues to the place they set out for and arrives on the day they would have. The loser is home (question 5). After a draw both are home.
2. **Who turns back when nobody is playing.** A commander turns back if, on what they believe of the other's strength, they are more likely to lose than to win. The game
   already works out such an estimate from a person's own beliefs. Someone who knows nothing of the enemy's strength stands, and so lies about numbers can turn an army.
3. A player who commands is asked, with the same estimate in front of them.

**What it changes, in the least code.** `world_q.gives_way` keeps its reckoning of the day they meet and loses its rule about who declared; it
answers for both hosts. On that day `loop/encounter.py` fights one host against the other, through the same call as any field, with the
terrain of the nearest land and no walls; or, where a commander turns back, does what it does now. `march` gets no new operand. `field_estimate`
with a person's beliefs (`believed_field`) is the estimate and exists.

**What it rests on.** Question 1: with a march needing men, two bands of nobles no longer meet as armies. The ending of a road battle uses question 5.

**What would show it is wrong.** In eight seasons at three worlds armies that meet turn back nine times in ten, so that the battle on the road never happens; or an army
beaten on the road still reaches its target.

**How sure.** High. The ruling's own words describe it, and the present rule turns an army back before three people.

---

## 5. An army that draws or loses is home the same day

**The question.** A beaten or drawn army stands again where it set out, on the same day, though the road took weeks. Keep that?

**Today.** Yes, for both. In nine seasons five fields were drawn or lost by the marcher, and one of the five marched again in the same season.

**Rulings that bear on it.** For a draw this is settled, in Jordan's words: "drawn aggressor army returns to their original station" (A-67); "**return is immediate**" (A-68); "defender army
on draw returns to their own base" (A-70). For a loss nothing has been ruled; the code marks it as an assumption. Jordan also ruled that "**armies carry fatigue and losses back**" (A-69).
Losses are carried. Fatigue is not: the switch `fatigue.carry` in `references/troops.yaml` is off, and `CLAUDE.md` section 0.2 says nothing ships turned off.

**The options.**
- *Keep it for both.* Best case: a defeat is over when it is over; no empty weeks of retreat for a player to watch; nobody is stranded. Against it: in a season
  counted in days, thousands of men cross the realm overnight.
- *Beaten armies walk home.* Truer to the calendar, and it would allow a pursuit along the road. But a draw and a defeat would then follow different clocks, which
  the draw ruling makes awkward, and it adds a state in which an army is neither here nor there.
- *Beaten armies walk home and may be caught.* The best story, and the most work. A-68 was recorded with the note "no contested march home".

> **DECISION.** Keep it: a beaten army, like a drawn one, is home the same day, as Jordan ruled for draws. It comes home tired as well as smaller, and does not
> march out again until the next season.

**Why the second sentence.** The free ride home matters only because it lets an army try again at once. Jordan's own ruling on fatigue closes that. An army that is spent can still defend the
place where it stands. A winner who has moved into a town is not forced home.

**If home is gone.** A beaten army whose own town has just been lost goes to the nearest town its side still holds; if there is none, its men disperse as the fled do.

**What it changes, in the least code.** Turn `fatigue.carry` on, delete its off arm, and let `fields_in_reach` offer no march to a commander whose army drew or lost this season (the army's row
already records its last field). An army that won may go on, tired. Nothing else moves.

**On the screen.** The report should say that the army "is back at" its town and spent, so that the jump reads as a summary and not a mistake.

**What would show it is wrong.** A beaten army marches again in the same season; or beaten factions, being unable to march, lose every war they lose one battle in.

**How sure.** Certain for draws. High for defeats: the same rule for both is the plainest reading of what was ruled. Medium on a whole season's rest; if war turns out too slow, one stretch of eighteen
days would serve.

---

## 6. Whether Altonia may conquer

**The question.** Altonia, the empire across the border, has three characters in the game and no soldiers. They march in and take towns. Should they?

**Today.** Yes, and they are the most successful conquerors in the realm. It starts with one town, and after three seasons it held 5, 2 and 5 in the three worlds. In the audit's runs all 13 towns taken after a march were taken by Altonia. The other way round is just as odd: the King, a guard captain and the Duke of Varfell each walked into Altonia's own town, which has no walls and
no people, and stood there unopposed.

**The ruling.** "Foreign powers act through envoys and trade, and get no armies for now ... A foreign army needs a later ruling, with a commander, a place to stand and a way to raise it" (ED-WR-0079, Jordan, 24 December 2026: "follow
recommendations"). Two others fit it: the foreign nations are "spoilers and limits to game world" (ED-IN-0310, Jordan's words), and the realm to be won is Valoria's own lands, not theirs (ED-IN-0355). So this is
answered. The nobles' marches slip past the ruling only because three people without soldiers count as an army.

The audit recommended letting it stand until question 1 is built, since it is "the only war that goes anywhere". Question 1 is the cure and not a reason to wait.

> **DECISION.** No. For now Altonia works in the realm through its envoys, its trade, its money and the people it can win over, and it takes no land; nor can anyone in the realm march on Altonia. If Jordan later gives
> it an army, that will be an invasion worth the name.

**What it changes, in the least code.** No rule names Altonia.
- The first half needs nothing beyond question 1: a march needs men, and Altonia has none.
- The second half: a march may only be aimed at land inside the realm. `world_q.is_field_kind` asks also that the place lies under a realm. Altonia's town and land do not; every one of the realm's does.
- A foreign power can still call for war under question 3, and someone in the realm with soldiers may answer. Backing one side of a quarrel is what a spoiler does.
- [GAP: what Altonia does instead. The plan's event cards ("the Katepano is instructed", `proposals/2026-12-23-content-and-events/04_first_content.md`) and the treaty rules are its real tools and are thin today. If they are not built soon,
  Altonia will be quiet.]

**What would show it is wrong.** With question 1 built and starting armies written in, no town in three worlds changes hands in four seasons: then Altonia really was the only source of war, and the quarrel between the realm's own powers needs feeding
(question 3), not Altonia an army.

A first sign of that is already there. In question 1's trial (three worlds, three seasons, without written starting armies) Altonia kept to its own town, as it should, and no town at all changed hands after a battle, because the two armies that won a town never claimed it.

**How sure.** Certain on the first half, which is a ruling. High on the second.

---

## 7. Whether an empty store holds an army back

**The question.** A rule is built, and switched off, by which a side can field only as many soldiers as its lord's store can feed. Turn it on, or delete it?

**Today.** Two rules, one on and one off.
- *Off* (`field_provisioning`): the store caps how many men fight. It was once on and was turned off because the King fielded nobody.
- *On* (`standing_ration`): an army standing on another's land at the season's end eats from the store of the lord who sent it. If the store is short a note is written, and nothing happens to the army.

I found why the King fielded nobody. An army eats from the store attached to the seat its commander marches through. The King marches as King, and the store attached to the kingship is empty from the first day and nothing ever fills it. His own duchy,
which he also holds, starts with 240 grain and he may not use it. The Duke of Varfell, by contrast, kept 3,750 men abroad for two seasons and his store fell from 240 to 31.

**Rulings that bear on it.**
- Nobody should have to feed people by hand: "Characters should not need to actively feed the town" (ED-SE-0097), and food may reach a town from "any land not cut off" (ED-SE-0098).
- The question was left open for Jordan as ED-MB-0103, with two choices: how much soldiers eat (a thousand men eat ten grain, as much as ten thousand townspeople), and which store feeds them.
- Hungry, hurt and fled men are partly recovered; deserters are not (A-78). Nothing ships switched off (`CLAUDE.md` section 0.2).

**The options.**
- *Turn it on as it stands.* The King, the player's likeliest seat, can never fight. And a player who has raised 4,000 men and sees 1,200 on the field has no way to guess why.
- *Delete it, and let armies eat nothing.* Simple. But then an army can sit in an enemy town for ever at no cost, and nothing presses anyone to finish a war or lift a siege.
- *Delete the cap; let hunger thin an army that stays away.* The cost falls where history puts it.

**History.** A soldier carried about ten days' food, wagons eat what they carry, and "an army that plans to be in the field for more than just a few days cannot bring all of the food it needs with it", so it lives off
friendly stores on the way and off the country beyond them (Bret Devereaux, a historian of ancient armies, "Logistics, How Did They Do It, Part I", 2022, [read in part](https://acoup.blog/2022/07/15/collections-logistics-how-did-they-do-it-part-i-the-problem/);
a scholar's blog, not peer-reviewed). The march in the game takes ten days a leg, so setting out on what men carry is right, and staying is what needs a store. The repository's own study draws the same conclusion
(`research/historical/precedents_warfare.md`, section 1.3a).

> **DECISION.** No: an empty store does not stop an army setting out, nor shrink it on the day of battle. It stops an army from staying: each season it stands on another's land it eats from its lord's stores without anyone having to
> arrange it, and when they cannot feed it, the men who go hungry go home.

The rest of the rule:
1. "Its lord's stores" means every store the commander's seats give them, the nearest first. The King's army eats from the King's duchy.
2. The hungry part of the army is counted as men who fled, and some come back in later seasons, by the rule already built for them.
3. A soldier abroad goes on eating as much as ten townspeople. That stands for the horses, carters and spoilage of feeding men far from home, and it is what gives the rule weight: 4,000 men take 40 grain a season from a
   store of 240 to 560, so a duchy can keep an army abroad for one to three years, less after a bad harvest. This settles the first choice in ED-MB-0103 as "keep".
4. **Lords must first be able to take grain from their towns, and B5's harvest must be found again with armies eating.** Harvests go only into the towns' stores. The critic ran a world for three seasons with nobody acting, and the duchies' grain fell from 1,040 to 619; the tester saw every one of 50 attempts to take grain refused, for want of a council that never sits. Until that is mended a
   lord's opening 240 to 560 grain is all the war there will ever be, and this rule should not be turned on.
5. An army on its own side's land eats at home as now. An army that sits before a town is abroad.

**What it changes, in the least code.**
- Delete `field_provisioning`, its bound, its debit at the battle, its refusal when a game is built, and the setting for which foods a field eats if nothing else reads it. `settlements.provision` keeps its one other caller.
- Delete the off arm of `standing_ration`. Its shortfall, already worked out in `loop/matter.py::_standing_ration`, is taken from the army's row as fled men.
- `seat_treasury` for an army reads the commander's seats together.
- Count an army's men together before rounding. Today each crowd's share rounds up by itself, so 3,750 men in nine groups eat as nine thousand.

**What it rests on.** First, rule 4: the taking of grain. Then question 1 (armies that matter), and B5, which stops soldiers being taken off the fields many times over and sets the harvest at which a peaceful realm holds steady. If stores still empty everywhere, no war will outlast a season.

**What would show it is wrong.** Over eight seasons no army ever leaves enemy land for want of food; or every army abroad melts in its first season.

**How sure.** High on deleting the cap: it failed for a reason nobody had traced, and thinning an army on the day of battle is the least visible way to charge for food. Medium on ten to one.

---

## 8. What breaks a unit and an army, and how long a battle lasts

**The question.** When does a body of men stop fighting; when does a whole army; and how many clashes should that take? With it: do we take
the work, now held back, in which each group of men stands or runs for itself; may tiredness alone break a unit; do trapped men fight harder; why
does Hannibal's cavalry never reach the Roman rear; and why do the same men split in two do differently from one block?

**How a battle is counted.** A unit is made of blocks of fifty to a hundred men, each about six metres square, which the code calls cells. A battle is at most six
clashes with a lull after each; a clash is 18 short steps of six seconds.

**Today.** On `main` a unit that is charged or struck in the flank rolls once, and a failure sends all of it running. It also breaks when half its men
stand in broken cells, and an army when broken units hold 60 per cent of its men. On the held branch (`claude/mb-standing`) each struck cell rolls for itself and
fright runs from cell to cell. Units below are of 1,000 heavy foot (medium armour, two blocks deep) unless named; ten battles a case.

| battle | `main` | held branch, cell by cell |
|---|---|---|
| three units against three, equal | never decided; nobody dies | never decided; nobody dies |
| six against three | 10 of 10 to the six, in 7 steps | 8 of 10, in 20 steps, 2 undecided |
| three of levy against three | 0 of 10, in 13 steps | 0 of 10, in 8 steps |
| three with 600 horse against three | 7 won, 2 lost, 1 both broke, 28 steps | 4 won, 1 lost, 4 both broke, 1 undecided, 96 steps |
| Cannae, one way round only | Rome won 7 of 10, in 4 steps (24 seconds) | Carthage won 5, Rome 4, 1 both broke, in 7 steps |

Equal lines of other foot, twenty battles a case (twelve for pikes); "lost" is the average of both sides:

| equal lines, three against three | `main` | held branch |
|---|---|---|
| spears | all decided, 25 steps, 23% lost | all decided, 16 steps, 13% lost |
| levies | all decided, 18 steps, 23% lost | all decided, 13 steps, 13% lost |
| pikes, four blocks deep | all decided, 97 steps, 19% lost | 10 of 12 undecided, 21% lost |

So there are two faults and not one. Heavy foot kill almost nobody in front, and being exhausted has no consequence, so they stand until night. Lightly armoured foot kill one another so fast that a quarter of both armies is down within a clash or two.

*Two faults the coordinating session's tester found, which I reproduced* (their 1,652 battles are in `open_rulings/harvest/V1.md` on `claude/open-rulings-1798319027`).
- **The same men cut into more units win.** 3,000 spears in six units beat 3,000 in three 53 to 6; I got 26 to 4.
- **Two identical mixed armies are not an even fight.** The army handed to the engine first lost 47 of 60; I got 35 of 48. Both causes are found below.

*From Jordan's own session on battles, as the coordinating session reports it (not yet pushed, and not run by me):* an army of 100,000 runs at step 4 with about 38 dead; eight historical battles end after 8 to 25 steps with 1 to 10 per cent lost; a unit under about 80 men runs on step 1 untouched, and an army of such units with it. I reproduced the last: ten units of 70 spears lost 12 of 12 to two of 350 on `main`, in two steps,
with nobody hurt.

*Attackers do not lose by being attackers.* An older note had 6,000 spearmen beaten or held in all 120 attacks on 3,000. That is no longer so. On `main`, twenty battles each: 6,000 against 3,000 won 19 with spears and 19 with heavy foot; 4,500 against 3,000 won 16 and 18; 9,000 levies against 3,000 won 10 of 10. Behind walls even
numbers do lose (question 1), as they should.

**Rulings that bear on it.**
- "One roll DOES NOT DECIDE. each cell in contact rolls individually" (Jordan, ED-MB-0167), and "Yes, build per-cell rolling for both casualties and standing" (Jordan to the session that built it, as the coordinating session quotes it; the ledger row still calls the second half an assumption and should be corrected). So
  standing cell by cell is not open. Only when, and with what beside it.
- "Combat pool for a subunit is misleading. It should be based upon combat pool per cell" and be "bottom-up" (Jordan's words, kept in `systems/mass_battle/sim/bat.py:173`). With the ruling above, this settles the principle: how men are grouped must not by itself decide a fight. More units may buy a commander more orders to give, and nothing else.
- The front cells are "continually replenished at the supporting cells' expense" (the second of Jordan's eleven statements, as the audit of 25 December gives it).
- "routs would occur as early as 15% losses with 30% the upper hand" (ED-MB-0031), and a shock may break men sooner, "a stand draw beside the band" (A-61).
- "it's extra bad, not just a divide-by-two" to be fought on two sides (ED-MB-0018).

**The five choices on the card, and what I found.**
1. *Raise the thresholds.* Measured, on the held branch: a unit that breaks only at nine-tenths broken, an army only when all of it is, or both. Equal lines are still never decided,
   and foot with horse against foot goes from four wins in ten to none in the first case and the third. It makes battles longer by making them pointless. **No.**
2. *An army holds while it has a formed unit that has not fought.* Sound, and it is what a reserve is for. **Yes, as half of the rule below.**
3. *A unit holds while it can feed its front from behind.* Jordan's second statement read to its end: when nobody is left behind to feed the front, the front fails. **Yes, the other half.**
4. *Slow the tempo and roll less often.* **Yes, in one respect:** exhausted men are asked to stand once a clash, not every step.
5. *Keep the short shock.* Against the record, and it leaves a player nothing to decide after deployment. **No.**

**Trying it, and correcting it.** I put choices 2, 3 and 4 together as one rule on a scratch copy of the held branch. A column of men with no strength left and nobody fresh behind it is asked, once a clash, to stand, on the ordinary roll.

*My first form of the rule was wrong,* and so was my statement that Jordan's 15 to 30 per cent stayed untouched: the held branch had deleted a unit's own breaking point, as the critic found. Under that first form six units of heavy foot beat three of the same men 24 times in 24, worse than today. These were at fault, each found by a run:

| what counted by unit, or by list, and should not | the cure I tried |
|---|---|
| a whole unit ran when half its men were in broken cells, taking its steady men with it | a unit has one breaking point of its own, Jordan's: its losses, drawn between 15 and 30 per cent. Otherwise columns of men give way, a unit is gone when all its columns are, and an army breaks when more than half of its *men* stand in columns that are gone |
| losses never showed at the front of a deep unit, because men are fed forward along the column | the same 15 to 30 per cent is also counted for each column of men |
| a unit of fewer than 80 men ran untouched | the fixed floor is deleted; it has nothing left to do |
| units in one line stood a cell apart, so more units made a wider line that lapped round the other | units ordered to stand in line stand shoulder to shoulder. The note beside the setting itself gives about none for a close line; an interval should be an order |
| an enemy touching a corner was read as an attack from the side, because sides were judged by angle | judged by place: whoever stands ahead of the line is in front |
| one touch at the end of a unit counted as its whole side struck, and strained every man in it: 1,066 such rolls for three large units against 17 for six small ones | the strain is the share of the unit's men actually struck, so large and small bear the same in all |
| an unused reserve could hold a broken army on the field for ever | it holds the army only until the next lull. Then it goes in or the army leaves, for players and computed commanders alike |
| **the order of the two armies:** men pressing on one another are pushed apart one pair at a time down a list, and the first army comes first in it (`hierarchy/units.py::_relax_bodies`, called by `resolve_toi_and_commit` and `separate_all_bodies`) | settle it in both orders and take the average |
| a broken unit went on shaking the army that had just beaten it, which turned that small lean into a lost battle (the audit's ruling A6) | the broken shake nobody |

The last two are the tester's second fault. On `main` the mixed armies fought 13 to 35 as handed over. Swapping only the order of that one step turned 8 to 24 into 17 to 13 over the same 32 battles; settling it both ways gave 27 to 15 over 48; with the broken shaking nobody as well, 26 to 20, which chance explains.

*The corrected rule, all of it together, every battle fought with the armies handed over both ways round:*

| battle | won to lost | |
|---|---|---|
| the same men in six units against three: heavy foot; spears; levies (60 each) | 34 to 22; 16 to 36; 26 to 30 | today 18 to 5 and 26 to 4 for the six |
| in two units against three: heavy foot; spears (36 each) | 11 to 24; 10 to 22 | |
| ten units of 70 spears against two of 350 (36) | 20 to 15 | today 0 to 12, in two steps |
| equal heavy foot, three against three (18) | 6 to 10, 2 both | none undecided; about 45 steps, the third clash |
| equal pikes (12) | 5 to 5 | 2 undecided; the fifth or sixth clash |
| equal spears; levies; light foot (18 each) | 10 to 5; 7 to 0; 11 to 6 | all inside the first clash; 12 to 14% lost; many battles where both broke |
| the mixed armies of 5,200 (18) | 9 to 5, 4 both | the third clash |
| heavy foot with 600 horse against heavy foot (36) | 28 to 4 | |
| heavy foot, four against three (36); six against three (24) | 33 to 1; 24 to 0 | still too certain |
| levies against heavy foot (24) | 0 to 24 | |
| three in line and one held back, against four in line (36) | 9 to 25 | on `main` 1 to 12 |
| Cannae, opened as close as today (24) | Rome 20, Carthage 4 | |
| Cannae, opened at 240 metres (12) | Rome 3, Carthage 1 | 8 without a winner |

**Does it achieve the principle? Not yet.** More units no longer win as such, and the smallest units no longer run untouched: the advantage has gone from about nine in ten to nowhere steady. But grouping still tilts a battle by as much as two to one, now one way and now the other, and in the repository's own test with bodies of 1,200 to 1,800 the force cut in three still does worse than the same force
whole (0 wins of 12 against 5, 2 against 8, 4 against 8). I watched why in one battle: units in one line shove forward one at a time, the line staggers, and each small unit's side lies open. That is the keeping of a line, step 5 of question 9. If step 1 cannot pass its own check without it, that part comes forward into step 1; nothing goes to `main` while the check fails.

**Is the order of the armies cured?** Nearly. Over all the decided battles in this table except Cannae the army named first won 277 and the other 240, which chance would do about one time in ten. The builder should look for a second, smaller cause.

*Which of my earlier mixed-army figures stand.* Foot with horse against foot: yes. I had given 27 of 30 and 18 of 20 with the horse's side always first; both ways round it is 28 to 6 on `main` and 28 to 4 now. Cannae: no. On `main` Rome won 7 to 3 as recorded, but 3 to 3, and 4 without a winner, handed over the other way. Every Cannae figure I gave before this one should be read as unproven.

What the rule still does not do:
- **Lightly armoured foot die too fast, and heavy foot too slowly.** The figure for how much killing there is in a front fight (0.1) was never fitted, and **no one figure will do**. At a fifth of it equal spears fought into a second clash and lost 5 per cent, equal light foot 7. Heavy foot need six times it to lose 7. Armour makes about thirty times the
  difference between men in a line, because the figures come from duels. (Measured with the first form of the rule.)
- **A reserve does not pay.** At a lull no computed commander is ever asked anything (the lists of who decides and at which moments are empty), so nobody sends it in.
- **Numbers are too certain, and Cannae is not Cannae.** Both wait on the later steps.

**Precedent and history.**
- The repository's research note on battles (`research/historical/mass_battle_casualties_and_results_grounding.md`, whose author read Krentz 1985 and Sabin 2000 whole; I read the note): battles not decided at the first shock
  "often dragged on for an hour or more". Collapse came from a breached line, a shock such as a general's death, "or the sheer accumulation of casualties and fatigue". Fresh men against tired ones "gave the Romans such an
  edge". **No source gives a share of losses at which men break**, so any threshold is ours, and a rule is better than a number nobody can defend.
- War games reached the same rule. In *Hail Caesar* the army breaks when more than half its divisions are broken; in *Lost Battles* units go from fresh to spent to shattered, and the leading unit rotates out when spent (both
  from the repository's war-game notes, the first from search excerpts only).

> **DECISION.** An army holds as long as it has steady, fresh men to put in front, and breaks when there are none left to put in and more of its line has given way than still stands; cutting the same men into more units gives a commander more orders to give, and never makes them hold longer. Between equals that should take two to four clashes, with a lull after each in which a reserve can be sent
> in, while a hard charge, a blow in the flank or long odds can end it in the first.

**The questions under it, answered.**
1. **Standing cell by cell lands, with this rule, and not as it is held.** It was held chiefly because Carthage broke every time at Cannae. That was the wrong test for it: the armies open so close that the battle is over before the horse has gone anywhere. Two things land in the same step: this rule, and the first fitting of the killing figure for light and for
   heavy foot, so that quick slaughter does not reach play.
   **Each struck cell judges from where its own men are looking whether it is struck in front, flank or rear,** not from its unit's front. That reading was written once (`_cell_arcs`, on `claude/mb-standing-wip`) and dropped because marching cells then faced the wrong way; that has been mended. I put it back and measured: plain battles do not change. It is also the only reading that fits Jordan's statements that each cell has its own facing and that turning takes time: a man who has turned to meet the blow is no longer struck in the flank.
2. **Tiredness alone may break men, but only men with nobody fresh behind them.** This is the closest any answer here comes to one of Jordan's rulings, and I read it as beside the ruling and not against it. Jordan's 15 to 30 per cent is put back as the point at which *losses* break a unit, and nobody holds beyond 30. The new thing is one more occasion for the
   standing roll Jordan already approved. Without it equal lines of heavy foot never decide, and Jordan's statements also have the front living on the men behind it. If this reading is wrong, the rest of the rule still works for shocks and reserves, and equal lines go on standing until night.
3. **Trapped men do not fight harder.** The sources disagree: Vegetius and others advise leaving a door open; at Cannae the ring simply killed (the audit, part 4, section 7). They simply cannot run. A closed ring therefore costs the winner time and yields prisoners, an open one
   gives a quicker rout and a longer chase, and that is choice enough without a bonus.
4. **A flank blow is felt at the first touch**, by the cells it touches. The audit asked whether to wait six steps because one roll then broke a whole unit; now a few cells failing cannot.
5. **Hannibal's cavalry** has three things against it, in this order: the battle ends in 24 seconds; the armies open three cells apart, about eighteen metres; and a unit that has beaten its enemy is given nowhere to go next. The first is answered here, the
   other two in question 9. Nothing is to be tuned until Cannae comes out right.
6. **The same men in one block or two.** They should do the same, and the table of causes above is why they do not. The split side does not always lose: on `main` two units of 1,000 beat one of 2,000 ten times in ten, while small bodies cut in three sometimes did far better than the whole and sometimes far worse.

**How long that is.** A clash and its lull stand for about a quarter of an hour, so equals fight for half an hour to an hour. This is only how the report speaks of time; nothing counts it.

**The bar to judge it by.** The card's bar misread one source. Krentz's 14 per cent for losers and 5 for winners are for the *whole battle, flight included*, not "before the chase".

| case | what should happen |
|---|---|
| equal lines | near even; decided past the first clash; rarely undecided |
| winner's losses | about 3 to 10 per cent |
| loser's losses, flight included | about 10 to 20 per cent; half or more when ridden down or trapped |
| two to one | the larger side usually, not always |
| foot with horse against foot | wins more often than not |
| one unit in reserve against the same men all in line | near even; better in a long fight |
| the same men in more or fewer units | near even, 35 to 65 in a hundred |
| the same two armies handed over the other way round | the same answer |
| equal pikes | decided more often than not; nobody stands beyond 30 per cent lost |
| Cannae | Rome breaks in most battles, Carthage in few; read, never fitted |

Beside these stand the nine cases of `run_cases.py`, which Jordan's session on battles is building on `claude/pensive-thompson-tavp54`, each with a control arm. The rule must meet both.

**What it changes, in the least code.** On the held branch, in the scratch copy, it came to about a hundred lines, and it deletes three tuned figures.
- `Unit.broken_cell_share` counts the men in columns that have no steady cell left, and the share at which a unit breaks (`CELL_BREAK_ROUT_FRAC`) is deleted in both places that ask it, every step and every sixth step.
- `core/state.py`: `_stochastic_break`, the unit's own point between 15 and 30 per cent, comes back from `main`; the same draw is made for each column. `UNIT_ROUT_FLOOR` (80 men) is deleted.
- `Army.derive_rout`: more than half of the army's men in columns that are gone, and either no formed unit that has not fought or a lull gone by since. The swept figure 0.6 (ED-MB-0071) is deleted.
- `orchestration.stand_strain`: the once-a-clash roll for spent columns, on the base difficulty already in `troops.yaml`. No new number. `support_strain` weighs a side by the share of the unit's men struck.
- `stand_sites`: `_cell_arcs` in place of the unit's side, already written; there and in `_contact_face`, half a cell ahead is the front.
- `DEPLOY_GAP` from 1 to 0 for a line. `_relax_bodies`: no answer that depends on which army is listed first. I averaged two orders, which doubled the time of that step; the builder should find a cheaper way with the same property.
- A broken unit raises no shock (`resolve_engagements`).
- Computed commanders are asked at each lull, from the short list the lull already offers, by the estimate question 4 uses. At the lull after its line has gone, an army with a reserve standing sends it in or leaves the field behind it; a player is asked the same.
- `systems/mass_battle/sim/mirror_probe.py` is run on a mixed army too. It reads clean today because it uses one body of heavy foot.
- [ASSUMPTION: the killing figure. Fit it by measurement to the bar above, once with unarmoured and light foot and once with heavy. If one figure cannot meet both, as I found, what armour is worth in a press must come down from what it is worth in a duel; that is a change to how the table is read, not to the table.]

**What it rests on.** Question 9 for the order; question 1 for there being battles at all.

**What would show it is wrong.** In a hundred equal battles of any one kind of foot more than one in ten is undecided at the last lull, or either side wins fewer than 35 or more than 65 of those decided; the same men in more units, or fewer, fall outside 35 to 65; either army does better for being listed first; an army that keeps a unit back loses to the same army
all in line more than twice in three once commanders are asked; or a deep unit always loses to a wide one of the same men.

**How sure.** High on the principle: Jordan's words settle it. High on the cause of the order fault: swapping one step moved it, and mending it all but cured it. **Medium to low on the rule in full:** it is better than today on grouping, on the order of the armies, on very small units, on reserves and on equal heavy foot; it is no better on numbers or the pace of killing, and a little worse on equal pikes, which `main` always decides. It still fails its own bar. It is a direction to build in and not a thing to ship. It ran only in a
scratch copy, in 12 to 60 battles a case, without the test suite; I did not try it with a fallen general, a feint or a siege. The coordinating session's figures for the held branch (equal foot decided in 4 to 9 steps at 1 to 2 per cent lost, foot and horse winning 13 in 60) are not what I measured in these battles; the forces must have differed, and the builder should run
both sets.

---

## 9. The order in which the rest of the movement and formation audit is built

**The question.** The audit of 25 December (`proposals/2026-12-25-mb-movement-formation-frontage-audit.md` and its four further parts) decided about twenty changes to how units move, turn and support one another, and gave an order of building. Some are built
and some were overruled afterwards. In what order should the rest come?

**Where it stands.**

| | what |
|---|---|
| built on `main` | a unit's blocks no longer stop one another on the march; discipline no longer slows a march; blocks face the way their unit faces (ED-MB-0169); a chase really chases (ED-MB-0170); losses fall block by block |
| built but held | each block stands or breaks for itself, and a unit struck from two sides tires and breaks sooner (`support_strain`; both ED-MB-0168) |
| overruled by Jordan (ED-MB-0167) | one roll for the whole unit taken after six steps, and "strain" as that one roll's difficulty |
| left | everything below |

**Rulings that bear on it.** Jordan's eleven statements of how a formation works, and ED-MB-0167. Fields must be able to end (ED-MB-0031, A-61). A war's cost and people's choices must show on the screen (A-81).

**The options.**
- *The audit's own order:* movement first, breaking last. Best case: each step can be judged by eye before the outcome of battles moves. Its reason for putting breaking last was the single roll with "strain" in it, and that has been overruled.
- *Breaking first, then movement.* Best case: every later step is then measured in battles that really end. Against it: Cannae will look wrong for a while.
- *All at once.* Nobody could tell which change did what.

**What decides between them.** Runs on the held branch, at today's opening distance and at the audit's 240 metres. Equal lines were never decided at either distance without question 8's rule (0 of 10 and 0 of 6), and with it nearly always at both (30 of 30, and 9 of 10). Six units against three were decided at
either distance with or without it (8 to 10 of 10). So the rule does not need the distance, and the distance does not cure the fault the rule cures. Beside that, breaking on one roll goes against a ruling of Jordan's that stands today, and every later step can only be judged in battles that end. The rule goes first.

**Precedent.** The audit's part 3 set the eleven statements beside nearly fifty histories, studies and rule sets, and I add none. What I take from it is that depth buys *endurance*, not a harder blow, and that relief of whole units is well attested while a steady exchange of fit men in the ranks is not. That is why relief between units is not left
to the end as a luxury.

> **DECISION.** First make battles end for the right reason and let commanders send in their reserves; then give armies room to manoeuvre; then make men turn, support and wrap round an enemy as real formations do. Each step is one change, measured by itself, and none is adjusted to make a famous battle come out.

| step | what a player would see | the audit's names for it | it is right when |
|---|---|---|---|
| 0 | nothing: an old plan is deleted, with its line in the ledger of retired files | B4 | the old path resolves |
| 1 | armies break when they have nobody fresh left, and not on one roll or by the count of their units; which army is listed first makes no difference; each struck block judges its own side by where its men look | question 8 whole: ED-MB-0168, `_cell_arcs`, sides judged by place (the reading in A3), A6, no gap in a close line, an even pushing apart, and a first fitting of the killing figure for light and for heavy foot | question 8's bar for equal foot, pikes included, both ways round; the same men in more or fewer units stay between 35 and 65 in a hundred. My scratch copy still fails that at up to two to one. If the builder's does too, the keeping of a line comes forward from step 5, and nothing goes to `main` until the check passes |
| 2 | at each lull every commander, played or not, may send in a reserve, relieve a tired unit, press or withdraw | the empty lists of who decides and when | an army with a reserve does better than the same men all in line in a long fight. With step 1 alone it still loses 25 to 9, and on `main` 12 to 1 |
| 3 | armies open 240 metres apart, and the walk forward does not use up the battle's time | A4 | no more battles are undecided than at step 2; two armies that both hold end the day without a fight |
| 4 | broken men leave by whatever way is open; those with no way out are cut down or taken | A1 | in a closed ring nobody gets away; the larger side still wins 70 in 100 or more at two to one |
| 5 | a unit has one front, set by its commander, and units in a line keep the line instead of shoving forward one at a time; a wheel takes the time its width needs; a unit that has won goes on to the next enemy; one that gives ground keeps its shape | C1, A2a, A2b, the rest of A3, and the fault that a retreating unit stretches | sliding an attacker along a side in quarter-blocks never changes which side is struck; the same men in one, two, three or six units win within the test's own margin, small bodies included; at Cannae the horse reaches the Roman rear |
| 6 | word of an attack runs through the unit, men turn to meet it, and only men facing an enemy strike | C3, B1, C10 | a unit struck in the rear does nothing at first and fights back fully once it has turned |
| 7 | tired and fallen men are replaced from the block behind, and an attack from two sides hollows the middle. The strain that step 1 lands is a stand-in for this, and is deleted here | C2 with B2 | two attacks at opposite ends tire a unit faster than two side by side; a deep unit lasts longer and hits no harder, and yet equal pikes break in most battles |
| 8 | battles cost what battles cost | the killing figure fitted again and for good, with the escape and the chase | question 8's bar for losses |
| 9 | idle blocks close round an enemy's end | C6 | a wide line beats a narrow one of the same men, without leaving a front one block deep |
| 10 | whole units change places in good order, and can be caught doing it | B3; step 2 gives the simple form | a relieved unit ends fresher than one that is not |

**Three points about the order.**
- Step 5 is one change because the audit found that any part of it alone leaves two ideas of what a unit's front is. I move one part forward all the same, the judging of sides by place: without it, step 1 rewards whoever cuts their men into more units. The stretching and staggering faults join step 5, since they too are about keeping shape.
- Step 4 must come before step 5: a unit cannot go on to its next enemy while the one it has broken still stands in its way.
- The strain of being attacked from two sides is already built on the held branch and lands with step 1, weighed by the men struck. It is Jordan's own point that a pincer has the largest effect, and in an early trial without it six small units lost to three large ones 29 to 3.
- The killing is fitted twice, at step 1 and at step 8. Once would be better, but today equal spears lose a quarter of both armies in a clash or two, and nothing about how long battles last can be judged until that is roughly right. The last fitting waits for step 7, because who is fighting, and how full the front is, decide how many die.
- The reading of flank by each block's own facing also belongs in step 1. It is what a block's own roll should ask.

**Older findings, weighed.** From the coordinating session's reading of past reports.

| finding | what I make of it |
|---|---|
| 6,000 spearmen won 0 of 120 attacks on 3,000 | out of date: 19 of 20 on `main` today (question 8) |
| levies never close with one another | out of date: equal levies all decide; 9,000 beat 3,000 in 10 of 10 |
| medium armour does worse than none against a dagger | still true in the table the battles read: the share felled at the first exchange is 3.0 per cent with no armour, 3.8 light, 4.4 medium, 2.7 heavy; a mace shows a little of the same. It comes from the duel, so the duel's owner mends it and the table is then measured again, before step 8 |
| a marshal's fall-back order changes 3 of a defender's 40 battles | step 2 decides whether it matters. An order nobody is ever asked about cannot be judged |
| light foot sent round a block of pikes gains little (262 of 400, against 249 in line) | the armies were mixed, so the order fault may be in it. Fight it again after step 1, both ways round; then it is the check for step 5, with step 9 after it. If going round still does not pay then, something is wrong with the flank and not with the light foot |
| adding numbers up more exactly made one Cannae battle end with nobody hurt | a battle that hangs on a rounding error is a deadlock. Step 1 removes most deadlocks; run that battle both ways afterwards. I did not run it |

**What it rests on.** Question 8 for step 1; question 1, since today only 1 march in 60 has a soldier in it and none of this would be seen. If work must be shared out, question 1 and steps 1 and 2 are worth more to a player than all the rest together.

**What would show it is wrong.** A step fails its check and passes only when a later one is added: then those two belong together and the order is mistaken there. Or, after step 5, the horse at Cannae still does not reach the Roman rear.

**How sure.** High that breaking comes before manoeuvre: the rule is owed already, and until it lands no battle figure for mixed armies or uneven numbers of units can be trusted. High that commanders' choices follow at once. Medium on steps 5 to 7, which follow the audit's own reasons; I tried none of them. Low on where step 9 falls.

---

## 10. Whether a march may carry its lord, or a whole court, along unasked

**The question.** When someone orders a march, who goes with them?

**Today.** Every member of the faction who happens to be in the same town, whoever they are, from the day the order is given until the army arrives. I had the Crown's marshal order a march on the first day, in each of the three worlds. With them went the
King, the Queen (regent in waiting), the heir, the princess, the lord steward and one more: the whole government, on the road for weeks. None of them is sworn to the marshal. In the audit's play as the King, it happened to the player,
who was not asked and not told, and whose plans were struck out. In the audit's 32 season-runs, 67 people of name were carried off by someone else's march.

It was built so because each person of name counted as a thousand soldiers. Question 1 ends that, so nothing is lost by leaving them at home.

**Rulings that bear on it.**
- **"A seat orders its sworn men, holders of seats it may revoke, and the unseated in its land; a writ to a superior is a petition"** (A-22). A marshal cannot order the King anywhere. This settles the first half of the question.
- An order to go somewhere is answered by the person ordered, who may refuse; the game is already built so for every other order (`comply`, in `loop/effects_migration.py`).
- "Retainers fight; a vassal's oath yields men" (`queries/world_q.py`, `seat_people_at`, a builder's words under the plan). Nothing Jordan has said takes a court to war.

**The options.**
- *Ask everyone.* Fair to all, but a dozen questions for each march, and computed people would mostly be asked to do nothing useful.
- *Take whoever the marcher may command* (A-22's list, whole). Lawful, but the King may command his whole court, so his heir and his ministers would still vanish with him by default, and the realm would stop.
- *Take only those who serve.* The army's men and officers, and those sworn to the seat that marches. Anyone else goes if they choose to, or are ordered to and agree.

> **DECISION.** A march takes only those who serve in it: the soldiers, their officers, and people sworn to the one who marches. Lords, families and ministers stay unless they choose to go. If the player is one of those who serve, they are asked, and refusing is remembered as disobeying an
> order.

The rest of the rule:
1. A king who wants to lead goes by his own order. An army whose paper he holds stays with him, so his marshal can march it only once he has handed over its command. Who holds the army becomes a choice with weight.
2. In defence nothing changes: whoever is in a town when it is attacked is in it.
3. Someone near death or in custody cannot be taken at all (question 2).

**What it changes, in the least code.** In `loop/sides.py::sides_of`, the company that sets out is the people sworn to the seat, its guard, and the officers named on the army's rows. The line that adds every member of the faction present
(`seat_people_at`'s first half, for a march) is deleted, and so is its use from a land's own ground. The question to a player uses the yes, no or later that callers already get.

**What it rests on.** Question 1 for the first part. D12 reached the same answer and leaves the rule to this question: everyone of name is asked, except those sworn to serve in that army. The giving of an army's command must be on a ruler's list; the paper can already be handed to another (`give`), and I did not test whether a computed king ever does it.
If none does, the Crown's army never marches without the King.

**What would show it is wrong.** In three worlds over four seasons any person of name is on the road with a march they neither ordered, nor swore to serve, nor hold a post in; or armies stop marching because no commander ever has one.

**How sure.** High. A-22 decides the marshal and the King, and question 1 removes the only reason for the rest.

---

## 11. Who may declare a war

**The question.** The present plan lets only a power's head declare war, builds that as a change that can be taken out again, and asks whether it is Jordan's. What of a lord who wants a war the head does not?

**Today.** The head alone declares, or, in a power that has no head's seat, any member with men to lead. Nobody else can so much as ask: the idea of a war is never put to them.

| three worlds, three seasons each | by a head | by someone else |
|---|---|---|
| wars declared | 10 | 0 |
| marches ordered, against a power theirs was at war with | 28 | 36 |
| marches ordered on another's land with no such war | 5 | 4 |
| marches ordered on their own side's land, or on land nobody held | 6 | 6 |

So a lord already may ride against a neighbour without a war, and it happened four times. Nothing marks it as a private quarrel, and nobody has to answer for it.

**Rulings that bear on it.** None decides the question. The ledger row on pardons and surrender says in so many words that it rules nothing "on who may declare war" (ED-FA-0080). The code calls the present rule "approved for now by Jordan"; the plan's own note calls it "our call; no words of Jordan's were found for either half". Either way the answer below keeps its core. What surrounds it is firm:
- The seats that wage a war end it (A-20). So people other than the head already have a say in war.
- A seat orders those below it, and "a writ to a superior is a petition" (A-22). So a lord cannot commit their head to anything; they can ask.
- No declaration is needed to march: "sending your military into another's territory is a pretty clear sign of aggression" (A-58). A claim or a grievance is reason enough to think of it (A-74), and the want of a claim never forbids it (A-103).
- Land taken by a winning attacker who marched for it passes, with its seats (A-57, A-58).

**The options.**
- *The head alone (built).* Wars are few and are acts of state. But a lord with a real wrong has nothing to do except ride off without a word, and a player who is not a head has no part in the largest decision in the game.
- *Anyone with soldiers.* Lively and local. The plan's own note records that four of five wars in some earlier runs were begun by people who were not heads. But then a border captain binds a king to a war, against A-22.
- *A vote of the power's leaders.* This is *Bannerlord*'s way: a vassal proposes, the clan leaders vote, and "the ruler has the ultimate word" at a price that grows with the majority overruled ([developers' blog, reprinted](https://www.gamebanshee.com/3whda), and a [player's guide](https://gamerempire.net/mount-blade-2-bannerlord-how-to-declare-war/), both read). It needs a council in every power,
  and most have none that sits.
- *The head declares; any lord may call for it; a lord refused may still pursue their own quarrel, at their own risk.* Uses what exists, and gives the refusal somewhere to go.

**History.** Both kinds of war lived side by side. In the German lands a feud was a recognized way to pursue a claim, and not only for nobles, until 1495, when the diet at Worms "abolished the traditional right to wage private warfare" ([Feud](https://en.wikipedia.org/wiki/Feud), read in part) and claims "were henceforth no longer to be decided in battle, but confirmed
through legal process" ([Ewiger Landfriede](https://en.wikipedia.org/wiki/Ewiger_Landfriede), read), though feuds went on for decades. It is a realm like that, with courts that work badly and lords who have men, that the game describes. The lawyers' doctrine that a true war needs a prince's authority I know only from memory. In *Crusader Kings III* vassals may fight one another unless the crown is strong
enough to forbid it (search summary only).

> **DECISION.** Only the head of a power can take it to war. Anyone who holds a post in it may call for one by naming what it is for, and the head must answer yes, no or not yet; a lord who is refused, or left a season without an answer, may drop it, press the head, or ride out on their own quarrel with their own men, and then the quarrel is theirs and so is the price.

The rest of the rule:
1. **A war begins when the head and someone with soldiers are both behind it,** whichever spoke first. A king with an army is both at once. A head with no soldiers, like the Church's, calls and waits for someone who has them. A lord calls and waits for the head. The head's word is asked for when the war begins and never again: after that A-20 holds, those who wage it end it, and it passes to whoever succeeds them.
2. **The call** names a place or a wrong, as in question 3. It reaches the head as a petition, and a no is remembered by the one who asked. Silence for a season counts as a no.
3. **Pressing the head.** The caller may ask again with something new, win over others who will ask too, or join those who would unseat the head, where the head can be unseated: a king by C5's motion, after a petition ignored for a season. The critic finds that a duke's title can be taken only by a monarch who holds the duchy, and that nobody may judge the Confessor or dismiss the Order's Grand Master; against those heads the choice is to drop it or ride.
4. **The private quarrel.** The lord marches with the men on their own army's paper and their own guard. It opens no war and binds nobody else in their power. The head may forbid it beforehand; going anyway is disobedience, for which a post can be taken away as now. The entry is judged as any other (A-68).
5. **The injured side chooses its answer:** ask the lord's head for redress, ride back, or declare war on the power, naming that lord as the person who did the wrong (question 3 allows exactly this). The head must then give the lord up, pay, or shelter them and fight. That choice is the reason to have the rule.
   **A peace can end a private quarrel as well as a war,** between the lord and the injured side, and settle any land taken; as C9 and D5 are written it is offered "on a war only".
6. **Land won on a private march** passes as Jordan ruled. It becomes the power's, so the head gains from the disobedience and must decide whether to give it back.
7. If the head is a prisoner or the seat is empty, nobody can declare for that power until someone holds the seat, or a regent holds its powers. A captive ruler can still agree to a peace: A-23 suspends what they do through their seat, not their word. Defending oneself never needed a declaration.
8. A power with no head's seat goes on as now: any member with soldiers declares.

**What it changes, in the least code.**
- `gate.may_declare` stays as it is and is no longer "removable". Beside it, `declare` is open to anyone holding a seat of the power. Theirs makes the same record with their own name on it.
- `world_q.at_war` gains one condition: where the declaring power has a head's seat, a head of it put their name to the war at its beginning. It reads that this was once done, never whether the seat's present holder has done it, or every succession would switch the war off. The head does so by the act that already exists for joining a cause (`commit`), when the call is put to them with yes, no or not yet, as question 3 puts peace.
- The three places that make a head think of war (`war_targets`, `grievance_creeds`, `claim_creeds`) are asked of any seat-holder.
- A private march needs nothing new. The offers to the injured side come from question 3's rule that a person may be the aim of a war.
- [ASSUMPTION: a season's silence is a no; it matches C5's and is not measured.]

**What it rests on.** Questions 1 and 3; the audit's repair that lets rulers answer what is put to them; C5 for a king. **The one doubt** is point 6: if private raids turn out to be how powers grow, heads will have every reason to refuse in public and profit in silence. That is good intrigue if it is seldom, and a loophole if it is usual.

**What would show it is wrong.** Over four seasons at three worlds: no lord ever calls; or heads say yes to more than nine calls in ten, or to none; or more land changes hands by private marches than by war; or a power finds itself at war without its head having agreed.

**How sure.** High that the head alone commits a power, and that others may ask: A-22 says both. High that a lord may ride out alone, since A-58, A-74 and A-103 already allow it and it happens today. Medium on how often a head will say yes; nothing has been tried.
