> SUPERSEDED IN PART, kept as input. First draft, written before Jordan's rulings of 30 December; 00_BRIEF.md overrides its main recommendation ("add no mechanism") and its questions for Jordan. Not yet read by a critic.

# Draft: how one strife card leads to another (planning only; nothing built, nothing edited)

Read against `origin/main` at `f8dce6502` (29 December 2026). Every path below is on that tree.
The strife study's findings are given in my own words from the private page; nothing is quoted from it.

**Standing of this draft.** A plan for the coordinator, not yet put to a critic (CLAUDE.md section 0 requires that
before Jordan sees it as a proposal). It changes no file. Nothing here was run except read-only `git show` and `git grep`.

**The recommendation in one paragraph.** Add no mechanism and no field on a card. A card already leads to another
through what people do: the card gives an occasion, a person acts, the act writes an event, and that event may open
another kind of trouble, which calls its own card when it passes its line (part 8, section 1.1, "The rule for every
row"). Three small edits make that passage visible, recorded and whole: (1) the act that answers a card cites the
card; (2) one reading, in REACH, composes four existing owners into "what each card's answers can open" and counts
what they did open; (3) one reader is widened where the composed table shows a dead end on the two best-supported
historical steps. The GATHERING is folded into STRAWS and not rebuilt; DEFIANCE is dropped as already answered.

---

## 1. What is missing, checked against code and plan

**Three corrections to the brief first.**

1. **The GATHERING and DEFIANCE were built, and then deleted.** They landed as B51.11 and B51.15, shipped switched on,
   and were removed on 17 December at commit `e42b2df33`. Its message records the reason: over seeds 0, 1 and 2, four
   seasons, 2,000 calls of each reader a seed, neither ever returned anything (no person stamped, no holder carrying
   the occasion), so under CLAUDE.md section 0.2 they went, with `world_q.aggrieved_share`, `defiance_known`, their
   four settings, both `occasion_answers` rows and six tests. v19 names this once, as a closed issue
   (`workplans/valoria_workplan_v19_part7.md:628`, row P1-056) and plans neither. So the true statement is: ratified,
   built, found to fire nowhere, deleted, and never re-planned. The design text is still ratified
   (`proposals/2026-12-07-strife-triggers-and-context-inputs/10_design_ruled_part3.md`, section 13.1), and Layer 1
   still carries the permission for a function that no longer exists (`architecture/holonic_ARCHITECTURE.md:777`,
   `:711`, `:1304`; `architecture/meta/09_WORKED_EXAMPLES.md:103`).
2. **The person's own grievance is built, as you said.** `engine/season/queries/person_q.py:628` (`aggrieved_toward`),
   its reader `world_q.aggrieved_at`, the setting at `engine/season/data/fixtures.py:2328` (1.0, shipped), and the row
   `aggrieved: {answered_by: [petition], steps: 2.0}` in `engine/season/rosters.yaml` (`occasion_answers`).
3. **"Nothing says how one card leads to another" is half right.** The plan does pass from card to card, by state, in
   three places, and says so: a kind is opened by events and one event opens at most one kind (part 8, 1.1, the rule
   under `ED-WR-0122`); three kinds standing in one place call one larger card (1.2, and the THR row of 5.1 names this
   as the plan's answer to the refused chains); and a card ignored is remembered by those it concerned, who "escalate
   by their own acts" (1.4, rule 7). What is missing is narrower, and is the four points below.

**What is actually missing.**

| | missing | where it shows |
|---|---|---|
| a | **Nothing composes the passage.** Four owners each hold one step: `rosters.yaml: occasion_answers` (card to acts), `verb_table.yaml: emits` (act to event), `harness/strife_moves.yaml` (event to move), and TROUBLES' readers (event to kind opened). Nothing reads them together. So a card whose answers all open nothing, or all open the same thing, cannot be seen before or after a run. | STRIFE DECK's run counts cards called, what gatherings decided and troubles ended within two seasons (part 8, STRIFE DECK, "Run"); it never counts what a card's answers opened. |
| b | **Nothing records it.** A trouble holds kind, place, sides, the event that opened it and the event that closed it (`engine/season/queries/world_q.py:13126`). Events carry what caused them, and an act formed on a standing occasion already cites the event that opened the occasion (`rosters.yaml:5703`, `standing_occasion_opened_by`; `engine/season/loop/resolve.py:421`). But STRIFE DECK's "Owns" does not make the called card's event that cited event. So "this rising came of the hearing on its hunger" is not in the record. | `proposals/2026-12-27-content-master/04_strife_deck.md`, section 2, last row, found the same: nothing opens a later strife from an earlier one. |
| c | **The passage stops where history's firmest steps go.** After a rising is put down, the study's two firmest links are a rebel leader taken and then put to death. The plan's captives kind reads only people taken in a fight of a war (part 8, 1.1, "captives held after a war"). And nothing is left on the town: the penalty laid on a place is the commonest last move in the study (`strife_moves.yaml`, `PC`, `ends: 12` of 102) and has no kind (`ED-WR-0122`: "No new kind for a new burden or persecution"; `ED-WR-0123` records that as not settled). | content-master/04, section 3: *The town in arms* ends "by nobody in particular". |
| d | **No threshold sums what people hold.** Every line in 1.1 and 1.2 is a world fact: how long a kind has stood, the share of a place's parts, the number of kinds. J-4 and J-5 (`00_head.md`, section 1) describe a threshold on the weighted sum of people's own held states. The gathering was the only thing of that form, and it is gone. | Section 6, point 1, lays out the choice. |

**Also true, and it makes this cheap:** none of the 32 cards is built. `engine/season/deck/` holds `grievance.yaml`,
`sickness.yaml` and `weather.yaml` only; `engine/season/data/tensions.py:51` lists four drawn families and no called
one. The edits below amend cards before they are written.

**Not checked:** the count "six kinds read today" is the plan's (part 8, 1.1); I did not count the readers in code.
Categories C to I of the study are not in the text I was given, so every support grade below rests on the pooled
links, the list of weaker links, and categories A and B.

---

## 2. The smallest addition

**What the study permits.** Its links are short steps, not a route. The average case spends under a quarter of its
moves on them. Six are firm and ten moderate. After any one move the next is spread over many, the commonest taking
roughly a fifth to a third of cases, and no category was shown to choose differently. So the right shape is: each
card has at least two answers that make different moves; what follows is whatever those moves open; and the study is
printed beside the realm's own figures as a reference, never as a bar to meet. That last is already the precedent in
`strife_moves.yaml` (the comment on `leave_rejoin`: "the study's reference and never as a bar").

**Three edits. No new file, no field on a card, no "next card" anywhere.** A next-card field would be a written
chain, which part 8, section 5.1 (rows THR-01 to THR-12) refused.

1. **The answer cites the card.** In `rosters.yaml: standing_occasion_opened_by` (or by the occasion's name, the
   route WORDS added in `loop/resolve.py::_opening_of`), the event written when a card is called (part 8, 1.4, rule
   2) is the opening event of the occasions that card gives. One roster edit, in STRIFE DECK's "Owns". The act then
   carries the card's event in `causes[]`; the event the act writes may open a kind; that kind's opening event
   therefore descends from the card. Nothing is stored beside the record.
2. **One reading says what each card can lead to, and what it did.** REACH (part 13, section 3) already reads, for
   every card, how often it was called, to whom, and what they answered. It gains one column from each side: *can*
   (composed from the four owners of point a: for each answering act, the events it emits and the kinds those events
   open) and *did* (for each trouble opened in the run, whether its opening event descends from an answer to a card,
   and which). `harness/strife.py::link_profile` already counts the study's sixteen links against a shuffle of the
   same run; the same shuffle is the control here. No guard, no new instrument.
3. **One reader is widened.** TROUBLES' captives row reads people held after any contest of force has ended, a
   rising put down as well as a war, so that *The prisoners of the war* can follow *The town in arms*. A crowd has a
   named spokesman who becomes a full person when dealt with (DEPUTIES, `workplans/valoria_workplan_v19_part3.md:332`
   to `:340`), so there is somebody to take. Whether a penalty left on a town is a kind is Jordan's (section 6).

**What each of the 32 cards can lead to.** Acts are in the plan's words (part 8, 1.1) and are not yet checked against
`verb_table.yaml`, since the rows are unbuilt. Moves are the study's, named as in `strife_moves.yaml`. Support:
**firm** = one of the six firmest links; **moderate** = one of the ten others drawn; **weak** = a link the study
lists but does not draw; **none** = the plan's own design, with no listed link. A card and its dense form share a row
because they share answers (1.3: cards within a kind differ only in sentence and question).

| card(s) | acts that answer it | the move each makes | the trouble or card that move can open | support |
|---|---|---|---|---|
| *The empty granary*, *Bread at the gate*, *The hungry province* | lord: call a hearing; send grain; levy elsewhere. Town: petition | talks; concession; new burden; petition | hearing decides nothing, or the plea is refused: *Petitioners at the gate*, then a refusal or riot (*The town in arms*). Levy elsewhere: *The writ defied* in the town levied | talks then refusal: firm. Burden then refusal, burden then rising, petition then refusal: weak |
| *The lean year*, *The realm goes short* | call the realm; open stores; seek a ship | talks; concession; outside power | levy to fill stores: *The dues withheld*. A ship sought: foreign pressure (no card, by design) | burden then refusal: weak. The rest: none |
| *Terms sought*, *The council of war* | offer terms; truce; council; levy | talks, settlement; mobilization; new burden | terms refused: the war stands. Peace: *The prisoners of the war*. A field lost and a holder killed: *The vacant chair*. Ground kept: *Under another's banner*, *The town not given up*. Levy: *The long muster*, *The writ defied* | talks then refusal, rising wins then authority leader killed, authority wins then leader captured: firm. Authority wins then surrender, force sent then authority leader killed: moderate |
| *Under another's banner*, *A province held* | holder: demand it leave; treat; march. Army's lord: withdraw; garrison by treaty; keep it | petition; talks, settlement; force sent; concession; refusal | march: a war (*Terms sought*). Kept and seized: *The town not given up*. Kept long: *The long muster* | talks then refusal: firm. Petition then refusal: weak |
| *The town not given up* | former holder: demand; petition a superior; march; cede. Taker: cede; offer agreement; hold | petition; force sent; surrender, settlement; refusal | march: a war. Petition unanswered: *Petitioners at the gate*. To law: *The assize* | petition then refusal: weak. The rest: none |
| *The vacant chair*, *Seats unfilled* | appoint; claim; call the election | successor installed; claim | two claims: *Two claimants*. A child seated: the new kind S13. Left empty: pleas and cases wait (*Petitioners at the gate*, *The assize*) | ruler dies then successor installed: firm. Onward to a rival claim: weak |
| *Two claimants* | hearer: hear; judge. Claimant: yield; press; offer agreement; go to law | talks, settlement; surrender; siege or battle; claim | press: civil war (*Terms sought*). Judgment refused: stands, and *The writ defied*. Loser taken: captives | talks then refusal: firm. The rest: weak or none |
| *Petitioners at the gate*, *The province unheard* | holder: answer yes; answer no. Superior: hear it instead | concession; refusal; talks | no: refusal of dues (*The writ defied*) or riot (*The town in arms*). Yes, later taken back: *The charter broken* | petition then refusal, refusal then petition, petition then violence: weak |
| *The assize*, *The circuit* | sit; dismiss | settlement or punishment | ruling not kept: *The writ defied*. A death sentence: a town that remembers it (S09), then *The town in arms* | leader executed then punishment: moderate, loosely. The study has no move for a case that waits: none |
| *The writ defied*, *The dues withheld* | giver: withdraw; forgive; recall the officer; send again; go to law. Refuser: comply late; petition; offer terms | concession; pardon; breach; new burden; punishment; surrender; petition; talks | sent again and refused more widely: *The dues withheld*, then *The town in arms*. Officer recalled: *The vacant chair*. To law: *The assize* | talks then refusal: firm. Spread then force sent: moderate. Refusal then spread, breach then refusal: weak |
| *The charter broken* | town: petition a superior; refuse. Maker: restore; offer another. Superior: hear | petition; refusal; concession; talks | refuse: *The writ defied*. Petition unanswered: *Petitioners at the gate* | breach then refusal: weak |
| *The town in arms*, *The province in arms* | lord: concede; hear; put down. Notables: speak for; speak against; petition | concession; talks; force sent then authority wins | put down: spokesman taken, tried (*The prisoners of the war*, with edit 3); a death remembered (S09). Spreads: *The province in arms*. Rising holds and the lord's officer dies: *The vacant chair*. Province lost: *The town not given up*. Conceded and later revoked: *The charter broken* | authority wins then leader captured, captured then executed, rising wins then authority leader killed, rising begins then mobilization: firm. Spread then force sent, spread then authority wins, authority wins then surrender, executed then punishment: moderate. Surrender then penalty on the place: weak, and has no kind |
| *The long muster* | commander: send home; relieve; hold. Lord: order it | concession; refusal | held: the company will not march (S06, *The writ defied*); desertion | refusal then spread: weak. Category H not read |
| *The prisoners of the war* | holder: pardon; exchange; try. Kin and lord: petition; offer exchange | pardon; settlement; punishment, execution; petition | tried and put to death: blood between houses (S12), a town that remembers (S09). Petition unanswered: *Petitioners at the gate* | captured then executed: firm. Executed then punishment: moderate |
| *The fever town*, *The fever road* | lord: send relief; call a hearing. Households: tend; leave | concession; talks; retreat | people leave: hunger where they arrive (*The empty granary*) | none |
| *The spreading ruin* | call an inquiry; send to examine; go to law | talks; punishment | an inquiry is a case (*The assize*). Preached on: a quarrel over creed (*The disputation*) | none |
| *The Church asks for ground*, *The Church takes ground* | head: ask; found a house; go to law; from 60, claim and take. Holder: grant; refuse; treat; resist | petition; seizure; concession; refusal; talks; force sent | taken: *The town not given up*. Resisted: a war. Refused and taken to law: *The assize* | talks then refusal: firm. Rising wins then seizure: weak. Category F not read |
| *The disputation* | call a disputation; make a law on worship | talks; new burden or settlement | law not kept: the ruling nobody keeps (S04, *The writ defied*) | burden then refusal: weak |
| *The failing town*, *The failing province* | superior: come; hear; relieve; replace | talks; concession; breach, successor installed | lord replaced: *The vacant chair*; if he contests, *Two claimants*. Otherwise each kind's own row | breach then refusal, breach then punishment: weak |

**What the table shows.** Every card has at least two exits that differ. Four answers recur as the way out of
almost every card: a hearing that decides, a concession, a refusal, and force; that matches the study, where
authority wins and spread are where cases most often leave and rejoin, and talks then refusal is a firm link. Two cards have no supported onward
step at all (sickness, torn ground), which is honest: the study files them as shocks that start a case. One firm
step lands on nothing without edit 3 (a rising put down), and one common ending lands on nothing at all (the penalty).

---

## 3. GATHERING and DEFIANCE: keep, fold or drop

**GATHERING: fold into STRAWS; do not rebuild.** Four reasons, in order of weight.

1. **It was built and fired nowhere** (`e42b2df33`, above). Rebuilding the same reader would repeat that reading
   unless the content beneath it has changed, which nobody has measured.
2. **Its one new thing is what Jordan has since ruled out.** The ruled design says the counted persons "learn one
   bit: that they are enough" (`10_design_ruled_part3.md`, 13.1, "The exception, exactly"). They learn it from a count
   of other people's private grievances that none of them has heard. `ED-WR-0124` (Jordan, 28 December) says nobody
   is moved by a trouble they have not heard of. The two do not sit together without an exception.
3. **What it was for is reached by hearing.** It existed so that several aggrieved people answer in the same season
   and a riot has more than one party (13.1, "Against R-1 and R-2, in play"). STRAWS prompts anyone holding an old
   wrong who then hears a fresh event touching the same lord or town (`workplans/valoria_workplan_v19_part4.md`,
   STRAWS, "Notice"). A public event, and a called card is one (part 8, 1.4, rule 8), is heard by many in the same
   season, so they are prompted together, each by what they heard. RISING makes a town one actor that asks, then
   refuses, then is risen (part 3, RISING).
4. **It lost to a person-side form only for want of news.** Option (c) of R-15, a person's own believed count of
   fellow-aggrieved, was rejected because at that time news reached nobody. NEWS, STRAWS and the called cards are
   that supply.

**What folding costs, said plainly.** Two things the gathering did are not answered: a person joining at half the
personal bar because others are past it, and counting a village by its headcount. **The fold is one line:** STRAWS'
list of straws gains "hearing that others under the same lord have petitioned, refused or risen" (it already has "a
neighbouring town's refusal being granted" and "any of these heard from someone else"). That is the study's spread
and joining, by hearsay. Then the Layer-1 permission for the deleted function is struck by the IN lane.

**DEFIANCE: drop; already answered.** It gave a holder an occasion when at least three people his own memory names
had refused his orders or risen, answered by concession and force alike (13.1, R-15b). *The writ defied*, *The dues
withheld* and *The town in arms* give the same holder the same occasion from what he has heard, with withdraw,
forgive and concede beside send again, go to law and put down (part 8, 1.1). Nothing is left for a second occasion
to do, and two would pay twice (1.4, rule 5).

**One finding of R-15b to carry into STRIFE DECK.** Concessions made with `give` and `transfer` name the person in a
second slot, and without a row that could match either slot the occasion leaned to force; the code for that left
with its only user (`333c25443`). When the holders' rows are built, check that every conceding act can receive the
occasion, or the cards will favour force against J-6. **Not checked** against today's `decision/choose.py`.

---

## 4. Which plan cards change, and the order they land

| plan card | the change | lands with |
|---|---|---|
| STRAWS (part 4) | one more item on the list of straws (section 3) | STRAWS |
| TROUBLES (part 8) | the captives reader reads people held after a rising put down as well as after a war (edit 3) | TROUBLES, after PLEA; the rising half when RISING lands |
| STRIFE DECK (part 8) | "Owns": the called card's event is the opening event of its occasions (edit 1). "Run": what each card's answers opened. "Wrong if": a card whose answers open the same one kind four times in five, or none of whose answers can open or end anything | STRIFE DECK's first landing |
| REACH (part 13) | two columns, *can* and *did* (edit 2) | REACH's second reading, when the strife deck is in |
| Layer 1 (`holonic_ARCHITECTURE.md` 22.4 clause 4 and its three echoes) | struck, only if Jordan takes option A of section 6, point 1 | IN lane, after the ruling |

No card is added and no order changes. Part 13, section 4's landing order for sessions sharing `occasion_answers`
(PLEA, PRIVATE CARDS, TORN GROUND, RISING, OFFICE CARDS, STRAWS, GATHERINGS, STRIFE DECK, ANSWERS) holds as written.
DENSITY, CLOSINGS, CARD COUNT and GATHERINGS are untouched.

---

## 5. The run that would show it does nothing

**The claim under test:** troubles follow from what people do in answer to a card, more than they would follow
anyway, and by more than one path.

**By hand first, one season, world 0** (one season is enough to see a citation). Bring a rising to its line; the card
is written; the lord puts it down by hand; the spokesman is held; the captives kind opens; walk `causes[]` from that
opening event back to the card's event. **Controls:** the same world with edit 1's roster entry removed (the act
cites nothing and the walk stops at the act), and with the card's row removed (the lord can still put it down by
hand, and the new trouble must then show no card behind it).

**Then RETELLING's four arms as they stand** (part 8, RETELLING): three worlds, seeds 0, 1 and 2; eight seasons,
because succession only accumulates; each arm replayed five times with other draws. Off (the cards' rows removed),
on, the fair placebo, and the shuffle. Read, per arm: the number of troubles whose opening descends from an answer to
a called card, by pair (kind of card, kind opened).

**It does nothing if,** in two of the three worlds: (i) "on" shows no more such pairs than the placebo, beyond the
spread among that world's five "off" replays; or (ii) in the "on" arm, shuffling the order of moves within each
sequence (the shuffle `harness/strife.py::link_profile` already runs; how it cuts sequences is not checked) gives as many card-then-kind successions as were
observed, which would mean troubles merely stand near cards in time. **It is wrong if** a rising or a refusal follows
a card more often under "on" than under the placebo (J-6; already STRIFE DECK's rule), or if any card's answers open
one kind four times in five. All numbers fixed before the run; undecided is not merged, as RETELLING says.

**Not checked:** whether edit 1 moves a world's content hash (it adds an id to `causes[]`); if it does, the hash
moves at edit 1 and at nothing else, and that is the fingerprint control.

---

## 6. What only Jordan can decide

**1. Should anything be called by the sum of what people privately hold?** This is where J-4 and J-5, your words of
27 December ("thresholds are summed game states"), `ED-WR-0122` and `ED-WR-0124` meet, and they do not all agree.
`ED-WR-0122` (a critic's decision, yours to overturn) counts kinds of trouble standing open, each once; apart from
three named exceptions a kind opens only on an event. That is a count of world facts. J-4 and J-5 describe a weighted
sum of people's held states. `ED-WR-0122` does not forbid the second in words, but its list of what may open without
a move leaves no room for it, and `ED-WR-0124` bars moving anyone by what they have not heard.
   - **A (recommended): no.** The player sees unrest only where something was heard. A lord quietly resented by half
     his people faces nothing until a public event reaches them; then many act in one season, and each can say what
     they heard. J-4 stays a permission not used; the Layer-1 clause is struck.
   - **B: yes, to the people themselves** (the gathering as ruled). The player-lord sees a concerted plea or riot on
     one day with no event behind it; a player among the aggrieved is offered it without knowing why now. Needs an
     exception to `ED-WR-0124` and the Layer-1 clause kept.
   - **C: yes, as a card.** "This lord is widely held to have wronged those under them" becomes a kind, dated to the
     deed that carried the weight past the bar, told as news; people act only once they hear it. The player sees it
     announced like hunger. Needs an exception to `ED-WR-0122` and the Layer-1 clause kept, and it publishes a sum of
     private feeling that nobody in the world could have counted.

**2. Does a rising put down leave anything on the town?** Today, and under this draft, a town put down returns to
its lord with a clean record; only private grudges remain. The alternative is one more kind, a town under penalty,
opened by what the lord does afterwards (a charter withdrawn, a levy, a ban), with a card to the lord (lift it, keep
it) and to the town (petition, refuse). History's commonest last move is exactly this, though its link from
surrender is a weak one. `ED-WR-0122` refused the kind; `ED-WR-0123` left it unsettled.

There is no third point. Everything else here is answered by an existing ruling, the plan, or the code.
