# How war games and battle simulations model formation movement, turning, flanks and encirclement (pre-gunpowder)

## Status: REFERENCE (2026-12-25, lane MB, ED-MB-0165). Research brief written for proposals/2026-12-25-mb-movement-and-routes.md. It resolves nothing at runtime.

**How this was read.** One research reader wrote this on 2026-12-25 from open web sources: rulebooks, manuals, designers' notes, forums and papers. It cites what the reader opened and grades each reading FULL, EXCERPT or SUMMARY/ABSTRACT. Sentences from memory with no page open are tagged [UNVERIFIED-MEMORY]. A figure marked CALC or [MY ARITHMETIC] or [INFERENCE] is the reader's own arithmetic or inference from a cited number, not a printed figure.

Research brief. Written 2026-12-25. Web reading only.

**Evidence tags.** `[KEY]` = a source actually opened this session (see SOURCES READ at the end, with FULL / EXCERPT / SUMMARY grade). `[UNVERIFIED-MEMORY]` = no page opened. `[MY ARITHMETIC]` = computed here from a rule that was read. A wiki, blog or third-party paraphrase is a SUMMARY of a rule, not the rule, and is marked so.

---

## A. Philip Sabin — *Lost Battles* (2007; boxed edition 2011), with *Simulating War* (2012)

**What was read.** Not the book. The rules below come from RulesPal's third-party *rewording* of the full boxed-game rulebook `[LB-RP]` (it uses "Orders", "Disordered", "decisive attack", "commander" where Sabin writes "commands", "spent", "all-out attack", "general"; the terms are matched here from an experienced player's overview `[LB-OV]`). Sabin's own writing read in full: his 2020 paper on modelling time `[SAB-TIME]` and (Cannae-relevant passages only) his 2000 JRS article `[SAB-JRS]`. *Simulating War* was NOT read, only a review `[SW-REV]`.

**Space.** 20 zones, 5 wide × 4 deep. A zone is 300–1,200 m across depending on the battle; a turn is about 3 minutes per 100 m of zone width; at most 10 turns `[LB-RP 2.1, 3.1]`. Position inside a zone is meaningless. No diagonals: corner zones count as two apart. Only one side may occupy a zone. About 20 units a side; unit headcount is scaled by a scenario multiplier M (average infantry 500×M, veteran 250×M, levy 1,000×M), so "a unit" is a fixed amount of *fighting value*, not of men `[LB-RP 1.2]`.
*Reason given.* A reviewer paraphrases Sabin: with sources this fragmentary "we are kidding ourselves if we go to any greater detail" `[LB-CROM]`; a historian critic agrees the abstraction "was a wise decision" for the same reason `[LB-BS]`. Players praise it because it removes micro-positioning ("none of the measuring and micro-positioning of units") `[LB-TMP]`.

**Frontage and stacking are two different limits.**
- *Stacking* (room to stand): 12 units per zone, 8 if it holds river/coast/marsh/forest; levies count double `[LB-RP 5.5.3]`.
- *Attack limit* (room to fight): only **3, 4 or 5** units (set per scenario) may attack out of one zone per turn. Veteran heavy infantry count as ½, most light troops and non-veteran cavalry as 2 `[LB-RP 6.3]`. Extra men behind the limit are only a reserve of hits. This is the rule that makes a deep Roman block at Cannae wasteful without saying so. A player commentator makes the same point: the limit plus "key zones" make a super-stack unattractive without forbidding it `[LB-PHX]`.
- *Lead unit*: one unit per zone takes every incoming hit from every direction, and rotates out when "spent". Fresh → spent → shattered (removed): two hits kill `[LB-RP 1.5, 6.4]`.

**Orders.** Each turn: 1d6 + (army fighting value ÷ 10) commands. 1 command activates one unit (or two veterans), 2 activate a larger group; a double move costs 1 (veteran) or 2 and forbids attacking; a +1 attack bonus costs 1–2. Generals add 1/2/4 free commands in their own zone `[LB-RP 4, 8.3]`. No routes, waypoints or plots. A group must act identically. A brilliant general may once reverse the turn order, giving two consecutive turns `[LB-RP 8.9]` — Sabin himself describes this as "a one-off stroke of tactical brilliance" `[SAB-TIME]`.
Sabin's argument against pre-plotted orders: they need umpires or AI to supply low-level initiative "when plotted actions clash and circumstances change"; the "default state of land forces is inertia", so the realistic constraint is on *how many units may act*, not on writing the route down `[SAB-TIME]`.

**Turning.** Four facings only. Infantry have 1 move per turn, cavalry 2. Each 90° *or* 180° turn costs one whole move: "heavy infantry may either move 1 zone forward or change facing" `[LB-RP 5.2]`. Free turns: (1) an about-face if no enemy threatens the flanks or the zones being turned toward — i.e. **an unoutflanked force may retire freely, an outflanked one may not** (hoplites never may); (2) a unit with no enemy ahead turns free to attack; (3) light infantry one, light cavalry two `[LB-RP 5.3]`. Attacking after any turn or move is −1.

**Flank and rear — small in the die roll, large in the count.**
- Direction bonus: +1 on 2d6, and only for heavy infantry attacking hoplites, phalangites or archers that are not facing the attack; cavalry get +1 as lead unit against the rear of heavy infantry `[LB-RP 6.5]`. A heavy-v-heavy hit needs 9+: 28% → 42% with +1, a factor of 1.5 `[MY ARITHMETIC]`.
- Sabin's published reason, as reported by a Society of Ancients member citing pp. 54–55: large flank bonuses "may be exaggerated" — at Ibera, Telamon and Ruspina troops fought on, sometimes for long, with enemies front and rear; hoplites, phalangites and close archers were the genuinely vulnerable types `[LB-SOA]`. Another member's summary of his earlier papers: the effect is the *surprise*, not the angle `[LB-SOA]`.
- What really hurts: an occupied zone can be attacked once per turn **from each of its four sides**, each side with its own attack limit `[LB-RP 6.2.2]`. Two sides = roughly twice the attacks; plus +1 attack if the attackers' own flanks are clear, plus +1 to the lead unit if the attackers' own flanks are clear `[LB-RP 6.3.2, 6.5]`. (A player describes the +1 limit as applying to zones "outflanked on one side but not both" `[LB-MANT]`; the two wordings do not match exactly and the book was not available to settle it.)
- Morale: −1 to a unit with enemies front-and-rear or on both flanks `[LB-RP 7.2]`; −1 to the whole army if the enemy holds ≥2 more of the central zones.

**Pushback.** There is no recoil. A line gives ground only if its owner *chooses* to about-face and retire (free while unoutflanked). An emptied zone may be entered by the victors, who may not attack again that turn `[LB-RP 6.9]`.

**Encirclement.** No "surrounded = destroyed" rule. It emerges from: multi-side attack limits; loss of the free about-face; the −1 morale; and the prohibition on entering enemy zones.

**The Hasdrubal rule.** Units in the five flank/rear zones **may not attack a central enemy zone on the turn they turn to face it**, "reflecting the delay in commanders reining in their own pursuing cavalry" `[LB-RP 6.1.3]`. So victorious cavalry always *can* return, at a price of about one turn. No control test. This is the cheapest treatment found in any design read.

**Cannae in this model.** Romans fighting value 70, Carthaginians 84, i.e. 7 v 8 commands plus a die each `[LB-OV]`. The book's own worked example is the first four turns of Cannae `[LB-SOLO, SUMMARY]`; its text was not available. The nearest thing read is a solo refight of a hypothetical "Cannae of Spain" (Dertosa): weak centre holds long enough, wing cavalry wins by about turn 6, three surviving cavalry units ride round, the Roman left-centre — every unit already spent, "enemy to front and rear" — goes in one turn, then the army routs `[LB-DERT]`. One play, by a fan.

