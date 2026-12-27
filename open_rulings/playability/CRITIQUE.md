# Critique of ADJUDICATION.md

**Verdict: the direction is right and most cuts hold, but do not show it to Jordan yet. The food verdict rests on a measurement that is false past the third season, the council design would seat rebels and foreigners and would hear no petitions, the materials cut leaves mining towns nothing to sell, and one verdict reverses a ruling of his without saying so.**

"Ran" = I ran it at `25686532`; scripts and outputs are in `/tmp/claude-0/s/236039572914/scratchpad/crit/`.

## Findings, worst first

### 1. §2.2(c), the crew table: "moved no town's hunger band" is true for three seasons and false after
The roster note it relies on says "seeds 0 to 2 over 3 seasons" (`engine/season/rosters.yaml`, `site_crew`). The realm starts with 2,400 grain and needs about 1,100 a season, so three seasons sit inside the opening stock. I ran ten seasons in which nobody acts (`food.py`):

| of 41 towns, number starving, by season 1–10 | crew on (shipped) | crew off (the verdict) |
|---|---|---|
| seed 0 | 0 0 0 0 18 14 19 26 21 26 | 0 throughout |
| seed 1 | 0 throughout | 0 throughout |
| seed 2 | 0 0 0 0 0 17 23 24 19 19 | 0 throughout |

- The adjudication's own overturn condition ("a run where the crew table moves a hunger band") is met.
- The crew table is currently what decides whether famine exists in two seeds of three. §7 calls hunger "the world's main unwatched drama", so (c) can quietly remove what §7 protects.
- It is also a live link between crowd size and food. ED-SE-0097's second sentence ("It will interact with cohort size") is not weighed.
- The base result matters too: with nobody acting, half the realm starves from about year two. No slice ran long enough to see it.

**Correction.** Drop "high" confidence and the "no hunger band" sentence. Say: "The table is unearned as detail, but it is holding food scarce. Remove it only with the harvest level re-set, checked over at least ten seasons." Limit of my run: nobody acts, so no levies, wars or repairs.

### 2. §2.2(a), "switch the year on": no values are given, and the only ones in the tree were never tested
- `season_terms` offers one unshipped arm: winter yield 0.25, others 1.0. That cuts the year's food by about 19%.
- Ran, seed 0, crew on: 27 towns starve in the first winter and 37 in the second.
- Ran with crew off as the verdict wants: 11, 0, 16, 37, 15, 15 from season 5.
- A year with the same total harvest (0.5, 1, 2, 0.5), crew off, gives nothing until season 9, then 21 and 16.

**Correction.** Keep the verdict, since ED-SE-0100 licenses it. Add: "the harvest moves to autumn with the year's total unchanged; (a), (b) and (c) are one change, tuned together." Medium confidence. Also say that ED-SE-0100 narrows A-54, his earlier ruling that weather, harvest and wear draw on one four-band ladder (`DECISIONS_ANSWERED.md:65`). The document never names A-54.

### 3. §2.12, the councils: three claims fail against the realm as built
**(a) The people.** "Filled first from the 13 named people who hold nothing" is presented as costing almost nobody. I listed them (`w2.py`):
- three are Restoration rebels, each with the goal "evade capture" (Vedel, Askeland, Hann);
- one is the Altonian whose goal is to conquer Valoria (Laskaris); another's allegiance is to foreign Schoenland;
- others include Edeyja, the commoner the play scenario uses, a Löwenritter and two Guild members.

The 12 "unseated" territories include Altonia itself (`terr_ALT`) and Schoenland's T16. The six "seated" ones mostly have court or church posts anchored there (T1 has 10 filled posts, none of them its governor), so they have no council either.

**(b) The petitions.** Point 4 says a petition stops at the council, and that judgment climbs. In code a petition stops only at a seat that holds the judging power (`petition_venue`, `world_q.py:834`; `BENCH_BASIS = "determine"`, `state/gate.py:209`). A council that cannot judge is walked straight past.

