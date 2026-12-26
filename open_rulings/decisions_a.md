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
| 3 | what a war is for | Name what you want: a place, or a person who wronged you. Your enemy is whoever holds it. When it is won, both sides' leaders are pressed to make peace, and decide. No war on a power without land | high; medium on which places may be named |
| 4 | two enemy armies meet on a road | They fight there, in the open, for no land. Either commander may turn back instead | high |
| 5 | a drawn or beaten army is home the same day | Keep it (ruled for draws, extended to defeats). It comes home tired and does not march again that season | certain for draws, high for defeats |
| 6 | may Altonia conquer | No, by Jordan's ruling: envoys, trade and money, no armies for now. Nor can the realm march on Altonia. No rule names it: a march needs men, and may only aim at land in the realm | certain; high |
| 7 | does an empty store hold an army back | It does not stop an army setting out or shrink it in battle; the switched-off rule is deleted. It stops an army staying: abroad it eats from its lord's stores, and unfed men go home | high; medium on how much soldiers eat |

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
2. **Only those with soldiers begin a war.** A head who has none, such as the Church's today, can call for one, as the game already has it; it starts when someone
   with soldiers takes it up, and by A-20 nobody is bound to.
3. **What may be named.** A place claimed or lost before; a place of the rival's bordering your own land; or the person who did you a named wrong. The first and last
   are remembered as just cause, the middle one as conquest, and people judge the declarer accordingly.
4. **When it is met.** A place: the declarer's side holds it. A person: they are in the declarer's custody, dead, or have been forgiven. If the place passes to a third
   party, the war has lost its object and the same prompt is given.
5. The other side may answer a lost aim with a war of its own to get the place back. That is a new war with a stated aim, and a good story.

**What it changes, in the least code.**
- `declare` (`verb_table.yaml`, `_eff_declare`) is formed on the thing wanted and not on the enemy's name, and the enemy is read from it with
  `holder_faction_of`. The aim goes into the war record's empty `predicate`; no new field. This also cures the offers to declare war on a
  rumour (audit: 123 of 177 refusals), and rule 1 needs no check of its own.
- `war_fields` already limits a war fought over a claim to the claimed places (`claimed_rungs`). It reads the aim instead, and `claimed_rungs` is
  deleted.
- One new question, "is the aim met", stamped on the leaders of both sides beside `peace_offered`, and answered by a peace or by leaving the war.
- `gate.may_declare` asks for soldiers and not only for a seat that could raise them.
- **Depends on** the audit's faults 1 and 2: until a ruler offers something other than homage and hands the paper over, being pressed to make
  peace leads nowhere. Depends on question 1 for a town being worth a war, and on D's rulings on how public news travels: an aim is known when the war is.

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
4. An army on its own side's land eats at home as now. An army that sits before a town is abroad.

**What it changes, in the least code.**
- Delete `field_provisioning`, its bound, its debit at the battle, its refusal when a game is built, and the setting for which foods a field eats if nothing else reads it. `settlements.provision` keeps its one other caller.
- Delete the off arm of `standing_ration`. Its shortfall, already worked out in `loop/matter.py::_standing_ration`, is taken from the army's row as fled men.
- `seat_treasury` for an army reads the commander's seats together.
- Count an army's men together before rounding. Today each crowd's share rounds up by itself, so 3,750 men in nine groups eat as nine thousand.

**What it rests on.** Question 1 (armies that matter), and B's decision on how much food the realm grows: if stores empty everywhere, no war will outlast a season.

**What would show it is wrong.** Over eight seasons no army ever leaves enemy land for want of food; or every army abroad melts in its first season.

**How sure.** High on deleting the cap: it failed for a reason nobody had traced, and thinning an army on the day of battle is the least visible way to charge for food. Medium on ten to one.