**Critics.** Manning: the model tunes unit sizes so the historical result is the expected one, and gives both sides full knowledge, so it reproduces but does not *test* the sources `[LB-BS]`.

**From the JRS article.** Sabin infers from Cannae's own clock — cavalry win one wing, ride round, beat the other, then hit the rear — that the infantry fight must have lasted "at least an hour, and probably a lot longer" `[SAB-JRS p.4–5]`; that formations "could give ground during combat … without fleeing altogether", citing the Punic centre going from convex to concave `[SAB-JRS p.6]`; and that the default state of a line fight is a stand-off with brief flurries `[SAB-JRS p.15]`. For a designer this is the timing constraint: **the centre must be able to lose slowly for longer than the cavalry need to win and return.**

## B. Kriegsspiel (Georg von Reisswitz the younger, Berlin 1824)

**What was read.** The 1824 German original in the Internet Archive's machine-read text `[KS-1824]` (EXCERPT: introduction, march rules §§34–43, close combat §§52–63, capture §69; translations here are mine; the big march table §34 is garbled by the scan, and other single figures may carry scan errors, so only figures stated in running text are used). International Kriegsspiel Society's rules page for the lineage `[KS-IKS]` (SUMMARY). Leeson's English edition and Verdy du Vernois were not opened.

It is a Napoleonic-era game, but its treatment of time, formation change and flank attack is the ancestor of everything else here, and several of its rules are better than their descendants.

**Space and time.** Continuous map, 1 inch = 400 paces. Blocks are cut to the *true* front of the formation: battalion deployed 250 paces, squadron 100, battery 200. Time in moves of **two minutes**, because "within a given number of such intervals no more and no less will happen than in reality" `[KS-1824 intro]`.

**March rates in text.** Infantry on the march 200 paces per move; 250 when deploying; cavalry 600 at a strong trot, up to 900 at speed `[§§34, 38, 59, intro]`. (OCR gives the upper figure for deploying cavalry as "000"; 900 is inferred from §59.)

**Formation change is timed by the tail.** To go from deep to wide, the *head must halt, or shorten its step, until the rear element reaches its place in the line*; the rear travels at the deployment rate. Worked example: if the last battalion needs two moves to come up, "the deployment of the column requires 4 minutes" `[intro; §§35, 38]`. No fixed penalty, no turning cost: the cost is geometry, the longest path any part has to walk. This is the same principle as the later "measure the outer corner of the wheel", applied to every evolution.

**Orders.** Dispositions are written first; players receive only what they could see. The umpire (*Vertrauter*) charges for command friction by the clock: he **times the commander's thinking with a watch, books half as many moves as minutes elapsed**, then adds the moves a messenger needs (at a gallop within 2,000 paces, then 700 paces per move). Until it arrives, the nearest subordinate acts on his own judgement as the umpire decides. The commander may not personally move troops he did not reserve to himself `[intro; §§41, 43]`. This is the only design read that has *both* a route-like written plan *and* a real cost for changing it.

**Flank and rear `[§56]`.**
- "Every battalion and every squadron that can attack in flank or rear **counts double**" when working out the odds. The die is then picked for the resulting strength ratio (die I = 1:1 up through 3:2, 3:1, 4:1).
- "**A flank or rear attack therefore presupposes surprise**": otherwise the target would have withdrawn or changed front. So it only counts if geometry allows it — against infantry, only if they are in line or march column, and only if attacking cavalry has no more than 600 paces (infantry 300) to cover *from the moment it is seen* until it reaches the flank; against cavalry, only if the target is standing still or cannot escape.
  In other words: attacker's distance-from-discovery against defender's reaction time. No other design read makes this explicit.
- Cavalry caught moving sideways or deploying within charge reach of the enemy fights on a worse die `[§55]`.
- A second line 400–800 paces behind (cavalry), or up to 400 (infantry), **cancels** flank attacks on the first line, unless the flank attack reaches the second line too. Placed closer than that, it loses this value `[§58]`.

**Pushback and defeat.** Three grades: *forced to retire* in order (2 moves before it can defend, 3 before it can attack); *beaten* (3 and 6); *totally beaten* (5 and 10) `[§53]`. With a proper second line, the first line's defeat is downgraded to an orderly retirement. A beaten formation passing through its reserves spoils the reserve for two moves `[§61]`.

**Encirclement `[§69]` — an explicit definition.** A body is encircled "when **all routes of retreat within 800 paces are cut off**, or, more narrowly, when the surrounding troops can directly reach one another." With 3:1 superiority and no relief possible, one die roll decides whether it can still resist at all; if it can, it must be beaten in combat, and defeat = immediate capture. Troops beaten against an impassable obstacle are captured only if the enemy follows up in time `[§63]`.

**Pursuit `[§59]`.** Victorious cavalry **must halt one move** to re-form, then pursues at half speed first, then faster (light: 500, 900, 900, then 600 paces; heavy: 400, 800, then 600). *Wing columns not engaged may pursue at once.* Return is therefore free: the cost is two minutes' re-forming, and the design advice is implicit — keep part of the wing unengaged.

## C. DBM / DBA (Phil Barker & Richard Bodley Scott, WRG)

**What was read.** The full official text of **DBM 3.2** (April 2011), free on WRG's history site `[DBM]`; and for **DBA 3.0** a detailed player-made crib sheet that cites rule numbers `[DBA-CRIB]` plus a second player quick-reference `[DBA-QRS]` (both SUMMARY). DBMM not read.

**Space.** Continuous table, uniform "elements" (the smallest body able to act alone, not a unit). Distances in paces of 0.75 m; base depth is deliberately over-scale. The minimum spacing rule is physical: no stacking, no gaps narrower than one element unless moving straight through `[DBM p.19]`. The designers' claim for the system: it "produces visible battle lines rather than the 'firework display' of independent units found with other rule sets … we must be doing something right, even if we are not entirely sure what it is!" `[DBM p.2]`.

**Orders: the PIP die.** 1d6 per command per turn; 1 PIP per move of one element *or one contiguous same-facing group* `[DBM p.16]`. Surcharges of +1 stack: beyond 1,200 paces from the general; general himself fighting; **irregulars who do anything except go straight ahead at full speed**; mixed horse and foot; artillery. Impetuous troops not paid for advance by themselves. No written orders: the designers call the die "simple and arbitrary" but claim it gives results "very similar to those from more detailed systems incorporating written orders, transmission by messenger and interpretation" `[DBM p.2]`. DBA 3.0: one die for the army, 1 PIP per move, +1 if out of command (8 base-widths; 20 for light horse) `[DBA-CRIB]`.
This is the main anti-omniscience device: a line that stays a line costs 1; once it is broken up, every fragment costs 1.

**Turning.**
- *Group*: may only go straight or **wheel, measuring the straight-line move of the outer front corner**; no sideways or oblique moves, no turn to the rear except all-light-horse or all-psiloi `[DBM p.16–17]`. So a wide line's wheel is slow in exact proportion to its width: a line of width W wheeling through θ uses 2W·sin(θ/2) of move `[MY ARITHMETIC]`; a four-element line 320 paces wide (40 mm bases at 25 mm = 50 paces, so 80 paces per element) wheeling 45° needs about 245 paces, more than one infantry move of 150–200.
- *Column one element wide*: wheels in succession at a point; only the lead element is measured — so a column snakes, a line cannot.
- *Single element*: any direction, provided no front corner travels further than the move. No drill test anywhere; drill shows only as the irregular +1 PIP.

**Threat zone.** Within one base-width in front of an enemy an element may only: advance at him, line up opposite him, or go straight back `[DBM p.17; DBA-CRIB 9.8]`. DBM's zone is blocked by intervening troops.