**(c) Lords already appear.** In one season people founded lordships over T3, T5, T6, T7 and T14 on their own (ran; three were filled). Twelve authored council seats beside them make two bodies for one job. The document does not mention this.

**Correction.** Replace point 1 with: "The body of a territory is its lord's seat, which play already creates, with that territory's crowds sworn to it. It holds the power to judge local matters; appeals, war and appointments climb. Who holds each is authored by faction; expect a few new named people." Delete the "13 people" sentence and the count of 12.

### 4. §2.12 covers land, not factions
ED-FA-0102, as recorded: "every faction has officials at every rung under its leader". ED-FA-0101 names religious leaders. The design gives 1 realm, 3 duchies, 18 territories, and nothing for the Church, Guilds, Löwenritter or Restoration. Slice E had recorded that the Church's head "has nobody sworn".

**Correction.** Add the Church explicitly (the Confessor's cardinals already hold seats; swear them to him). State that the smaller factions are not designed.

### 5. §2.12 point 2: "the crowd is the representative" leaves gaps and stretches ED-FA-0104
- Four of the 41 settlements have no crowd: S-101 to S-103, and Altonia's (ran). Three of the 54 crowds are guards. "54 crowds already live in the 41 settlements" hides both.
- ED-SE-0098 records that a crowd of two "dies whole" in famine, and 53 of 54 crowds are that size. The spokesman disappears exactly when the village most needs one.
- Jordan's pattern (ED-FA-0103) is nameless people "represented by one or two named characters". A nameless crowd speaking for itself is the reverse. The brief reads him as "one representative each".

The departure is disclosed, but only as a departure from a session's assumption. The steelman is good: 105 generated people would break ED-FA-0105. A middle route exists.

**Correction.** "Each settlement's crowd has a named spokesman as a label (a name on the crowd, not a person who is simulated). They become a person only when the player deals with them." If that is not wanted, put the choice in §6. It is a truer question than the present question 2.

### 6. §2.1 with §2.11: iron provinces end up with nothing to sell, and "lots" means nothing
- T3, T4, T7, T10 and T17 have mines and no field or harbour (ran). The verdict says "No stock", so only food and salt remain as goods. Under §2.11 money flows against goods, so these provinces buy food forever and earn nothing.
- ED-SE-0101, his ruling the same day, keeps surplus and deficit in goods. Slice A gave the reading that satisfies both (resources belong to the territory; a settlement may still store traded goods). The adjudication dropped it silently.
- Three levels are proposed ("none, some, lots") and the replacement reads only yes or no. That fails the document's own question 2.
- With "not cut off" reach, everyone not at war has everyone's iron. "Varfell has iron; we do not" is false in peacetime. The honest gain is "war can cut off our iron".
- The cut reaches every `works_cost` cell. That includes the grain stake a new hearth is founded with, and the roster refuses any plan with no price. Buildings become either free or unbuildable.

**Correction.** "Wood and iron are territory levels and are traded like food: a place with more earns from places that reach it. Nothing is mined or counted in the ground. Building costs money once money exists. The grain stake stays."

### 7. §2.4 reverses a ruling and does not say so
A-32, his recorded answer on news of a change of office: "A: realm-wide shipped; B built as the test arm" (`DECISIONS_ANSWERED.md:38`). The verdict ships B and describes A-32 only as having "named the local arm as a measured alternative".

It also buys less than implied. Ran, seed 0: total claims fall from 54,672 to 42,348 after one season and from 82,350 to 68,079 after two.

**Correction.** Leave what people know alone and filter what the player is shown (PRESENT-ONLY). Otherwise ask him to reverse A-32, with those figures. My recommendation is the first.

### 8. The weapon designer he asked for is missing from "where depth should grow"
His own example was "choosing your own weapon primitives". His 2026-12-14 direction was to "build the weapon designer from primitives" and let a user "define the primitives … and see its performance". §3 offers only picking from what a place stocks. §2.7 shows derived figures "not parts". It then cuts part `material`, citing "ED-SE-0099 says do not grow ore grades". That row says no such thing; the phrase is slice B's. Slice H says material passes as a weapon primitive if it changes how the weapon behaves.

**Correction.** Add to §3: "Design a weapon: a few parts to choose (head, length, grip, guard), with the derived figures shown as you change them." Reword material: "does nothing today; delete it or make it a design choice". Remove the false citation.

### 9. §2.11 is a new system and is called none
§5 says "no new store, gauge or table". §2.11 adds money in each settlement, priced automatic trade, debt, and powers to tax or forbid. ED-SE-0101 requires much of this, so keep it, but label it. ED-SE-0101 also marks as unsettled "which trade happens by itself and which a person arranges". The adjudication decides that ("Trade is not something the player does by hand") without marking it as its own choice.

**Correction.** Say: "This is the one addition. It is required by the ruling. That it runs by itself is our choice; say if wrong."

### 10. §6 question 2 is not a question, and its costing leaves out the main cost
- Its recommendation is to keep what he ruled. That is answered already; remove it.
- "Fifty a season is minutes" counts battles only. A commander weighing a march fights 40 imagined battles (`believed_field_samples=40`, `fixtures.py:1258`). At the quoted five seconds that is over three minutes per march considered.
- The §2.8 replacement for the odds display is those same 40, against §1's "never run it hundreds of times".

**Correction.** Move this to §2.8: "the estimate, not the battle, is the cost; 40 is cheaper, and still too slow at full army size."

### 11. The test is applied by two standards
Question 2 asks for a swap run "within a few seasons".
- Scar shifts read 0% and are kept because "one season cannot judge it".
- `duty` (0.4%), `fit` and the crew table are cut on one to three seasons.

Finding 1 shows this is not pedantry.

**Correction.** Add to §1: "Anything that builds up or runs down (stores, soil, scars, grudges) must be run past its opening stock before it is cut."

### 12. Small errors
- §2.9: `debate` is not unused. The theocracy row outlaws it by name, and the loader refuses the file if the name is gone (`arrangements.py:483`). Cut both together.
- §2.6: the crisis of faith is not a plain switch. The drawn setting raises an error until its difficulty is set (`crisis_obstacle=None`, `H-473`). The scruple is recorded as waiting on an open choice (`fixtures.py`, above `refusal_axis`). Say "needs one number each".
- §2.12 says a petition "already climbs"; §5 says "petitions do not climb". Say "the route exists; almost nothing travels it (18 filed, 1 carried)".

## What survived

- **Personality trimmed to two or three pursuits.** My strongest attack failed. The probe ignored that pursuits also shape regard, and that Jordan may want character to pull harder. Including regard, the top two change 4.0% of first choices (not 1.8%); at ten times the pull, still 4.0%; at thirty times, 8% (ran, seed 1, 226 decisions). Quote 4%, and prefer three to two.
- **The smithy chain is dead.** `craft` is withheld and `arms` is mapped to no fighter. The case for keeping it (starve a rival of ore) is met by being cut off.
- **Menu, seat fan, verb grouping, digest.** Presentation only; nothing in the world is lost.
- **One order to raise a unit, no roll.** A-104 calls raising an army a menu order; the limits in ED-IN-0306 are kept.
- **Second-weapon types folded into a unit choice.** This matches his words, "a unit can carry different weapons".
- **`accusatorial` equals `default`; hearths need nothing; salt stays; `equipment/` stays.** Checked or ruled as stated.
- **Question 1 (where money comes from)** is a real question. Finding 6 strengthens it: trade income is what an iron province would live on.

## Not checked

Slice G and H sources; battle re-runs (stand roll, mirrored armies); the King's offer counts; trade never succeeding; interview refusals; whether a lapsed petition lowers regard; the Godot client. My food runs have no acting characters. My council, crowd and mine counts are seed 0 at world build.
