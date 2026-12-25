# Eight design pages for the day season

## Status: PROPOSED (2026-12-24). Lane: IN. Reference under CLAUDE.md §0.05; builds nothing and ratifies nothing.

One page for each piece that `workplans/valoria_workplan_v17_part2.md` §6 marks "write one page of design first":
**M.D1** journeys, **M.D2** letters and orders that travel, **M.D3** the answer, **M.D5** orders, **M.D6** courts by
day, **M.D8** long work, **M.D9** a day about a place, **M.D10** the plan and the player's calendar. The plan's card
says what to build and which files it may edit; the page here answers what the card lists as silent, and any further
gap the code showed. All eight sit on M.C, the day core, which is not built.

**Standing.** *Ruled* is Jordan's, with its number: R*n* in the time model's part 2 §2, A-*n* in his November answers.
*Decided* is a row of `11_time.md` (X*n*, M.*x*) or `10_decisions.md` (C*n*, O*n*, V*n*). *TM 12* is the time model's
part 12 §B1, proposed. *Precedent* names the code that already does it that way. *Our call* is decided here and is
Jordan's to overrule.

**Paths** are under `engine/season/`. A function marked *new* does not exist. Everything about today's code was read on
2026-12-24 in this tree. No season was run. Two things were
computed: the road lengths in M.D1, and the counts of people and benches in M.D6 and M.D9 (realm built at seed 0).

**Two things all eight share, decided once here.** Both are our call.

- *A day* is written `(season, day)`, day 1 to 90, and compared in that order. "Ten days after day 85" is day 5 of the
  next season. M.C owns the arithmetic; no page here adds a second.
- *One state for what a person is in the middle of.* A journey (M.D1) and long work (M.D8) are the same fact: something
  that takes a run of days, and a person is in the middle of one at most. So there is one carrier, `Underway`, in one
  field, `Person.under_way`: `act` (what began it), `place` (where it holds them; `None` on a road), `origin`, `begun`,
  `until`. It is hashed. M.D1 and M.D8 run at once, so whichever merges first adds the class, the field and its hash,
  and the other only uses them. One function lands both: `loop/calendar.py::fall_due(w, token, day)` (*new*), called by
  the driver at the head of each day it folds, with the acts token, as `_relocate` writes under today. The days folded
  in a stretch are those that hold an act or on which something falls due.

---

## M.D1, journeys

**What will be built.** A journey becomes something a person is in the middle of. On the day they set out they leave
their place; until the day they arrive they are in no place; on that day they are put in the new one, this season or the
next. Setting out, `_relocate` closes the `contain` edge and writes `under_way`. Arriving, `fall_due` opens the new edge
and clears it. `move`, `migrate`, an obeyed order that names a place, and an envoy all use it. `march` does not (M.D7).

| silent point | answer | standing |
|---|---|---|
| what a reader that asks "where is this person" gets | Nothing. `containment.home_of` has no entry for them, because they have no live `contain` edge; no reader is changed to know about roads. | Precedent: a person in a razed town already reads so (`_eff_raze`), and `place_of` returns `None` |
| being seen, met, fought, taught, robbed | Impossible: every such act asks `with` or `present`, which reads false. `arrest` does not ask it today, so it gains one refusal where the subject is in no place. | Decided ("met by nobody", M.D1). The `arrest` line: our call |
| what they saw before leaving | They witness what happened where they stood on that day. `place_on(w, person, day)` (*new*) answers from `under_way` and the live edge: the origin before `begun`, nowhere until `until`, then the destination. WITNESS asks it; nothing else needs to. | MAP §1.1 (presence is by the day). The function: our call |
| their office, land and orders | An office is held from a road as from anywhere: purview is read off the office's rung. A person on a road is in nobody's land. | Precedent: `purview_reaches`; `commands`, third class |
| eating | Someone on the road when the season's accounts fall neither draws on a larder nor goes hungry in them. | Precedent: an army abroad leaves its home larder (`away`). Only common people eat today (`larder_draw`), so this touches a migrating cohort alone |
| papers and goods they hold | Go with them, and nobody can reach them. | Precedent: `place_of` a Record is its holder's place |
| prisoners, guards, companions | Nobody rides with anybody. A prisoner stays: custody is owed to a seat, not to the captor's person. Guards stay at their post. People who want to travel together each set out. | Precedent: `restrained` refuses a prisoner's journey; `detain`'s object is a seat |
| what they may do on the road | Nothing, and they are not asked. A letter or order "written on the road" would leave from where they arrive, so it is written there. | Our call; it delays an order and forbids none (R12) |
| what may follow a journey in the same stretch | Nothing. What is at the far end is not known at the choosing, so a journey is the last thing packed. A journey that would run over a day already promised (M.D3, M.D6) is not packed, unless it arrives there in time. | Our call |
| how one throw scales with length | It does not. The throw is the draw of the act that began the journey, taken once. A lost one adds one leg (7 days) whatever the length: a long road already costs its days. The other bands arrive on time; `migrate`'s half win still lodges without settling. | V3, X19 (slower, never sent home). One leg: our call |
| `road_hazard` | Deleted with `road_base`, `road_step_ob`, `road_step`, `road_input` and the `settlements.exposure` step. It ships off, and a second throw for the same road is a second ladder. What is lost is a chance of being hurt on the road, which the shipped game does not have. | CLAUDE.md §0.2, §0.06 (S). Departs from the card, which draws it once |
| an obstacle on the way | Only one exists: a settlement on the route is razed. They are turned back on the day of the razing and stand again where they set out, having spent the days ridden and no more. | X19; the plan's test |
| the destination is gone, or the origin too | Gone destination: turned back, as above. Both gone: they are placeless, as someone whose town was razed is, and L4's `uprooted` answers it. That relation must read the event that closed their place, never "has no place", or a rider would match it. | `12_verbs.md` §1, L4 (1) |
| the destination is full on arrival (`migrate`) | They lodge and do not settle. Room is asked at setting out and again on arrival. | Precedent: `migrate` at a half win |
| arriving armed on another faction's land | The entry draw is taken on arrival, with the same key. | Precedent: `_entry_of` ("belongs to the arrival") |
| death on the road | The journey ends with them. It is known to those tied to them; no town sees it. | Precedent: `remove_person`; the channels as they are |

