# Court, custody, orders and seats (23 verbs)

## Status: PROPOSED. Merging this ratifies nothing; every item is held back. No game code changes.

Read with `01_shared_and_index.md`, which settles where the parts overlap, and `02_choice.md`, which owns every choice-side change.

Paths are under `engine/season/`. Sizes: S = data, M = one owner function, L = several. Premises quoted most often:
- **Proceedings**: "A proceeding is an occasion at which persons address persons who may dispose of a matter" (ratified as intent, ED-SC-0039).
- **Brute verbs** (owner, 2026-11-13): an act "authorised, gated or recorded by a seat … its efficacy not in question … does not roll at all" (`rosters.yaml: brute_kinds`).
- **B.3**: "A verb that emits success while writing nothing is … a consequence with no effect, which teaches every witness something false" (`architecture/meta/03_VERBS_AND_LOOPS.md:88`).
- **AX-2**: "A person decides from what they hold, and what they hold may be false."
- **Settlements** (intent): "It assigns officers to manage settlements within that province. An officer who governs well builds standing."

Two parallel proposals are cited, not redesigned; both are PROPOSED:
- **TIME**: `origin/claude/quirky-davinci-5ti0g2`, `proposals/2026-12-23-season-time-model_part2.md` and `_part4.md`. RULED there: an act done in writing takes no scene slot (R1).
- **CONTENT**: `origin/claude/hopeful-heisenberg-8v2k8d`, `proposals/2026-12-23-content-and-events/` (02 gaps, 03 verbs, 04 first content). Its tables are drafts; in the game they would live in `rosters.yaml` or `arrangements.yaml`, never a `.md`.

Since TIME was written, Jordan's position (2026-12-24, "I think") is that time is counted in days with travel, with a count only for administrative acts that are not orders. Nothing here depends on turns or slots.

"Needs" lines name what a verb takes from them.

## The four chains, link by link

**1. Court.** wrong done → `petition` or `open_case` → matter on the docket → `convene` → sitting fires → `speak` → `determine` → sentence → (`pardon`)

| Link | Connects today? | Where it breaks |
|---|---|---|
| complaint → docket | Yes | MATTER dockets it (`loop/matter.py::dock_petitions`) |
| docket → `convene` | **No** | The convener is shown the waiting matter (`world_q.matters_awaiting`, name `matter`), but no `occasion_answers` row says convening answers it. No sitting was called in 3 saved runs of 4 seasons, though 3, 1 and 1 matters waited |
| `convene` → bench asked | **No** | `world_q.sittings_before` needs the judge to hold a `date.fired` claim about the venue. Only people standing at the venue, or who hold it, get one |
| bench asked → `determine` | **Weak** | The accused is shown (name `party`), but no row says determining answers it |
| `determine` → sentence | **Partly** | Every computed case names no form of hearing, so every sentence is a term of service, never custody or exile |
| sentence → `pardon` | **No** | Pardon closes custody and exile only, which computed sentences never create |

**2. Custody.** docketed accused → `warrant` → officer told → `arrest` → `interrogate` → confession on file → `pardon`. Breaks at "officer told", so nobody arrests; everything after it starves.

**3. Orders.** need in the land → `dispatch` or `issue` → addressee told → `comply`, `evade / defy`, `construe` → issuer learns → `revoke`. Breaks at "what is ordered" (no destination), at "addressee told" for a distant man, and at "issuer acts on defiance" (name `recall` has no row).

**4. Seats.** seat empty → `confer` or `succeed` → seat held → `revoke` or `release` → seat empty. The links connect. The faults are in what people are told and in one self-destroying claim.

### What a trial of the fixes showed

I put the small fixes (rows for `matter` and `party`, `date.fired` at realm reach, warrant text to its officer, the "told" repair) into a scratch copy of the engine, and played on from the saved season-4 worlds. The unpatched copy reproduced a recorded season exactly (same hash, seed 1). The trial scripts are not committed.

| | Seed 0 | Seed 1 | Seed 2 |
|---|---|---|---|
| seasons played | 1 | 2 | 3 |
| sittings called (0 in the saved runs) | 2 | 1 | 2 |
| sittings held | not reached | not reached | 2 |
| a judge chose to rule | - | - | **yes, once** |
| orders read by the person ordered (18 of 38 in the earlier check) | 5 of 5 | 5 of 5 | 7 of 7 |

So calling, holding and being asked now connect. The ruling itself was **refused**: the lord of T17 sat on p_npc_007, who had by then left T17. A judge may only bind someone present in their ground. The matter lapsed the next season. That is a further broken link, handled under `determine`. It is also the reason `warrant` exists. No verdict, custody or arrest was reached, so the links after `determine` are read, not run.

---

## Court

#### petition
- **Meant to:** ask someone with power over a matter to act; the request reaches them.
- **Belongs to:** social contest: "a person builds a case, brings it before someone who decides" (PROPOSED). Fits.
- **Gap:** None in the act. It is chosen (57 in 12 seasons), the addressee is told wherever they are, and an accusation is docketed.
- **Proposed behaviour:** leave as is. The missing "no" is not worth an act: silence already tells the petitioner (`petition.ignored`), and `transfer` or `open_case` are the "yes".
- **Change:** leave as is.
- **Should be chosen by:** the short of food and the wronged, to the seat over them. Works.
- **Proved wrong by:** already observed in the saved runs.
- **Known:** H-75 (closers undone), H-299 (repaired).