**Frontage and depth.** One element fights one element. Neighbours count only as −1 "overlap" on each exposed front corner. Depth: spears +1 for a second rank, pikes +1 each for the second and third, warband +1 `[DBM p.22]`. "Additional rear rank elements will not add to the strength … and will be swept away if the front rank element is destroyed": any friends less than a base depth behind a destroyed element die with it, so legionaries are told to leave "two base depths between" lines `[DBM p.23, 26]`. DBA: solid spears get +1 only from a spear or blade **beside** them `[DBA-CRIB 11.2]` — a shoulder-to-shoulder rule that makes the end man of a line weaker.

**Flank and rear.**
- Who may do it: only troops who *start* behind the line of the target's flank (or rear) edge `[DBM p.18, Fig 5]`. This blocks clever swivels at short range.
- Turning to face: if the target is **not** already fighting to its front it turns automatically and free at the end of movement, rear attacker first; if it **is** frontally engaged it does not turn `[DBM p.21]`.
- Effect while engaged: the flanker does not fight; he is −1 and — the real rule — **"a recoiling element is destroyed if it starts or ends its recoil with an enemy element's front edge in contact with its flank or rear"** `[DBM p.23]`. Same in DBA 3.0 `[DBA-CRIB 12.1]`.
- Odds `[MY ARITHMETIC]`, equal spears (+4 v +4), one bout: frontal — 42% recoil or worse, 2.8% destroyed outright. With one flank contact: loses 58% of the time and every loss is destruction. **Kill chance per bout goes from about 3% to 58%, roughly 20×**, from a −1 modifier and one rule about recoil. Flank contact on both sides: 72%. A mere overlap (−1, no flank contact) raises recoil to 58% but does not kill.

**Pushback.** Recoil = one base depth (DBA 3.0: foot ½ base-width) straight back, still facing the enemy, still in the fight `[DBM p.23; DBA-CRIB 12.2]`. Same-facing friends behind are passed through or pushed back too. This is a true bend-without-breaking. Pikes, irregular blades, knights and impetuous troops **must follow up**, so the successful centre drives itself into the pocket and exposes its own sides as neighbours fail to keep pace; others may choose not to `[DBM p.24]`.

**Encirclement: explicit rule of blocked recoil.** A recoil is fatal if the rear edge meets enemy, friends it cannot pass or push, or impassable ground — in DBM `[DBM p.23]`. **DBA 3.0 softens this**: a recoiler that *meets* an obstacle merely stops; it dies only if already touching it when forced back `[DBA-CRIB 12.5]`. No separate "surrounded" status, no morale penalty for it: the box kills because there is nowhere to go back to. Flanked elements may not break off either `[DBM p.16]`.

**Pursuit and return.** One base depth only; no troops leave the field by pursuing (the pursuit is cancelled if it would) `[DBM p.24]`. So Hasdrubal's return costs only PIPs — one per move if his wing stays one group — and is limited by dice, not by loss of control. Impetuous knights are the exception: they go after the nearest visible enemy unless paid to stop.

**Army breaking.** A command that loses ⅓ of its elements is demoralised and flees; the army goes at ½ `[DBM p.25]`.

## D. GMT Great Battles of History — *SPQR* (Berg & Herman, 1992; 4th-edition living rules, revised Oct 2022)

(The full 44-page official rules PDF was opened `[SPQR]`. The combat *charts* are on separate cards and were not found.)

**Space.** Hexes of about 70 yards; a turn is about 20 minutes; 100–150 infantry per size point. A phalanx fills **two hexes** (150 yards of front), everything else one `[SPQR 2.5]`. The stated reason for unit sizes is that they make "frontages realistic" and the game playable. One unit per hex; only same-legion Romans and double-depth phalanxes stack `[SPQR 6.6]`. Moving through friends costs both units a cohesion hit unless they are skirmishers or same-legion Romans.

**Cohesion is the single currency.** Terrain, second moves, awkward turns, interpenetration, charge checks and combat all add "cohesion hits"; at hits = Troop Quality (typically 5–7) the unit routs. Hits do *not* weaken fighting power, only bring rout nearer `[SPQR 10.12]`.

**Orders.** Leaders activate from worst to best; each gives as many individual orders as his initiative (Hannibal 7), or one line command (Hannibal 2). A line command moves a whole contiguous, same-facing line at once `[SPQR 4.3, 5.2]`. After a phase the leader may roll ≤ initiative for another ("momentum"); an enemy leader may roll to steal it ("trump") `[SPQR 5.3–5.4]`. A unit moved a second time in a turn takes 1 hit `[SPQR 6.13]`. No plotted routes: the brake is the hit, not a planning delay.

**Turning `[SPQR 6.4, 7.1]`.**

| unit | cost of turning |
|---|---|
| ordinary unit | 1 MP per vertex (60°); move only into front hexes |
| Roman legionary | 1 MP for *any* turn |
| skirmisher | free |
| elephant | 2 MP per vertex |
| phalanx, pivoting on one half | moves the other half forward; **1 cohesion hit per hex** |
| phalanx, wheeling while half is in enemy ZOC | that hit **plus** a quality check: at least 1 more hit |
| phalanx, about-face | 3 MP, no hits; not in enemy ZOC or rough ground |
| anyone in rough ground | 1 hit per vertex (elephants, skirmishers exempt) |

**ZOC.** Front hexes only. Stop on entering. Leave only if faster than every pinning unit. **Cannot turn in an enemy ZOC**, except: up to half the move, if pinned by one unit only and none in its own front `[SPQR 7.23–7.24]`. The designers say they relaxed an earlier flat ban so that a unit *not engaged to its front or attacked from several directions* can turn to face a flank attack.
*Reaction facing:* when an enemy moves adjacent, a non-phalanx unit not already in a ZOC may turn one vertex, then checks quality and always takes ≥1 hit (cavalry reacting to infantry exempt) `[SPQR 7.15]`. So: a free unit can half-turn at a price; a pinned one cannot turn at all. A unit already fighting to its front is therefore helpless behind — by the ZOC rule, not by a flank rule.

**Column.** +1 move, fewer terrain hits, but −2 quality, only one front hex, cannot attack, and any attacker is automatically superior `[SPQR 6.7; SPQR-RP 6.75]`.

**Flank and rear.** "Position Superiority" → attack superior → **defender's hits doubled** (tripled against a double-depth phalanx) `[SPQR 8.46, 9.53]`. The base column also moves: Roman legionaries attack a phalanx frontally on column 5 (on column 1 if its flanks are covered by other phalanxes), heavy cavalry in its rear on column 11 `[SPQR 8.45, 9.41]`. GMT's own guide: flank/rear attacks are "columns 9–11" and doubling "almost guarantees an immediate rout" `[GMT-GUIDE]`. A phalanx normally rolls to stand when it should rout; **attacked with position superiority it gets no roll** `[SPQR 8.47]`. No position superiority if the *attacker* is itself in a ZOC from its own flank or rear — added to stop attacks on the "joints" of an echeloned line `[SPQR 8.46]`.

**Depth.** Double-depth phalanx: sizes add, enemy checks at +1, own at −1; but cannot wheel, about-face or use column, and blocks all passage `[SPQR 9.5]`. Size ratio shifts one column per step.

**Pushback.** None. A unit stands or routs; victors *must* advance into the vacated hex ("the inability of units to stop once they started a shock charge") `[SPQR 8.5]`. "Orderly withdrawal" exists, but only for faster units *before* contact, and only outside enemy ZOC `[SPQR 6.5]`. **The Cannae centre's fighting retreat therefore cannot be produced by combat**, only by placing it forward and trading routs for hexes.

**Encirclement: emergent, by blocked rout.** A routing unit moves 2 hexes toward its table edge; enemy units and *unoccupied enemy ZOC hexes* block it; it may swivel to look for a gap; **if none, it is eliminated** `[SPQR 10.22–10.24]`. A phalanx cannot swivel: if it cannot go straight ahead or straight back, it is gone. Routed units have quality 1 and are removed by any further hit.