**Writes.** `_relocate` (sets out), `_turned_back` (no longer sends anyone home; used by the razing case),
`_eff_move`, `_eff_migrate`, the travel half of `_eff_comply`; `fall_due` and `place_on` (*new*); `pack_scenes`, the
price in days through `days_between`. Event `travel.set_out` (*new*) on leaving; `travel.moved` or `residence.changed`
moves to the arrival; `travel.ended` and `travel.delayed` go. **Deleted:** `Person.travel_leg`, `_legs`, `_LEGS_AT`,
`leg_of`, `LEG`, `leg_price`, the travel pass in `loop/matter.py`, `budget_leg_penalty`, `route_pricing`.
**Beyond the card's list:** `_eff_arrest`, one line (COURTS' on `main`); `loop/driver.py::season`, the call to
`fall_due`; `modules/settlements/exposure.py` and its composition row.

**What to expect.** Read off the map on 2026-12-24: all 666 pairs of the 37 settlements are joined; 1 to 6 legs, most
often 3. So a usual ride is 21 days and the longest 42.

**The test that would show it wrong.** Hand-built, two legs apart. Set out on day 80: on day 85 `home_of` holds no entry
for them; on day 4 of the next season they are at the far end. A one-leg ride whose destination is razed on day 4 leaves
them at the origin with four days spent. The same ride at a lost throw arrives on day 15, not day 8.

---

## M.D2, letters and orders that travel

**What will be built.** A written act still happens on its day. What changes is when the person it is for learns of it:
`days_between` for a rider, three days a leg, counted from the writer's settlement. Until then it waits in one list on
the world. WITNESS, at the end of a stretch, delivers everything due by the stretch's last day and stamps each claim with
the day it arrived. The writer knows their own letter at once, and so does anyone in the room.

| silent point | answer | standing |
|---|---|---|
| which acts travel | Those whose `reach:` row says `writing`, and `either` when the two stand in different settlements; and the answer to an order going back to its giver, "when word comes back". Other news keeps the reach it has. | M.D2; the ruled model (TM 9 §2). The answer going back: our call from its last words |
| someone who moves after it is written | It reaches them wherever they are, on the day first reckoned. | The plan's card |
| someone on a road when it falls due | It waits and reaches them on the day they arrive. One written to someone already riding is reckoned to where they are going, and arrives no sooner than they do. | Our call: nobody is met on a road (M.D1) |
| someone who has died | It lapses on the day it would have arrived. The writer learns so after the same number of days again: `letter.lapsed`. | TM 12 ("the other learns why"); X22 |
| someone held | It is delivered; they may read it. Whether they may answer is unchanged. | Precedent: custody stops travel and nothing else (`_decline_custody`); `H-293` on writing |
| a blocked road, where the days read `None` | The letter is not sent: the act is refused, the writer knows at once, and it spends none of the five. No two settlements are cut off as the map stands, so this only guards the function. | X19 (what cannot start costs nothing) |
| a writer or reader in no settlement (a territory, a hearth) | A hearth is its settlement. Anywhere else reads one leg. | Precedent: `ancestry`; `leg_price`'s floor |
| when each witness of a proclaimed decree learns of it | By place. One entry for each settlement, reckoned from where it was proclaimed. On its day, those then in that settlement whom the existing channels would admit learn the terms. The person it names is served separately, by person, as any addressee. | A-21 (whoever learns of it holds its terms) decides *whether*. By place: our call; 37 entries at most, not one per person |
| a decree's force | It binds a person once the terms are in their ledger, which is what the code already asks. | Precedent: `writs_addressed`, clause 2 |
| word arriving first by another route | Allowed. Someone told the terms by a traveller holds them and may act on them; the letter, when it comes, adds a claim of its own day. | Precedent: a telling carries a proclaimed writ's terms (`proclaimed`) |
| a letter written while riding | There is none (M.D1). | as M.D1 |
| an offer and its withdrawal | Both are letters. An answer given before the withdrawal arrives stands. | M.D2 (SI S7) |
| a letter still on its way when the season ends | Stays in the list. | TM 9 §2, "carry over" |
| does arrival spend anything of the reader's | No. Answering does, on their own day, and a first reply is free. | R2, X5 |