#### carry
- **Meant to:** take a petition in one's hand and get it onto the docket of the court it is addressed to.
- **Belongs to:** proceedings. Fits if changed.
- **Gap:** The room is found from the carrier's own place, not from the court the paper names. A petition about a place or household can take a slot no verdict can clear, until it lapses after four seasons. The earlier check is right. Chosen once in play, refused, because MATTER had already docketed the matter.
- **Proposed behaviour:** anyone holding the paper; costs a scene; the paper goes to its addressee's court. Under TIME R1 a written act takes no slot; whether carrying counts as one is TIME's. A petition no bench can hear is refused before the roll, and says so.
- **Change:** edit owner. `queries/world_q.py::petition_venue`: start from the seat of the paper's `to`, not from the carrier; a matter that is neither a person nor a council's count gives no venue. M.
- **Should be chosen by:** someone holding a petition their lord has sat on (`petition.ignored`), taking it above that lord. Not someone whose matter is already docketed.
- **Proved wrong by:** a carrier in duchy A with a paper addressed to a judge of duchy B: the docket item stands at B.
- **Known:** H-B50.02 route for council counts. No ruling on the room found.

#### open_case
- **Meant to:** a judge formally charges a person with a wrong, and that person learns of it.
- **Belongs to:** proceedings. Fits if changed.
- **Gap:** The "charge" may be any claim about the accused. In the saved seed 0 run the Cardinal of Justice opened three cases, each on the charge that the person had *finished a journey* (`travel.ended`). The citation stays in the judge's hand, so the accused is not served. The earlier check is right on the charge; this adds the observed case.
- **Proposed behaviour:** a seat that may judge; no roll. The charge must be a wrong the judge holds against the accused (the same reading that made them someone to accuse). **Needs CONTENT §2** (offences): once that list exists, "a wrong" is an event on it; until then, the deed behind the dispute. The accused is told the charge. Refused, visibly, if already before a bench.
- **Change:** edit owner. (a) `decision/options.py::opening_set`: for this row bind `said` to the deed claim behind the dispute (`person_q.holds_dispute` already finds it), not the newest claim. (b) `rosters.yaml: read_to_addressee`: add `dispensation: [open_case, …]` (see Shared cause 1). M.
- **Should be chosen by:** a judge who holds a petition naming someone, or who knows of a wrong in their ground. Not a judge with only a private dislike; the deed claim is the bar.
- **Proved wrong by:** season 3, seed 0: any `case.opened` whose `said.predicate` is not a deed kind; any accused with no claim of the citation.
- **Known:** H-52 (who may open a case) stays as is: ordinary people already reach a bench by `petition`. ED-IN-0515.

#### convene
- **Meant to:** call a sitting so a waiting matter is heard.
- **Belongs to:** proceedings. Fits if changed.
- **Gap:** The first broken link of the court, and it is double. (1) Nothing marks convening as the answer to a waiting matter. (2) The prompt itself is mixed: `matters_awaiting` also returns places where the person was once refused for want of a council's vote. At season 4, 9 of 14 "a matter waits here" prompts had no person's case within reach. That is why CONTENT found that a general reason to convene gave "sittings … at the wrong bench and no case was heard". It also accepts a venue the seat does not govern, and a past date.
- **Proposed behaviour:** a seat with the power to convene, over its own ground, for a date to come; no roll. As a summons in writing it takes no slot (TIME R1). Its bench and the parties are told when the sitting opens. Refused visibly outside its ground.
- **Change:** data plus owner. (a) `queries/world_q.py::matters_awaiting`: return only the rungs of persons' cases, where the seat is on the bench or above it; stamp the council-vote rungs under their own name (M). Then `rosters.yaml: occasion_answers`: `matter: {answered_by: [convene], narrows: true}` (S), CONTENT §4's "waiting case". (b) `loop/predicates.py::_req_convene`: also ask `state/gate.py::purview_reaches` of the seat, and that `due_at` is later than now (M). (c) `rosters.yaml: witness_channels.event_reach`: `date.fired: realm`, exactly the line that already carries `matter.docketed: realm` (S). It reaches bench, accused and witnesses alike.
- **Should be chosen by:** the seat over a waiting matter. `narrows` stops empty sittings: with no matter waiting it is not offered.
- **Timing:** today a sitting is held one season after it is called. Ruled 2026-12-23: what is set in motion may arrive later in the same season, so a sitting may be held in the season it is called. The amendment is TIME's (part 4 item 6, `loop/driver.py:293`). The chain works without it, one season slower: about three seasons from complaint to verdict.
- **Proved wrong by:** the trial above; and a duke convening in another duchy must be refused.
- **Known:** H-278, H-297. ED-FA-0057 licenses occasion rows.

