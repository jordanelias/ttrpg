# Information, papers and bonds (23 verbs)

## Status: PROPOSED. Merging this ratifies nothing; every item is held back. No game code changes.

Paths are under `engine/season/`. Read with `01_shared_and_index.md`, which settles where the parts overlap, and `02_choice.md`, which owns every choice-side change.

Figures marked *natural* come from the saved three-seed, four-season runs of the verb premise check (PR #770, `engine/season/verb_premise_check*.md`), recounted for this part. Figures marked *trial* come from patched copies of the code in the scratch folder, replaying three saved seasons (seed 0 seasons 2 and 3, seed 1 season 4; the trial scripts are not committed). The unpatched copy reproduced the natural hash for seed 0 season 2, so the comparison is fair. Three single seasons show a direction, not a rate.

Two parallel proposals are cited, not redesigned: **Content** (`origin/claude/hopeful-heisenberg-8v2k8d`, `proposals/2026-12-23-content-and-events/`) and **Time** (`origin/claude/quirky-davinci-5ti0g2`, `proposals/2026-12-23-season-time-model_part2.md`). What each verb needs from them is in one table near the end.

## The chains, and where each breaks

| Chain | Links that hold | Break |
|---|---|---|
| 1. Find out, conclude, say, accuse | `examine`, `research`, `surveil` leave claims. `reconstruct` leaves "this person did it" (`concluded:<deed>`). | (a) `reconstruct` is never on the first question a person answers (H-1363). (b) When a person then speaks, `person_q.said_of` picks "a conclusion was reached", not whom it names. `world_q.conclusions_held` needs an utterance of the name, so the conclusion itself leads to no accusation. |
| 2. Ask, answer | `interview` reaches the person and opens an `asked` question in them (`world_q.asked_questions`). | (a) 151 of 169 refused interviews were aimed at someone the asker had no knowledge of at the season's start. (b) The asked question never comes first and gives no reason to answer, so 18 successful interviews brought 0 delivered answers. |
| 3. Lie, get caught, lose standing | A caught liar raises a question in the hearer (`world_q.contradicted_tellers`) and is believed less (`record_gain` 0.5). | Only a *later* firsthand look catches them. A hearer who already knew better at the time is not alerted. |
| 4. Paper: write, hand on, read, take, burn | Reading, forging, burning. | (a) An account never leaves its writer. (b) A warrant heard of licences a seizure but does not prompt one. (c) The person deprived is not told. |
| 5. Offer, consent, bond, breach | `commit` binds; breach is weighed (`world_q.breach_strength`). | (a) `covenant` counts as accepted if the other party was already committed for other reasons. (b) `retain` can swear in someone who is elsewhere and never hears of it. |
| 6. Plot: invite, join, act, end | Backers attend to the target first; the end is ruled (`succeed` or `revoke`). | The first person who says yes is not joined, and the invited person need not be there. |
| 7. Grudge, forgiveness | `forgive` clears the grudge and cools the deed. | A stored grudge does not make forgiving harder; an empty forgiveness is drawn as if it could fail. |

## Verbs

### Chain 1: find out, conclude, say

#### examine
- **Meant to**: a person looks closely at a place or building and learns its state and what was done there.
- **Belongs to**: fieldwork. Premise: "investigation is not a contest seam. it is its own thing." (`rosters.yaml:5135`, ruled). **Fits.**
- **Gap**: a Partial look at a condition of 900 can report above 1,000, the top of the scale. The drift rule (`person_q.py::drifted`) has no upper limit.
- **Proposed behaviour**: a poor look is wrong within what is possible. Everything else stays.
- **Change**: edit the owner. `person_q.py::lossy_copy` (called by `witness.py::_told_value`) limits a `condition` figure to `Fixtures.condition_scale`. This also fixes the liar's and the teller's figures, which use the same rule. **S.**
- **Should be chosen by**: someone at a damaged or suspicious site who does not know who did it; the `lead` occasion already names it.
- **Proved wrong by**: 100 Partial looks at a site of condition 900; any figure over the scale.
- **Known**: `lead` row (B26.18). None found on the limit.

#### research
- **Meant to**: read a paper closely for what it says, who holds it and whether it is genuine.
- **Belongs to**: fieldwork, same premise. **Fits.**
- **Gap**: none of substance. **Leave as is.** It is the reader that `forge` and `create_record` rely on.
- **Should be chosen by**: a holder of a doubtful paper, or of one naming a wrong done to them.
- **Proved wrong by**: a forged paper of quality 1 being caught as often as quality 0.
- **Known**: none found.

#### surveil
- **Meant to**: watch a place for a season and see what happens there.
- **Belongs to**: fieldwork. **Fits if changed.**
- **Gap**: two draws are taken for one sight. The watch admits the watcher by its band (Overwhelming always, `epistemic.py::_surveil_band`), then `epistemic.py::notice` draws again and makes it one step *harder* because the watcher was not simply standing there. Someone deliberately watching sees less than an idle bystander; in the chain test 11 of 11 deliveries were missed.
- **Proposed behaviour**: a watch that succeeded sees at least as well as a bystander.
- **Change**: edit the owner. In `epistemic.py::notice`, the channel step (`steps = (not head) + …`) counts nothing for `WATCH_CHANNEL`. If the watch is still too blind, let its band replace the notice draw, since that band already is the noticing. **S.** The proposed rename to `watch` (03_VERBS_AND_LOOPS.md:100) is sound but cosmetic.
- **Should be chosen by**: someone with a lead at a place, or an officer over it. Watching a *person* is not possible; leave that out.
- **Proved wrong by**: a watcher at Overwhelming seeing fewer of 100 thefts than a bystander.
- **Known**: H-1362 (the rates). H-496 (notice).

#### reconstruct
- **Meant to**: put together what one knows and conclude who did it.
- **Belongs to**: fieldwork. Premise (PROPOSED): "the loop has to close through consequence, never through a verifier" (06-fieldwork:11). A person may conclude wrongly. **Fits if changed.**
- **Gap**: never tried in play. Of 97 deliberations by someone able to conclude, 0 opened on that question (H-1363). With nothing to go on, a hand-made act still reports "conclusion reached".
- **Proposed behaviour**: whoever holds enough to name a doer gets that as an occasion; the conclusion names the person; with no basis the act is refused.
- **Change**: (1) data plus a term: a new `concludable` row in `rosters.yaml: occasion_answers`, answered by `reconstruct`, stamped in `world_q.py::questions_for` from the existing reader `person_q.conclusion_cites`. Pin the deed under its own class and list `reconstruct` in `class_sourced`: a pinned item forms on the first question whatever that is (`02_choice.md` §2.9, which overrules re-ranking the questions). (2) `_admits` refuses when the act carries no conclusion. **M.** The `lead` row cannot serve: it names deeds whose doer is *unknown*.
- **Should be chosen by**: a victim, their kin, or an officer who holds traces of a named person.
- **Proved wrong by**: `conclusion.reached` still 0 at three seeds over two seasons.
- **Known**: H-1363 names this very remedy and leaves it as a design call; H-497.

#### utter
- **Meant to**: say something openly to a room, as fact or as what ought to be.
- **Belongs to**: social (NSP for a room statement as such); R-07 "imperfect knowledge" (`requirements.yaml:761`). **Fits if changed.**
- **Gap**: (a) of 146 natural utterances, 53 said only that something exists and 72 that something failed or was refused. (b) After a conclusion, the speaker never says whom they concluded did it: the choice in `person_q.said_of` goes to the surest claim. (c) "It ought to be 8" is received as "it is 8": the room gets the claim, not the mood.
- **Proposed behaviour**: people say things worth saying; a stated conclusion names the person; a wish is heard as a wish.
- **Change**: (a) and (b) are one owner, `person_q.py::said_of`. Add a short data list of things that are never news (existence, own failed attempts, refusals, "a conclusion was reached"), beside `said_slants` in `rosters.yaml`, and take them out of the pool *after* the subject's deeds are added, or those come back. Put a conclusion that names a person first, the newer before the older. None of the four settings already written does this. *Trials*: `unshared_first` and `valence` left the content much the same; leaving out existence, refusals and failures before the deeds are added let "a document was spoiled" back in and turned the rest into "a tenure was opened". (c) `witness.py::_told_items` passes nothing on as fact when the mood is `OUGHT`; the room keeps the Proposition itself. **M.**
- **Should be chosen by**: someone holding fresh news, a conclusion, or a creed.
- **Proved wrong by**: after `reconstruct` then `utter`, `world_q.conclusions_held` still empty.
- **Known**: H-196 (the settings). H-1462 kept `newest` and says "do not tune the slant", because rumours stop at the dice; this proposal changes what counts as news, not the setting.

#### tell
- **Meant to**: pass on what one knows or believes to someone present.
- **Belongs to**: social; AX-2 "A person decides from what they hold, and what they hold may be false." (01_AXIOMS.md:104-106). **Fits.** The verb works; what it carries is thin.
- **Gap**: 108 of 139 natural tellings report a failure or a refusal ("a document was spoiled"). 37 landed, and 15 of 21 clean successes gave the hearer nothing they did not already hold. The teller does not consider whether the hearer was there too. The skill column says `copying`, a scribe's skill, while the earlier check found the roll using `argue` (`sigma.py:2580`); one of the two is misleading.
- **Proposed behaviour**: people tell what the hearer probably missed. A garbled Partial stays (it is how rumour changes).
- **Change**: `said_of` as under `utter`. Then an own-ledger preference in `decision/options.py::opening_set`: if the teller's own `seen` claims place the hearer at the same event, form the telling on their next claim instead. This reads belief, so it can be wrong (R-08), and is not a limit on repeats. Correct the skill cell or the reader. **M.**
- **Should be chosen by**: a witness toward someone affected; someone asked a question; someone bound to the hearer.
- **Proved wrong by**: the share of successful tellings that add a claim not rising above 6 of 21.
- **Known**: ED-IN-0282 (ruled): hearing is by presence, private whispers are not built, telling writes no regard. H-1462: most tellings are lost on the dice.

### Chain 2: ask, answer

#### interview
- **Meant to**: question someone face to face and get an answer, a lie or silence.
- **Belongs to**: fieldwork's own row (premise as `examine`); the answer belongs to social. **Fits if changed.**
- **Gap**: 169 of 237 natural attempts were refused because the person was not there; 151 of those were aimed at someone the asker held no knowledge of at the season's start. *Trial*: with point 1 below, refusals over the three seasons fell from 65 to 10. The 18 questions that succeeded brought no delivered answer. The person asked does not have the question first, and has no reason to answer when it is: with point 2a alone, `tell` scored 2 against 8 for `argue` and no one replied; with 2a and 2b, both people asked at seed 0 replied to the asker (both replies lost on the dice), and the two at seed 1 chose something else.
- **Proposed behaviour**: people question those they can see. Someone asked answers next: truth, lie or silence. A Partial question may let slip why it was asked, but the person questioned should learn the *topic*, not receive the asker's own claim as news.
- **Change**: (1) `decision/options.py::opening_set`: someone the actor has already found absent is declined even if they only know of them by hearsay (`02` §2.2). People never sighted can still be tried once, as Layer 1 §C.3 requires. (2a) `world_q.py::attention_key`: an `asked` question heads tier 0, as a summons does. Its own docstring says "a person asked a question attends to it". (2b) being asked becomes an occasion: `asked: {answered_by: [tell, lie], slot: to}` in `rosters.yaml: occasion_answers`, the term added to `world_q.OCCASION_TERMS` and stamped by `asked_questions` with the asker's id. (3) `rosters.yaml: told_on_kinds`: remove `interview.disclosed`; `asked_questions` already gives the topic. **S each.** Point 1 also governs `tend`, `train`, `fight`, `capture` and `challenge`; they benefit alike, but their families should know.
- **Should be chosen by**: someone with a lead, toward a witness, the victim or a suspect in the room.
- **Proved wrong by**: refusals for absence staying above a tenth of attempts; or fewer than half of 20 successful questions drawing a `tell` or `lie` to the asker.
- **Known**: ED-FI-0004 (interview merge). B11.69 kept unknown persons on purpose ("only a belief declines"); the count above is the reason to revisit it. H-1361 (pressing).

### Chain 3: lie, exposure

#### lie
- **Meant to**: tell someone something false about a matter they care about, at the risk of being caught.
- **Belongs to**: social; AX-2. **Fits if changed.**
- **Gap**: 45 of 48 natural lies deny that someone or something exists, sometimes to that person's face. **The earlier check is partly wrong** in saying a lie can never be exposed: `world_q.contradicted_tellers` raises the liar as a question when the hearer later sees otherwise, and `person_q.record` then lowers belief in them. What is missing: a hearer who *already* knew the truth is not alerted, because only fresh sightings are checked.
- **Proposed behaviour**: lies are about amounts, conditions and, above all, who did what. A hearer who knows better notices at once.
- **Change**: (1) `person_q.py::lie_said_of`: leave out existence readings. (2) `world_q.py::contradicted_tellers`: also check a freshly *told* claim against an older firsthand one. (3) build the lie about a deed: name another person as the doer. Earlier routes fail because `lie_said_of` admits only cell values and a deed claim is always "true"; but a `concluded:<deed>` claim *does* carry a person as its value, so the false value can be another person the liar's ledger places there. No new carrier is needed. **S, S, M.** Do 1 and 3 together: in the trial, 1 alone left no lies at all.
- **Should be chosen by**: the doer or their ally, when asked; a rival of the person blamed.
- **Proved wrong by**: a hearer with firsthand knowledge who holds a contrary telling and no `q:liar` question.
- **Known**: H-198 (deed lie open, waiting on a carrier and a test), H-357, H-183.

### Chain 4: papers

#### create_record
- **Meant to**: write something down so it outlasts the moment and can be read by others.
- **Belongs to**: §B.1 "The EFFECT is the state change. The CONSEQUENCE is what people come to believe happened." **Fits if changed.**
- **Gap**: 61 of 214 accounts record only that something exists, and 51 a failure or refusal. Every account written also reports "record taken up": the account branch of `effects_information.py::_eff_create_record` calls the mint without naming its event, unlike the branch below it. No account is ever handed on, because `give` is prompted only by addressed papers. A hand-made account of something the writer does not hold is accepted.
- **Proposed behaviour**: people write down deeds, amounts and conclusions, and give the paper to whom it concerns.
- **Change**: (1) add `earns="record.created"` to that one call. (2) `said_of` as above. (3) the account carries `to`, the seat-holder or person it concerns, from the writer's own ledger, in `rosters.yaml: record_kinds.account` and `_account_of`; `delivery_sourced` then prompts `give` with no new rule. **S, shared, M.**
- **Should be chosen by**: a witness of a deed, a steward, someone building a case.
- **Proved wrong by**: accounts given still 0 after three seeds and four seasons.
- **Known**: none found on accounts.

#### forge
- **Meant to**: make a false copy of a paper so that a reader believes the wrong thing about someone.
- **Belongs to**: §B.1, as above. **Fits.**
- **Gap**: 127 of 213 attempts succeed; the bulk of its problem is that everyone present, including the person falsely named, sees "a record was forged". That is right for a forger careless enough to do it in company. Overwhelming is no better than Success (quality 1 both).
- **Proposed behaviour**: as now, with a brilliant forgery harder to detect.
- **Change**: data. `rosters.yaml: forge_quality.bands.Overwhelming: 2`. Leave the co-present rule: privacy comes from choosing the moment. If owners want forgers to wait until alone, that is a preference for all covert deeds, not for this verb. **S.**
- **Should be chosen by**: someone holding a paper and a grievance or rival; not simply anyone holding a paper.
- **Proved wrong by**: `research` exposing Overwhelming forgeries as often as Success ones.
- **Known**: H-210 (quality values are drafted). H-337 (grudge sign on `forge` is unset).

#### conceal
- **Meant to**: hide one's part in something.
- **Belongs to**: §B.1; NSP for disguise. **Fits if changed.**
- **Gap**: the act is "take a cover", a false identity, whatever it was aimed at. `_eff_conceal` ignores its subject, yet it is offered on every referent and a failure is filed against an uninvolved person or place.
- **Proposed behaviour**: a person with something to hide takes a cover before or after a covert deed; the record says it is about themselves.
- **Change**: data first. Offer it only when the person's own ledger holds a covert deed of their own, or they are in a live plot: one row in `occasion_answers` with `narrows: true`, on a term built in `questions_for` from `person_q.attributed_deeds` for oneself. File the event about the actor. **M.** Concealing a *thing* is a different act; not proposed.
- **Should be chosen by**: plotters, forgers, saboteurs.
- **Proved wrong by**: a cover taken by someone with no covert deed and no plot.
- **Known**: B11.64; `held_document_declines` stops a second cover.

#### destroy_record
- **Meant to**: burn a paper that would harm its holder.
- **Belongs to**: §B.1. **Fits. Leave as is.** It is offered only on damning papers the person holds, and a botched burning is seen. It is rare because damning papers seldom reach the person they damn; the `create_record` delivery fixes that upstream.
- **Should be chosen by**: someone holding a paper that names them.
- **Proved wrong by**: still 0 executed after accounts are delivered.
- **Known**: H-1363, H-75.

#### seize
- **Meant to**: take a paper (or a town after a war) by authority, against the holder's will.
- **Belongs to**: factions; "a faction's act is a person's act `via` a seat" (requirements.yaml:96). **Fits if changed.**
- **Gap**: (a) an officer who has *heard* of a warrant addressed to them is licensed (`world_q.warrants_for`) but not prompted: `world_q.papers_warranted` reads only warrants in hand. (b) The licence is checked after the draw, so an unlicensed attempt mostly reads "resisted". (c) The person deprived was not told in 19 of 97 takings.
- **Proposed behaviour**: a warrant heard of is acted on; an unlicensed attempt is refused as unauthorized; the person robbed of a paper knows it.
- **Change**: `papers_warranted` reads its licence from `warrants_for`; `loop/predicates.py`'s seize predicate asks the same reader before the draw; the previous holder is a party to `record.seized` in `witness.py`. **S, S, M.**
- **Should be chosen by**: the officer named in the warrant.
- **Proved wrong by**: an attempt without a warrant reporting "resisted".
- **Known**: H-295 (open; whether a ruler may take *land* in peace needs a ruling, not asked here). Theft is out of scope.

### Chain 5: offer, consent, bond, breach

#### commit
- **Meant to**: bind oneself to a cause, a creed, an offer or a faction.
- **Belongs to**: factions; "Membership is `commit`" (`world_q.py::members`). **Fits.**
- **Gap**: 45 of 50 natural attempts were refused, all of them trying to join a faction that had not admitted them. That refusal is right; the person simply could not know, and nothing leads them to ask.
- **Proposed behaviour**: someone who wants in asks; a member who may admit answers; then they commit.
- **Change**: (1) formation: `opening_set` declines a faction the person's own ledger does not show as having admitted them, unless it is theirs. (2) the wish becomes a `petition` to the faction's head, and the head's `utter` of the admission answers it: rows in `occasion_answers`, no new verb. The admission shape already exists (`world_q.admission_stands`). (3) a second commit to the same thing is refused by hand-made acts too, in `_eff_commit`. **S, M, S.**
- **Should be chosen by**: the admitted; the offered; the persuaded.
- **Proved wrong by**: commit refusals still above half of attempts, or no admission ever uttered.
- **Known**: B21.63 (admission). An `admitted` rule is deliberate; not reopened.

#### covenant
- **Meant to**: offer another person terms which, once both accept, bind both.
- **Belongs to**: factions; same premise as `seize`. **Fits if changed.**
- **Gap**: `world_q.py::_covenant_strength` counts *any* live commitment to the terms, including one made years before for other reasons, so an offer can be in force before the other party has heard of it. The maker is not bound by their own offer. 64 natural offers were made; the paper reaches the other party only by `give`.
- **Proposed behaviour**: offering binds the maker; the other party is bound when they accept after receiving it; breaking it costs standing (already built).
- **Change**: `_covenant_strength` counts the counterparty's commitment only if opened at or after `world_q.made_at(rid)`. `_eff_covenant` opens the maker's own `commit` in the same write, as `_eff_conspire` does with `_commit_edge`, when they hold none. **M.** A counterparty already committed to the terms must be able to accept: let `accept` or a renewed `commit` count as the later act.
- **Should be chosen by**: a seat-holder with a rival or neighbour whose support they need.
- **Proved wrong by**: a covenant in force whose counterparty holds no claim of it.
- **Peace offered two ways** (ED-FA-0058, ruled, PR #773). *By envoy:* the paper is carried and handed over with `give`, as built. In person the envoy can argue for it; the cost is the journey, and the envoy can be taken. *By letter:* the covenant is delivered to its `to` wherever they are (`rosters.yaml: read_to_addressee`, to the addressee only), takes no scene, and may arrive the same season. Its cost is interception, which **does not exist and must be built**: the lightest form is a draw at delivery when the way crosses ground held by an enemy of the sender, the paper then going to that holder, who can read it or forge it. Not checked against the code. Either way the attacker's `release` must be given a reason by an occasion row on the offer they hold (ED-FA-0057): today it ranks about 1,560th. Its term and slot are not designed.
- **Known**: ED-FA-0056(i)/0057 name covenant; ED-FA-0058 as above. The ruling that a peace offer is the defender's way out stands.

#### oblige
- **Meant to** (as built): swear oneself to the service of a seat.
- **Belongs to**: factions; §A.4 openers carry an end (03:48). **Fits; the name does not.** In plain English, to oblige is to bind someone else.
- **Gap**: 132 of 165 attempts are lost on the dice and 19 more are refused outright; a vacant seat accepts service, though nobody is there to receive it.
- **Proposed behaviour**: same act, called `pledge`. Service is offered to a seat someone holds.
- **Change**: rename in `verb_table.yaml`, effect and predicate (03_VERBS_AND_LOOPS.md:190 proposes it). The *bond* kind `oblige` can stay, so fewer files move. Add "the seat is held" to `loop/predicates.py::_req_oblige`. **M, S.** The world hash moves, by the name alone.
- **Should be chosen by**: a member of the seat's faction without a post.
- **Proved wrong by**: a pledge accepted by an empty chair.
- **Known**: H-298 (the name), H-173 (a sentence and a job are the same bond).

#### retain
- **Meant to**: take someone into the service of one's seat, with their consent.
- **Belongs to**: factions, same premise. **Fits if changed.**
- **Gap**: the person need not be present, is sworn in all the same and is not told. No occasion leads to it; it was never chosen. A second oath to the same seat is not barred.
- **Proposed behaviour**: an offer made face to face, accepted or refused; a seat short of people makes it.
- **Change**: for an offer in person, add the `with` conjunct on `to` (the cell `tell` and `tie` use), its refusal key, and `untied`-style "not already sworn to this seat"; the presence fan follows automatically (`options._hears_by_presence`). Then an occasion: a held seat with no sworn person (`world_q.establishment_of`), answered by `retain`. **S, M.**
- **Should be chosen by**: a seat-holder who may confer, whose establishment is thin.
- **Proved wrong by**: a retained person holding no claim of it.
- **Known**: B21b.16; ED-FA-0056(i) expects `retain` built out by its own batch.

### Chain 6: plot

#### conspire
- **Meant to**: draw someone into a secret plan against a seat-holder.
- **Belongs to**: factions and characters; R-02 "decisions affect subsequent decisions". **Fits if changed.**
- **Gap**: the first person who says yes is not joined ("there was no plot when they were invited"), so the plotter must ask again. The invited person need not be there. 268 natural attempts, 219 refused.
- **Proposed behaviour**: you ask someone to their face; if they agree, both are in it; if they refuse, they now know, and may tell.
- **Change**: `_eff_conspire` opens both commitments in the first write; add the `with` conjunct on `to`. The gate `may_recruit` accepts it as the plot is written first in the same act. *Trial* (one season): this was admitted by the gate and joined the first person at once. **M.** The end is as ruled (2026-12-16): `succeed` or `revoke` on the seat.
- **Should be chosen by**: someone who holds a seat-holder illegitimate, toward a person they trust who is with them.
- **Proved wrong by**: a plot laid with one member.
- **Known**: B21b.18 chose "not yet a backer" on purpose [their assumption, open to correction]; ED-IN-0282 rules out whispers, so bystanders still overhear.

### Chain 7: grudge

#### forgive
- **Meant to**: let go of a wrong someone did.
- **Belongs to**: characters; R-07 "characters must have memories and feelings and attitudes and relationships" (requirements.yaml:761). **Fits.**
- **Gap**: 3 attempts, none succeeded. A grudge kept as a feeling rather than a remembered deed does not make it harder (`sigma.py::_grievance_of` reads only deeds). A hand-made act with nothing to forgive rolls and reports "failed", not "refused". **The older register row H-340 is out of date**: the grudge no longer lowers the score (`regard_sign: 0`).
- **Proposed behaviour**: bigger grudges are harder to drop, whatever their source; nothing to forgive is refused.
- **Change**: `_grievance_of` adds the size of `person_q.held_against`; the refusal is asked in `_admits` with the effect's own test. **S.** An occasion after the other person makes amends (`tend`, `give`, `restore` toward the holder) would lead to it; an `occasion_answers` row, **M**.
- **Should be chosen by**: kin, sworn companions, someone since helped by the offender.
- **Proved wrong by**: a grudge of 10 forgiven as often as one of 1.
- **Known**: H-1262 (`grievance_step`), H-340.

### Land, faction and thread verbs

#### survey
- **Meant to**: the word suggests looking over land. As built: draw up a sheet on a faction's strength.
- **Belongs to**: governance/economy; "a faction sheet is those Queries … frozen into a `Record`" (quoted in `_eff_survey`). **Fits; the name misleads.**
- **Gap**: naming a place returns its holder's faction, not the place. Three of five sheet fields have no reader (H-169).
- **Proposed behaviour**: naming a place gives a sheet of that place: stores, condition, holder.
- **Change**: extend the dispatch in `effects_information.py::_resolved_sheet` so a rung returns a rung sheet, read by `transfer` and `requisition` operands (03:103 proposes it). Without that reader, do not build the sheet. **L.** Until then **leave as is**.
- **Should be chosen by**: a steward or a rival planning a move.
- **Proved wrong by**: a sheet of a town that says nothing about the town.
- **Known**: H-169 (five limits).

#### tie, knot, thread_read (held: described only)
- **Held** by the owner's word and workplan v16 part 4 §11 C1; the rows are kept (ED-IN-0515). No build is proposed.
- **tie**: makes a one-sided personal bond, which raises trust in the partner's word. The partner is told but not bound. 64 of 85 attempts were refused because the partner was absent or already tied; in the trial, the formation change under `interview`, extended to `to`, cut refusals from 16 to 1 over three seasons.
- **knot**: a thread bond; has a reader (the other's acts are felt at a distance, `epistemic.py::_ch_witness_key`) but no effect, so choosing it is stopped.
- **thread_read**: asks only for sensitivity of 30. It reports that "a finding was made" and nothing about bonds (H-331), and does not require the site to exist or be near. Premise (PROPOSED): threadwork "requires going beyond oneself" (06_operations.md:14).

## Shared causes (one fix, several verbs)

1. **Only the first question is answered.** `world_q.py::attention_key` orders; `H-54` takes the first. This stops `reconstruct`, replies to `interview`, `destroy_record` and `seize`. Fix without answering more: a question put to one's face goes first *and* is an occasion to answer (rank alone changed nothing in the trial); the other verbs are pinned as occasions (`02_choice.md` §2.4). Verbs: `interview`, `tell`, `lie`, `reconstruct`, `seize`, `forgive`.
2. **What a person chooses to say.** `person_q.py::said_of` favours what they are surest of. Of 547 natural statements and accounts (`tell`, `lie`, `utter`, `create_record`), 169 say only that something exists (or does not) and 231 that something failed or was refused; 147 say anything else. One rule there improves `tell`, `utter`, `create_record` and `lie`. None of the settings already written is enough.
3. **Asking people who are not there.** Presence is a condition on some rows (`tell`, `tie`) and missing on others (`conspire`, `retain`), and `decision/options.py::opening_set` keeps strangers as candidates. One formation rule plus one cell per row.
4. **Impossible acts are rolled for first.** In `loop/resolve.py::_fold` the draw precedes checks that live in the effect, so "you had no warrant" reads as "resisted" and "nothing to forgive" as "failed". Per row, move the test the effect already uses into the precondition, so the refusal shows (§B.3). Verbs: `seize`, `forgive`, `reconstruct`, `survey`.
5. **Consent counted without knowledge.** `covenant` (terms already sworn to), `retain` (absent person sworn). Rule: a bond another person bears opens only in their presence, or by their own later act on a written offer. Time lists all of these as "person or letter"; until letters exist, in person is the only form, and the presence condition then applies to that form alone.
6. **Success reported with nothing conveyed**, against §B.3 ("a consequence with no effect, which teaches every witness something false", 03:88-89): `tell` with nothing said, `reconstruct` with no conclusion, `create_record` reporting "taken up".

## Upstream needs

- **Accounts must be addressed** before `give`, `destroy_record`, `research` and a case can use them (`create_record`).
- **Warrants for papers** must be told apart from errands (Content, `02_gaps.md` B), issued and heard of before `seize` can happen in play.
- **Someone must admit** people to factions before `commit` can succeed there.
- **Named wrongs** (sabotage, forging, killing with a witness) must occur and be seen for `reconstruct` and accusations; that belongs to the families of force and justice. The accusation itself (`petition`, `open_case`) already forms on a doer the person's own ledger names (`world_q.complaints_held`), so it does not have to wait for `reconstruct`.
- **Amends** (`tend`, `give`, `restore`) as the occasion for `forgive`.

## What these verbs need from the two parallel proposals

Content's tables are drafts. The Time column was written when time was counted in turns and slots; Jordan's position since (2026-12-24, "I think") is days with travel, and a count only for administrative acts that are not orders. Read "slot" as whatever that model gives.

| verb | from Content | from Time (PROPOSED unless marked) |
|---|---|---|
| `examine`, `research`, `surveil`, `reconstruct` | clues, archives and hidden places to find (`03_verbs.md`, first table; `04_first_content.md` §1). My changes make a finding travel; they create nothing to find | no slot |
| `tell`, `lie` | nothing | "person or letter": a letter is the only way past the ruled presence rule. Until it exists, both stay face to face |
| `interview` | the `summoned` occasion and the gate camps (§1, §4); `lead` already exists in the code | open question 2, whether a letter that asks waits for an answer. The reply in the room does not wait on it |
| `create_record`, `forge` | `forge`: what else a copy may falsify (`rosters.yaml: forged_key`) | RULED R1 and R2: written acts take no scene slot, and five may be started a season. Better accounts matter more under that limit |
| `conceal`, `conspire`, `forge`, `destroy_record` | the offence table (§2). It charges conspiracy on `plot.joined`, which today the first recruit never triggers; my change makes it fire | `conspire` spends a slot |
| `seize` | an order kind that alone licenses, and `warrant` read to its officer (`03`, shared cause 2) so they learn what it names. **My `seize` prompt must land after this**, or an errand would prompt a seizure | spends a slot |
| `covenant`, `commit` | written forms for peace, cession and the rest (`instruments.yaml`) | the offer by letter (ruled for peace), and "refusing costs nothing". My rule (bound only by a later act) holds for either route |
| `oblige`, `retain` | an oath of service is also a sentence there; the rename touches that wording | spend a slot; in person or by letter |
| `forgive`, `survey`, `utter` | none | none; Time lists `forgive` and `survey` as done alone, which agrees with the code |

**One disagreement to settle:** Content lists `tell`, `lie`, `utter`, `interview`, `conceal`, `commit` and `oblige` as having no content gap. That is right for authored content. Their fault is in choosing what to say and to whom, which is this file's subject.

## Not verified

- No test suite was run. The trials cover points 1 (in its earlier, wider form, which also declined people never sighted), 2a and 2b of `interview`, presence for `tie` and `conspire` (`retain` was patched too but never chosen, so its change is untested), the first recruit of `conspire`, and three settings of what people say. Every other change is a reading of the code.
- `retain`'s occasion, the `concludable` occasion, `covenant`'s dating rule, the watch change and the deed lie are designs, not trials. [UNVERIFIED: that a `concluded:` claim with a false name passes the told channel unchanged.]
- The figures for `forge`, `survey`, `commit`'s targets, `surveil`'s missed deliveries and the 19 of 97 seizures come from the verb premise check (PR #770, `engine/season/verb_premise_check*.md`) and were not recounted.
