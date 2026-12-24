# Making the verbs work in play

## Status: PROPOSED. Input to the next plan; nothing here is built.

**Verdict.** Most of the 75 verbs already work when tried by hand. They fail in play for a small number of shared
reasons, and each reason has one place in the code where it can be repaired. Repair those first, in the order of
dependencies in `03_order.md`, and measure before doing anything to a single verb.

**Recommendation.** Take the shared changes in `02_changes.md` (twenty-three; one is held as half designed). About
half are corrections that hold under any design of time or content and can start now. The rest give people reasons to
act, and their effect should be read again once the days-based season you accepted is built. If the measure of breadth has not moved after the
reasons-to-act changes, stop.

This proposal was reviewed adversarially once and rewritten. It is a design. **One change in it has been seen to
work in the running game** (mending buildings). Everything else is designed and not run.

## Where this sits in the work

You described the work as filling content gaps, wiring in verbs, time and action budgets that make more verbs
available, and the era, regime and strife story. This is the second: wiring in verbs. It relies on, and does not
repeat, the days-based season (PRs #768 and #769), which you accepted on 24 December as the one to design around, and
the content proposal (PR #771). It carries out rulings of yours recorded on PR #773.

## What goes wrong today

From the verb check in PR #770: three starting worlds, four seasons each. Quoted, not recounted.

- 4,246 acts were chosen. 26% succeeded, 39% lost the dice and 35% were refused.
- 27 of the 75 verbs were never chosen. Ten were never offered, fourteen were offered and always outscored, three
  were queued and never reached.
- Tried by hand, 73 of the 75 succeeded at least once.

## What would change in play

| today | after |
|---|---|
| A judge hears of cases and never calls a court | A case waiting to be heard is a reason to call one |
| An officer is sent a warrant and never learns whom to arrest | The warrant's text reaches the officer it names |
| People obey alike whether they like or hate their lord | Liking whoever holds the seat that gave the order makes obeying likelier; hating them, less |
| Ignoring an order costs nothing | The person who gave it learns it went unanswered, and it counts against you |
| A dismissed officer standing in the room may fail to notice | Someone an act is done to, where word of it reaches them, does not have to roll to notice |
| An impossible act rolls dice, "fails", and is tried again | It is refused |
| A war has no practical way to end | Peace can be offered by letter or by envoy; a letter can be read by an enemy on the way |
| Ruined buildings stay ruined | People mend them |

The last row is the only one shown to work. In an earlier trial, mending was tried 6, 15 and 30 times in three
worlds and worked 3, 8 and 12 times, against none in six runs without the change. Five data rows were added
together in that trial, so it shows nothing about the other four.

## The one decision that is yours

Each open question was put through the five tests in `CLAUDE.md` §0 (superseded, irrelevant, answered by a design
document, by precedent, by what suits the code). One survives.

**When do the common people move?** Migration is about a quarter of everything that happens, mostly whole
communities moving again and again with no stated need.

- *Option A, recommended:* they move only when hungry, homeless or in danger. The map is steadier, and a crowd on
  the road means something is wrong where it came from.
- *Option B:* as now. The map keeps churning and other acts stay crowded out.

Why it is yours: you ruled migration one of the few heavy moves the common people have (A-56), and the two
options give visibly different worlds. Why it matters beyond migration: the plan's own search found that mending
stopped (88 tries to none) at the change that let common people move.

**Still yours, not asked here:** the threadwork rows (`tie`, `knot`, `thread_read`). Your ruling of 18 December
(ED-IN-0515) kept 25 other rows and named these as yours; your ruling of 24 December settled `pardon`, `surrender`
and `succeed` and left threadwork alone.

## Calls taken, yours to overrule

| call | basis |
|---|---|
| A crown court sentences to custody; a church court to a ban on office and oaths. The offence list in PR #771 chooses otherwise when it lands | precedent: the forms in `arrangements.yaml` already say this, and every church form is a ban. A ban sends nobody away |
| A person may lie about **who** did a deed, once courts work | precedent: D-44 and D-45, closed by the five tests and not by you ("only people cause errors"; wrong conclusions come from lies and forgeries) |
| An ordinary journey is slowed by a bad throw, not turned back | the code: next door fails 64% of the time, which no design asks for. H-1343 records the difficulty as yours to correct, so this is the likeliest call to overrule |
| An order left unanswered counts the same as an open refusal in what the sender holds against you | the code: the ignored petition already works this way. No ruling or research was found either way |
| Three seasons of defiance before dismissal is prompted | the code and ED-IN-0047: suspicion is meant to build |
| The head of a faction may declare war if **any** seat of that faction can wage it | needed for the Church: its head cannot send troops, two of its other seats can. Otherwise "only a head declares" would leave the Church unable to declare at all |
| Verb names in code are not changed; only the words on screen | renaming changes that verb's dice and leaves old saves naming an unknown verb |

## Followed here

| what | standing |
|---|---|
| Peace by letter and by envoy (ED-FA-0058); feeling toward a lord affects obedience, and disobedience has consequences (ED-FA-0059) | your rulings of 23 December; ratified on PR #773, still `proposed` on this branch |
| A slate is a plan; five meetings and fights **started** per person; an order may be given after the season opens and goes to someone under you; changing a standing rule of a place or office you run takes no days and no count | your answers of 24 December, on PR #773 |
| Keep the verb rows; `restore` and `revoke` at zero are regressions to repair (ED-IN-0515) | your ruling of 18 December |
| Rulers may pardon prisoners, the losing side in a war may surrender, heirs may inherit a title | your ruling of 24 December, on PR #773 (its ledger row is not on this branch). It says these three are in the game; it does not say how they work. They are designed in `05_court_custody_seats.md` and `07_force_land_goods.md` |
| The season is ninety days: five meetings or fights and five written pieces, travel and long jobs use up days, orders to people under you are free; day lengths adjustable | accepted by you on 24 December as the one to design around, on PR #773 |
| Rows, not new scoring code (ED-FA-0057); one question at a time (A-48) | your rulings |
| Suspicion builds and is worked off by obeying (ED-IN-0047); fighting is exceptional (ED-IN-0337, ED-IN-0340) | your rulings |
| Only a faction's head declares war; a pardon lifts the sentence and leaves the verdict standing; theft is out of scope | recommendations in the v16 plan, approved on 16 December by your "Approve rulings". The plan marks as its own assumption that this covered them, and left their rows deferred |
| The council's licence for a levy stays (ED-WR-0025) | decided under your delegation; overrulable |
| Foreign powers act by envoys and trade, without armies; groups are not tried (PR #771) | your answers of 24 December |

## The strongest objections

1. **Cut verbs instead.** Seventy-five is many, several do not do what their word says, and three are switched off
   or raise an error. *Answer:* you ruled on 18 December to keep the rows, because a zero is a missing feed and not
   a dead verb. The proposal follows that. It names which rows remain yours (above).
2. **Fix how people choose first.** Feeling toward a person decides 1,953 of 4,246 acts; character and goals
   decide 14. More prompt rows are more hand-set weights. *Conceded in part.* Rows are the ruled route
   (ED-FA-0057), and whether character should weigh more cannot be judged while most reasons are missing. But this
   proposal does not make people act more from who they are, and two requirements ask for that. It should be the
   next question after the reasons-to-act changes are read.
3. **Wait for time and content.** Counting in days changes what is crowded out. *Answer:* the corrections do not
   depend on it. The prompt rows do, and `03_order.md` says so.
4. **Rebuild around plans people hold.** *Answer:* a new subsystem, when one data row has been seen to move a dead
   verb. The stop rule tests whether rows are enough.
5. **Nothing can be measured.** The tool for balance over a campaign is retired with no successor. *Conceded.*
   This proposal claims only that something happens where it did not. It sets no rates.

## What is not verified

- No season was run with any change in place, apart from the mending trial.
- The figures from PR #770, and each verb's "today" line, are quoted from that check.
- Whether a person sent an order knows which seat sent it (`02_changes.md`, change 14).
- The fold rule in change 4 was checked by reading and by a scan of the effect functions, not by running it.
- Three seeds can show whether something happens. They cannot show how often.

## The parts

| file | for |
|---|---|
| `01_architecture.md` | where each behaviour lives, what the changes cost in saves and in the Godot port |
| `02_changes.md` | each shared change: owner, today, change, test, what would show it failed, size |
| `03_order.md` | what must land before what |
| `04_choice.md` | why people choose what they choose |
| `05_court_custody_seats.md` | 23 verbs |
| `06_information_papers_bonds.md` | 23 verbs |
| `07_force_land_goods.md` | 29 verbs |