#### speak
- **Meant to:** address the bench on a matter, for or against.
- **Belongs to:** proceedings. Fits if changed.
- **Gap:** A speech that cites nothing files nothing, yet still announces "matter carried" or "advanced": B.3's false lesson. A speaker who is elsewhere can advance the matter. Code correction: `opening_set` already forms a citing version (B24.27) when the speaker holds evidence, so the uncited one is the empty twin.
- **Proposed behaviour:** a person at the sitting speaks; those present hear. With evidence, it is filed at the strength of the roll. Without evidence, the room heard them and that is all: `matter.held` at best. Absent speakers are refused (`speech.unheard`).
- **Change:** edit owner. `loop/effects_information.py::_eff_speak`: where nothing is filed, earn `matter.held`, not the band's kind; `verb_table.yaml: speak.requires_typed`: add presence at the matter's venue for a dated item. M.
- **Should be chosen by:** the accused, the accuser and whoever holds a claim about the deed, at the sitting. Not strangers.
- **Proved wrong by:** an uncited win: no `matter.carried` in the log; the case file unchanged.
- **Known:** H-276, H-279, H-948, H-949.

#### determine
- **Meant to:** the bench decides, and the decision binds.
- **Belongs to:** proceedings: "persons who may dispose of a matter". Fits if changed.
- **Gap:** Never reached in play, because no sitting was ever called. Once reached, a computed case names no form of hearing, so every sentence is the same four-season service to the judge's own seat. The forms that end in custody (legal trial, examination) and exile (tribunal, inquisition) are written and idle.
- **Proposed behaviour:** a judge at a fired sitting; contested; the sentence is the one its form of hearing carries. A lost draw is a failed ballot, and the last ballot dismisses the matter, as now. If the bench adjourns, nothing is decided: the matter stays before the same standing court and is heard again.
- **Change:** data plus owner. (a) `rosters.yaml: occasion_answers`: `party: {answered_by: [determine], narrows: true}` (S). (b) `loop/effects_information.py::_eff_open_case` and `loop/matter.py::dock_petitions`: name an arrangement on the docket item (M). Which one is **decision 1** in `00_head.md`. (c) The accused who has gone: stamp `party` only where `state/gate.py::may_determine` admits the judge through a seat of theirs, and exercise *that* seat (`queries/world_q.py::parties_before`; M). In `loop/calendar.py`, an item whose venue no longer lies over the accused goes back to undated, so `matters_awaiting` offers it to a seat that does reach them (M). Jurisdiction by presence stands (J-17, H-174). (d) `_eff_determine`: where `world_q.adjourned_by` names the bench, write the `adjourned` stage and nothing else: no sentence, no ballot counted, the matter left docketed. `_voided`, beside it, already does exactly this for a sitting that could not decide (M). This closes TIME part 4 item 7. *When* it resumes is TIME's (its "news about the matter" test, item 9).
- **Needs CONTENT** §2 (sentence per offence) and `02_gaps.md` A (two sources disagree on the sentence at Partial: `arrangements.yaml: disposal` and `data/arrangements.py::kind_at`; one must go before the forms are switched on).
- **Should be chosen by:** the judge the sitting is before. Not a judge who is the accused.
- **Proved wrong by:** over ten determinations by hand under two arrangements, the sentence kind must differ.
- **Seat fault, seen by hand:** the king is on the bench through two seats, and in seeds 0 and 2 one of them (the duchy) cannot reach the accused; ruling through it is refused.
- **Second check:** an adjourned sitting: matter still docketed, no new edge.
- **Known:** H-80 ("no source exists" for the form of hearing), H-944.

#### argue
- **Meant to:** win someone over to one's position on a question.
- **Belongs to:** social contest: "this subsystem obviously owns all social contests" (ED-SC-0033). Fits if changed.
- **Gap:** The most-chosen verb here (265). The hearer moves toward the arguer's general outlook, whatever the topic. The hearer never learns the position argued.
- **Proposed behaviour:** as now, and the hearer also comes to hold the proposition as told by the arguer, as a claim they may believe or not. A lost argument still moves the arguer.
- **Change:** edit owner. `rosters.yaml: told` route used by `tell` / `utter`: let a won `argue` carry the Proposition as its `said`, bound in `decision/options.py::opening_set`. M. The movement of outlook stays.
- **Should be chosen by:** someone who holds the position, to someone whose support they need. At 22 a season it already is; not promoted.
- **Proved wrong by:** two arguments on opposite topics by the same person must leave different claims with the hearer.
- **Known:** B27.05 ("topic read by nobody"). No ruling found that the topic should not matter.

#### construe
- **Meant to:** read an order's words one's own way, and act on that reading.
- **Belongs to:** the design moves it to governance as "third answer to a writ" (03:137). Fits if changed.
- **Gap:** The reading is stored and nothing consults it. All five natural tries were refused, since few orders state a proposition.
- **Proposed behaviour:** the person ordered; contested. A taken reading counts as their answer: the order is no longer outstanding for them, and the issuer learns it was read otherwise. A failed one leaves the order standing.
- **Change:** edit owner. `rosters.yaml: writ_answers`: add `construe`, and its won kinds to `data/verbs.py::WRIT_ANSWERED_KINDS`, so `world_q.writs_addressed` nets it out and the issuer is told by the existing block; `occasion_answers.writ.answered_by`: add `construe`. S/M. The loader asks a listed verb to have a `draw` clause, so its refusal cell needs keying.
- **Should be chosen by:** an addressee who disagrees with the order's claim but will not defy openly. Not someone who agrees, nor a bystander.
- **Proved wrong by:** after a won reading, `writs_addressed` no longer lists the order for that person.
- **Known:** H-951, H-1422.

## Custody

