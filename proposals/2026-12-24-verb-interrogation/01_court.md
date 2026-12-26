# Court, custody, orders and seats: 23 verbs interrogated for time, action cost and wiring

## Status: PROPOSED. Reference only; merging ratifies nothing. Verb-by-verb pass: court, custody, order and seat verbs. `00_head.md` overrides it where they differ (its §7).

Read against the tree at `/home/user/ttrpg` (paths below are under `engine/season/` unless they start elsewhere).
"#772" is the verb design in `vd_05_court_custody_seats.md` and "change N" its `vd_02_changes.md`. `evade / defy`
is one table row, so the 23 verbs are 23 rows. Each entry says what I opened or ran; anything else is marked as read
from a proposal.

**How time is charged today, for every verb below (opened, `state/carriers.py:743-753`, `decision/budget.py:52-55`):**
the only price is `Scene.cost`: one scene action per scene (more if it fills more than one slot), zero only when every
act's verb is in `rosters.yaml: management_orders`, which ships empty (`rosters.yaml:1887-1895`). A person has
`base − wound bands − travel legs` scene actions, floor 1. No verb row carries a time or day field, nothing
distinguishes a meeting from a letter from an order, and the person met spends nothing. So "Cost today" is the same
for all 23: **one scene action from the doer, nothing from anyone else**, unless an entry says otherwise.

**How anything is offered and chosen, for every verb below (opened):** no verb of this group is named in `decision/` (grep of `options.py`, `choose.py`); in `loop/` they are named only
where an effect is registered. A verb is offered when `queries/world_q.py::questions_for` stamps a referent of the row's `referent_class` on the question
a person answers (the occasion terms are built at `queries/world_q.py:8839`), and `decision/options.py::_opening_set`
(`:124`) forms one candidate per stamped id. What makes it *chosen* is the score in `decision/choose.py::score_terms`
(`:551`): pursuit, regard, and an occasion worth paid only where `rosters.yaml: occasion_answers` (`:5678`) lists the
verb for that occasion. "No occasion row" below means nothing but regard and pursuit lifts the verb. A season is five
laps (`loop/driver.py:352-358`, `Fixtures.scene_budget`); each lap runs choose, resolve, witness once, so news
made in one lap can be acted on in the next. That is the only "arrives later in the same season" the code has.

**Three runs of my own** (scripts in `/tmp/claude-0/s/243666122169/scratchpad/verbs/work/`; nothing in the repository
was touched): `p1.py` (does an order reach a commanded person, seed 0, hand-built acts through the real fold and
witness), `p2.py` (what witnesses believe after a dismissal), `ap.py` (three seasons of seeds 0 and 1 through
`harness.aperture`, counts per verb). Figures marked [#770] are quoted from the premise check and were not re-run.

---

## Court

### petition
- **Means:** ask someone who governs where you live to do something about a wrong or a want.
- **Time:** WRITTEN as coded: the paper is "sent" and no presence is asked (`rosters.yaml:3359-3363`,
  `read_to_addressee: petition`). One of the five written pieces; none of the sender's days; should take days to
  arrive. The model also allows going in person (a MEETING where an office-holder hears several callers a day); the
  code has no such mode. The class should depend on a declared mode, not on the verb. The addressee's answer is an
  ANSWER (no count).
- **Wiring today:** offered on a `Complaint` (`world_q.complaints_held`) to each `Governor` the petitioner's own ledger
  names (`world_q.py:7930`) → chosen through the `complaint` and `aggrieved` rows (`rosters.yaml:5715, 5724`) →
  requires a person and a place (typed) → no draw (`brute: counterparty`) → mints a `petition` Record held by the
  petitioner (`loop/effects_information.py:1272-1291`) → `petition.filed` → WITNESS delivers the text to the addressee
  wherever they are, in the same lap (`loop/witness.py:838-853`) → addressee's `petition_held` occasion (`transfer`,
  `open_case`); MATTER dockets it; ignored petitions are remembered. Cost: one scene action. No link broken.
- **Faults:** delivery ignores distance: it is the same lap for the next room and the far end of the realm
  (`witness.py:845-853` has no place test). Only a fault once days exist.
- **Architecture:** conforms. Delivery delay belongs in the one delivery step (`loop/witness.py`, the
  `DELIVERY_CHANNEL` block), not in the verb.
- **Correction:** none to the verb. When days are built: the delivery block holds a document until its road days have
  passed. Test first (`tests/test_vm_s1_b_documents.py`): a petition to a governor two road legs away is not in their
  ledger the lap it is written, and is after the legs' days.
- **Against #772:** agrees it works; #772 calls "heard at any distance" a pass, which the days ruling makes a defect
  ("writing takes days to arrive").
- **Confidence:** high.

### carry
- **Means:** take a petition you hold to a court that can hear it.
- **Time:** in person: road days to the court, then a caller's hearing before an office-holder. Counts as one MEETING
  started; the bench spends no count (it came to them) and may hear several callers a day. Fixed by the verb.
