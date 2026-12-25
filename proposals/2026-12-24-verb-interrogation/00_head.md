# The 75 verbs: time, action cost and wiring. Head document

## Status: PROPOSED. Reference only; merging ratifies nothing. Nothing is built.

Asked for by Jordan, 2026-12-24: "use fable to interrogate each and every verb time/action/wiring in terms of coding and
architecture then correct and discuss all as required for use in comprehensive workplan". Read against game code equal to
`main` at `806545a9`, PR #772 at `562c3a578` and the days model on PR #769. Reconciles `01_court.md`, `02_information.md`
and `03_force_goods.md`; where they differ from this file, this file holds (§7). `in/...` and `scratchpad/...` paths named
here are working files of the session, not in the repository.

Paths are under `/home/user/ttrpg/engine/season/` unless they start elsewhere. "04" is
`architecture/meta/04_CODE_ARCHITECTURE.md`; "change N" is PR #772's. **[run]**: executed for this document (scripts
in `scratchpad/verbs/head_work/`; seed 0, the built realm of 100). None is a rate.

## 1. Verdict

The three files agree on the main thing, and it holds in code: **the game has one price, one scene action per
scene, and no verb carries a time class, a day length or a second person's cost** (`state/carriers.py:743-753`).
One column on the verb row gives the ruled ninety-day season its data home.

Three load-bearing claims in the files failed a check, and each would have misdirected the plan:

1. **"A lost roll on a free order can be rolled again every pass" is false.** A lost roll already closes that
   attempt for the season. Only `give`, `oblige` and `conspire` leak (§4, fault 2).
2. **"Change 2 will not get an order to someone in another town" is false.** 2 of 12 today, 12 of 12 with it [run].
3. **"Fill the free-order list and the army acts will be used" has no support.** With thirteen acts made free, nobody
   gave an army order, a warrant, a dismissal or an appointment in a season [run].

The wiring faults reduce to nine shared ones (§4), each with one owner. None waits for the days.

## 2. How time and action cost are stored and charged: one design

**Stored.** One required column, `time:`, on every `verb_table.yaml` row, from one closed list in `rosters.yaml`,
refused at load when missing as `public:` is. The value is the class the act has *when its actor starts it*:

`meeting` · `fight` · `own_work` · `long_work` · `written` · `order` · `standing_rule` · `answer` · `passing` (a word
to someone already there) · `in_sitting` (inside a gathering already paid for) · `desk` (official business addressed
to nobody under you; question 1) · `none`.

A row with two routes (`transfer`: own store, or through an office) names a class per route; the act already says
which it took (`Act.via`). No mode key is added. Day lengths are `Fixtures` entries, adjustable as ruled.

**Charged.** `Scene.cost` stays the one price owner and returns three numbers: days, a count toward the five
meetings or fights started, a count toward the five written pieces started. `decision/budget.py::budget` bounds
each. The rest is read from what a scene already carries, never stored on a person:

- **What came to you.** A scene whose occasion is a question put to you, a paper addressed to you or a challenge is
  an answer or a first reply: no count (`Scene.occasion`, `carriers.py:723`, which the price does not read today).
- **The person met** spends the same day, read from the season's acts (the row's `counterparty:` names them), as
  the budget is already a Query (04 Part D row 51).
- **The person ordered** spends days only, never one of their five: the model lists "an order to carry out" as long
  work (`time_part9.md` §2, §3).
- **The road** is `move`'s: one journey body (`loop/effects_migration.py::_relocate`), one distance price
  (`data/geography.py::leg_price`, off under `route_pricing`). An in-person act keeps its presence check and the
  chooser forms the journey first: "the road included" is the road's days plus the meeting's.
- **A scene holds one class**, as the packer already isolates free orders (`decision/choose.py:1364-1379`).

**`rosters.yaml: management_orders`, and what R13 decides.** The list is Jordan's held content (A-104; v16 §11 C10)
and ships empty. R13 with R23 supersedes the *list* question for acts that go to someone under you: `issue`,
`warrant` and `dispatch` ask the command basis in their own precondition (`queries/world_q.py:4680`), `revoke` asks
it through dismissal, and `confer` and `recruit` are A-104's own examples. They take `time: order`, and the roster is
**deleted in that commit** with its `FORK:` row, so the fact has one owner. R13 does **not** decide official acts
addressed to nobody under you (question 1), nor license filling the roster first. Do not fill it; replace it.