#### warrant
- **Meant to:** a court orders a named officer to bring in a named accused.
- **Belongs to:** governance; design folds it into `issue` ("scope enumerates executors"). Rows are kept (ED-IN-0515). Fits if changed.
- **Gap:** The officer is never told what the paper says, so nothing makes them arrest. In seed 2 the duchess warranted her guard against p_npc_007 and nothing followed. Seats that could never hold the prisoner can issue one.
- **Proposed behaviour:** a seat that may issue and whose bench could hold the accused; the officer is told, not the public (a public warrant would warn the accused). The draw stays: the row records that the paper exists at every band and the draw sets its force (B21.56).
- **Change:** data plus owner. (a) `rosters.yaml: read_to_addressee: dispensation: [warrant, …]` (Shared cause 2). Not `proclaimed`, the place CONTENT suggests: that would read the warrant to everyone, the accused included. (b) `queries/world_q.py::accused_before` already limits the stamp to benches; the row should ask the same of a hand-built act, by a `bench` basis conjunct on `subject` in `verb_table.yaml: warrant.requires_typed` (S).
- **Should be chosen by:** the judge of a docketed accused who may leave or has not come; the trial above lost its accused exactly so. If they have left the ground, only a wider seat (king, cardinal) can. Not for the dead or the officer themself (the bench conjunct refuses the first).
- **Proved wrong by:** issue one across the realm; the officer's ledger holds its content and `arrest` is among their options next lap.
- **Needs CONTENT** §2: the offence the paper names.
- **Known:** H-945, H-951. ED-IN-0515 names warrant's feed as owed.

#### arrest
- **Meant to:** the named officer takes the accused into custody.
- **Belongs to:** governance: "opens `detain` prisoner → warrant seat, contested" (03:142). Fits if changed.
- **Gap:** The officer need not be where the accused is. The roll comes before the paper is checked, so an unlicensed attempt reads as "resisted". An ordinary `dispatch` order works as a warrant against the very man it sends: all 7 successful trial arrests used that.
- **Proposed behaviour:** a seat with the power to send, holding or named on a **warrant**, beside the accused; contested. No warrant: refused before any struggle. Partial, Success: custody. Failure: resisted, and the accused knows they are wanted.
- **Change:** edit owner. (a) the repair CONTENT asks for: `queries/world_q.py::warrants_for`, `warrants_heard` and `papers_warranted` count a paper only if the act that made it (`world_q.minting_verb`, already there) is one `rosters.yaml: warrant_sourced` lists. The roster value grows from `dispensation` to `{kind: dispensation, made_by: [warrant]}`, `read_to_addressee`'s shape. Not a new record kind: `comply` and `construe` read the kind. If CONTENT's `order_kinds` lands, its `arrest` order replaces `made_by`. (b) `verb_table.yaml: arrest.requires_typed`: add `with`. (c) ask `_warrant_custody_seat` in admission (`loop/predicates.py`), so `arrest.refused` precedes the draw. M.
- **Should be chosen by:** the officer named. The occasion row `warrant → arrest` exists.
- **Proved wrong by:** arrest on a `dispatch` order: refused; arrest from another town: refused with no draw.
- **Known:** H-951, H-293. TIME part 4 item 10 confirms a jailed king still commanded armies: H-293's remaining half, a separate owner (the army verbs).

#### capture
- **Meant to:** take an enemy alive.
- **Belongs to:** personal combat ("aim alive; subject taken into custody", 03:60). Fits if changed.
- **Gap:** An officer whose seat cannot hold a prisoner fights, wins, and holds nobody (22 of 40 trials). Someone already in custody is fought again.
- **Proposed behaviour:** as now, but the prisoner goes to the nearest seat above the captor that can hold them. If none can, the attempt is refused before the fight. A prisoner cannot be captured again by their holder.
- **Change:** edit owner. `loop/effects_combat.py::_eff_capture`: custody seat = the captor's own `via`, else the first seat commanding it that `may_determine` admits; put the same question and "not already held" in `loop/predicates.py`. M. [UNVERIFIED: that the write gate's `warrant` basis admits an edge to a superior seat; it does so for a warrant's issuing seat.]
- **Should be chosen by:** an officer at war, or facing someone they know did a crime, beside them. Feed is war (family B) and crime.
- **Proved wrong by:** 40 trials from a seat without a bench: every win holds a prisoner, or the act was refused.
- **Known:** H-257, H-1443, H-1461.

#### interrogate
- **Meant to:** question a prisoner to get the truth, or what passes for it.
- **Belongs to:** social contest "a proposition", under custody (03:92). Fits.
- **Gap:** Starved: it needs a live custody, and none has occurred. One small fault: the prisoner has no memory of having confessed.
- **Proposed behaviour:** as now; the prisoner holds what they said.
- **Change:** `loop/witness.py`: the person an act is done to is a witness of it (Shared cause 1). No change of its own.
- **Should be chosen by:** the judge holding a charged prisoner. If it stays unchosen once prisoners exist, add an occasion row `detainee: {answered_by: [interrogate]}` (S).
- **Proved wrong by:** after `confession.made` the prisoner's ledger holds it.
- **Known:** H-310 answered by `person_q` / `_founded_confession`; H-951.

