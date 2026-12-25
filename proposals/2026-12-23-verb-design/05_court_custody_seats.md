# Court, custody, orders and seats: 23 verbs

## Status: PROPOSED. Input to the next plan; nothing here is built.

"Change N" means `02_changes.md`. Paths are under `engine/season/`. Each entry gives what the verb is for, what is wrong, what this
verb needs beyond the shared changes, and what would show the result is wrong. "Own work: none" means the shared changes are enough. Every
change is designed, not run, unless marked. S, M and L are sizes.

## The chains, and where each breaks

| chain | first broken link | mended by |
|---|---|---|
| complaint → docket → `convene` → sitting → `determine` → sentence → `pardon` | nobody has a reason to call the sitting | changes 8, 23 |
| accused → `warrant` → officer told → `arrest` → `interrogate` | the officer is never told what the warrant says | changes 3, 7 |
| need → `dispatch` or `issue` → told → `comply` or `evade / defy` → sender learns → `revoke` | the order names no place; silence is not noticed | `dispatch` below; changes 13 to 15 |
| empty seat → `confer` or `succeed` → `revoke` or `release` | none; the faults are in what people are told | changes 2, 5 |

An earlier trial with rough versions of changes 2, 3 and 8 got as far as one judge choosing to rule. The ruling was refused, because the accused had
left the judge's ground. No verdict, arrest or custody has yet been seen in play; everything after `determine` is read from the code.

## Court

#### petition
- **For:** asking someone with power over a matter to act.
- **Today:** works; chosen 57 times in twelve seasons and heard at any distance. An unanswered petition is noticed.
- **Own work:** none. It gains one use: asking to join a faction (change 12).
- **Wrong if:** a petition to a distant lord goes unheard.

#### carry
- **For:** taking a petition to the court it is addressed to.
- **Today:** the court is found from where the carrier stands, not from the paper. Chosen once.
- **Own work:** `queries/world_q.py::petition_venue` starts from the seat the paper names; a matter no bench can hear gives no venue. M. Plus change 4.
- **Chosen by:** someone whose lord has sat on their petition, taking it higher.
- **Wrong if:** a paper addressed to a judge in another duchy is docketed at home.

#### open_case
- **For:** a judge formally charging someone, who learns of it.
- **Today:** any claim about the person will do as the charge. In one run the Cardinal of Justice opened three cases for having *finished a journey*. The
  accused is not told.
- **Own work:** `decision/options.py::opening_set` binds the charge to the wrong behind the dispute (`queries/person_q.py::holds_dispute`
  already finds it). M. PR #771's offence list later defines what a wrong is. Plus changes 3 and 23. **This lands before
  change 8,** or the first courts to sit try people for nothing.
- **Wrong if:** any case is opened on a deed that is not a wrong, or the accused holds no claim of the charge.

#### convene
- **For:** calling a sitting so a waiting matter is heard.
- **Today:** never called in play, though matters waited. A hand-made act may name a place outside the seat's ground, or a past date.
- **Own work:** `loop/predicates.py::_req_convene` also asks whether the seat's ground covers the place and the date is ahead. M. Plus change 8.
- **Timing:** a sitting is held the season after it is called. Same-season sittings belong to the time proposal; the chain works without them.
- **Wrong if:** a duke can call a sitting in another duchy.

#### speak
- **For:** addressing the bench for or against.
- **Today:** a speech with no evidence announces that the matter advanced, and someone absent can give one.
- **Own work:** presence at the matter's place, by the existing `present_at` relation. M. Plus change 5.
- **Wrong if:** an unsupported speech moves a matter.

#### determine
- **For:** the bench decides, and the decision binds.
- **Today:** never reached in play. By hand, every sentence is the same service to the judge. An adjourned sitting closes its matter for good.
- **Own work:** M each. (a) An accused who has left the ground: the case returns to waiting and is offered to a seat that does reach them
  (`queries/world_q.py::parties_before`). A judge rules only over people present in their ground; that stays. (b) An adjourned
  sitting writes only the adjournment and keeps the matter open. Plus changes 8 and 23.
- **Kept as built:** the verdict serves the petitioner or the seat they name (A-38), and stands per matter, one sentence per case as a first step
  (ED-SC-0038). A new hearing needs new grounds (A-39).
- **Wrong if:** ten rulings under two forms of hearing all give one sentence, or an adjourned matter disappears.