**Layer-1 amendments owed, each with its ruling.**

| where | change | ruling |
|---|---|---|
| 04 §B.9 (line 449), Part D row 51 | the budget bounds three sums; a scene of orders or standing rules costs nothing | R11, R2, R13, R15, R23; A-104 kept |
| Part D row 51 (a refused scene counts as a made one) | a "no" from the person met costs the days, not the count | R23 ("costs you no count") |
| 04 §C.1, Part D row 17, `holonic_ARCHITECTURE.md:1210` | a day inside the season; a thing set in motion arrives later the same season | R9, R14 |
| 04 §A.3 row 15 | an office-holder hears several callers a day | R3 |

Rows 45, 21, 1 and 52 stand.

## 3. The disagreements, settled

1. **Storage.** 01 and 03 wanted the roster filled now; 02 called a list of names the wrong shape. See §2.
2. **Delivery.** Two routes ignore distance and land in the same pass: the realm-wide reach of
   `dispensation.issued`, `order.given` and `warrant.issued` (`epistemic.py:692`), and the delivery block
   (`loop/witness.py:838-853`) keyed by `rosters.yaml: read_to_addressee`. `issue` arrives because its addressee is
   the row's counterparty and skips the notice roll; `dispatch` names none. One owner: those rosters, their loader
   and the fan in `loop/witness.py`, where road delay attaches once for every channel but presence. Handing over
   (`give`) stays the only act that moves the paper itself.
3. **Presence.** 02 put the road inside the act; 01 and 03 a check plus a journey. The second (§2).
4. **Lost rolls** are not re-rollable (§1); no ruled roll is removed on that ground. **The other person:** §2.

## 4. Shared faults, in the order to fix them

| # | fault | owner | verbs | test that fails first |
|---|---|---|---|---|
| 0 | game start-up imports a test tool | `boot/realm.py:2544` | army six | `tests/test_boot_module.py`, red today [run] |
| 1 | an impossible act that loses its roll reports a lost roll | `loop/resolve.py::_fold` (change 4) | `arrest`, `seize`, `declare`, `pardon`, `confer`, `conspire`, `retain`, `forgive`, army six | an unwarranted `seize` is refused, never "resisted" |
| 2 | a lost roll shares the refusal's event kind, so it is retried at once and the "no" is no deed | the three rows (data) | `give`, `oblige`, `conspire` | a lost pledge is not formed again that season [run: 6 such retries; none for other verbs] |
| 3 | in-person acts ask no presence; nobody goes to the person wanted | each row's typed cell; `decision/options.py::opening_set` (changes 1, 6) | `arrest`, `speak`, `interrogate`, `seize`, `retain`, `conspire`, `exchange`, `work`, `carry` | an officer in another town is refused for absence |
| 4 | an addressed text does not reach its addressee | `read_to_addressee` and its loader (`data/rosters.py:866`, change 3); `dispatch` row (change 2); `world_q.served_at` | `warrant`, `open_case`, `dispatch`, `challenge`, `create_record` | a distant officer holds the warrant's text |
| 5 | success announced for a write that did not happen, or a wrong amount | each effect (change 5) | `create_record` (12 of 12 [run]), `speak`, `revoke`, `succeed`, `discharge_troops`, `requisition`, `tend` | an account emits no `record.taken_up` |
| 6 | units built past the ceiling; the builder rolls dice | `modules/mass_battle/armyrecord.py::_organise` | army six | no unit above the ceiling |
| 7 | no siege can begin | `rosters.yaml: march_postures` | `march`, `surrender`, `marshal` | a besieged place can be surrendered |
| 8 | nothing gives a reason to choose | `rosters.yaml: occasion_answers`, one row at a time | most (17 of 02's 23, 20 of 03's 29) | per row, against three re-runs |

The tenth is time itself (§2; all 75; T1 to T6).

## 5. Work items and what each waits for

**Before the days season (corrections; none waits for it):**
- W0 fault 0: waits for nothing. W1 fault 1: lands alone. W2 fault 2: data only, before T1. W3 fault 3: after W1.
- W4 fault 4: change 3, then 7; change 2 alone. W5 fault 5: `revoke`'s before its reason row (change 15).
- W6 faults 6 and 7: `surrender` after a siege can begin.
- W7 fault 8, one row at a time, each after its producer. **Not replaced by free orders** (§1).