#### pardon
- **Meant to:** a sovereign or judge lifts a sentence and the person goes free.
- **Belongs to:** the brute-verb ruling: a seat's own decision. Fits if changed.
- **Gap:** The pardon is rolled *against the prisoner*, so mercy can be "denied" by the one receiving it. It cannot lift a service sentence, the only kind computed courts pass. The freed person was told in 2 of 25 trials.
- **Proposed behaviour:** the seat whose sentence it is, or its appeal seat; costs a scene; no roll. Ends custody, exile and the imposed service. The verdict stays on record (ruled 2026-12-16). The freed person is told.
- **Change:** (a) `verb_table.yaml: pardon`: `brute: seat`, the revert its own note names (S). (b) `loop/effects_governance.py::_eff_pardon`: also close an `oblige` with `Tenure.imposed`; `domain:` adds `oblige`; `state/gate.py::tenure_write_basis`: the `determination` basis admits closing an imposed `oblige` on its own seat (M). (c) `world_q.restrained_on_seats`: include them, so it is offered (M).
- **Should be chosen by:** a judge or ruler who regards the sentenced person well, or whose view of the deed changed. Not routinely after each sentence.
- **Proved wrong by:** service sentence, pardon: the edge ends, `matter.determined` remains, the person holds `pardon`'s event.
- **Known:** the 2026-12-16 ruling answers ED-SC-0056, whose row still reads "open". A sworn oath is still never closed by pardon (D-5). The same approval leaves the plan row (B27.35) **deferred**: designed here, not buildable until that deferral lifts.

#### release
- **Meant to (as built):** give up what is one's own: a seat, an oath, a cause, a tie.
- **Belongs to:** governance: "holder closes own edge; `resign`, `abdicate`, `abandon` … folded" (03:131). Fits.
- **Gap:** The common sense "let a prisoner go" is `pardon`'s work, and splitting it is right: a prisoner must not free themself. What misleads is the word. In play 4 of 20 were the disowning of a blood relative, which the roster allows on purpose ("divorce or disowning is the owner's own").
- **Proposed behaviour:** unchanged. A person disowns kin only over a wrong they hold.
- **Change:** edit owner, one line: `decision/options.py::opening_set`, at the `OWN_EDGE_DECLINES` block: a `kin` edge is offered only where `holds_dispute` or `held_against` is true of that person. M. The act itself stays lawful. Rename not proposed.
- **Should be chosen by:** the officer at odds with their lord, the sworn who no longer believes, the declarer of a war who has had enough (which ends it).
- **Proved wrong by:** 12 seasons: every released `kin` names someone the actor holds a wrong against.
- **Known:** H-205, H-1223, H-1461; `tenure_kinds` note on `kin`.

## Orders