#### argue
- **For:** winning someone over on a question.
- **Today:** the most chosen verb here. The listener moves toward the speaker's general outlook whatever the topic, and never learns what was argued.
- **Own work:** a won argument also leaves the listener with the position argued, as something they were told. M. The movement of outlook stays. Plus change 1.
- **Wrong if:** two arguments on opposite topics leave the same claim.
- **Note:** A-131 asks that convictions and relationships shape arguments; that is wider and is not designed here.

#### construe
- **For:** reading an order one's own way and acting on that reading.
- **Today:** the reading is stored and nothing uses it. All five tries in play were refused.
- **Own work:** a won reading counts as the addressee's answer: one row in `rosters.yaml: writ_answers`, and the won event in
  `queries/person_q.py::WRIT_ANSWERED_KINDS`. M. Plus change 14 and change 16 (order 3). Its sign toward the order is −1 today and is left.
- **Wrong if:** the order is still outstanding for them after a won reading.

## Custody

A held person's acts through an office are already refused, by the gate and by the choice step. The remaining gap is the four army
orders anyone may give as themselves (`form_unit`, `assign_troops`, `disband_unit`, `order_unit`): a prisoner may still command an army (H-293; read, not
run). Ask the same reader there, once, with change 4.

#### warrant
- **For:** a court ordering a named officer to bring in a named accused.
- **Today:** the officer is never told, and seats that could not hold a prisoner may issue one.
- **Own work:** the row asks for the judging seat's own standing, by the existing `bench` basis. S. Plus changes 3 and 7.
- **Chosen by:** the judge of an accused who may leave or has not come.
- **Wrong if:** the officer does not have `arrest` among their options the next lap.

#### arrest
- **For:** the named officer taking the accused into custody.
- **Today:** the officer need not be with the accused; an unlawful try reads as "resisted"; an ordinary errand licenses it.
- **Own work:** none. Changes 1, 4, 6 and 7. The prompt row exists.
- **Wrong if:** an arrest rests on an errand paper, or happens at a distance.

#### capture
- **For:** taking an enemy alive.
- **Today:** an officer whose seat cannot hold prisoners fights, wins and holds nobody (22 of 40 tries by hand). Someone already held can be fought again.
- **Own work:** `loop/effects_combat.py::_eff_capture` gives the prisoner to the nearest seat above that can hold them; none, or already held, is refused
  before the fight. M. The write gate already admits custody on another seat where the licence holds (read). Plus change 4.
- **Wrong if:** a win holds nobody.

#### interrogate
- **For:** questioning a prisoner.
- **Today:** never possible, since nobody is held. The prisoner has no memory of confessing.
- **Own work:** none; change 2 covers the memory. A prompt row (change 16, order 8) only once prisoners exist and it still goes unchosen.
- **Wrong if:** a prisoner who confessed holds no claim of it.

#### pardon
- **For:** a ruler or judge freeing a prisoner or lifting a sentence. You ruled on 24 December that rulers may pardon
  prisoners (PR #773); how it works was not ruled. The verdict stays on record (a v16 plan recommendation, approved 16
  December).
- **Today:** the dice are read against the prisoner, so the one receiving mercy can deny it. It lifts custody and a ban, not service.
- **Own work:** the row's `brute: seat`, which its own note offers, so a seat's own decision does not roll. S. Lifting **service** is on hold: it needs
  a Layer-1 amendment, and if courts default to custody it seldom matters (`01_architecture.md` §4). A sworn oath is never lifted by pardon.
- **Not claimed:** the freed person learning of it needs change 2 only; no extra column.
- **Chosen by:** not designed. Nothing prompts mercy today, and no prisoner has yet existed in play. The honest sources
  are a petition for the prisoner, or a card from the content proposal; do not invent a motive.
- **Wrong if:** any pardon is denied by the prisoner's roll.

#### release
- **For:** giving up what is one's own: a seat, an oath, a cause, a tie. It is not freeing a prisoner; that is `pardon`, and a convict cannot free
  themselves (A-37).
- **Today:** 4 of 20 uses disowned a blood relative for no stated reason.
- **Own work:** a kin tie is offered only where the person holds a wrong against that relative: a need declared on the row and read by
  the one filter in `decision/options.py::opening_set`, not a branch for this verb. S. The act stays lawful. It ends wars, so change 17 gives it a prompt.
- **Wrong if:** kin are disowned over nothing.

## Orders

An order goes to someone under you: your sworn people, the holders of seats you may dismiss, and those without a seat in your land. This is built (A-22). It may
be given after the season opens (ruled 24 December).

#### issue
- **For:** a seat putting out a decree.
- **Today:** works. A decree whose roll fails still exists and may still be answered; that is a recorded reading (A-81) and is left.
- **Own work:** none. Changing a standing rule, such as a toll, takes no days and does not count toward the five (ruled). No verb changes a standing
  rule today; that is a gap for the time and content proposals.