**Writes.** `World.under_way` (*new*, a list, hashed): `(event id, addressee or settlement, arrives)`. In
`loop/witness.py::witness`: the addressee, proclaimed and `WRIT_ANSWERS` blocks put an entry in the list instead of
joining the fan when the days are more than 0, and one block at the head takes out what is due. `writs_addressed` needs no
edit for a proclaimed or served writ, since it reads the addressee's ledger; the builder confirms it for a held paper.
Event `letter.lapsed` (*new*). No change to `loop/calendar.py`: a letter due in a stretch is read at the end of that
stretch, and the next choosing is the first that could answer it either way.

**One join to watch** (MAP §1.7). A person's ledger works out that two claims came from one event by their subject and
stamp. A served person who was also in the room must not get the content twice on two days: whoever was in the room is
served there and gets no entry in the list.

**The test that would show it wrong.** Hand-built, two legs apart. An order written on day 10 is in no claim of its
addressee's dated before day 16, and is in one dated day 16. Written on day 88, it arrives on day 4 of the next season.
Its writer holds it on the day it is written. Addressed to someone who died on day 12, it leaves the writer with
`letter.lapsed` dated day 22.

---

## M.D3, the answer

**What will be built.** After everyone has chosen for a stretch, and before anything is folded, each person who was
approached answers each approach: yes, no, or another day. A yes takes that day from both. A no costs the asker the day
and no count. Another day books the meeting. An approach is a meeting's lead act aimed at a person in the same place; to
meet someone elsewhere, a person first makes a journey, as today.

| silent point | answer | standing |
|---|---|---|
| when the answer is worked out | At the end of DELIBERATE, on the same frozen world, in one pass over the approaches in day order and then the fold's own order (`_canonical_order`). It cannot be done person by person, because two callers may want one day; sorted this way it does not depend on the order people are stored in. RESOLVE never decides for anyone. | Our call. Precedent: `settle_answers` settles before release; `04` Part D row 41a (nothing depends on visiting order) |
| which score counts as no | Below zero. The act is scored for the one approached as if they had proposed it to the asker, by `score_terms`, with the regard term read toward the asker. At zero or above it is yes. So a no comes from disliking the asker or from the thing going against what they live for; a stranger with an ordinary matter is received. | Decided: the ranking they already have (M.D3). Zero: our call, since a refused day would otherwise go unused, and it adds no number |
| is there a term for being asked | Yes, so the card's STOPPED does not apply: `regard` toward the asker, and `pursuit` for the kind of act. | read in `decision/choose.py::score_terms`, `stance_term` |
| a yes with no room on that day | The meeting moves to the first later day of the stretch both have free. The asker has not set out, so it costs them nothing extra. | Our call |
| which day "another day" is | The first day of the next stretch both have free, bookings counted. It may be in the next season, and then counts against that season's five. The asker has spent the day of asking. | A-64 (visits may be booked). First day: our call |
| what a booking holds back | One of the asker's five and that day of both. Neither count moves until it begins. | The plan's card; the holding back: our call, or a booking could fall to someone with none left |
| how news is judged to be about the matter | As today: a claim about the act's subject or about the other person, newer than the no, has reached the asker, leaving out the refusal's own kinds. One test is added: a claim of the asker's own doing is not news. | Precedent: `news_since`, `_closed_by_refusal`; M.D3 ("did not cause"); `Claim.doer` |
| across the season's end | `_refused` is no longer emptied. The other three tallies still are. It stays on the driver: no world is saved and reloaded today. | M.D3; `state/world.py` ("a World does not pickle") |
| a meeting that needs three | There is none. A meeting is two people and up to three things done between them; an act names one other person. Anyone else present only sees. More than two is a gathering (`convene`). | X1; TM 12 ("a day you and another person give each other") |
| do the common people answer | Yes, by the same score. A cohort is many people, so it never answers "another day" and loses no day. | Our call; `Person.is_cohort` |
| who is not asked | The target of any `force` verb, anyone under a summons (M.D6), someone the asker holds in custody, and anyone spoken to in a day about a place (M.D9). | M.D3 (force and a summons); custody: our call |
| the player, when approached | Is asked. The chooser gains a second entry, `answer(person, view, approach)`; for everyone else it is the score above. | TM 12 ("something arrives that asks an answer" stops the days) |
| what a no leaves | `approach.refused`, whose cause is the asker's act, held by both. A booking leaves `approach.deferred`. The act itself is not folded. | M.D3; `04` row 51 (a refusal changes nothing) |
| a booked meeting that cannot happen | If either is dead, held or not there on the day, it lapses as `approach.lapsed`, spends no count and no day, and the other learns which. | The plan's card; TM 12 |
| a yes and then a poor roll | Two different things. Yes gives the day; the act's own draw decides how it goes. | X2 (a lost roll is a meeting held) |