**Pursuit and return.** Attacking cavalry that routs a unit rolls against quality; if it fails, it chases along the rout path and attacks again; either way it is **finished for the turn**. If it leaves the map it returns only when the overall commander spends his *entire* orders phase on "Regroup and Return" `[SPQR 8.62–8.64]`. Optional pursuit ratings make heavy/Roman cavalry harder to hold than light (3 v 5) `[SPQR 8.66]`. **No pursuit if the defender was surrounded** `[SPQR 8.61]`: the encircling cavalry stays put by rule.

**Cannae specifically.** Named leader capabilities rather than scripting: Hannibal's subordinates may issue line commands without being near him `[SPQR 4.6]`; Triarii may not move until the enemy is within 3 hexes, nor attack until the army is half-broken, "for Rome, doctrine was … unassailable dogma" `[SPQR 9.7]`. That last is openly a historical handcuff.

## E. Field of Glory (tabletop), Hail Caesar, Warhammer Fantasy

**What was read.** *Field of Glory* tabletop: not the rulebook; the lead designer Richard Bodley Scott's own posted wording of the v5.04→v6.00 rule changes, May 2007 pre-publication `[FOG-DES]` (EXCERPT, first-party), and players' forum answers `[FOG-FAQ]` (SUMMARY). *Hail Caesar*: Warlord's official play sheets and "Useful Rules" summary, 2011 `[HC]` (EXCERPT; the movement/order chapter itself not read). *Warhammer Fantasy 8th ed.*: individual rule entries reproduced on a fan-run reference site with page numbers `[WFB8]` (EXCERPT at second hand).

**Field of Glory (tabletop).**
- *Drill test (CMT, "complex move test").* The kind of move decides whether a test is needed, and drill decides which moves are complex. A "difficult forward move" is one with **a single wheel and/or less than the full move**; it is only an issue within 6 MU ("movement units") of enemy and is waived if a commander is with the unit `[FOG-DES]`. Drilled foot may turn 90° then move; nobody may turn 180° then advance — a moderator's stated reason: otherwise "it would be almost impossible to actually get into contact with drilled troops that didn't want to fight"; another player notes the 90° version is itself abused `[FOG-FAQ]`.
- *Pinning.* Within 2 MU directly in front of an enemy a unit may only do a short list of things ("restricted area") `[FOG-DES]`.
- *Flank charge conditions.* The charger must **start** with no part in front of the target and at least one base wholly behind the line of its front `[FOG-DES]`.
- *Effect.* Contacted bases turn to face at once (90° or 180°) unless already fighting to their front; if all are, one turns anyway. The unit then "counts as fighting enemy in 2 directions" `[FOG-DES]`. It also drops one cohesion level immediately; fail badly in the impact and it can drop two more `[FOG-FAQ]`. Skirmishers do not cause this to formed troops.
- *Orb/square*: test to form or leave, needs ≤4 files, cannot be flanked, fights in any direction with a quarter of its bases `[FOG-DES]`.
- *Overlap*: one file per end only `[FOG-DES]`.
- *Encirclement*: "If the path of a rout move is obstructed by unbroken enemy that cannot be bypassed, the battle group is **destroyed at the end of the phase**" (moved to phase-end so pursuers still pursue). Mounted troops engaged in two directions may not break off `[FOG-DES]`.
- *Pursuit*: winners always pursue, except foot who have broken mounted; pursuers hit fresh enemy unless they pass a test to stop 1 MU short `[FOG-DES]`.

**Hail Caesar.** Orders are command rolls that can fail (the mechanism itself is in the chapter not read); *drilled* units get one free move even when the order fails, *eager* ones a free charge `[HC]`. Blunders include "drift left/right". Being "engaged to the flank/rear" is **only −1 to hit for the victim** `[HC]`. The pushback scale is the most graded read: on the break test a beaten unit may hold, *give ground in good order together with its supports*, give ground disordered, or break; infantry hold where cavalry give ground and skirmishers break `[HC]`. So a deep line bends as a body.

**Warhammer Fantasy (8th).** Wheel: "every model counts as having moved as far as the outside model"; several wheels allowed per move; none backwards. Reform to any facing and depth about the centre costs the whole move `[WFB8 p.14]`. Which face is hit is decided by where most of the charger's front rank stands *before* the charge is declared `[WFB8 p.21]`. Flank +1, rear +2 to combat result; and a flanker with ≥2 ranks of 5 "disrupts", cancelling the target's rank bonus `[WFB8 p.52–53]` (rank bonus itself up to +3 [UNVERIFIED-MEMORY]). A second flanker adds nothing: +1 once per unit, flank + rear = +3 `[WFB8 p.59]`. Here the flank removes the *benefit of depth*, which is the nearest thing in any rule read to what deep infantry suffered at Cannae.

## F. Computer games

### F1. Slitherine: *Pike & Shot* and *Field of Glory II* (Byzantine/Bodley Scott) — official manuals read
`[PS-MAN]` (2015-era 110-page manual) and `[FOG2-MAN]` (175 pages, 2022 update), both official PDFs, relevant chapters read in full.

**Space.** Square grid, one unit per square, 8 facings. Chosen over hexes because it "allows realistic looking battle lines, and 8 directions of movement instead of 6" `[FOG2-MAN §32]`. Infantry unit = 480 men, cavalry 240; extra men count only as extra depth/resilience.

**Orders.** Free control each turn, action points; whole-command moves only when no enemy is within 5 squares. No waypoints, no plots. Only the angle between start facing and final position is charged, so a route's twists cost nothing `[FOG2-MAN §12.4.3]`.

**Turning.**

| | in command, manoeuvrable | "unmanoeuvrable" *or* out of command |
|---|---|---|
| first 45° | free, once a turn | 4 AP |
| to 90° | 8 AP | 8 AP |
| more | whole move | whole move |

(one straight square = 4 AP). Light troops: one free turn of any size. Unmanoeuvrable = undrilled heavy foot, warbands, cataphracts, elephants, heavy chariots, **all large/deep units including standard pike phalanxes**, raw troops `[FOG2-MAN §12.4]`. "Most non-light foot … cannot turn more than 45 degrees and also move in the same turn."

**ZOC.** FoG II: primary = square in front; secondary = squares either side of it. Move in but not beyond; leave only within 45° of straight back; in a primary ZOC you may turn only to answer a flank threat or another primary ZOC. **Units in close combat, routing or in square exert none** `[FOG2-MAN §12.1.1]` — so a line that is fully engaged cannot stop riders passing behind it.

**Flank attack.** Charger must begin its whole move behind the flank line.
- *Pike & Shot*: automatic loss of one cohesion level (of four) and net advantage 200 = the cap, regardless of anything else. Keils/late tercios immune in flank, early tercios all round `[PS-MAN §9.4.5]`.
- *FoG II*: the same **only if the target is already in combat** (or evaded this turn); against an unengaged unit just a floor of +50. One automatic drop per turn. Squares immune `[FOG2-MAN §12.12.5]`.
- 100 points ≈ a 33% modifier, so 200 ≈ 66% `[FOG2-MAN §14.2]`.
- The change between the two games was criticised on both sides: the older version let one flank charge roll up 3–5 units without any of them turning; players' reasoning for the new one is that an unengaged unit "will observe the impending charge and take some action" `[FOG2-FLANK, forum]`. This is Reisswitz's surprise condition again, reached by a different route.

**Several enemies.** A unit in melee with more than one opponent loses 20% strength per extra enemy, to −50% `[FOG2-MAN §14.1]`. Threatened flank: −1 on every cohesion test, even before contact `[§15.2]`.

**Pushback.** Introduced to replace over-long infantry pursuits: foot that *lose badly* to attacking pikes, spears or impact foot are pushed back and followed up, averaging half a square per bad loss, deliberately rationed so units are not "pushed back further … than is historically realistic"; it lets pikes be drawn "into positions where they could be flanked by the Roman second line" `[FOG2-MAN §14.4, §32]`. The loser keeps fighting.