#### issue
- **Meant to:** a seat puts out a decree that binds its addressee.
- **Belongs to:** governance (03:132). Fits.
- **Gap:** The roll does not alter what the addressee gets: a failed decree still exists and may still be answered. That is a recorded reading (A-81, "a failed order stays answerable"), so I do not reopen it. An issuer cannot take a decree back.
- **Proposed behaviour:** leave as is.
- **Change:** leave as is. Withdrawing a decree has no act that fits and no premise that asks for one; its clock ends it.
- **Should be chosen by:** seats with a cause to press; 7 in 12 seasons, by a duke and the Restoration's leader. Reasonable.
- **Proved wrong by:** not applicable.
- **Known:** H-259 (partly answered by the writ's stages), A-81, B21.56.

#### dispatch
- **Meant to:** send one of your people somewhere to do something.
- **Belongs to:** governance: the design's `order`, "needs a reader" (03:133). Fits if changed.
- **Gap:** Nobody is told where to go: 0 of 48 natural orders named a place, though the need that prompted the order is known. The person sent hears of it only if near (18 of 38).
- **Proposed behaviour:** a seat that may send, one of its people, to the place in need that prompted it; no roll. The person is told wherever they are. Refused if the place is outside the seat's ground.
- **Change:** edit owner. (a) `queries/world_q.py::errands`: return (person, place) pairs; carry them on the question as `Question.works` already does for building plans; `decision/options.py::opening_set` puts the place in `dest` (M). (b) `verb_table.yaml: dispatch`: `counterparty: subject` (S). News of it already goes realm-wide and its text is already public; the person sent misses it only because they are treated as a bystander who must notice (Shared cause 1).
- **Needs CONTENT** §3: what the person is to *do* there. The place alone is worth having first.
- **Should be chosen by:** a seat that knows of hunger or unrest in its ground and is not going itself. Today the duchess orders the same guard almost every season; with a place already ordered and unanswered, that pair should drop out of `errands`.
- **Proved wrong by:** 4 seasons, 3 seeds: every order from an errand carries a place, and a complying addressee is found there.
- **Known:** `errands`' own docstring, limit (1); B21.57.

#### comply
- **Meant to:** do what was ordered.
- **Belongs to:** governance. The design says "writes nothing", since overtaken by B28.03's duty edge. Fits if changed.
- **Gap:** For a journey, it does it. For anything else it only opens a duty to the seat. Anyone who heard the order can "comply", even the issuer (8 of 10), and repeatedly by hand.
- **Proposed behaviour:** the addressee only, once, while the order stands. A journey is made; any other order opens the duty, as now. With `dispatch` carrying a place, journeys become doable. "Obeyed when" for every other order is CONTENT §3's table; until it lands, the duty edge is the honest limit.
- **Change:** edit owner. `verb_table.yaml: comply.requires_typed`: an `addressed` relation (its reader `person_q.addressed_to` exists), and "not already answered" from `world_q.writs_addressed`. The same two on `evade / defy` and `construe`. M.
- **Should be chosen by:** the addressee who likes the one who ordered it. Ruled 2026-12-23 (ED-FA-0059, PR #773): feeling toward the issuer affects obedience. See `evade / defy`.
- **Proved wrong by:** issuer, bystander, second answer: all `compliance.impossible`.
- **Known:** H-259, H-260 (partly repaired), H-44.

#### evade / defy
- **Meant to:** refuse an order, openly or on the quiet.
- **Belongs to:** the design splits it into covert `evade` and open `defy` (03:135). Fits if changed.
- **Gap:** The issuer is always told, so there is no evading. It works on one's own, lapsed or already obeyed orders. Doing nothing is free, so defiance is only ever a worse silence. A failed defiance says "yielded" and nothing is obeyed (8 of 10).
- **Proposed behaviour:** one row, defiance: the addressee, once, while the order stands. The quiet form is silence, and silence stops being free: when an order's last stage passes unanswered, its issuer counts it as withheld. A failed defiance leaves the order standing, still to be answered.
- **Change:** edit owner. (a) `requires_typed`: `stage_open`, addressee and unanswered, as `comply` (S/M). (b) `queries/person_q.py::suspicions`: also count a writ of his own making whose last stage he knows has matured with no answer claim (M). (c) Failure kind: `compliance.wavered` in place of `yielded`, or keep the kind and drop it from anything read as an answer (S) [readers of `compliance.yielded` not all traced: UNVERIFIED].
- **Should be chosen by:** the addressee who dislikes the one who ordered it and dares say so. Not everyone too busy to answer.
- **Regard toward the issuer** (ED-FA-0059, ruled): (a) what the addressee learns of an order must name who gave it; no reading on the person's side holds that today (H-1484). (b) `decision/choose.py::stance_referent` reads regard through the issuer for the rows that answer a writ, as it already reads an office through its holder; `regard_sign` +1 on `comply`, −1 on `evade / defy`, 0 on `construe`. It is read from the rows, not from verb names. M. (c) The answer is still one draw. Chance is small beside regard (`choice_temperature` 0.1 against regard of up to 20 and more), so a strongly held feeling decides almost every time; more doubt is a tuning value.
- **Consequences of not obeying** (ED-FA-0059, ruled; ED-IN-0047, ratified): open defiance already opens a strand of strife and is a judged deed (`rosters.yaml`, `compliance.withheld`). Silence has none: when the last stage matures unanswered, count it as withheld and emit the same deed against the addressee. ED-IN-0047 rules how it mounts up: "if there is a way to advance suspicion from non-compliance, there must be a way to reduce suspicion by over-compliance and consistency/predictability. Build the counter to cumulative." `person_q.suspicions` does both (at most one a season up, one down), so silence goes into that fold and obedience works it off. The issuer's recourse is `revoke` (next section) and, once the offence is in data, a court. Whether the issuer's own liking for the defier falls was not checked [UNVERIFIED].
- **Proved wrong by:** orders ignored in three seasons: the issuer's `suspicions` reads 3 and `recalls` names the person; an obeyed season lowers it.
- **Needs CONTENT** §2: "defying a lawful order" as an offence gives the issuer a court as well as `revoke`.
- **Known:** H-260, H-1222, H-1422, H-1144. The two-row split is designed but not needed for this.

## Seats

#### confer
- **Meant to:** give someone a seat.
- **Belongs to:** "It assigns officers to manage settlements" (intent). Fits.
- **Gap:** 6 of 11 natural refusals offered a lordship to a company of guards, which can hold no seat. With the seat empty the roll is made against a stand-in, and a failure reads "resisted" with nobody resisting. A displaced holder was told in 11 of 60 trials.
- **Proposed behaviour:** a seat with the power to appoint, to a living individual. An empty seat has nobody resisting, so it is drawn against the task alone; a held seat is contested against its holder, who is told.
- **Change:** (a) `queries/person_q.py::commanded_read` feeds the candidates; drop bodies of people in `decision/options.py::opening_set` where the row's `to` must be an individual (M) [UNVERIFIED which own-ledger fact marks a company; the stamp in `questions_for` can carry it]. (b) the vacant case drawn against difficulty only: `loop/resolve.py`'s opponent for a seat contest = the sitting holder or none (M). (c) told: Shared cause 1.
- **Should be chosen by:** the lord over an empty seat. `vacancy → confer` exists and works (4 filled in 12 seasons). The conferee's consent needs no step: they may resign by `release`.
- **Proved wrong by:** no `confer.bad_conferee` for a company in 12 seasons; no "resisted" on an empty seat.
- **Known:** H-207, H-292 (elections by decree), H-353, H-611.

#### revoke
- **Meant to:** take a seat back from its holder.
- **Belongs to:** governance (03:128). Fits if changed.
- **Gap, why it is never chosen:** it is offered to four people and always outscored. The one prompt that names someone to strip (`world_q.recalls`) counts only *known refusals of orders*, needs three, and the most anyone reached is two; and no row says revoking answers it. Lowering the bar to two was tried and changed nothing (H-1222), because the row was missing. Yet lords do hold grounds: at season 4 the king held a wrong against 4 of the 6 officers he could dismiss (seed 2), and the Duke of Varfell against 1 of 3 (seed 0). `recalls` named nobody.
- **Gap, what it does:** the officer is also banned from the revoker's seat, and that ban is announced with the same word as the emptied seat, so witnesses conclude the *revoker's* seat is empty. The officer learned of it in 7 of 60 trials.
- **Proposed behaviour:** a superior seat; contested against the holder; the seat empties and the ban stands. The holder is told. Witnesses believe only that the holder lost *that* seat. A lord thinks of it when an officer has defied them, ignored orders included; a lord's other grudges already weigh through liking.
- **Change:** (a) `rosters.yaml: occasion_answers`: `recall: {answered_by: [revoke]}` at the common worth, with the D-6 exception recorded (S). The prompt `recalls` is not widened: rule D-8 (`02_choice.md` §2.9). It is reached through counting ignored orders (`evade / defy`, change (b)). (b) `loop/effects_governance.py::_eff_revoke`: the ban edge earns no claim about the revoker's seat; `epistemic.py::_public_edge_ends` reads a ban by its person only (M). Keep `recall_suspicion` at 3: a bar of 1 would leave nothing to accumulate (ED-IN-0047). The highest reached so far is 2 (H-1222); counting silence may reach 3, untried. Trimmed powers keep the word `tenure.closed` for now: the code warns that the alternative unprices `establish`.
- **Is this the special case H-207 (A) forbids?** No. It adds no score term, weight or motive for `revoke`; it lists the answer to a prompt in the same table as `vacancy → confer`, which ED-FA-0057 licensed.
- **Should be chosen by:** the king, the duchess, the duke, over their own officers. A plot against that seat may end here (ruled). Not a peer; not over plain dislike.
- **Proved wrong by:** after three seasons of ignored orders the issuer is not offered it, or ranks it below third. After one: `person_q.vacant_named(witness, revoker's seat)` is False. If it is offered and never tried, H-1222 stays open.
- **Known:** H-1222, H-207, H-295. ED-IN-0515: "a regression to repair".

#### succeed
- **Meant to:** the heir takes the empty seat.
- **Belongs to:** governance (03:130). Fits if changed.
- **Gap:** A half-won claim takes the throne for two seasons *and* lays down the heir's title for good. When the two seasons end the heir has neither, and cannot claim again. A failure reads "contested" even with no rival. A situation has not arisen: no titled seat fell vacant in 12 seasons.
- **Proposed behaviour:** a holder of a listed title, on hearing the seat is empty. Won outright: seat taken, title laid down. Half won: seat held for the term, title kept, so the heir may make the claim good. Lost: no seat, title kept.
- **Change:** edit owner. `loop/effects_governance.py::_eff_succeed`: `held` is empty when `_provisional(res)`. M. The gate should admit it: its claim basis counts a title not laid down as still held (docstring at B21.16; dukes already keep theirs) [read, not run].
- **Should be chosen by:** the heir, and rivals with a listed title. `heir → succeed` exists. Also the end of a plot (ruled).
- **Proved wrong by:** a Partial claim by hand, three seasons on: the claimant still holds the title.
- **Known:** H-611, H-1223, H-1659.

#### establish
- **Meant to:** found an office over one's holding, or change what an office may do.
- **Belongs to:** "assigns officers to manage settlements". Fits.
- **Gap:** Minor. The same place can be given two offices of the same kind, one after another. Chosen 28 times, landed 14.
- **Proposed behaviour:** leave as is, except: a lord is not prompted to found a second office where one of that kind stands.
- **Change:** edit owner, optional: `queries/world_q.py`'s `holding` term in `questions_for` drops rungs already carrying such an office. M. Nothing downstream waits on it.
- **Should be chosen by:** holders of land with no officer. Founded seats then go to `confer`: both links work.
- **Proved wrong by:** 12 seasons: no rung with two offices of one post.
- **Known:** H-291, H-610, H-1251.

#### declare
- **Meant to:** a faction's leader publicly declares war.
- **Belongs to:** factions: "a faction's act is a person's act via a seat". Fits if changed.
- **Gap:** Anyone whose seat can send troops may do it. Of five wars in the saved runs, only the Grand Master's was by a faction's head; the Jarl, two Riskbreakers and the Katepano each started one. Ruled otherwise. One in three seat-holders of the faction attacked hears of it.
- **Proposed behaviour:** the holder of the declaring faction's head seat only; no roll; public; the seats of both factions are told. Others are refused visibly. Ends by the declarer's `release`, or the defender's peace offer (ruled; built elsewhere).
- **Change:** edit owner. `state/gate.py::may_wage` is shared with who keeps a war alive, so do not narrow it; add one gate predicate, `may_declare` (`may_wage` and `queries/world_q.py::head(w, faction) == actor`), read by `_eff_declare`, by admission, and by the three prompts (`war_targets`, `grievance_creeds`, `claim_creeds`) in place of `may_wage`. M. Told: the news already goes realm-wide; the seats of the attacked faction are dropped by the notice draw (Shared cause 1).
- **Should be chosen by:** a head with a grievance against, or a claim on, the target. This removes four of the five wars of the saved runs: expect far less war. A faction with no head cannot declare, which follows the ruling.
- **Proved wrong by:** 12 seasons: every `war.declared` by a head-seat holder.
- **Trap found:** `head()` prefers "the last person with a graded commitment" over the head seat. A drawn `commit` now writes such a grade, so someone who joins a faction by `commit` could read as its head. Not seen in the saved worlds (all six heads read right). Drop that branch before relying on it.
- **Known:** ruling 2026-12-16; ED-FA-0058 (ruled: peace by letter and by envoy, PR #773); B21.58. The same approval leaves the plan rows it touches **deferred**: designed here, not buildable until that deferral lifts.

---

## Shared causes

1. **The person an act is done to is treated as a bystander.** `epistemic.py::notice` rolls to see whether each person noticed a deed, and excuses only its doer, the row's named `counterparty`, and ids literally listed as changed. A seat or custody change lists the *edge's* id, not the person on it. So the officer dismissed, the lord displaced, the prisoner freed and the man sent away must each "notice" what was done to them. **Fix, one owner:** in `notice`, also excuse anyone `_public_edge_ends` names on a changed edge; and give `dispatch` and `pardon` `counterparty: subject`. Repairs `confer`, `revoke`, `pardon`, `dispatch`, `determine` and part of `declare` together. The dismissed officer's news needs no new channel: seat news already travels the realm.
2. **A paper's text does not reach the person it orders.** `rosters.yaml: read_to_addressee` already delivers by verb, wherever the addressee stands. It cannot list `dispensation` only because `data/rosters.py::check_record_verb_rosters` clause (d) forbids a *kind* in both rosters. **Fix:** refuse a (kind, verb) pair in both, not a kind; then add `dispensation: [warrant, open_case]`. Repairs `warrant` → `arrest` and the accused's summons.
3. **A prompt with no answer listed.** `matter`, `party` and `recall` are stamped on people's questions, but `rosters.yaml: occasion_answers` has no row for them, so `decision/choose.py::occasion_of` gives them no worth. **Fix:** three data rows (with `matters_awaiting` and `recalls` corrected first). Repairs `convene`, `determine`, `revoke`.
4. **The roll comes before the licence.** `loop/resolve.py::_admits` runs before the draw but the effect's own refusals run after it, so an unlawful `arrest`, `capture` or `carry` can read as a loss. **Fix:** ask the effect's existing licence reader in `loop/predicates.py`; no new rule.
5. **Rolls with nobody opposite**: `pardon` against the pardoned and `confer` on an empty seat. The brute-verb ruling takes the draw off `pardon`; `confer` keeps its draw and loses the stand-in opponent. `warrant` keeps its draw (B21.56).
6. **An answer to an order can be given by anyone, more than once by hand.** One relation, "addressed and unanswered", on three rows: `comply`, `evade / defy`, `construe`. ED-FA-0059 (ruled, PR #773) records that the choice step already stops one person giving two answers in one scene, at the choice step; this covers the issuer, bystanders and hand-made acts, and leaves that row's open question (whether obeying and defying share one worth) where it is.
7. **An errand and a warrant are the same paper.** `issue`, `dispatch` and `warrant` all mint a `dispensation` whose `terms` may name a person, and `world_q.warrants_for` reads any of them as a licence to arrest them. So a sender holds a licence against the man they sent. **Fix:** `_eff_warrant` marks the paper it mints (a key in `rosters.yaml: record_kinds.optional`), and the three licence readers accept only a marked paper: `world_q.warrants_for`, `world_q.warrants_heard`, and the `warranted` narrowing in `decision/options.py::opening_set`. The kind stays `dispensation`, so delivery, `comply`, `evade / defy` and the suspicion count are untouched. A writ from `issue` naming a person stops licensing an arrest. M. Not built or run. Repairs `arrest` and `seize`; it comes before the `seize` prompt.

## Upstream needs

- **CONTENT** §2 offences and sentences (`open_case`, `determine`, `warrant`), §3 orders (`dispatch`, `comply`), §4 occasions (agrees with shared cause 3).
- **TIME**: same-season sittings (item 6), now ruled; whether carrying a petition is "in writing". Nothing in this proposal sets a turn or slot rule.
- **H-54** (a person answers only their first question): a judge with a sitting is asked about it first, so the court is safe. `revoke`, `declare` and `pardon` sit behind other business. Not changed here.
- **War** (family B): `capture` and `interrogate` need war or crime near an officer.
- **Vacancies**: `succeed` needs a titled seat to fall empty; none did in 12 seasons.

## Leave as is

`petition`, `issue`, `establish` (one optional tidy-up). `interrogate` needs no change of its own, only prisoners.

## Not verified

- No verdict, warrant-led arrest, interrogation or pardon was reached in the trial; those links are read from code only.
- The trial used the unsplit `matters_awaiting`, without `narrows`, purview or future-date checks. One of its two seed-2 sittings was called by the guild leader, who sits on no bench.
- The trial ran one to three seasons a seed, with no matched unpatched run of the same seasons; the comparison is with the earlier saved seasons 1 to 4.
- The `recall` row, `succeed`'s kept title, `declare`'s head test, `dispatch`'s place, `construe` as an answer and silence counted were **not** run.
- Whether `revoke` wins a choice once its row stands is unknown.
- Realm reach for `date.fired` gives everyone in the realm one more claim per sitting; its effect on memory limits was not measured.
- Items marked [UNVERIFIED] in place. Both parallel proposals were read only in the parts named above.