**Writes.** `decision/choose.py::settle_requests` (*new*, beside `settle_answers`); `loop/deliberate.py::deliberate`
(calls it after the map; the debit), `_closed_by_refusal`; `person_q.news_since`, one conjunct; the `_refused` line in
`loop/driver.py`; `loop/resolve.py`, to write the three events for an approach not held; `boot/chooser.py`, the answer
entry. State: `World.booked` (*new*, a list, hashed) of `(act, asker, asked, day)`, held by `fall_due` on its day.
**Beyond the card's list:** `boot/chooser.py`, `queries/person_q.py`, `state/world.py`, `loop/calendar.py`.

**The cost to watch.** Today nobody can say no to being visited, so every no is new. The build reports, at seeds 0 to 2
over one season, how many approaches ended in each answer. If nearly all are yes, that is this rule working on a realm
whose people hold few opinions of each other, and is reported, not tuned.

**The test that would show it wrong.** Hand-built, two people in one town. B holds a grudge against A: A's approach is
refused, A's five is unchanged, A's day is gone, B's is not, both hold the claim, and next season A is not offered it
again. Plant news about the matter from a third person and A is. With the grudge removed and B's stretch full, the answer
is another day; the meeting is held on the first day of the next stretch, and only then does A's count fall to four. The
same callers given in two store orders get the same answers.

---

## M.D5, orders

**What will be built.** An order goes to someone under the giver, costs the giver nothing, and arrives by rider. The one
who receives it obeys, refuses, or puts it off, on their own days. Nothing is added for the giver's standing with them:
L5 already reads that.