**Encirclement.** "Routers that have no route of escape are dispersed" `[both manuals]`. No surrounded penalty beyond the 20% per enemy and flank drops.

**Pursuit and return.** Mounted normally pursue at least once, then test each turn to stop (gendarmes and cavaliers are "very likely to continue" in *Pike & Shot*); no orders until they stop; they hit fresh enemy in their path; if they follow routers off the map they have a chance each turn to come back near the exit point `[PS-MAN §12.6; FOG2-MAN §15.6]`. A random return, not a decision.

**Does Cannae work?** Users repeatedly say no: "close to impossible to replicate the … encirclement"; Roman players spread wide, or string triarii out as "an anti cavalry cordon". Diagnoses offered: player omniscience, no command limit (they ask for GBoH-style orders), infantry ZOCs too strong against cavalry, Roman units too manoeuvrable; the proposed cure is fewer, larger, *unmanoeuvrable* Roman blocks, plus keeping pushbacks, on which "Hannibal quite literally banked" `[FOG2-CANN1, FOG2-CANN2; forum opinion, not the designer]`. Some later scenarios script the losing side's opening moves.

### F2. Creative Assembly: *Total War*

Official evidence is thin; most numbers are players' measurements and are marked so.
- **Official.** *Rome II* patch 4 notes: "Flanking and rear charge morale penalties have been increased", "Increased effect of rear attack in melee", "Enemies routing now have double the morale impact" `[TW-P4]`. No values given. Feral's published formula document for *Rome Remastered* gives formation bonuses (phalanx +2 morale, testudo +4, wedge attack +10/defence −5) but, on the page as read through a summarising tool, **nothing** on flank, rear or surround `[TW-FERAL]`.
- **Community, *Rome: Total War* (2004)** — one author's memory-inspection of the running game `[TW-RTW, community]`. Morale is a sum compared with bands (rout ≤ −2 after about 4 s of wavering). Attacked in rear −5; in a flank −3 (twice for both, −6), doubled for loose formations when charged; *merely having* one flank exposed −2, both −5 (within 40 m); outnumbered nearby 2:1 −4 to 6:1 −12; losing decisively −8; 80% casualties −12. A good unit near the enemy sits at about 14–16. So **no single flank blow breaks steady troops: the envelopment breaks them by stacking** (rear −5, both flanks −6, exposed −5, outnumbered −4 or worse, losing −8).
- **Community/mod developers, *Rome II*** `[TW-MARS]`: in the shipped later version the flank-attack morale term was 0, only the rear term counting (players quote −30); a consultant-led "MARS" rebalance proposed −5 for flanks. Players' standing complaint: surrounded units "just sit there and take it" at 40 of 160 men.
- **"Fights to the death" when no escape.** The community guide mentions units "fighting to the death" as a state but the text read does not give its trigger. The usual account — a routing unit that is boxed in turns and fights to the last — is [UNVERIFIED-MEMORY].
- Unit facing speed, drag-to-set width, and shift-click waypoints: [UNVERIFIED-MEMORY]; no developer document found. It is the only family here where waypoints are a normal player order.

## Extra: Commands & Colors: Ancients (Richard Borg, GMT)

`[CCA]` = a six-page fan-made rules summary (SUMMARY); `[CCA-CAN]` = the Cannae page of the Commands & Colors site, with users' replays. Included because it is the opposite pole: **no facing at all, so no flank or rear modifier**. What makes position matter:
- a retreat hex that cannot be taken costs **one block (of about 4) per hex** — blocked retreat converted to casualties, on a sliding scale rather than destruction;
- a unit adjacent to two friends (or with a leader) ignores one retreat result — a line is steadier than an island.

A user's replay of its Cannae scenario narrates cavalry winning by turn 6, encirclement from turn 7, Roman collapse by 12 `[CCA-CAN]`. One account; the scenario set-up fixes the deployments.

## G. Academic and professional modelling

**Direct answer first.** No peer-reviewed *agent-based* simulation of Cannae was found, in a general web search and one 25-result academic-index search. The search was not exhaustive. Three things come close:

1. **Weinerth 2010**, "The constructal analysis of warfare" (*Int. J. of Design & Nature and Ecodynamics*, 9 pp., read in full) `[G-WEIN]`. Not a simulation but an arrival-time geometry: slow centre (speed V0), medium wings (V1), fast cavalry (V2) should be spaced so that **all reach front, side and rear at the same moment**: wing offset W2 = √[(V1·D/V0)² − (D + L/2)²], cavalry offset W3 = √[(V2·D/V0)² − (D + L)²], for an enemy of depth L at distance D. Against an *advancing* enemy the author states the shortest time is when "the slowest company retreats, drawing in the enemy". So the withdrawing centre appears as an optimum, not a script. Caveats: no resistance, no combat, no enemy reaction; the optimisation step is asserted more than shown; the journal is outside military history, and the paper misdates the battle to 215 BC. Usable as a **waypoint-timing formula**, not as evidence about Cannae.
2. **Scogings & Hawick 2012**, Isandlwana (1879) with one agent per soldier, 20,000+ (*Winter Simulation Conference*, read) `[G-ISAN]`. Attackers have four rules in priority order: fight if adjacent; spread from adjacent friends; charge if within range; else **follow the regiment's preset movement vector**. The outflanking right horn is a preset vector, i.e. a scripted route; but the *crescent* shape of the front emerged unprompted. An unchanged rule-set with the British in a square gave a different result. Clear illustration of the split: *route as order, shape as emergence*.
3. **Rubio-Campillo, Valdés & Ble 2015**, "Centurions in the Roman Legion" (*J. Interdisciplinary History*) `[G-RUB]` — abstract plus a computer scientist's summary only. Agents carry stress raised by nearby enemies and friendly casualties, and advance or retreat on it. A few stress-resistant men **in the front rank** matter out of proportion; more ranks substitute for poor ones; experienced centurions can outweigh 30%+ more enemy. No flanks, no turning, no envelopment.

**Lanchester.** MacKay's introduction (arXiv 2006, read) `[G-MACK]`: ancient hand-to-hand fighting obeys the *linear* law (strength = effectiveness × numbers) because only the front fights; the square law needs everyone to bear on everyone. Its moral for the weaker side: prevent "the enemy from bringing all his units to bear (like Hannibal at Cannae)". Splitting the enemy into N successive engagements divides his square-law strength by N. Every attack limit, overlap rule and "extra ranks don't count" rule above is a discrete linear law; encirclement is what changes the frontage term. For a square block of n×n men, front-only exposure is n files, full encirclement 4n: the encircler's engaged men rise four-fold while the interior stays idle `[MY ARITHMETIC]`.

**Dupuy.** The Dupuy Institute gives a surprise multiplier of up to **2.5 on casualties** for complete surprise (reduced by historical period) `[G-DUP2]` and reports Dupuy holding that surprise "could more than double" combat power, with Cannae as his example of surprise achieved *by a defender* `[G-DUP1]`. Asked whether envelopment had its own factor, the Institute's writer answered only that Dupuy did not tie manoeuvre specifically to surprise, but that envelopment, encirclement or penetration are the commonest reasons for *involuntary retreat* `[G-DUP1, comment]`. The "flanks" verity is qualitative `[G-DUP3]`. No flank or envelopment number was found on the pages opened.

**Othismos.** Bardunias' own 2008 statement of his crowd model (essay, read) `[G-BARD]`: files pack belly-to-back and then behave like a crowd; forces are sustained, comparable to crowd-crush levels, lethal without the hollow shield; "with only the rear rankers able to push sideways" and men in the middle not controlling their own movement. Design reading: a compressed block **loses the ability to turn or react from the inside out**. A 2025 *Greece & Rome* article using structural testing supports real pushing `[G-LANPH, abstract]`; Goldsworthy 1997 rejects it `[G-GOLD, abstract]`. No published crowd-dynamics simulation of a *surrounded* formation was found.