- **Wiring today:** offered on a held `petition` Record (`referent_class: Record.petition`) → **no occasion row**
  (chosen once in twelve seasons [#770]) → requires the paper exists, is held, is fresh (typed) → a task draw
  (`plain` plus the room's terms) → `_eff_carry` (`effects_information.py:694-784`) re-winds the paper's stages and
  appends a docket item; a lost draw appends a `declined` stage only → `petition.carried` / `carry.failed` → read by
  the docket, `determine`, the lapse pass. Cost: one scene action. **Broken:** the court is found from where the
  *carrier stands* (`world_q.py:821`, `place_of(w, actor)`), not from the seat the paper names; the carrier does not
  move and no travel is charged.
- **Faults:** (1) venue from the carrier, as above. (2) `capability: none` with a note that the skill has no
  definition row (`verb_table.yaml`, `carry.capability_note`). (3) Nothing prompts it.
- **Architecture:** conforms in shape. The venue is `world_q.petition_venue`'s to fix (one owner). Travel belongs to
  the existing journey body (`loop/effects_migration.py::_relocate`, `:223`), which already charges legs.
- **Correction:** `petition_venue` starts from the seat the paper's `to` names and walks up from there; if the carrier
  is not at that court's place the act is refused on a `present_at` conjunct (existing relation), so the person must
  `move` first. An occasion row `petition.ignored → carry` gives the reason. Test first
  (`tests/test_proceedings_residue.py`): a paper addressed to a judge in another duchy is not docketed at home.
- **Against #772:** agrees on the venue. Corrects it on time: #772 leaves the carrier standing still; under the days
  ruling "taking it to the court" is a journey, and the presence conjunct is what makes the days real.
- **Confidence:** medium (venue read and not run by me).

### open_case
- **Means:** a judge formally charges a named person, putting the matter on the court's list.
- **Time:** a desk act of an office on someone in its jurisdiction: no meeting, no travel. The model has no class for
  this (the accused is not "under" the judge in the sworn sense of an ORDER). By the precedent of A-104 (desk orders
  cost no scene) it takes no days and no count; the summons it writes travels as writing does. See (B) and (C1).
- **Wiring today:** offered to a seat with `remit:determine` on an `Accusable` (`world_q.accusables_held`,
  `world_q.py:7792-7806`: anyone the judge holds a dispute with) and through `petition_held` (`rosters.yaml:5688`) →
  requires the seat's scope, any claim about the person in the judge's own ledger (`own_ledger`, conjunct `charge`),
  fresh → no draw (`brute: seat`) → `_eff_open_case` (`effects_information.py:522-632`) mints a case file, a docket
  item and a summons addressed to the accused (`_citation`, `:642-655`) → `case.opened` → read by `determine`,
  `warrant` (the `accused` occasion), `interrogate`, `speak`. Cost: one scene action. **Broken:** the summons stays in
  the judge's hand (it is a `dispensation` minted by `open_case`, and `rosters.yaml: read_to_addressee` and
  `proclaimed` list neither, `:3368-3387`), so the accused is not told unless it is handed over with `give`.
- **Faults:** (1) the accused is not told, as above. (2) The `charge` conjunct accepts any claim about the person; the
  case file's `charge` is the optional `said` operand (`:606-608`) and may be empty. (3) Seven of ten tries in play
  were refused [#770].
- **Architecture:** conforms. The delivery fact is one roster row; the charge is `opening_set`'s to bind.
- **Correction:** as #772: change 3 (the loader compares kind-and-verb pairs; add `dispensation: [warrant, open_case]`)
  and bind the charge to the wrong behind the dispute. Test first (`tests/test_fa_decree_binds.py`): an accused in
  another town holds the summons text.
- **Against #772:** agrees. Adds the time class, on which #772 is silent.
- **Confidence:** medium (I read the summons path; I did not run a case).

### convene
- **Means:** a seat calls a sitting of its court or council for a given place and day.
- **Time:** two parts. Calling it is a desk act (no days, no count, notice travels as an order to the bench).
  Holding it is the ruled gathering: three days from the caller ("whoever calls a gathering attends it"), from each
  bench member and from each party who comes, plus their road. It counts as one MEETING started by the caller.
  Fixed by the verb.
- **Wiring today:** offered on a `Rung` where a matter waits (`world_q.matters_awaiting`, `world_q.py:7297-7345`) or a
  place the question names → **no occasion row**; queued and never carried out in play [#770] → requires only that
  the venue is a place above a person (`loop/predicates.py:825-870`) → no draw → `_eff_convene`
  (`loop/effects_governance.py:514-578`) writes a Date due at `w.tick + 1` unless told otherwise (`:559`) →
  `date.scheduled` → `loop/calendar.py` fires it when the next season opens and re-slots waiting matters. Cost: one
  scene action, from the caller only. **Broken:** nobody is summoned; the caller is not required to be there; the
  sitting is always next season, because the only clock is the season's opening.
- **Faults:** `_req_convene` checks neither that the seat's ground covers the venue nor that the date is ahead
  (`predicates.py:859-870`). The default date is next season (`effects_governance.py:559`).
- **Architecture:** conforms today. A sitting inside the season needs CALENDAR to fire on a day, which `04` §C.1 and
  PART D rows 17 and 45 forbid as written; ruling R14 allows that amendment. Until then the chain works a season late.
- **Correction:** `_req_convene` gains the two checks (#772). One occasion row (`matter → convene`, change 8). For
  days: the Date carries a day; attendance is read, not stored: whoever holds the Date (`date["holder"]`, `:571`) and
  the bench spend its days. Test first (`tests/test_authority_occasions.py`): a judge over a waiting case ranks
  `convene` in their first three; a seat cannot convene outside its ground.
- **Against #772:** agrees on the checks and the reason. Corrects one thing: #772 treats attendance as outside its
  scope; "whoever calls a gathering attends it" is ruled, and today the caller can be anywhere.
- **Confidence:** high on the code, medium on the days reading.

### speak
- **Means:** address a sitting, for or against, on a matter before it.
- **Time:** part of a sitting, never a meeting of its own. For the bench and the parties it is covered by the
  sitting's three days. For anyone else it is a MEETING they start (they travel to the sitting and spend its days).
  So the class depends on the speaker's role at that sitting, not on the verb. The model does not say whether an
  uninvited speaker counts against the five; I read it as yes (they started it).
- **Wiring today:** offered on a `Matter` the person holds a docket claim of (`world_q.py:950-981`) → **no occasion
  row**; never offered in my run (formed 0, seed 0, three seasons) because no sitting fires → requires only that the
  docket item exists (typed, one conjunct) → contest "a matter" → `_eff_speak` (`effects_information.py:1048-1078`)
  writes `filed` or `excluded` stages on the case file only when the speech cites something; otherwise nothing →
  `matter.carried / advanced / held / turned` → read by `determine`'s exhibits. Cost: one scene action. **Broken:** no
  presence is asked, so someone in another town can address the bench; a speech that cites nothing still announces
  that the matter moved.
- **Faults:** the row's cell has one conjunct, existence of the docket item (`verb_table.yaml`, `speak.requires_typed`);
  the row's own `requires` says "at the actor's venue" and nothing checks it. `capability: copying` is declared and
  `argue` is what moves the draw [#770, not re-run].
- **Architecture:** PART D row 5 forbids a success event for a write that did not happen, and the fold enforces it
  for every row except those listed in `rosters.yaml: write_optional` (`:3913-3916`). `speak` is listed there with all
  four of its kinds, which is the one place the empty speech is licensed.
- **Correction:** add the existing `present_at` relation to the cell (venue of the docket item); form a speech only
  where `world_q.filings` finds something to cite (change 5), and then drop `speak` from `write_optional` so a
  hand-built empty speech is refused, not announced. Test first (`tests/test_proceedings_residue.py`): a
  speaker in another place is refused `speech.unheard`; an uncited speech is not offered.
- **Against #772:** agrees.
- **Confidence:** medium (read; the presence gap was not run by me).

### determine
- **Means:** the bench decides the matter in front of it and the decision binds the party.
- **Time:** the closing act of a sitting. No count and no days of its own: the judge's days are the sitting's three,
  already spent by attending. The party spends the same three if present. Fixed by the verb.
- **Wiring today:** offered on a `Party` of a fired sitting before the judge's bench (`world_q.parties_before`,
  `world_q.py:875`), which needs the judge to hold a claim that the sitting fired (`sittings_before`, `:868-870`) →
  **no occasion row** → requires party, docket item, bench, quorum, case file, sitting (six typed conjuncts) →
  contest "a verdict", deferred to ENCOUNTER → `_eff_determine` (`effects_information.py:788-998`) opens the sentence
  edge the docketed arrangement names, clears the docket item, moves the judge's own aims → `matter.determined` etc.
  → read by custody and ban readers, `pardon`, the party's ledger. Cost: one scene action. **Broken upstream:** never
  offered in my run (formed 0 of 8 eligible seats, seed 0) because no sitting was ever called.
- **Faults:** (1) every computed case names no arrangement (`open_case` passes `arrangement` only from a hand-built
  payload, `:580`), so the sentence is the fallback: service to the bench. (2) An adjournment is written as one more stage beside
  the sentence (`:980-981`), and the docket item is still cleared (`:991-992`), so "adjourned" does not keep the
  matter open [read, not run].
- **Architecture:** conforms. The sentence kind is data (`arrangements.yaml`); the arrangement must be named where the
  case is opened (`_eff_open_case`, `loop/matter.py::dock_petitions`).
- **Correction:** changes 8 and 23 as #772. For time: nothing on the row; `determine` inherits the sitting. Test first
  (`tests/test_proceedings_residue.py`): two forms of hearing give two different sentences.
- **Against #772:** agrees. I checked #772's "a judge rules only over people present in their ground": it holds.
  `may_determine` reads `home_of`, which despite its name is where the person stands (`state/gate.py:1076-1084`,
  "PRESENCE, NOT RESIDENCE", J-17). Under days this means a party who leaves before the third day escapes the
  sitting, so the summons and the party's attendance have to be part of the same design.
- **Confidence:** medium (no verdict has been seen in play, by me or by #770).

### argue
- **Means:** try to win someone present over to your view.
- **Time:** MEETING: one day, counts as one of the five for the arguer, and the same day from the hearer, who "may
  say no". Fixed by the verb.
- **Wiring today:** offered on a `Proposition` the question carries, to each known person who can hear → no occasion
  row, and it does not need one (attempted 74 times in three seasons, seed 0, my run) → requires the proposition
  exists and the hearer is `with` the arguer (typed) → contest "a proposition" → `_eff_argue`
  (`effects_information.py:1160-1215`) moves the hearer's aims toward the arguer's on a win, the arguer's toward the
  hearer's on a loss → `argument.won / held / lost`, `pursuit.moved` → read by the chooser through the moved aims.
  Cost: one scene action from the arguer; nothing from the hearer.
- **Faults:** (1) the topic is passed and never read: `_argued` (`:1218-1231`) takes `topic` and does not use it.
  (2) 8 of 74 tries refused `argument.refused` (my run): the hearer was not there. (3) The hearer cannot decline;
  the only resistance is the draw.
- **Architecture:** conforms.
- **Correction:** as #772 (a won argument leaves the hearer holding the position argued; change 1 for the absent).
  For time: the hearer's day is a read, not a write: a person's days used are the scenes they started plus the
  meeting-class acts that named them as counterparty (the row's `counterparty: to` already says who). Test first
  (`tests/test_vm_s1_c_persuasion.py`): two arguments on opposite topics leave different claims.
- **Against #772:** agrees; #772 is silent on the hearer's day and their right to refuse.
- **Confidence:** high.

### construe
- **Means:** read an order your own way and act on that reading.
- **Time:** ANSWER to something that came to you: no count. It is one of the three answers to an order (obey,
  refuse, reinterpret), so it should cost what they cost. Fixed by the verb.
- **Wiring today:** offered on a `dispensation` addressed to the person (`world_q.writs_addressed`, `world_q.py:5763`)
  → the `writ` occasion row lists only `comply` and `evade / defy` (`rosters.yaml:5680`), so nothing lifts it (formed
  for 2 people, attempted 0, my run) → requires the writ, a claim of it, and a differing belief (typed) → contest "a
  proposition" → `_eff_construe` (`effects_information.py:1929-1948`) mints a Proposition holding the reader's value
  → `terms.construed` etc. → **read by nothing that decides the order**: it is not in `rosters.yaml: writ_answers`
  (`:3742`) nor in `person_q.WRIT_ANSWERED_KINDS` (`person_q.py:2728`). Cost: one scene action.
- **Faults:** the reading changes no obligation (above). It is offered where the fold then refuses before the draw
  [#770].
- **Architecture:** conforms; the fix is two data members and one frozenset, at their owners.
- **Correction:** as #772: `construe` joins `writ_answers`, its won event joins `WRIT_ANSWERED_KINDS`, and the `writ`
  occasion row lists it. Test first (`tests/test_fa_decree_binds.py`): after a won reading the order is no longer
  outstanding for that person.
- **Against #772:** agrees.
- **Confidence:** medium (not run by me).

---

## Custody

### warrant
- **Means:** a court orders a named officer to bring in a named accused.
- **Time:** ORDER: no days, no count, any day, travels at a rider's pace; the officer spends their own days. Fixed
  by the verb, and the row already proves it: its cell asks `basis: command` of `to` (the officer is under the seat).
- **Wiring today:** offered to a seat with `remit:issue` on a `Docketed` accused, narrowed by the `accused` row
  (`rosters.yaml:5709`) → requires the officer exists, is commanded, and the judge holds a claim of the accused →
  contest "a standing" against the officer → `_eff_warrant` (`effects_information.py:390-394`) mints the same paper
  `issue` does, at every band including Failure → `warrant.issued / ignored` → read by `warrants_for`
  (`world_q.py:5971`) and the `warrant` occasion (`arrest`). Cost: one scene action. **Broken:** the text never
  reaches the officer: `proclaimed` lists `dispensation: [issue, dispatch]` and not `warrant` (`rosters.yaml:3386`).
  Formed for nobody in my run (no docketed accused reached a commanding seat).
- **Faults:** (1) not delivered, as above. (2) A lost draw still writes the warrant (`writes.Failure: [Record.exists]`)
  and announces it "ignored". (3) Any seat with `remit:issue` may issue one, whether or not it can hold a prisoner.
- **Architecture:** conforms. Delivery is one roster row once the loader compares (kind, verb) pairs
  (`data/rosters.py::check_record_verb_rosters`).
- **Correction:** changes 3 and 7 as #772, plus the `bench` basis on the row. Test first
  (`tests/test_fa_decree_binds.py`): an officer across the realm holds the warrant's text the lap after.
- **Against #772:** agrees. Adds: a free order should not be rolled against the officer at issue; the officer's
  answer (obey, delay, refuse) is where regard and difficulty belong, which is what ED-FA-0059 rules. Today the
  roll changes nothing downstream [#770: a "failed" warrant arrests as well as a good one].
- **Confidence:** high.

### arrest
- **Means:** the named officer goes and takes the accused into custody.
- **Time:** the officer's own days, carrying out an order: the road to the accused, then a FIGHT of one day ("force
  asks nobody"), then the road back with the prisoner if custody is elsewhere. The model does not say whether a
  fight started under orders counts against the officer's five; I read it as counting (they start it). Fixed by
  the verb.
- **Wiring today:** offered to a seat with `remit:dispatch` on a person a paper names (`world_q.warrants_heard`,
  `:6053`) through the `warrant` row (`rosters.yaml:5683`) → requires only that the subject is a person (typed, one
  conjunct) → contest "a standing", capability `arms` → `_eff_arrest` (`effects_information.py:1763-1798`) checks
  the paper, custody, purview, and opens a `detain` edge to the issuing seat → `arrest.made / resisted` → read by
  every custody reader. Cost: one scene action. **Broken:** no presence conjunct, so the officer need not be with the
  accused; the licence is checked in the effect, after the dice, so an unlawful try that loses reads "resisted".
- **Faults:** (1) no `with` on the row. (2) `warrants_for` (`world_q.py:5979-5991`) accepts any `dispensation` whose
  subject is the person, so an errand order naming them licenses their arrest. (3) Formed for 1 person and never
  attempted in my run.
- **Architecture:** conforms in shape; presence is an existing relation; the warrant test has one owner (the roster
  `warrant_sourced` and its readers).
- **Correction:** changes 4, 6, 7 as #772 (the `with` relation on the row; a warrant mark). For time: with `with` on
  the row the officer must `move` first, which is what makes the order cost them days. Test first
  (`tests/test_proceedings_residue.py`): an arrest at a distance is refused; an errand paper licenses none.
- **Against #772:** agrees.
- **Confidence:** high on the row, medium on play (never seen).

### capture
- **Means:** take an enemy or wrongdoer alive by force.
- **Time:** FIGHT: one day, counts as one of the five, asks nobody; the road to reach them first. The person
  captured loses the same day. Fixed by the verb.
- **Wiring today:** offered to a seat with `remit:dispatch` on a `Person` the actor has a war or crime context against
  → no occasion row (formed for 3, attempted 0, my run) → requires the person exists, is `with` the actor, both are
  individuals (typed) → the combat module → `_eff_capture` (`loop/effects_combat.py:545-610`): wounds, and a `detain`
  edge only if the *subject* yielded → `person.captured`, `body.changed`, `person.died` → read by custody readers.
  Cost: one scene action. **Broken:** where the officer's seat cannot hold a prisoner and no warrant names one that
  can, a won fight holds nobody (`:601-604` returns the wounds alone).
- **Faults:** as above; and a person already held can be fought again (`:589` returns the wounds).
- **Architecture:** conforms. The custody seat is `_eff_capture`'s to choose; the gate already admits custody on
  another seat under licence [#772, read].
- **Correction:** as #772: give the prisoner to the nearest seat above that can hold them; none, or already held, is
  refused before the fight (a typed relation, because a fight cannot be undone, change 4 step 2). Test first
  (`tests/test_in12_step9.py`): no won capture leaves the loser free.
- **Against #772:** agrees.
- **Confidence:** medium (read, not run by me; #770 ran 22 of 40 holding nobody).

### interrogate
- **Means:** question a prisoner you hold.
- **Time:** MEETING: one day, counts as one of the five for the questioner. The prisoner cannot refuse the meeting
  (they are held) but may say nothing, which the draw already is. The questioner must be where the prisoner is kept.
  Fixed by the verb.
- **Wiring today:** offered to a seat with `remit:determine` on a `Detainee` → no occasion row; never offered (no
  prisoner has existed in play) → requires a person, held, held for this seat, inside the seat's purview, with a
  docketed charge (`loop/predicates.py:626-668`) → contest "a proposition" → `_eff_interrogate`
  (`effects_information.py:1082-1119`) files a confession stage on the case file → `confession.*` → read by the
  hearing's exhibits. Cost: one scene action.
- **Faults:** presence is not asked: `_req_interrogate` checks that the prisoner is inside the seat's *purview*
  (`predicates.py:664`), not that the questioner is with them. A realm-wide seat can question a prisoner anywhere.
- **Architecture:** conforms. The row has no typed cell, so the check lives in `loop/predicates.py`; presence is the
  existing `with` relation and would be the row's first typed conjunct.
- **Correction:** add `with` (questioner and prisoner in one place). An occasion row only once prisoners exist
  (#772). Test first (`tests/test_in12_step9.py`): a judge in another town is refused.
- **Against #772:** #772 says "own work: none". Corrects it: the missing presence check is the same fault #772
  repairs for `arrest` and `speak`, and under days it decides whether questioning costs a journey.
- **Confidence:** medium (read; never reached in play).

### pardon
- **Means:** a ruler or judge frees a prisoner or lifts a ban.
- **Time:** a desk act of the seat that holds the restraint: no days, no count; the word travels at a rider's pace
  to wherever the prisoner is kept, and they are free when it arrives. Fixed by the verb. (Precedent: A-104.)
- **Wiring today:** offered to a seat with `remit:determine` on a `Restrained` person (`world_q.restrained_on_seats`,
  `:7280`) → no occasion row; never offered (nobody is held) → requires a person the seat sits over as a bench
  (typed) → contest "a matter" with the prisoner as the opposition → `_eff_pardon`
  (`loop/effects_governance.py:463-499`) closes the restraints the band allows → `detention.ended`, `ban.ended`,
  `pardon.denied` → read by every custody reader. Cost: one scene action.
- **Faults:** the seat's own mercy is rolled against the person receiving it (`contests: "a matter"`, no `brute`);
  [#770: 59 of 60 denied at even skill]. It lifts custody and bans, never a sentence of service (`:493`,
  `RESTRAINT_KINDS`).
- **Architecture:** conforms. `brute: seat` is the row's existing way to say "the seat decides, no draw"
  (`open_case`, `convene`, `dispatch`, `declare` use it).
- **Correction:** `brute: seat` on the row, as #772. Test first (`tests/test_in12_step9.py`): no pardon is denied
  by a roll.
- **Against #772:** agrees. Adds the time class: a free act must not also be a gamble, or the free order becomes a
  free re-roll every lap.
- **Confidence:** medium (read; the 59 of 60 is #770's).

### release
- **Means:** give up something that is yours: a seat, an oath, a cause, a tie.
- **Time:** depends on what is given up, and the model does not say. Resigning a seat or leaving a cause is a
  declaration to whoever you held it from: WRITTEN (one of five), or said in person at a meeting you are already
  in. Ending your side of a war is ruled to work by letter and by envoy (ED-FA-0058), so the class follows a
  declared mode. It is never an ORDER (it goes up or sideways).
- **Wiring today:** offered on the object of a live edge the person owns (`decision/options.py::_opening_set`), no
  occasion row (attempted 5, all done, my run) → requires a live releasable edge the person owns that no bench
  imposed (`loop/predicates.py:499-535`) → no draw (`brute: own`) → `_eff_release`
  (`loop/effects_governance.py:318-364`) closes the edges → `tenure.closed`, `commitment.ended` → read by seat,
  war and faction readers. Cost: one scene action.
- **Faults:** kin ties are releasable, so people disown relatives with no stated cause [#770: 12 offers at tick 0,
  4 of 20 uses]. The act is `public: false`; I did not trace who learns of a resignation.
- **Architecture:** conforms. What may be released is `rosters.yaml: releasable_kinds`; the reason belongs in
  `opening_set`'s one filter.
- **Correction:** as #772 (a kin tie is offered only where the person holds a wrong against that relative; an
  occasion row for ending a war, change 17). For time: a resignation or a peace reaches the other side by the
  delivery step, like a petition. Test first (`tests/test_instruments.py`): the lord whose officer resigned holds a
  claim of it without having been present (run it on today's code first: it may already pass through change 2's
  reader, `epistemic.py::_public_edge_ends`).
- **Against #772:** agrees; #772 is silent on the time class.
- **Confidence:** medium.

---

## Orders

"Under you" already has one owner in code: `queries/world_q.py::commands` (`:4680-4705`): your sworn people, holders of
seats you command, and seatless people in your land. `issue` and `warrant` ask it in their typed cell (`basis:
command`), `dispatch` asks it in `loop/predicates.py:760`. So for these three the ORDER class is fixed by the verb's
own precondition, and R13 needs no list for them.

### issue
- **Means:** a seat puts out a decree to someone it commands.
- **Time:** ORDER: no days, no count, any day, rider's pace; the person it reaches spends their own days and may
  obey, delay or refuse. Fixed by the verb (the cell asks `basis: command`). A decree that sets a lasting rule for a
  place or office (a toll, a law) would be a STANDING RULE, equally free; no computed `issue` is one today.
- **Wiring today:** offered to a seat with `remit:issue` on a `Proposition` it holds a claim of, to a commanded
  person → no occasion row (attempted 3 times in three seasons, seed 0, my run) → requires executor, command, a
  claim of the terms (typed) → contest "a standing" against the addressee → `_eff_issue`
  (`effects_information.py:347-364`) mints a `dispensation` at every band, Failure included → `dispensation.issued /
  ignored` → proclaimed (`rosters.yaml:3386`), so the addressee's `writ` occasion offers `comply` and `evade / defy`.
  Cost: one scene action.
- **Faults:** (1) it arrives at once at any distance: in my run 18 of 18 decrees to a commanded person standing
  elsewhere were in that person's ledger after the same lap's witness step (`p1.py`; 7 more were refused before
  minting). (2) The draw changes nothing for the person ordered: a Failure writes the same paper
  (`writes.Failure: [Record.exists]`) [#770 ran the downstream comparison; I did not].
- **Architecture:** conforms. `04` PART D row 51 as amended by A-104 already prices a scene of management orders at
  zero, and `Scene.cost` (`state/carriers.py:743-753`) implements it; the roster it reads is empty.
- **Correction:** for time, `issue` is a member of the free class (see B) and, being free, takes `brute: seat` so it
  cannot be re-rolled without limit; the addressee's answer carries the uncertainty (ED-FA-0059). Delivery waits the
  road's days. Test first (`tests/test_management_orders.py`): a scene of one `issue` costs nothing; and
  (`tests/test_fa_decree_binds.py`) a decree to a person two legs away is unread until the legs' days pass.
- **Against #772:** corrects it. #772 says "own work: none" and keeps the failed-roll decree as a recorded reading
  (A-81). Under a free order that reading becomes a free retry every lap, because only a precondition refusal bars
  a repeat (`loop/deliberate.py:295-301`), not a lost draw.
- **Confidence:** high on delivery (run), medium on the retry consequence (read).

### dispatch
- **Means:** send one of your people to go somewhere and do something.
- **Time:** ORDER, fixed by the verb. The person sent spends the days: the road (seven a leg) and then the work
  (ten to thirty if it is long work), and is held by it.
- **Wiring today:** offered to a seat with `remit:dispatch` on a commanded person through the `errand` row
  (`rosters.yaml:5691`; `world_q.errands`, `world_q.py:10948-10972`) → attempted 9, given 8, seed 0, my run →
  requires the person exists and is commanded, and any destination lies in the seat's purview
  (`loop/predicates.py:744-767`) → no draw (`brute: seat`) → `_eff_dispatch` (`loop/effects_governance.py:47-63`)
  mints an order whose `at` is the payload's `dest` → `order.given` → the addressee's `writ` occasion. Cost: one scene
  action. **Broken twice:** no computed order names a place: `dest` is read at `effects_governance.py:63` and
  `predicates.py:762` and written nowhere in `decision/` or `queries/` (grep). And the order reaches its addressee
  only by chance: 8 of 19 when standing with the sender, 4 of 25 when elsewhere (`p1.py`).
- **Faults:** as above. `errands` returns the people and drops the place in need that prompted it (`:10965-10971`).
- **Architecture:** conforms. The place is `errands`' to return; delivery is `epistemic.py::notice` and the delivery
  step.
- **Correction:** as #772: `errands` returns (person, place) and `opening_set` puts the place in the order;
  `counterparty: subject` on the row so the person sent does not roll to notice (change 2). For days: delivery by
  the delivery step at a rider's pace, not by presence. Test first (`tests/test_dispatch_sends.py`): a computed
  order carries a place, and the person sent holds it without having been in the room.
- **Against #772:** agrees. One correction: change 2 "reaches nobody new", so after it a person sent who is in
  another town still never hears (4 of 25 today). An order must be *delivered*, which is the petition's mechanism
  (`loop/witness.py:838-853`), not the notice draw's.
- **Confidence:** high (run).

### comply
- **Means:** do what you were ordered.
- **Time:** ANSWER: no count. The doing takes the complier's own days: the road if the order names a place, and
  LONG WORK if it names a task. Fixed by the verb; the days depend on the order.
- **Wiring today:** offered on a `dispensation` the person holds a claim of, through the `writ` row
  (`rosters.yaml:5680`) → formed for 3 people, attempted once, seed 0, my run → requires the writ, a claim of its
  terms, a stage still open (typed) → a task draw (`routine`) → `_eff_comply`
  (`loop/effects_migration.py:132-184`) opens an obedience edge to the issuing seat and, if the order names a place
  and is addressed to the complier, relocates them through `_relocate` (`:223-252`), which appends the journey's
  legs to `Person.travel_leg` → `compliance.given`, `travel.ordered` → read by `person_q.suspicions`
  (`person_q.py:2731`). Cost: one scene action now, and one fewer scene action per leg afterwards
  (`decision/budget.py:54`; MATTER wears one leg off each season, `loop/matter.py:1111-1192`).
- **Faults:** (1) the cell does not ask that the order is addressed to the complier (`comply.requires_typed`: writ,
  own claim, open stage), so anyone who heard it may answer; the addressee test is applied to travel only (`:171`).
  (2) Obeying is drawn and can fail with nothing lacking [#770: 38 of 60]. (3) The journey is instant: the
  complier is at the destination in the same lap (`_relocate` closes and opens the `contain` edge at `w.tick`).
- **Architecture:** conforms; `travel_leg` is the existing owner of "the road costs you", and is where days attach.
- **Correction:** change 14 (a) as #772 (one relation, "addressed to you and unanswered"). For days: the legs
  `_relocate` already appends become road days; no new field. Test first (`tests/test_fa_decree_binds.py`): a
  bystander's `comply` is refused.
- **Against #772:** agrees.
- **Confidence:** high on the row, medium on play (one attempt seen).

### evade / defy
- **Means:** refuse an order, openly or by slipping it.
- **Time:** ANSWER: no count, no days. The ruling names three answers: obey, delay, refuse. One row covers refuse
  only. Delay is not a verb and should not become one: it is silence until the deadline, which change 13 prices.
- **Wiring today:** offered on a `dispensation` through the `writ` row → attempted 7, withheld 5, seed 0, my run →
  requires the writ and a claim of it (typed; no open-stage conjunct, unlike `comply`) → a task draw → no effect
  (`writes: []`) → `compliance.withheld`, or `compliance.yielded` on a lost draw → read by `suspicions`, which feeds
  the `recall` occasion (`world_q.py:5620-5647`), and by local unrest (`rosters.yaml:7174`). Cost: one scene action.
- **Faults:** (1) a lapsed order can still be defied (no `stage_open`). (2) `compliance.yielded` writes nothing and
  obeys nothing (its deed cells are 0.0, `rosters.yaml:6628`). (3) There is no evading: the sender always learns
  [#770: 30 of 30]. (4) Ignoring an order costs nothing, so refusing is strictly worse than silence.
- **Architecture:** conforms.
- **Correction:** as #772: the `stage_open` conjunct `comply` has; a failed defiance leaves the order standing;
  change 13 (silence counts) and 14 (the sign toward the sender). Test first (`tests/test_vm_s1_b_documents.py`):
  an order delivered and ignored counts once; a lapsed order cannot be defied.
- **Against #772:** agrees, and adds the missing conjunct, which #772 does not list.
- **Confidence:** high on the row.

---

## Seats

### confer
- **Means:** give someone a seat.
- **Time:** Jordan's own example of a desk order ("assign this", A-104): no days, no count, and the news travels at
  a rider's pace. Fixed by the verb. The person appointed "may say no", and no new mode is needed for that: their
  refusal is their own `release` of the seat, which exists and works. The person appointed does learn of it
  [#770: 60 of 60]; the person displaced mostly does not [#770: 11 of 60], which change 2 covers.
- **Wiring today:** offered to a seat with `remit:confer` on an `Office` its holder believes empty, narrowed by the
  `vacancy` row (`rosters.yaml:5679`) → attempted 4, all refused (`confer.bad_conferee` 2, `confer.across_chains` 1,
  `confer.refused` 1), seed 0; attempted 5, 3 refused, seed 1 (my run) → requires ten clauses (`loop/predicates.py:122-223`) → contest "a seat"
  against the incumbent, or a stand-in when the seat is empty → `_eff_confer` (`loop/effects_governance.py:89-171`)
  closes the old hold and opens the new → `tenure.opened / closed`, `appointment.resisted` → read by
  `person_q.holders_named`, `vacant_named`. Cost: one scene action.
- **Faults:** (1) seats are offered to groups, which the fold always refuses (`confer.bad_conferee`, 2 of 4 in my
  run). (2) An empty seat can "resist" (a stand-in opposes) [#770: 107 of 200]. (3) The person appointed is not
  asked.
- **Architecture:** conforms. Who may sit is `state/gate.py::may_sit` (`:864-874`); the offer should use the same
  test where it is formed.
- **Correction:** as #772 (offer only individuals; an empty seat rolls against nothing). Test first
  (`tests/test_authority_occasions.py`): no seat is offered to a group.
- **Against #772:** agrees; #772 is silent on time.
- **Confidence:** high (run: 9 tries over seeds 0 and 1, 7 refused, 2 done).

### revoke
- **Means:** take a seat back from the person holding it.
- **Time:** ORDER: Jordan's own example ("fire this person", A-104). No days, no count; the dismissed person is under
  the dismisser by the gate's own test (`state/gate.py::may_revoke`, `:939-951`). Fixed by the verb.
- **Wiring today:** offered to a seat with `remit:revoke` on an `Office`; a `recall` occasion is stamped
  (`world_q.py:8839`, `recalls` at `:5620`) but `occasion_answers` has no `recall` row (I listed the loaded roster:
  19 rows, none named `recall`) → formed for 4 people, attempted 0, seed 0, my run → requires the seat, a disposal,
  authority, a holder, any needed concurrence (`predicates.py:672-740`) → contest "a seat" against the holder →
  `_eff_revoke` (`loop/effects_governance.py:367-447`) closes the hold and, on a full win of an appointed seat,
  opens a ban from the dismissed person to the *revoker's* seat (`:433-437`) → `tenure.closed`,
  `revocation.resisted`. Cost: one scene action.
- **Faults:** the ban edge is announced under the act's one kind, `tenure.closed` (`:446`, no `earns`), and a ban is
  read as both its ends (`epistemic.py:113-114`), so hearers take the revoker's seat as vacated. **Run (`p2.py`,
  the 13-seat fixture, band forced):** at Success the revoker themself comes to believe their own seat empty while
  still holding it; at Partial (no ban) nobody does.
- **Architecture:** the event is false about a seat, which PART D row 5's intent forbids. Owner: `_eff_revoke`
  names the ban's subject with its own kind, as `_eff_pardon` does for each edge (`:499`).
- **Correction:** as #772, before the `recall → revoke` row (change 15). Test first (`tests/test_notice_draw.py` or
  the governance tests): after a full dismissal, `vacant_named` of the revoker's seat is false for every hearer.
  My `p2.py` is that test in script form and fails today.
- **Against #772:** agrees. Adds: as a free order it must not be a re-rollable draw (see A3).
- **Confidence:** high (run).

### succeed
- **Means:** the heir takes the seat that has fallen empty.
- **Time:** the model does not answer it. It is the heir's own claim, not an order and not a meeting. Cheapest
  consistent reading: a desk act like the others of office (no days, no count), with the news travelling at a
  rider's pace, and the heir's journey to the seat a `move` of their own. Fixed by the verb.
- **Wiring today:** offered on an `Office` whose succession title the person holds and whose vacancy their ledger
  names, through the `heir` row (`rosters.yaml:5684`) → never offered in my run (no titled seat fell empty) →
  requires the seat, no ban, an individual, a claim the gate admits (`loop/predicates.py:227-253`) → contest "a
  seat" → `_eff_succeed` (`loop/effects_governance.py:174-244`) opens the hold, closes the heir's title, gives rival
  title-holders a grudge → `succession.claimed`, `succession.contested`. Cost: one scene action.
- **Faults:** on a partial win the hold is given a short term (`:219`) and the heir's title is closed all the same
  (`:232-233` closes every `held` title with no test of the band), so when the term ends they hold neither [read;
  #770 ran it].
- **Architecture:** a false success in PART D row 5's sense (the title is spent for a seat that is not kept).
  Owner: `_eff_succeed`.
- **Correction:** as #772 change 5: keep the title when the win is provisional. Test first
  (`tests/test_authority_occasions.py` or the succession tests): three seasons after a half-won claim the claimant
  still holds the title.
- **Against #772:** agrees.
- **Confidence:** medium (read, not run by me).

### establish
- **Means:** found an office over your own holding, or change what an office you run may do.
- **Time:** STANDING RULE: "changing a standing rule of a place or office you run" is this verb's second half
  exactly, and founding an office over your own holding is the same kind of act. No days, no count. Fixed by the
  verb. This corrects the days paper, which says no verb gives R15 anything to apply to.
- **Wiring today:** offered to a seat with `remit:confer` on a `Holding` (`world_q.founds_over`) through the
  `holding` row (`rosters.yaml:5682`) → attempted 9 in three seasons, seed 0, my run → requires seven clauses
  (`loop/predicates.py:374-495`) → contest "a seat", `demanding` → `_eff_establish`
  (`loop/effects_governance.py:247-315`) writes the new office, or rewrites an existing office's grant → 
  `office.established`, `remit.changed`, `office.unrecognised` → the founder is then offered `confer` on it. Cost:
  one scene action.
- **Faults:** none in the wiring. For time: a free standing rule that is drawn at `demanding` [#770: 66 of 100
  failed] is a free retry every lap, as for `issue`. The "change what an office may do" half is reachable only by a
  hand-built act [#770; the overlay keys have no source in `decision/`, not re-checked by me].
- **Architecture:** conforms.
- **Correction:** none needed for wiring. For time: member of the free class, and `brute: seat` (your own holding,
  your own decision). Test first (`tests/test_management_orders.py`): a scene of one `establish` costs nothing.
- **Against #772:** agrees on wiring ("own work: none"); #772 is silent on time. Corrects `time_part9.md` §4.
- **Confidence:** medium (the standing-rule reading is mine; it is free under either reading if C1 is answered as
  recommended).

### declare
- **Means:** a faction's leader publicly declares war on another faction.
- **Time:** the model does not answer it: a proclamation to the world is not an order (it goes to nobody under
  you), not a meeting and not a letter. Recommended: a desk act, no days and no count, the news travelling at a
  rider's pace; see C1. Fixed by the verb.
- **Wiring today:** offered to a seat with `remit:dispatch` on a faction's `Proposition` → no occasion row in
  `occasion_answers`; its reasons are the three war prompts (`world_q.war_targets`, `:5162`, and the two creed
  readers) → formed for 13 people, declared 3 times in three seasons, seed 0, my run → requires only that the
  target exists (typed) → no draw (`brute: seat`) → `_eff_declare` (`effects_information.py:1960-1986`) checks own
  faction, membership and `may_wage`, then mints the war and the declarer's commitment → `war.declared` (public) →
  read by `faction_q.at_war`. Cost: one scene action.
- **Faults:** any member whose seat can muster may declare (`:1977`, `may_wage`; `state/gate.py:1271-1281`): the
  test is "holds a seat that can send troops", not "leads the faction". The real checks sit in the effect, after
  admission, so an impossible declaration is refused by the write clause and not by a named reason.
- **Architecture:** conforms. The new test belongs beside `may_wage` in `state/gate.py`, asked by the effect and by
  the three prompts.
- **Correction:** as #772 change 22. Test first (`tests/test_cp_t09_declare.py`): a jarl is refused, a duke is not.
- **Against #772:** agrees.
- **Confidence:** high on the code; who declared in my run was not broken down.

---

## The 23 at a glance

| verb | time class it should have | fixed by | cost today | first broken link |
|---|---|---|---|---|
| petition | WRITTEN (or MEETING in person) | declared mode | 1 scene | none; arrives at once at any distance |
| carry | MEETING + road | verb | 1 scene | court found from the carrier; no journey |
| open_case | desk act, free (C1) | verb | 1 scene | accused never told |
| convene | desk act to call; 3-day gathering to hold | verb | 1 scene | no reason to call; caller need not attend; always next season |
| speak | inside a sitting | role at the sitting | 1 scene | no presence; empty speech announced |
| determine | inside a sitting | verb | 1 scene | never reached: no sitting |
| argue | MEETING, 1 day both | verb | 1 scene, arguer only | topic unused |
| construe | ANSWER | verb | 1 scene | reading read by nothing |
| warrant | ORDER | verb (`basis: command`) | 1 scene | text never reaches the officer |
| arrest | executor's days: road + FIGHT | verb | 1 scene | no presence; errand counts as warrant |
| capture | FIGHT, 1 day | verb | 1 scene | win may hold nobody |
| interrogate | MEETING, 1 day | verb | 1 scene | no presence; no prisoners exist |
| pardon | desk act, free (C1) | verb | 1 scene | rolled against the prisoner |
| release | WRITTEN or in person | declared mode | 1 scene | kin disowned for nothing |
| issue | ORDER (or STANDING RULE) | verb (`basis: command`) | 1 scene | arrives at once; roll changes nothing |
| dispatch | ORDER | verb (`commands`) | 1 scene | no place in the order; reaches by chance |
| comply | ANSWER; own days for road and work | verb | 1 scene + legs | anyone may answer; journey instant |
| evade / defy | ANSWER | verb | 1 scene | lapsed orders defiable; silence is free |
| confer | desk order, free (A-104) | verb | 1 scene | offered to groups |
| revoke | ORDER, free (A-104) | verb | 1 scene | false news of the revoker's own seat; no reason to choose |
| succeed | desk act, free (model silent) | verb | 1 scene | half win destroys the title |
| establish | STANDING RULE, free | verb | 1 scene | none |
| declare | desk act, free (C1) | verb | 1 scene | not limited to the faction's head |

**What my runs showed** (`ap.py`, the built realm, three seasons, through `harness.aperture`; "offered" is people
offered the verb at least once, "tried" is acts chosen):

| verb | seed 0 offered / tried / refused | seed 1 offered / tried / refused |
|---|---|---|
| petition | 29 / 22 / 0 | 13 / 7 / 0 |
| carry | 5 / 0 / 0 | 2 / 0 / 0 |
| open_case | 8 / 4 / 1 | 5 / 0 / 0 |
| convene | 11 / 0 / 0 | 11 / 0 / 0 |
| speak | 0 / 0 / 0 | 3 / 0 / 0 |
| determine, warrant, interrogate, pardon, succeed | 0 / 0 / 0 | 0 / 0 / 0 |
| argue | 35 / 74 / 8 | 36 / 52 / 5 |
| construe | 2 / 0 / 0 | 3 / 0 / 0 |
| arrest | 1 / 0 / 0 | 0 / 0 / 0 |
| capture | 3 / 0 / 0 | 1 / 0 / 0 |
| release | 46 / 5 / 0 | 46 / 4 / 0 |
| issue | 4 / 3 / 0 | 5 / 3 / 0 |
| dispatch | 3 / 9 / 1 | 3 / 9 / 0 |
| comply | 3 / 1 / 0 | 4 / 6 / 0 |
| evade / defy | 3 / 7 / 0 | 4 / 1 / 0 |
| confer | 2 / 4 / 4 | 3 / 5 / 3 |
| revoke | 4 / 0 / 0 | 4 / 0 / 0 |
| establish | 3 / 9 / 0 | 3 / 8 / 0 |
| declare | 13 / 3 / 0 | 13 / 1 / 0 |

Twelve of the 23 were never tried in six seasons: `carry`, `convene`, `speak`, `determine`, `construe`, `warrant`,
`arrest`, `capture`, `interrogate`, `pardon`, `revoke`, `succeed`. This agrees with #770 on the same code and is two
seeds, not a rate.

---

## (A) Faults shared by several verbs, each with its one owner

1. **Acts done in person do not ask for presence.** `speak`, `arrest`, `interrogate`, and in effect `carry` (the
   court) and `convene` (the caller). `argue` and `capture` do ask (`with`). **Owner:** each row's typed cell, with
   the relations that exist (`with`, `present_at`; grammar in `data/requires.py`). No code. This is also the whole
   of how these verbs come to cost road days: with presence asked, the person must `move` first, and `_relocate`
   already charges legs.
2. **A paper addressed to someone reaches them in four different ways.** `petition`: same lap, any distance
   (`loop/witness.py:838-853`). `issue`: same lap, any distance (18 of 18, `p1.py`). `dispatch`: by chance (8 of 19
   together, 4 of 25 apart, `p1.py`). `warrant` and the summons of `open_case`: never. **Owner:** the two rosters
   `read_to_addressee` and `proclaimed` (`rosters.yaml:3348-3387`), their loader
   (`data/rosters.py::check_record_verb_rosters`), and the one delivery block in `loop/witness.py`. Travel time for
   writing and orders attaches at that block and nowhere else.
3. **Acts the rulings make free are drawn, and a lost draw does not bar a retry.** `issue`, `warrant`, `confer`,
   `revoke`, `establish`, `pardon` each declare `contests:`. The bar on repeating an act covers a refusal on a
   precondition only (`loop/deliberate.py:295-301`). Free and re-rollable means the roll decides nothing. **Owner:**
   the row's `brute:` column (`open_case`, `convene`, `dispatch` and `declare` already say `brute: seat`). See C2.
4. **Nothing gives a reason to choose.** `carry`, `convene`, `speak`, `determine`, `construe`, `capture`,
   `interrogate`, `pardon`, `revoke` have no row in `rosters.yaml: occasion_answers` (`:5678`; 19 rows loaded). For
   `revoke` the occasion is already stamped and unanswered. **Owner:** that roster, one row at a time (#772 changes
   8, 15, 16).
5. **The licence is checked after the dice.** `arrest`, `declare`, `pardon`, `confer` on an empty seat: the effect
   holds the real test, so an impossible act that loses its roll reports a loss. **Owner:** `loop/resolve.py::_fold`
   (#772 change 4).
6. **The other person spends nothing and cannot decline.** `argue`, `interrogate`, `carry` (the bench), `convene`
   (bench and parties). **Owner:** none today. The row's `counterparty:` column already names who is met; the days
   they lose should be read from the season's acts, as the budget is (`04` PART D row 51: the budget is a Query),
   not stored on the person.
7. **The court chain cannot finish inside a season.** `_eff_convene` dates a sitting for the next season
   (`loop/effects_governance.py:559`) and only the season's opening fires a date (`loop/calendar.py`). Complaint to
   sentence is two seasons at best. **Owner:** `loop/calendar.py`, under `04` §C.1 and PART D rows 17 and 45; ruling
   R14 permits the amendment.

## (B) What the time model cannot express for these verbs, and what the code would need

**What it cannot express.**

1. **Official acts that are not addressed to anyone under you:** `open_case`, the calling half of `convene`,
   `pardon`, `succeed`, `declare`. They are not orders by R13's test, not letters and not meetings. A-104's "menu
   orders ... or whatever" is the nearest precedent (C1).
2. **Acts inside a gathering:** `speak`, `determine`. Their cost is the sitting's, and depends on why the person is
   there. The code already has the right container: a `Scene` carries up to three acts
   (`Fixtures.interactions_per_scene`) and is priced once. A sitting is one scene; the verbs inside it are not
   priced again.
3. **A fight started under orders** (`arrest`): the model says the executor spends their own days and does not say
   whether it counts against their five. The plain words ("you start at most five meetings or fights") say it
   counts. I took that reading; it needs no ruling.
4. **Delay** as an answer to an order. It needs no verb: it is silence until the order's deadline. The deadline
   exists (the paper's stages) but is counted in seasons.
5. **Verbs whose class depends on how they are done:** `petition` and `release` (by letter or in person). The code
   has a list of declared choices an act may carry (`rosters.yaml: choice_sourced`); a mode is one more key there.
6. **Several callers a day** for an office-holder (`carry`, a petition in person). Nothing in code models a seat's
   capacity, and `04` §A.3 row 15 refuses one ("no seat carries a bonus"). This is an amendment the days paper
   already lists.

**What the code would need, in one data home.**

- **Checked:** there is one price owner, `Scene.cost` (`state/carriers.py:743-753`), read by `pack_scenes`
  (`decision/choose.py:1362-1410`) and DELIBERATE (`loop/deliberate.py:169-193`). It knows two prices: zero for a
  scene made only of `rosters.yaml: management_orders` (`:1887-1895`, **empty**), else one or more scene actions.
  `04` PART D row 51 was amended for exactly this (A-104). So the free class is built, tested
  (`tests/test_management_orders.py`) and switched off for want of a list.
- **Smallest step, no architecture change:** fill that list. R13 supplies the test in place of a list: `issue`,
  `warrant` and `dispatch` are orders by their own precondition (`commands`), `revoke` and `confer` by Jordan's own
  examples. That is five members. Add the desk acts if C1 is answered as recommended. It moves the seeded hashes
  once (the roster's own note says so). Land it together with A3, or the free acts become free re-rolls.
- **The full step: one required column on each verb row, `time:`,** drawn from one closed roster of classes
  (meeting, fight, own work, long work, written, order, standing rule, answer), refused at load when missing, as
  `public:` is. `management_orders` is then the rows whose class is order or standing rule, **derived, and the
  hand-kept roster deleted**; keeping both would be two owners of one fact. `Scene.cost` stays the one owner of
  price and returns what the scene counts against (the five meetings, the five written pieces, or nothing). The
  day lengths are `Fixtures` entries beside `scene_budget` and `budget_leg_penalty`, so they are configurable as
  ruled. A row whose class depends on a mode names the choice key that decides it.
- **Days used are read, not stored:** a person's days are the scenes they started, the meeting-class acts that
  named them as `counterparty`, the gatherings their seat called, and their `travel_leg`. That keeps `04` PART D
  row 51's shape (the budget is a Query) and adds no field to `Person`.
- **Delivery delay lives in one block** (`loop/witness.py`, the delivery step), using the road price that exists
  (`data/geography.py::leg_price`).
- **What cannot be done without the amendment R14 allows:** an event carrying a day. Today the only clock inside a
  season is the lap, and it is deliberately not on any carrier (`loop/driver.py:238-249`). Days inside the five
  laps (eighteen days a lap) would let orders, letters and journeys be built first and sittings last.

## (C) Questions only Jordan can answer

Each was put through the five tests (superseded, irrelevant, design document, precedent, architecture). Two
survive.

**C1. When a ruler or a judge does official business from their own desk that is not an instruction to one of their
own people (charging someone, calling a court session, pardoning a prisoner, declaring war, claiming an inheritance)
does it use up any of their time, or one of their five letters or five meetings?**
- *If it is free:* rulers and judges are limited only by travel, meetings and attending their own court sessions. A
  busy judge can open many cases in a season. This matches what you said about "assign this", "fire this person"
  and "raise army".
- *If it counts as a written piece:* a judge runs out after five acts of office a season, and court business
  competes with their private letters.
- *Recommendation:* free, with two limits that already follow from your rulings: news of it still takes days to
  travel, and whoever calls a court session must attend it for its three days.
- *Why it is asked:* your rule for orders covers only what goes to someone under you, and your earlier examples end
  in "or whatever".

**C2. When a lord dismisses an officer or appoints one, can the person affected resist on the spot, so that the
dismissal or appointment may simply fail, or does it always take effect, with any resistance being something that
person does afterwards?**
- *If it can fail on the spot (as now):* since dismissing costs the lord nothing, they can try again immediately and
  as often as they like, so the chance of failing means nothing unless a failed try also locks them out for a
  while.
- *If it always takes effect:* the uncertainty moves to what the officer does next (refuse to go, appeal, rebel),
  which is where you ruled that regard for the lord should count.
- *Recommendation:* it always takes effect. The same for giving an order and for a pardon: the act is the lord's
  decision, and the dice belong to the answer.
- *Why it is asked:* the present rule for appointing and dismissing is marked as ruled in the game's data, so
  changing it overwrites an earlier decision.

Answered without Jordan, and how: whether a fight under orders counts against the five (yes; the plain words of the
ruling). Whether a petition can be made in person as well as by letter (yes; "office-holders may hear several
callers a day" presupposes it). Whether delaying an order needs a verb (no; it is silence, change 13). Whether someone appointed against their
will can say no (yes, by `release`, which exists; your rule that the first reply is free makes declining free). Whether
`establish` is a standing rule or a desk act (free either way under C1's recommendation). Whether a judge tries
people by where they live or where they stand (where they stand; already settled, J-17, `state/gate.py:1076-1084`).

## (D) What I did not verify

- **Never seen in play by me or by #770:** a sitting, a verdict, an arrest, a capture that holds, an interrogation,
  a pardon, a succession. Everything I say about `determine`, `interrogate`, `pardon` and `succeed` beyond their
  rows is read from the code or quoted from #770.
- **Quoted from #770 and not re-run:** every band count (59 of 60 pardons denied, 107 of 200 empty seats resisting,
  38 of 60 failed obediences, 66 of 100 failed foundings), that a failed decree or warrant behaves like a good one,
  that the sender learns of every defiance, that `speak` rolls on `argue`, the kin-release counts.
- **Read, not run:** `carry`'s venue; the adjournment path of `determine`; `succeed`'s lost title; `capture`
  holding nobody; that a lost draw is not barred from retry (I read the bar's docstring and body, I did not run a
  repeat); that no `establish` formed in play changes an existing office.
- **Not traced:** who learns of a `release`; why `issue` reaches a distant addressee and `dispatch` does not (I
  measured the difference and did not find the channel); whether `speak`'s docket item carries a venue that
  `present_at` can be asked of; which of the people who declared war in my run led their faction.
- **My runs are small:** `p1.py` is one seed and up to 25 pairs per arm; `p2.py` is one dismissal in the 13-seat
  test fixture with the band forced by replacing `loop/resolve.py`'s `degree_of` for the run; `ap.py` is two seeds
  of three seasons. None is a rate.
- **Not checked at all:** the Layer-1 rows I cite beyond PART D rows 1, 5, 17, 21, 45, 51, 52, 53, §A.3 row 15 and
  §C.1, which I opened; `01_AXIOMS.md` and `holonic_ARCHITECTURE.md` were not opened. The rulings A-104, ED-FA-0058,
  ED-FA-0059 and J-17 are cited as the code and the papers quote them; I did not open their ledger rows. No test
  suite was run. The test file named for each correction exists; the case described does not.
- **Design claims are mine:** every time class above is a reading of the ruled model, not something the code does.