**The days season, in order:**
- T0 the four amendments, shown to Jordan.
- T1 the `time:` column, class list and day fixtures; `Scene.cost` reads the column; `management_orders` deleted.
  A free scene must also stop using the pass's one release (`loop/deliberate.py:244`, `scenes_per_lap = 1`), or "any
  day, no count" is false. Waits for W1, W2 and question 1.
- T2 three counts; answers and first replies by occasion; one class per scene. After T1.
- T3 days inside the five passes: delay at the fan; road days from `leg_price`; the slow-journey repair; delete
  `march_cap_per_territory`; convert the challenge window and the siege test. After T2, W4.
- T4 being held (`surveil`, `work`, `restore`, `train`, `raze`, a siege, an order carried out), ripening under MATTER
  as a paper's stages do. After T3.
- T5 an order names a deed and a place, and a named person carries it out; army orders gain a recipient. After T4, W4.
- T6 a sitting called and held in one season; callers per day. After T3 and change 8.
- Then re-read which acts are offered and outscored; tune no reason's worth before.

## 6. All 75 verbs

**M** one of five meetings or fights started · **W** one of five written pieces · **–** none. Days are start values;
"+road" is a separate `move` first.

| verb | time class | days | counts | main fault | correction |
|---|---|---|---|---|---|
| petition | written | 0; arrives later | W | lands same pass at any distance | delay at the fan (T3) |
| carry | meeting | 1 +road | M | court found from where the carrier stands | venue from the paper; presence; reason row |
| open_case | desk (Q1) | 0 | – | accused never told; charge may be empty | change 3; bind the charge |
| convene | desk to call; sitting | 3, caller and bench | M | no reason; caller need not attend; always next season | two checks; change 8; T6 |
| speak | in_sitting | sitting's | – | no presence; empty speech announced | `present_at`; form only with something to cite |
| determine | in_sitting | sitting's | – | never reached; sentence ignores charge | changes 8, 23 |
| argue | meeting | 1, both | M | topic unused | won argument leaves the position held |
| construe | answer | 0 | – | reading decides nothing | join `writ_answers` |
| warrant | order | 0; officer's days | – | text never reaches officer | changes 3, 7 |
| arrest | order carried out | 1 +road | – | no presence; errand paper licenses it | `with`; changes 4, 7 |
| capture | fight | 1 +road | M | a win may hold nobody | custody to a seat that can hold; else refused |
| interrogate | meeting | 1 +road | M | no presence | `with` |
| pardon | desk (Q1) | 0 | – | rolled against the prisoner | `brute: seat` (#772) |
| release | own_work | 0 | – | kin disowned without cause | offer needs a wrong held |
| issue | order | 0; addressee's days | – | lands same pass | T3; roll stays |
| dispatch | order | 0; road and work for the person sent | – | names no place; reaches by chance | place in order; change 2 |
| comply | answer; then long_work | road + 10–30 | – | anyone may answer; journey instant | change 14a; T4 |
| evade / defy | answer | 0 | – | lapsed order defiable; silence free | `stage_open`; change 13 |
| confer | order | 0 | – | offered to groups; empty seat resists | individuals only |
| revoke | order | 0 | – | revoker's own seat read as vacant | name the ban's own kind; then change 15 |
| succeed | desk (Q1) | 0 | – | half win destroys the title | keep title when provisional |
| establish | standing_rule | 0 | – | second half only by hand | none for wiring |
| declare | desk (Q1) | 0 | – | not limited to the head | change 22 |
| examine | own_work | 1 +road | – | Partial copy unbounded above | clamp in `lossy_copy` |
| research | own_work | 1 +road | – | none | none needed |
| surveil | long_work | 10–30, held | – | lasts the season, holds nobody | T4; notice fix (#772) |
| reconstruct | own_work | 1 | – | prompt and offer exclude each other | new occasion from `conclusion_cites` |
| interview | meeting | 1 +road, both | M | 24 of 28 refused for absence [run] | fault 3; data fix on `told_on_kinds` |
| survey | written | 0 | W | sheet is of a faction, not a place | none now |
| utter | passing | 0 | – | content mostly empty | `said_of` (#772) |
| tell | passing; answer if asked | 0 | – | answer priced as a start | T2 |
| lie | passing; answer if asked | 0 | – | liar never caught if truth seen first | pair told claims with held firsthand |
| create_record | written; reply if answering | 0 | W | false `record.taken_up`; account never delivered | `earns=`; addressee key |
| forge | written | 0 | W | best result no harder to detect | one value in `forge_quality` |
| conceal | own_work | 1 | – | offered with nothing to hide | offer needs a hidden deed |
| destroy_record | own_work | 0 | – | starves upstream | none needed |
| seize | order carried out | 1 +road | – | no prompt; no presence; licence after dice | `warrant` row; presence; change 4 |
| commit | own_work; reply on a paper | 0 | – | second commit possible by hand | `NO_CHANGE` in effect |
| covenant | written | 0 | W | maker not bound | changes 6, 17 |
| oblige | meeting; answer if offered | 1 +road, both | M | vacant office accepted; 21 of 25 were lost rolls sharing the refusal kind [run] | held-seat clause; fault 2 |
| retain | meeting | 1 +road, both | M | no presence; no prompt | `with`; reason row |
| conspire | meeting | 1 +road, both | M | first recruit not joined; no presence | both commits in one write; fault 2 |
| forgive | own_work | 0 | – | no prompt; difficulty ignores stance | `_grievance_of` |
| tie | meeting (held) | 1 | M | none formed | held by Jordan |
| knot | none | – | – | no effect | held |
| thread_read | own_work (held) | 1 | – | withheld | held |
| recruit | order | 0; muster 10 for those called | – | never chosen; builder rolls | W6; T5 |
| form_unit | order | 0 | – | ceiling not respected | `_organise` |
| assign_troops | order | 0 | – | pours into one unit | `_organise` |
| disband_unit | order | 0 | – | never chosen | none |
| discharge_troops | order | 0 | – | named count unscaled | `_scaled` |
| order_unit | order | 0 | – | not reproduced | fix in the module, not the loop |
| march | fight | 3 + 7 a leg; siege 10–30 | M | per-season cap; no siege | T3; W6 |
| surrender | answer | 3 | – | no siege can exist | `besiege` posture; narrow the offer |
| seize_place | own_work | 1 | – | counts heads, not weight | change 20 |
| raze | long_work | 10 [assumption] | – | residents left nowhere | changes 4, 21 |
| marshal | standing_rule | 0 | – | order read at the wrong place | `field_input`; keep its reason row |
| fight | fight | 1, both | M | none | none needed |
| challenge | meeting | 1, both | M | heard in person is never "served" | `served_at` |
| accept | answer; then fight | 1, both | – | spent challenge fought twice by hand | conjunct on `is_spent` |
| riot | fight | 1 | M | none seen | none needed |
| sabotage | own_work | 1 | – | needs a heard holder | none |
| work | long_work | 10–30, held | – | no presence | `present_at`; T4 |
| craft | own_work | per recipe | – | ships switched off | offer at a workshop; delete the switch |
| tend | own_work | 1, patient too | – | last point never heals | round up |
| restore | long_work | 10–30, held | – | outscored | change 16 row 1 |
| build | own_work | 1 | – | none | none needed |
| found | own_work | 1 | – | none | none needed |
| train | long_work | 10, pupil too | – | teacher's skill unread | #772 |
| move | own_work | 7 a leg | – | bad roll turns back; distance free | slow, not stopped; T3 |
| migrate | own_work | 7 a leg | – | over half of all acts | changes 9, 21c |
| give | meeting | 1, both | M | lost roll emits the refusal kind | fault 2 |
| transfer | order via an office; else own_work | road days | – | giving store not tied to the actor | one relation on `from` |
| exchange | meeting | 1, both | M | other side never asked | counterparty and contest |
| requisition | order | collectors' days | – | offered without the vote; half share refused | change 8; `ceil` |

## 7. Corrections that override the three files or #772

1. **01 (A)3 and C2; 03's third shared fault; 01's `brute: seat` for `issue`, `revoke`, `confer`, `establish`.** The
   driver records an act as done unless its event is a refusal kind (`loop/driver.py:400-410`), and 60 rows emit a
   lost-roll kind of their own. [run] Of 413 attempts in one season, none was repeated in a later scene after such a
   loss. The ruled rolls stay; `pardon`'s `brute: seat` stands on #772's own grounds.
2. **01 on `dispatch` against change 2.** Change 2 delivers (§1). #772 stands.
3. **01 (B) and 03 on filling `management_orders` now; 03, `vd_03` and the draft plan on army, `marshal` and
   dismissal prompts perhaps not being needed.** Held content; and free did not get them used (§1).
4. **01 on `arrest`:** a fight under orders does not count toward the officer's five (§2).
5. **02 A1:** the road is not part of the in-person act (§3).
6. **02 on `interview`:** an absent person is not asked again each pass; a precondition refusal closes the attempt
   until news (`loop/deliberate.py:295`). Its "52 of 62" counts twice the follow-up questions hung on a refused
   first one (11 of 28 attempts [run]).
7. **02 on `tell`, `lie`, `utter`, `commit`, `survey`; 01 on `petition`, `release`.** One class each, no mode. A word
   in passing is not a meeting (`time_part9.md` §2); `petition` is the letter and `carry` the visit; by R1 the form
   decides, so `survey` (a sheet) is written and `release` (no paper) is not.
8. **`time_part9.md` §4, "no verb changes a standing rule":** `establish`, `marshal` and `order_unit` do; none sets a
   toll or a law (question 2).
9. **#772 is wrong where the files said so** [read]: `retain` already declines a second oath
   (`loop/effects_governance.py:656`); a half `requisition` is refused, not reported (`:705-707`).

## 8. Questions for Jordan

The three lists held nine. Six are dropped: may a dismissal fail on the spot (irrelevant: its premise failed, §7.1);
does talking to someone already there use one of five (design document: a word in passing is not a meeting); does
carrying out an order use one of five (design document, §2); do nursing and teaching count (the ruling's words:
neither is a meeting or a fight); is razing a day or weeks (a day length, ruled adjustable; ten, marked an
assumption); does reading another's paper need leave (no change is proposed).

**1. A ruler or judge sometimes acts officially without instructing one of their own people: charging someone with a
crime, calling a court session, pardoning a prisoner, declaring war, or claiming an inheritance. Should each of these
be free, as an order is, or should each use up one of the five written pieces a person may start in a season?**
*If free:* rulers and judges are limited only by travel, meetings and the court sessions they attend; a busy judge
can charge many people in a season. *If counted:* a judge is done after five official acts, and court business
competes with their private letters. *Recommendation:* free. News of the act still takes days to travel, and whoever
calls a court session attends it for its three days.

**2. You gave setting a toll and making a law as examples of changes a ruler makes for free. Today nobody in the game
can set a toll, a regular tax or a law that keeps applying season after season. Should the plan add that?**
*If yes:* it is new building; rulers gain income and rules that run without a fresh decision each season. *If no:*
your ruling applies only to changing what an office may do and to standing battle instructions, and taking goods
stays a one-time act needing a council's approval each time (in one test season all 14 attempts were turned down
for lack of it). *Recommendation:* yes, as later work after the ninety-day season is built.

**3. When villagers are called up to fight or are marched away, should their village lose their labour for those
days?** *If yes:* raising and keeping an army costs food, and a long siege can starve the attacker's own villages; the
game must then track how many of a village are away. *If no:* an army costs nothing to keep in the field.
*Recommendation:* yes as the aim, built after the ninety-day season; until then, called-up villagers lose no days.

## 9. Not verified

- My runs are seed 0, one or two seasons. The free-order trial shows free did not suffice there, no more.
- Not re-run: 01's `revoke` and `issue` probes; counts from #770 or #772; 03's army figures.
- The classes in §6 are readings of the rulings; no days code exists.
- Calls of mine, open to overruling: `survey` and `forge` as written pieces; `conceal`, `commit`, `release`,
  `forgive` as own work; an unopposed `march` counts; `seize` and `arrest` never count, since each needs an order.
- Not designed: where an army is; goods on the road; days for a body of people (question 3); the three-day treaty,
  which no verb holds.
- Not opened: `01_AXIOMS.md`; the ledger rows behind the rulings cited; 04 beyond line 449, the Part D rows named
  here and §A.3 row 15.
- The test cases named do not exist.