**Rowland, Dstl, RAND adjudication of flank attack**: nothing opened. See NOT READ.

---

## ANSWERS TO THE NINE QUESTIONS

### 1. Space
Four families: zones (Sabin), hexes (GBoH, C&C), square grid (FoG II), continuous (Kriegsspiel, DBx, FoG, Warhammer, Total War). The reasons actually given: zones, because sources cannot support finer detail; squares, for straight-looking lines and eight directions; continuous with temporary groups, because it "produces visible battle lines". Frontage is always the scarce thing. Minimum distance is handled as *no stacking* nearly everywhere; Lost Battles alone separates **room to stand (12)** from **room to fight (3–5)**, and that pair does more to make overcrowding costly than any crush rule. **No design read models crush directly** (loss of fighting ability through over-density).

### 2. Orders
Per-turn free control limited by a budget is the norm: dice (PIPs, commands), leader ratings (GBoH), or none (FoG II). Only Kriegsspiel has written dispositions plus messenger delay; only the Isandlwana model and Total War have movement vectors/waypoints. Three brakes on changing one's mind recur:
(a) **fragmentation tax** — a line moves for the price of a man, a broken line does not (DBx, GBoH line commands);
(b) **contact lock** — in a front-ZOC you cannot turn or slip sideways (all but Lost Battles and C&C);
(c) **repeat-move wear** — a second move costs cohesion (GBoH).