| silent point | answer | standing |
|---|---|---|
| when it is put off | When obeying is what they would choose, and they have no free day left in the stretch to begin it, or are held by long work and the order names another place. Only the beginning has to fit: a road or a job may run on. | The ruled model ("obey, delay or refuse"; "spends their own days"). The test: our call |
| what a put-off order is kept as | The order itself, still in their hands and unanswered. `writs_addressed` goes on offering it at each choosing. What is written is one event, `compliance.deferred`, the first time only. | Our call: no new store |
| until when | Until the paper's own last stage, in whole seasons, when it can no longer be answered. | X24; precedent: the `stage_open` conjunct |
| how that differs from silence | Silence is a paper delivered and never answered: the giver hears nothing, and at the last stage counts it as defiance. Putting off sends word: the giver knows it was received and is waiting. | V4; L5's `order_ignored_by` |
| put off, and never done | At the last stage it counts once, exactly as silence does. | F2, "Yes, but ensure consequences for not obeying". Without this, putting off would be a free refusal. `12_verbs.md` §1 L5 (2) has "put off" never counted as silence; this keeps that while the paper is open and departs from it at the end |
| does putting off cost anything | No day and no count: it is word sent back. It is made of the answering act itself, marked `later`, so no verb is added. | R1 (writing takes no days) |
| several orders at once | In the order their own choosing ranks them, one answer to each. Neither the giver's rank nor the order's age is a rule; regard and duty are already in the ranking. | Precedent: `settle_answers` ("the drawn order decides") |
| an order passed further down | Two separate things: they obey the one they had, and give one of their own. The first giver looks to the one they ordered. No chain is recorded beyond what prompted the act. | X22 (a named person); R13; S2's `prompt` |
| an order to a unit | `order_unit` stays as it is: free to the commander, and the unit's answer is the draw it already has (`order.unheeded`). A unit does not put off. | X21 (a unit you command is under you) |
| an order to a post with nobody in it | Orders name a person. If the post is empty when it is written, the act is refused and the giver knows at once. If the person dies before it arrives, it lapses and the giver learns by M.D2's `letter.lapsed`. If they have only left the post, it still reaches them. If the seat can no longer command them, it forms no answer. | X22; precedent: `issue.refused` (`executors`), `writs_addressed` clause 2 |
| what obeying costs | One day, or the road where the order names a place. A meeting or letter the order calls for is a separate act of theirs and spends their own five. | X7; precedent: `_eff_comply` ("what compliance performs is the separate act the writ names") |
| what refusing costs | One day (`evade / defy`'s row). With no day free, refusing waits like obeying does, but no word is sent. | M.B2's value |
| when the giver learns | When the answer has ridden back (M.D2). | "You learn which when word comes back" |

**Writes.** `decision/choose.py::settle_answers`: the answer kept for a writ becomes the same Candidate marked `later`
when it cannot be begun (`release`, its caller, hands it the free days), and is dropped if their ledger already holds a `compliance.deferred` of their own on that writ.
`loop/effects_migration.py::_eff_comply`: marked `later` it changes nothing, and earns the new kind.
`verb_table.yaml`: `compliance.deferred` in `comply`'s `emits`. In the same file as `_eff_comply`, `_ORDERED` is derived as
every kind of that row which is not an answer, so it must leave the new kind out, or every journey on an order would also
report the order put off. The kind is **not** a `WRIT_ANSWERED_KINDS` member: that
roster nets a writ out of `writs_addressed` and closes `awaiting`, and a put-off order must stay open in both.
`world_q.order_ignored_by` (L5's) therefore needs no edit: at the last stage, with nothing but a deferral, it reads the
order as run out unanswered. The builder confirms that on L5's merged form. No new state.
**Beyond the card's list:** `verb_table.yaml`, one kind.

**Not built.** An order recalled by its giver: `revoke` ends a grant, no verb ends an order, and adding one is a new
feature. A late order whose reason has gone is the giver's loss.

**The test that would show it wrong.** Hand-built. A seat gives ten orders to one officer in a season: both the giver's
counts are unchanged and no more are obeyed than the officer had days for; the rest are each `compliance.deferred`, once.
One of them left until its last stage leaves the giver with one claim of defiance, and one obeyed in time leaves none.
Over 40 keyed draws of one order, an officer who dislikes the seat's holder refuses more often than one who likes them,
and neither always does.

---

## M.D6, courts by day

**What will be built.** Calling a court sets a day, not "next season". It may be later in this season, if word can reach
those called and they can get there. It sits on that day and takes three days from the bench and those who attend.
"Those called" are the bench at the venue (`judging_set`) and the persons whose matters wait to be heard there.

| silent point | answer | standing |
|---|---|---|
| the earliest lawful day | For each one called: the day the summons arrives (3 days a leg), then the opening of the next stretch, since that is when they next choose, then their road to the venue (7 days a leg). The latest of these. Anyone on a road, held, or at long work elsewhere is called but not waited for. | R9 (it may sit this season); M.D2 (a summons travels). Waiting for the next choosing: our call, or a summons would name a day nobody could keep |
| which day the caller picks | The earliest lawful one on which the caller has three days not already promised. An automated caller weighs nothing else. A player may name any later day; an earlier one is refused and costs nothing. If the day falls after the season's end it is a day of the next season. | Our call: no new number and no preference |
| how three days are taken from people already busy | The day is entered on the `Date` with the names called. From the time they have heard, those three days are not free. It asks nobody (a summons is not an approach), so it displaces what they had only planned. It does not displace what has begun or is already promised, and of two sittings the one heard of first stands. | M.D3 (a summons asks nobody); TM 12 (a plan is yours to change until a thing begins) |
| how they get there | By their own journey. `pack_scenes` packs the road to a promised day before anything else. A player may leave it out, and is then absent. | Our call. L1: nobody is moved without an act of their own |
| a judge who does not come | Is not on that bench. Only judges standing at the venue on the first day count. If fewer than `bench_quorum` came (1 as shipped), the sitting decides nothing, the matter stays on the docket and the next calling marks it, all as today. | Precedent: the `quorum` clause, `unvoided_refusals`. Asking that a judge be there: our call, from "attend" |
| a party who does not come | The case is heard without them. They cannot speak at it. | Precedent: `determine` asks only that the party exists; `speak` asks to be at the venue |
| the caller | Attends. It is one of their five, held back when called and spent when it sits. If they do not come it sits without them. | X6 |
| order or written piece | An order if every other person called passes `under`; otherwise one written piece, however many are called. | X6, X21 |
| which day the acts at a sitting carry | The first. All of them fold in the order they do now, speaking before judging. The other two days are only used up. | Precedent: the strata of `_canonical_order` |
| when the bench is asked | In the stretch that holds the sitting. Today a judge is asked only after hearing that the date came due, which is one choosing too late: a court of day 40 would be judged in the fourth stretch. `sittings_before` accepts having heard the court was called for that day. | Our call; without it the plan's test fails |
| `slot_for`, and re-slotting | `slot_for` is unchanged: the nearest venue with an open slot. Re-slotting runs whenever a date comes due, at the opening of that stretch, not once a season: a court called on day 5 for a waiting matter would otherwise open on day 40 with an empty slot. The lapse of unheard matters stays once a season. | Changes one line of M.C's table ("lapse and re-slotting stay once a season"), for this item only |
| an adjourned sitting | Sits again on the earliest lawful day, reckoned from the day it adjourned. Nobody's count moves: it was called once. | M.B4; our call |
| two dates, one seat and place | The day goes into the date's id, so both stand. | The plan's card |
| comparisons in seasons | `fired_tick` becomes the season and day; `sitting_asked` and `sittings_before` compare days, since they order events. `reopening_barred` and `lapsing_items` count a term and stay in seasons. `asked_questions`: a question put to someone stands until they have next chosen, so one put on day 88 is not lost. | X24; MAP §1.5 |

**Writes.** `loop/effects_governance.py::_eff_convene` (the day, the id, the `called` names on the `Date`);
`loop/calendar.py::calendar` (re-slot after dates fire); `loop/effects_information.py::_eff_determine`, only the day it
sets when adjourning; the five readers above; `decision/choose.py::pack_scenes`, the road to a promised day; the
`bench.size` reading in `WorldReader`, judges present. One new reader, `world_q.earliest_sitting(w, caller, venue)`. New
state: the `called` and day keys on the existing `Date`. No new Event kind.
**Beyond the card's list:** `pack_scenes`, `_eff_determine`'s adjourned day, `WorldReader`'s `bench.size`.

**The cost to watch.** In the realm as built at seed 0, 36 settlements have a bench over them and in 7 a judge is
standing there. Asking a judge to be present is what makes court days real, and it will mean fewer rulings a season. The
build reports `matter.determined` at seeds 0 to 2 over one season before and after. If it falls to none, stop and say so
before merging: the way back is to count the bench as today, wherever its members stand.

**The test that would show it wrong.** Hand-built. A court called on day 5 for day 40, everyone in town, sits in that
season's third stretch, on day 40, and judges a matter that was already waiting; day 41 of a judge who attended is not
free. With a judge three legs off, a day before day 40 is refused. A caller whose bench are all their own officers, with
no outside party, writes no piece; one outsider makes it one.

---

## M.D8, long work

**What will be built.** Founding, building, restoring, crafting, watching and researching take the days in their `reach:`
row. Beginning one writes `Underway` with the place. Until it ends the person stays there. They may be visited, meet
those there, write and give orders. Each day given to a meeting or to a day about that place moves `until` one day later.
It carries over the season's end, so M.C's rule against beginning what would not finish is deleted.

| silent point | answer | standing |
|---|---|---|
| are costs taken at the start or the end | At the end, with everything else. The act is folded once, on its last day, by the effect it has now: conditions, draw, price, result. The conditions are also asked at the start, so nobody begins what they could not pay for that day. | Precedent: `_eff_build` pays and builds in one write. Splitting six effects in two would be six new rules |
| the stores are gone by the end | The act is refused, as it would be today, and the days are lost. | X2 (turned away by the rules: days, no count) |
| what half-done work leaves | Nothing but the days spent. Work in stages exists already: `build` raises the first courses at condition 0, and `restore` and `work` raise them. | Precedent: `_eff_build` ("raising the first courses") |
| may it be dropped, and by whom | No, once begun, by anyone. The longest is 30 days. | TM 12: "your plan is yours to change **until a thing begins**" |
| sickness or a wound | Does not stop it. It reduces the five, as it does now. | TM 9 §2; `budget` |
| being taken prisoner | Ends it; nothing is left. | Our call: custody and work cannot both hold a person |
| death; the place razed; the thing worked on gone | Ends it; nothing is left. | Precedent: an act's `exists` conjunct |
| losing the office it was done through | Is found at the last day, when the act is asked again who may do it, and refused. | Precedent: eligibility is asked at the fold |
| a summons | They do not attend, unless the court sits where they are; then its three days are added. | X4; M.D6 |
| an order | One that names another place is put off until the work ends (M.D5). One that does not may be answered; the day is added. | X4; M.D5 |
| a fight brought to them | They fight; the day is added. The work goes on if they live and are not taken. | Our call; force asks nobody |
| a second long work | Not while the first holds them. | One field |
| several people on one work | Each has their own, and it lands on its own last day. Two restoring one mill each raise it. A second builder finds it built and is refused. Days are not pooled: no rate exists for that. | Precedent: `made_id` ("the works has already built") |
| a watch | Is folded on its **first** day, because how well they watch decides what they see. It then holds them for its days, and every event at that place on one of them is within the watch, across the season's end. | Precedent: `_surveil_band` reads the band of the finding. X4 |

**Writes.** `Person.under_way` (shared with M.D1); `loop/deliberate.py::deliberate`: a held person's free days, and
candidates elsewhere not offered; `loop/calendar.py::fall_due`: hands the act to the day's fold, or clears it;
`epistemic.py::_watches`: watches whose days cover the event's day, read from `under_way`, not from this season's log.
`fall_due` clears a finished watch at the next opening, so the last stretch's events are still read against it. The
effects themselves are not edited. No new Event kind: a work that ends early is read from what ended it.

**The cost to watch.** Crafting falls hardest: a person who could craft five times a season can finish at most four, with
nothing else done. Most goods are made by the common people. The build reports `goods.made` at seeds 0 to 2 over one
season before and after. Twenty days is a marked assumption and one value in `reach:`; if stores collapse, that value is
what to change, and the coordinator decides it.

**The test that would show it wrong.** Hand-built. A 20-day restoring begun on day 1, with one visitor accepted on the
way, lands on day 21 and not before; nothing that needs another place is offered meanwhile. Begun on day 80 with no
visitor it lands on day 9 of the next season. The larder emptied on day 10 leaves it refused and nothing written. A watch
begun on day 85 admits an event at its place on day 3 of the next season and not one on day 6.

---

## M.D9, a day about a place

**What will be built.** A day in which a person goes about the place they are in and says or asks up to three small
things of whoever is there. It costs them the day, and nothing from the five. The people spoken to lose nothing.

| silent point | answer | standing |
|---|---|---|
| how the place is picked | It is where they are. Going elsewhere is a journey. | M.D1 |
| how the people are picked | By the ranking. Small things are candidates already, one for each person and matter. The day is led by the best-ranked one and takes the next two best at that place. No new search and no new draw. | Precedent: `opening_set` fans a telling per hearer; `pack_scenes` runs down the ranking |
| how it competes with a meeting | By rank. The packer walks the ranked list: a meeting takes a day and one of the five, a small thing opens a day about the place, and further small things fill that day before opening another. So someone who has used up the five still has things to do. | Our call; no new weight |
| a small thing for someone they are also meeting | Goes into that meeting, as one of its three. | X1 |
| more than one such day in a stretch | Allowed. The days are the limit, and the same thing is not said twice to the same person. | X2 ("the day is the limit"); precedent: `opportunity_key` |
| what makes someone decline | The act's own losing result, which exists: `interview.declined`, `news.untold`, `challenge.declined`. Nobody is asked first, since no day of theirs is wanted. | Precedent: the verbs' Failure rows. `train` has no such result; its trainee does not decline |
| can the common people be spoken to | Yes. Most of what is known in a town is known by them. | Precedent: `interview` asks that the asker be one person, not the one asked |
| who counts as an office holder | Whoever holds a live `hold` on a seat, of any rung. Their own small things to others are not limited. | X8; TM 12 |
| what happens to a small thing aimed at one | It leads a meeting instead: it asks for their answer (M.D3), and spends one of the asker's five. | X8 ("reached only as a caller") |
| someone at long work | May give a day about the place they are held at; the work ends a day later. | M.D8 |

**Writes.** `decision/choose.py::pack_scenes`: the small run, beside the free runs M.C builds. In `decision/options.py`
nothing: the test on the person addressed is asked in the packer, which already knows small from meeting, so no
candidate is hidden and OFFER's function is left alone. Who holds an office is read from the asker's own ledger, not from
the world: the newest `held_by` claims that name the person, the claims `holders_named` and `believed_holder` read from
the seat's side. The limit of three is `interactions_per_scene`. No new state, no new Event kind.

**The cost to watch.** In the realm as built at seed 0 there are 100 persons: 54 are groups of common people and 33 of
the other 46 hold an office. So of the named characters, 13 can be spoken to in passing; a word with anyone else costs a
meeting. That is what X8 decides, and it will slow news among the great. The build reports `news.told` before and after,
seeds 0 to 2, one season. Reading "office holder" as territory rank and above would be the lighter rule, if Jordan wants
it.

**The test that would show it wrong.** Hand-built, one town, a person with no office and five people about them. Of four
small things wanted, three happen on one day and the fourth on the next; the asker's five is unchanged and those spoken
to have all their days. Give one of the five a seat, and a word to them is a meeting: asked, answered, and counted.

---

## M.D10, the plan and the player's calendar

**What will be built.** In `harness/play_surface.py`, for a seated player: their plan kept from one stretch to the next,
one calendar, a list of what they sent, and a rule for when to stop. The world and the loop learn nothing new.

| silent point | answer | standing |
|---|---|---|
| where the plan is kept | In the play surface, with the player's own picks. `choose` already returns everything a person packed and `deliberate` releases only what fits the stretch; the surface keeps the rest. Not on the world: nothing in play reads a plan, and choosing may write nothing. | Our call. Departs from the card, which names `deliberate`; that function needs no edit |
| what is kept when a person chooses again | What has begun, and what is promised (a booked meeting, a sitting they were called to), stand because they are facts of the world. Everything else is chosen again from what they now know. For everyone but the player that is the whole rule: their plan is remade each stretch. | R10 ("Plan", not a commitment); precedent: `deliberate` asks again from nothing |
| the player's kept picks | Shown first at the next stretch and carried on unless changed. A pick matches a row of the new offer by its verb, subject and seat (`act_key`). One that matches nothing "can no longer happen" and stops the days. | TM 12, the reasons to stop |
| news touches only later days | Holds by itself: a stretch is chosen at its opening from what has arrived, and nothing chosen reaches back. | TM 9 §2 |
| which broken plans are broken word | Only a promise to somebody: a booked meeting not kept. It lapses (M.D3) and the other holds a claim of who was not there. Changing a private plan is nobody's business. Missing a court is judged by the court; refusing an order is M.D5. | TM 12 ("breaking your word to someone is remembered") |
| does it lower their regard | Not by any new rule. The claim is held and can be told. | No new feature |
| what halting does | Stops at the next opening, since a stretch is folded whole. What is under way goes on: a journey, a letter and long work are past changing (M.D8). | X9; TM 12 ("until a thing begins") |
| when the days run on | At each opening the surface asks whether there is a reason to stop. With none it returns the kept picks, or nothing if there are none, and says one line. | X9 |
| the reasons to stop | Read off the player's own ledger since the last stop, and their calendar. (1) Something of theirs begins this stretch. (2) Something asks an answer: an approach, an order, a first reply. (3) A pick can no longer happen, a booking lapsed, or a letter did. (4) Force was used on them. (5) The season ended. | TM 12 |
| orders they gave | Obeyed or put off: added to the list, no stop. Refused, or run out unanswered: a stop. | The plan's card; "put off" on the list: our call, since nothing is asked of them |
| what firm, asked and their own mean | Firm: begun, booked, or summoned. Asked: sent and unanswered. Their own: a kept pick. | The plan's card |
| the last word on what they sent | The newest claim in their ledger about that paper, with the day it reached them; with none, "sent, no word". | TM 12 ("never the truth, only what has reached them") |
| what the player is told about days | That there are five stretches of eighteen days, and that replies come at the next one. | M.D10 (stretches, not a promise of days) |
| a player approached | The surface asks for yes, no or another day (M.D3's `answer`), at that point of the stretch. It is one more message on the pipe. | M.D3 |

**Writes.** In `harness/play_surface.py`: `Kept` (*new*, the picks and the last stop), `calendar_rows(p, kept)`,
`sent_rows(p)` and `stop_reasons(p, kept, since)` (all *new*, all from the person's own facts and ledger, with no world
passed in); `serve` and `deliberation_message` send the rows and accept `{"halt": true}` and `{"answer": ...}`.
`SurfaceRow.lap` becomes the day. No world state and no Event kind. The seat with the control pick keeps the automated
run's hash, which is the check that the surface still adds nothing.

**The test that would show it wrong.** Hand-built. The player gives two orders; one is obeyed and one refused. The first
word raises no stop and the second does. A season with no picks reaches its end with stops for reason (5) alone. A
calendar row is looked for whose source is in neither the player's claims, their own state, nor their picks: there is
none. A pick whose subject dies is listed as no longer possible at the next opening after word reaches them, and not
before.

---

## Where these pages differ from the plan's cards

The plan's text is not edited here; the coordinator decides which wins.

| piece | the card | this page |
|---|---|---|
| M.D1 | the hazard is drawn once a journey | there is one throw, the act's own; `road_hazard` and its step are deleted |
| M.D1, M.D8 | two states on the person | one, `Underway` |
| M.D5 | silent; `12_verbs.md` says "put off" is never silence | it is not while the paper is open; never done by the last stage, it counts once |
| M.C, M.D6 | re-slotting once a season | after each date falls due, from M.D6 on |
| M.D9 | `options.py` holds back office holders | the packer makes it a meeting; `options.py` is not edited |
| M.D10 | the plan is kept in `deliberate` | the plan is kept in the play surface |

**Files these pages need that the cards do not list:** M.D1 `_eff_arrest`, `driver.py::season`, the exposure module and
its row; M.D3 `boot/chooser.py`, `person_q.news_since`, `state/world.py`, `loop/calendar.py`; M.D5 `verb_table.yaml`;
M.D6 `pack_scenes`, `_eff_determine`, `WorldReader`.

## For Jordan

Two. Each is built on its default.

| question | default | in plain words |
|---|---|---|
| Must a judge be at the court to judge? (M.D6) | Yes. | Courts become places people travel to, and there are fewer rulings. Otherwise judges go on ruling from anywhere, and a court day costs its three days only to those who happen to be there. |
| Is every office holder out of reach of a passing word, or only the great ones? (M.D9) | Every one (X8). | Two in three named characters hold some office, so almost any word between characters costs one of the five. If only territory rank and above, small officers can be talked to in the street. |