- **Wrong if:** a decree never reaches its addressee.

#### dispatch
- **For:** sending one of your people to do something somewhere.
- **Today:** none of 48 orders in play said where to go. The person sent heard of it only if nearby (18 of 38).
- **Own work:** `queries/world_q.py::errands` returns the person **and** the place in need that prompted it, and `opening_set` puts the place in the order.
  A pair already ordered and unanswered drops out. M. Plus change 2 with its one row. What to *do* there comes from PR #771.
- **Wrong if:** an errand carries no place, or a person who complies is not found there.

#### comply
- **For:** doing what was ordered.
- **Today:** anyone who heard the order can comply, the sender included. Journeys happen; any other order opens a duty.
- **Own work:** none. Change 14.
- **Wrong if:** a bystander's or a second answer is accepted.

#### evade / defy
- **For:** refusing an order.
- **Today:** the sender always learns, so there is no evading. A failed defiance reads as yielding, though nothing is obeyed.
- **Own work:** a failed defiance leaves the order standing and says so. S; trace every reader of `compliance.yielded` first. Plus changes 13 and 14. The quiet
  form is silence, and change 13 gives silence its cost. Open refusal already feeds local unrest (H-1144).
- **Wrong if:** three ignored seasons leave the sender's suspicion below three, or a season of obedience does not lower it.

## Seats

#### confer
- **For:** giving someone a seat.
- **Today:** works. 6 of 11 refusals offered a lordship to a body of guards. On an empty seat a failed roll reads "resisted", with nobody resisting.
- **Own work:** M each. Offer it only to individuals, by a stamp made in `questions_for` with the gate's own test (`state/gate.py::may_sit`). An empty
  seat is rolled against the task alone. Plus change 2.
- **Wrong if:** any seat is offered to a group, or an empty seat resists.

#### revoke
- **For:** taking a seat back from its holder.
- **Today:** never chosen: the prompt that names a defiant officer has no row. When done by hand, the revoker's own seat is announced empty, and
  everyone who hears believes it.
- **Who can be dismissed** [run, seed 0]: 13 pairs. The King through the duchy of Valorsmark can dismiss 6; the Duchess of Hafenmark 3 (legal
  advisor, military commander, commune representative); the Duke of Varfell 3 (senior jarl, skald chief, military jarl); the Confessor 1, the King, and
  only by joint concurrence. Nobody can dismiss the duchess or a duke: that needs the duchy to lie in the monarch's own holdings (H-207).
- **Own work:** in `loop/effects_governance.py::_eff_revoke`, the ban on the dismissed officer makes no claim about the revoker's seat. M. **This
  lands before change 15.** Plus change 2. It was tried 4, 8 and 9 times in play before PR #704 and never since (ED-IN-0515): read that merge first.
- **Is the row allowed?** H-207 bars a motive for `revoke` in the scoring. The row adds none: it lists an answer to an existing prompt, which
  ED-FA-0057 later licensed.
- **Wrong if:** anyone who hears of a dismissal believes the revoker's seat is empty.

#### succeed
- **For:** the heir taking the empty seat.
- **Today:** a half-won claim holds the throne for a term and destroys the heir's title, so afterwards they have neither.
- **Own work:** none beyond change 5. Its prompt exists. You ruled on 24 December that heirs may inherit a title (PR #773). No titled seat fell
  empty in twelve seasons, so it will be seen only when a holder dies or is removed; deaths by age wait for ages to be authored (A-15).
- **Wrong if:** three seasons after a half-won claim the claimant no longer holds the title.

#### establish
- **For:** founding an office over one's holding, or changing what an office may do.
- **Today:** works; 28 tries, 14 done.
- **Own work:** none.
- **Wrong if:** founded offices are never filled by `confer`.

#### declare
- **For:** a faction's leader publicly declaring war.
- **Today:** anyone whose seat can send troops may do it; four of five wars were declared by others.
- **Own work:** none beyond change 22. Changes 2 and 17 cover who hears and how a war ends. No war-cause test is proposed. Expect fewer wars.
- **Wrong if:** a war is declared by anyone who holds no head seat. Who may declare is an approved plan recommendation, not your own ruling; the
  ruling of 24 December left it alone.

## Not verified

- No verdict, arrest, interrogation or pardon was reached in any trial.
- Whether the gate admits a kept title in `succeed`, and whether `capture` works through a seat above, were read, not run.
- Everyone in the realm would hold one more claim per sitting under change 8; the effect on memory limits was not measured.