### 3. Turning
Three pricing methods:
- *geometry* — pay the distance the outer corner (Warhammer, DBM) or the last man (Kriegsspiel) travels. Gives width-dependence for free;
- *flat per angle* — 60° = 1 MP (GBoH), 45° free / 90° = two squares' move / more = everything (FoG II), any turn = one infantry move (Lost Battles);
- *risk* — a drill test or automatic disorder (FoG tabletop's test; GBoH phalanx, 1 hit per hex pivoted).
*Drilled v undrilled*: Romans turn any amount for 1 MP; FoG II undrilled and deep units lose the free 45°; DBM irregulars pay +1 PIP for anything but straight ahead. *Line v column*: a column snakes behind its leader (DBM), gains speed, but cannot fight. *Cavalry*: same price per turn but twice the budget, so it can turn **and** move. *About-face* is cheaper than a wheel for a phalanx in GBoH (no hits) and in Lost Battles it is free if unthreatened; FoG tabletop bans about-face-and-advance to stop evasion.

### 4. Frontage and depth
One-to-one across the contact, plus one overlapping file per end. Overlap: −1 of six pips (DBx); half the strength difference (FoG II); +1 attack in about 4 (Lost Battles). Depth buys: pushing/hitting for pikes and spears only (DBx +1 per rank to 2–3); staying power (FoG II, Lost Battles); morale (Warhammer ranks); better charge checks (GBoH). DBM and Kriegsspiel both **punish support that stands too close**: it dies with, or is infected by, the front line; and Kriegsspiel rewards support at the right distance by cancelling flank attacks.

### 5. Flank and rear

| design | effect when hit on flank/rear while engaged | rough size `[MY ARITHMETIC]` unless cited | can he turn? |
|---|---|---|---|
| Lost Battles | +1 on 2d6 for a few match-ups; **a second set of attacks** | ×1.5 per attack; ×2+ in number | not once enemies are front and side; turn = whole move |
| Kriegsspiel | flanking unit counts double | ×2 on the flanker's numbers: two equal units on one, one of them flanking, is 3:1 not 2:1 | yes, if warned in time; then no flank attack exists |
| DBM / DBA | −1 and recoil = death | death per bout 3% → 58% | free if not frontally engaged; never if engaged |
| SPQR | ×2 hits, base column e.g. 5 → 11 | "almost guarantees an immediate rout" `[GMT-GUIDE]` | 1 vertex, ≥1 hit, only if in no enemy ZOC |
| FoG tabletop | −1 cohesion level (of 4) at once | plus possible 2 more | contacted bases turn; unit then "fights in 2 directions" |
| FoG II | −1 level + 200 POA if engaged; else +50 | 200 ≈ +66% `[FOG2-MAN]` | next turn, unless engaged/pinned |
| Hail Caesar | victim −1 to hit | small | not read |
| Warhammer | +1 / +2 to combat result; ranks cancelled | about 1–5 points of result | not read |
| C&C Ancients | none | 0 | no facing |
| Rome: TW (community) | −3 flank, −5 rear morale, on a base near 15 | needs stacking | yes, freely, but not measured |

**The real split** is not size but *what is being modelled*: angle (SPQR, DBx, FoG), surprise (Kriegsspiel explicitly; FoG II's engaged/unengaged distinction implicitly; Dupuy), or simply more men able to reach (Lost Battles, Lanchester).

### 6. Pushback
Bends under pressure: DBx recoil (base depth, facing kept, compulsory follow-up for impetuous and pike), Hail Caesar "give ground with supports", FoG II pushback (rationed to about half a square per bad loss). Cannot bend: SPQR (stand or rout), Lost Battles (owner must choose to retire). When blocked: destroyed (DBM), stops (DBA 3.0), lose blocks (C&C), "drops a cohesion level" when a break-off is blocked (FoG tabletop `[FOG-DES]`).

### 7. Encirclement
Explicit definition only in Kriegsspiel (all retreat routes within 800 paces cut → may be captured on a roll at 3:1). Otherwise emergent, by one of two mechanisms:
- **no way out** — recoil or rout path blocked = destroyed (DBM, SPQR, FoG tabletop and II, C&C as damage);
- **many ways in** — attacks per side and per-enemy penalties (Lost Battles; FoG II −20% per extra enemy; Total War's stacked morale).
Only Lost Battles (−1), Total War (stacked) and FoG (threatened flank −1) attach *morale* to being surrounded. **Nobody read models the opposite effect** — trapped men fighting harder — with a stated number.

### 8. Pursuit and return

| design | does winning cavalry leave? | price of return |
|---|---|---|
| Lost Battles | no; it may advance one zone | cannot attack the centre on the turn it turns: about 1 turn |
| Kriegsspiel | halts one 2-minute move, then as ordered | 1 move; unengaged wing columns free at once |
| DBM | one base depth | PIPs; impetuous must be paid to stop |
| SPQR | rolls ≤ quality or chases; finished for the turn either way; none if the enemy is surrounded | off-map: the general's whole phase |
| FoG II / P&S | pursues at least once, then tests every turn | random; may return from off-map near the exit |
| FoG tabletop | always (foot excepted v mounted) | test to stop short of fresh enemy |

### 9. The minimum for an unscripted double envelopment
No designer read states such a list in so many words. What follows is my inference from which rules do the work, and from what users say is missing when it fails.
1. **A fighting-frontage cap below the standing cap**, so mass behind the line is idle.
2. **A centre that loses ground without dissolving**, at a rate slower than cavalry need to win and return (Sabin: over an hour), with the winner drawn forward.
3. **Engaged troops cannot turn, and the engaged line cannot block passage behind it** (DBx, SPQR, FoG II).
4. **Attack from extra sides adds attackers**, whether or not each blow is stronger.
5. **A broken or recoiling unit with nowhere to go is destroyed or worn down.**
6. **Winning cavalry can come back at a price of about a turn.**
7. **A command budget that makes reshaping a committed deep formation dear**, else the Roman player simply spreads out or posts an anti-cavalry cordon.

**Where designs fail or admit it.**
- FoG II lacks 7: its users report Cannae "close to impossible" and ask for GBoH-style command limits or unmanoeuvrable Roman blocks `[FOG2-CANN1/2]`; Pike & Shot-family scenarios are said to script the loser's first moves.
- SPQR lacks 2, and supplies Roman passivity by an explicit scenario doctrine rule (Triarii).
- Lost Battles lacks 2 in combat (retreat is chosen) but has 1, 3 (as loss of the free about-face), 4, 6, 7.
- DBM has all seven in some form (extra depth is useless, 6 costs only PIPs), and is the shortest rule set read that does; its text makes no claim about Cannae and no replay of it was read, so that is untested here.
- Manning's objection to Sabin applies to all: a model tuned until Cannae comes out is not evidence for why it did `[LB-BS]`.

---

## COMPARISON TABLE

| | Lost Battles | Kriegsspiel 1824 | DBM 3.2 / DBA 3 | SPQR (GBoH) | FoG tabletop | FoG II | Total War |
|---|---|---|---|---|---|---|---|
| space | 5×4 zones, 300–1,200 m | map, 1 in = 400 paces | continuous, elements | 70-yd hexes | continuous, bases | squares, 8 facings | continuous, men |
| turn | ~3 min/100 m | 2 min | ~15 min per pair | 20 min | not read | not stated | real time |
| orders | 1d6 + FV/10 commands | written + delay | 1d6 PIPs per command | leader rating, momentum roll | drill tests | free, AP | free, real time |
| route/waypoints | no | as disposition | no | no | no | no | yes [UNVERIFIED-MEMORY] |
| turn cost | whole infantry move | tail's walk | outer corner | 1 MP per 60°; phalanx 1 hit | test if difficult | 45° free, 90° 8 AP | not found |
| men in contact | 3–5 units per zone side | strength ratio | 1 v 1 + overlaps | all sizes in ZOC, ratio | file v file + 1 overlap | 480 v 480 + half excess | figures in reach |
| flank | +1 rarely, extra attacks | counts double | −1, recoil kills | hits ×2, column + | −1 level | −1 level, +200 | −3 / −5 morale (community) |
| pushback | chosen | graded retreat | recoil + follow-up | none | break-off only (as read) | rationed | not found |
| encircled | −1 morale, multi-side attack | capture roll | blocked recoil dies | blocked rout dies | blocked rout dies | blocked rout disperses | stacked morale |
| cavalry return | 1 turn delay | 1 move halt | PIPs | roll; general's phase | test | test each turn | free [UNVERIFIED-MEMORY] |

---

## SOURCES READ

| key | author | date | title | venue | kind | URL | grade |
|---|---|---|---|---|---|---|---|
| LB-RP | Sabin (rules); reworded by RulesPal | n.d. | Lost Battles rulebook | RulesPal | third-party rewording of a published rulebook | https://rulespal.com/lost-battles/rulebook | SUMMARY (complete in coverage; not Sabin's words) |
| LB-OV | "Prufrock" (blogger) | 8 Feb 2011 | Rules Overview: Lost Battles | Here's no great matter | web essay | https://prufrockian-gleanings.blogspot.com/2011/02/rules-overview-lost-battles.html | SUMMARY |
| LB-DERT | same | 24 Sep 2010 | Dertosa | same (read via blog search page) | play report | https://prufrockian-gleanings.blogspot.com/search?q=lost+battles+cannae | FULL (post) |
| LB-PHX | same | Sep 2018 | Quick review: Phil Sabin's PHALANX | same | web essay | https://prufrockian-gleanings.blogspot.com/2018/09/quick-review-phil-sabins-phalanx.html | EXCERPT |
| LB-BS | Sean Manning | 31 Aug 2013 | Some thoughts on Sabin's "Lost Battles" | Book and Sword | review | https://www.bookandsword.com/2013/08/31/some-thoughts-on-sabins-lost-battles/ | FULL |
| LB-CROM | Camp Cromwell blog | Jul 2009 | Lost Battles by Phillip Sabin | blog | review | http://campcromwell.blogspot.com/2009/07/lost-battles-by-phillip-sabin-review-by.html | EXCERPT |
| LB-SOLO | Solo Slow Wargaming blog | Jul 2021 | Book Review: Lost Battles | blog | review | https://soloslowwargaming.blogspot.com/2021/07/book-review-lost-battles-by-philip-sabin.html | EXCERPT |
| LB-SOA | forum members | Jun 2013 | What happens at the flanks of a line? | Society of Ancients forum | forum; reports Sabin pp. 54–55 | https://forum.soa.org.uk/?topic=661.30 | SUMMARY |
| LB-TMP | forum members | 2008–11 | "Lost Battles" topic | The Miniatures Page | forum | http://theminiaturespage.com/rules/boards/msg.mv?id=4690 | EXCERPT |
| LB-MANT | Geordie's Big Battles blog | Jul 2015 | Strategos II, First Mantinea pt 2 | blog | play report | http://exiledfog.blogspot.com/2015/07/strategos-ii-aka-lost-battles-first_16.html | EXCERPT |
| SAB-TIME | Philip Sabin | Apr 2020 | Modelling Time in Wargames | PAXsims (hosted) | designer's paper | https://paxsims.wordpress.com/wp-content/uploads/2021/01/modelling-time-in-wargames-sabin-4.20.pdf | EXCERPT (general and land sections) |
| SAB-JRS | Philip Sabin | 2000 | The Face of Roman Battle | Journal of Roman Studies 90 | peer-reviewed article | https://www.gwern.net/doc/history/2000-sabin.pdf | EXCERPT (passages on flanks, Cannae) |
| SW-REV | Tides of History blog | Sep 2021 | Reviews: Lost Battles & Simulating War | blog | review | https://thetidesofhistory.com/2021/09/05/book-reviews-lost-battles-simulating-war-by-philip-sabin/ | EXCERPT |
| KS-1824 | G. H. R. J. von Reisswitz | 1824 | Anleitung zur Darstellung militairischer Manöver mit dem Apparat des Kriegs-Spieles | Berlin; Internet Archive text scan | published rulebook (German original) | https://archive.org/stream/reisswitz-1824/Reisswitz1824_djvu.txt | EXCERPT |
| KS-IKS | International Kriegsspiel Society | n.d. | Rules | kriegsspiel.org | society web page | https://kriegsspiel.org/rules/ | SUMMARY |
| DBM | Phil Barker & Richard Bodley Scott | Apr 2011 | De Bellis Multitudinis 3.2 | WRG | official rulebook PDF | http://www.wrg.me.uk/WRG.net/History/DBM%203.2.pdf | FULL for command, movement, combat; diagrams not viewed |
| DBA-CRIB | "Super Stevie" | Jan 2017 | Detailed Crib Sheets for DBA 3.0 | Fanaticus wiki | fan summary with rule numbers | https://vignette.wikia.nocookie.net/fanaticus-dba/images/c/cf/DETAILED_CRIB_SHEETS_for_DBA_3.0.pdf/revision/latest?cb=20170104004718 | SUMMARY |
| DBA-QRS | ancientwargaming blog | Feb 2015 | DBA 3.0 quick reference | blog | fan summary | https://ancientwargaming.wordpress.com/wp-content/uploads/2015/02/dba3_qrs.pdf | SUMMARY |
| SPQR | Richard Berg & Mark Herman | Oct 2022 | SPQR 4th Edition rule book, revised | GMT Games | official living rules PDF | https://gmtwebsiteassets.s3.us-west-2.amazonaws.com/gbsp/SPQR_4thEdition_Living_Rules_Draft_Oct2022.pdf | FULL for movement, facing, shock, pursuit, rout; other sections skimmed; no charts |
| SPQR-RP | RulesPal | n.d. | SPQR Deluxe rulebook | RulesPal | third-party rewording | https://rulespal.com/spqr-deluxe-edition/rulebook | EXCERPT |
| GMT-GUIDE | GMT Games | n.d. | SPQR: A Guide to Playing the Game, Part 2 | InsideGMT | publisher's article | https://insidegmt.com/spqr-a-guide-to-playing-the-game-part-2 | EXCERPT |
| FOG-DES | Richard Bodley Scott | 7 May 2007 | Changes in 6.00 (from 5.04) | Slitherine forum | designer's posted rule text (pre-release) | https://forum.slitherine.com/viewtopic.php?p=25269 | EXCERPT |
| FOG-FAQ | forum members | c. 2009 | "Turn 180 and advance"; "Charged in the flank" | Slitherine forum | forum | https://forum.slitherine.com/viewtopic.php?p=110177 ; https://forum.slitherine.com/viewtopic.php?p=94256 | SUMMARY |
| HC | Warlord Games | 2011 | Hail Caesar play sheets; Useful Rules Summary | Warlord Games | official summary PDFs | http://www.warlordgames.com/wp-content/uploads/2011/04/HC-playsheets-grey.pdf ; http://www.warlordgames.com/wp-content/uploads/2011/09/Hail_Caesar_Useful_Rules_Summary.pdf | EXCERPT |
| WFB8 | Games Workshop; fan-hosted | 2010 text | Wheel; Reform; Flank and Rear Charges; Flank Attack; Rear Attack; Disruption | 8th.whfb.app | fan reproduction of rulebook entries | https://8th.whfb.app/movement/wheel (and sibling pages) | EXCERPT |
| PS-MAN | Slitherine/Byzantine | n.d. | Pike & Shot full manual | Steam | official manual | https://steamcdn-a.akamaihd.net/steam/apps/377520/manuals/Pike___Shot_full_manual_EBOOK.pdf | EXCERPT (all battle chapters bearing on this) |
| FOG2-MAN | Slitherine/Byzantine | PDF Nov 2022 | Field of Glory II manual | Steam | official manual | https://store.steampowered.com/manual/660160 | EXCERPT (chs 10–12, 14, 15, 32) |
| FOG2-FLANK | forum members | n.d. | A few questions about FoG II | Slitherine forum | forum | https://forum.slitherine.com/viewtopic.php?p=949995 | EXCERPT |
| FOG2-CANN1 | forum members | Nov 2021 | Better Cannae? | Slitherine forum | forum | https://forum.slitherine.com/viewtopic.php?p=949970 | EXCERPT |
| FOG2-CANN2 | forum members | n.d. | Cannae encirclement thread | Slitherine forum | forum | https://forum.slitherine.com/viewtopic.php?p=1006596 | EXCERPT |
| TW-P4 | Creative Assembly | 2013 | Total War: Rome II Patch 4 | Total War Wiki | official patch notes | https://wiki.totalwar.com/w/Total_War_ROME_II:_Patch_4 | EXCERPT |
| TW-FERAL | Feral Interactive | n.d. | Battle and Campaign Formulae | GitHub | developer documentation | https://github.com/FeralInteractive/romeremastered/blob/main/documentation/feature_guides/Battle_and_Campaign_Formulae.md | SUMMARY (machine-extracted) |
| TW-RTW | _______NAACAL_____ | Aug 2025 | Morale values in RTW | Steam Community guide | community measurement | https://steamcommunity.com/sharedfiles/filedetails/?id=3551870303 | EXCERPT (most of it) |
| TW-MARS | forum members and modders | n.d. | MARS: Morale & Fatigue | Creative Assembly community forum | forum | https://community.creative-assembly.com/total-war/total-war/forums/110-mars/threads/14579-mars-morale-fatigue | EXCERPT |
| CCA | Richard Borg (rules); fan summary | n.d. (v1.6) | Commands & Colors: Ancients summary | Order of Gamers | fan summary | https://www.orderofgamers.com/downloads/CCAncients_v1.6.pdf | SUMMARY |
| CCA-CAN | site and users | n.d. | 007 Cannae (216 BC) | commandsandcolors.net | scenario page + replays | https://www.commandsandcolors.net/ancients/scenario-list/second-punic-war-218-202-bc/007-cannae-216-bc.html | EXCERPT |
| G-WEIN | G. Weinerth | 2010 | The constructal analysis of warfare | Int. J. Design & Nature and Ecodynamics 5(3), 268–276 | journal article | https://www.witpress.com/Secure/ejournals/papers/D&NE050307f.pdf | FULL |
| G-ISAN | C. Scogings & K. Hawick | 2012 | An Agent-Based Model of the Battle of Isandlwana | Winter Simulation Conference | conference paper | https://informs-sim.org/wsc12papers/includes/files/con269.pdf | EXCERPT (model and scenarios) |
| G-RUB | Rubio-Campillo, Valdés, Ble | 2015 | Centurions in the Roman Legion | J. Interdisciplinary History 46(2) | peer-reviewed; read through a summary | https://chuniversiteit.nl/papers/centurions-in-the-roman-legion-simulation | SUMMARY (+ abstract in Consensus index) |
| G-MACK | Niall MacKay | 2006 | Lanchester combat models | arXiv math/0606300 | preprint / teaching article | https://arxiv.org/pdf/math/0606300 | EXCERPT (most) |
| G-DUP1 | Shawn Woodford | 13 Jul 2017 | Human Factors in Warfare: Surprise | Dupuy Institute blog | institute essay | https://dupuyinstitute.org/2017/07/13/human-factors-in-warfare-surprise/ | FULL |
| G-DUP2 | Dupuy Institute | 26 Dec 2019 | How Attrition is Calculated in the QJM vs the TNDM | Dupuy Institute blog | institute essay | https://dupuyinstitute.org/2019/12/26/how-attrition-is-calculated-in-the-qjm-vs-the-tndm/ | EXCERPT |
| G-DUP3 | Shawn Woodford | 30 Aug 2018 | Dupuy's Verities: Seek the Flanks! | Dupuy Institute blog | institute essay | https://dupuyinstitute.org/2018/08/30/dupuys-verities-seek-the-flanks/ | FULL |
| G-BARD | Paul Bardunias | Nov 2008 | Crowd othismos model | Hollow Lakedaimon | author's web essay | http://hollow-lakedaimon.blogspot.com/2008/11/crowd-othismos-model.html | FULL (post) |
| G-LANPH | H. W. Lanphier | 2025 | The Bronze Hoplite Panoply and the Othismos in the Early Phalanx | Greece and Rome | peer-reviewed | Consensus index record | ABSTRACT only |
| G-GOLD | A. K. Goldsworthy | 1997 | The Othismos, Myths and Heresies | War in History | peer-reviewed | Consensus index record | ABSTRACT only |

## NOT READ (wanted, not opened or not obtainable)

- Sabin, *Lost Battles* and *Simulating War*, the books themselves (Internet Archive copy is lending-only; its search-inside refused). His Cannae chapter in particular. Steven Thomas's "Philip Sabin's Analysis of Ancient Warfare" (balagan.info) refused access.
- Leeson's English Reisswitz; Verdy du Vernois; Tschischwitz; Meckel. Reisswitz's §34 march table (scan unreadable).
- DBA 3.0 and DBMM rulebooks. *Field of Glory* published rulebook (2008) and v3. Hail Caesar main rules. Warhammer Ancient Battles. *Warhammer* turning/rank-bonus/overrun pages. Osprey's *Battalion* rulebook (site certificate failure).
- SPQR charts (Clash of Spears and Swords, Shock Superiority, Shock results) and the Cannae scenario page; Berg/Herman's C3i designer articles (archive copies unreachable). Simple GBoH charts were opened but the flank matrix did not extract.
- Total War: any official document on facing, turning rate, formation width, waypoints or "no escape" behaviour; the Warhammer wiki pages on Flanking and Leadership (refused).
- Rubio-Campillo et al. 2015 full text; their 2013 *Journal of Simulation* paper; Waniek's Kokenhausen/Petro models; Poggie's continuous-flow Pickett's Charge; Krakovsky 2021; Vaz et al. 2011 (player-authored tactical *plans* for ancient battles — relevant to waypoints, worth obtaining).
- Du Plessis or UCL phalanx simulations: no result found. Dupuy's *Numbers, Predictions and War*; Rowland's *The Stress of Battle*; Dstl and RAND adjudication papers.
