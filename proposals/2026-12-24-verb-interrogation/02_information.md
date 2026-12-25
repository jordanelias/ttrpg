# Verb interrogation, group 2: information, papers, bonds (23 verbs)

## Status: PROPOSED. Reference only; merging ratifies nothing. Verb-by-verb pass: finding out, saying, papers and bonds. `00_head.md` overrides it where they differ (its §7).

Read at `/home/user/ttrpg` (game code as `main`). Paths are under `engine/season/` unless they start otherwise.
"04" is `architecture/meta/04_CODE_ARCHITECTURE.md`. **[run]** = executed in this pass; everything else was read.
Nothing in the repository was changed.

## What holds for all 23 (checked once, not repeated per verb)

- **Offered.** One loop offers every verb: `decision/options.py:209` (`for verb, row in sorted(VERB_TABLE.items())`)
  inside `_opening_set` (`:124`). A verb is dropped there by its row's eligibility, its referent class, and the
  roster gates named per verb below. No verb has its own offering code.
- **Cost today.** No verb has a cost. `state/carriers.py:678` `Scene.cost` (`:743`) prices the *scene*: 1 point for a
  one-act scene, `extended_scene_cost` (2, `data/fixtures.py:653`) for a scene of two or three acts, 0 only for a scene
  made wholly of `rosters.yaml:1887 management_orders` members, and that list is empty (`orders: []`). Each person has
  5 points a season (`scene_budget=5`, `data/fixtures.py:339`), less wounds (`decision/budget.py:53`).
  **[run]** seed 0, two seasons, built realm of 100: 754 acts; of my verbs' acts the large majority sat in a
  three-act scene costing 2 (for example `interview` 51 of 62, `conspire` 41 of 46). So today an in-person
  questioning, a forged paper and a private change of heart all cost the same two thirds of a point.
- **No time class exists in data.** `verb_table.yaml` has no column for days, mode (in person / letter / order),
  or count. The only verb-level time facts anywhere are `rosters.yaml:4460 journey_verbs` (`[move, migrate]`, read
  only with `route_pricing` on, which ships `off`, `data/fixtures.py:2169`) and the empty `management_orders`.
- **"Those that come to you do not count" is not expressed.** Answering a question put to you (`tell`/`lie` on an
  `asked` question, `rosters.yaml:660 question_sources`) costs the answerer the same scene points as starting
  something. `Scene.cost` does not read `Scene.occasion`, though the occasion is on the scene (`carriers.py:723`).
- **Presence, where asked, is a precondition and not a journey.** `with` / `present_at` refuse the act if the other
  party or place is elsewhere; nothing travels. [run] `interview` 52 of 62 refused, `tie` 12 of 16, `tell` 4 of 19.

Counts quoted "from #770" are PR #770's three seeds of four seasons and were not recounted. Counts marked [run]
are mine: one seed, two seasons, enough to show that something happens, not how often.

---

## Finding out

### examine
- **Means:** look closely at a building or site you are standing at, to learn its state and what was done there.
- **Time:** OWN WORK, fixed by the verb: at a place, nobody else's days, no count. Start value 1 day, plus the road
  if you are not there. The model does not say whether solitary work at a place is one of the five; it names only
  "meetings or fights", so it is not.
- **Wiring today:** offered on a `Site` you stand at or have heard of (`verb_table.yaml:2798`; `rosters.yaml
  choice_sourced.examine: [site]`, ledger ids added at `options.py:316`) -> its only prompt is the `lead`
  occasion (`rosters.yaml:5678 occasion_answers.lead`) -> requires the site exists and you are `present_at` ->
  drawn by the `graded_tasks` inquiry route -> writes nothing -> `finding.made` / `finding.none` -> the finding is a
  claim in the actor's own ledger (WITNESS). [run] 3 acts: 1 found, 1 found nothing, 1 refused.
  **Weak link:** a site only heard of is offered, then refused for presence; there is no journey to it.
- **Faults:** a Partial look copies numbers through `queries/person_q.py:2539 drifted`, which clamps at zero and has
  no upper bound (`:2553-2554`), so a condition can be reported above the scale's top. Read, not run.
- **Architecture:** conforms (a finding is a claim minted at WITNESS, 04 §C.6). The clamp belongs in `drifted`'s
  caller `lossy_copy` (`person_q.py:2565`), the one copy rule.
- **Correction:** clamp to the stem's scale in `lossy_copy`. Test first: 100 Partial looks at condition 900, none
  above the scale. Time: a row value `time: own_work`, days from configuration (section B).
- **Against #772:** agrees. #772 is silent on time.
- **Confidence:** high on class; medium on the clamp (not run).

### research
- **Means:** read a paper for what it says, who holds it, and whether it is genuine.
- **Time:** depends on where the paper is. OWN WORK (1 day) if you hold it or it lies in an archive where you are.
  If another person holds it, the row puts the paper wherever its holder is, so reading it means going to them:
  that is a MEETING in the model (your day and theirs, they may say no). **The code does not ask the holder
  anything**; the model does not answer whether a look at someone's paper needs their leave.
- **Wiring today:** offered on a `Record` the question names or a paper heard of that lies where you stand
  (`verb_table.yaml:2933`; stamp at `queries/world_q.py:9013 papers_consulted`) -> `lead` occasion -> requires the
  record exists and is `present_at` (a record is where its holder is) -> inquiry draw -> writes nothing ->
  `finding.made` (content, holder; forgery judged against `Record.forgery_quality`) -> actor's own ledger.
  [run] 7 acts: 3 found, 3 nothing, 1 refused.
- **Faults:** none found beyond the holder's consent above, which is a design gap and not a defect.
- **Architecture:** conforms.
- **Correction:** none to wiring. Time class by one derived fact, "the subject is held by someone else", which
  `present_at`'s reader already knows; no new column per mode is needed for this verb.
- **Against #772:** agrees ("works"); silent on time and on the holder.
- **Confidence:** medium.

### surveil
- **Means:** keep watch on a place over time and see what happens there.
- **Time:** LONG WORK, fixed by the verb. The model names "a watch" as long work: 10 to 30 days, holds you at the
  place, you may be visited, you start nothing elsewhere. No count.
- **Wiring today:** offered only on the one place you stand in (`verb_table.yaml:2971`, class `Vantage`, stamped
  at `world_q.py:9020`) -> `lead` occasion, and regard sign -1 (the row's `regard_sign`) -> requires present, an
  individual -> inquiry draw -> writes nothing -> `finding.made`, or `finding.none` + `watcher.seen` -> a winning
  band admits the watcher to **every event at that place for the rest of the season** (`epistemic.py:731 _watches`
  reads all of this tick's findings; `:753 _surveil_band`). [run] 8 acts: 3 found, 5 failed and were seen.
- **Faults:** (1) the code already treats a watch as lasting the season but charges it as one act in a scene; the
  watcher is free to act elsewhere while "watching" (nothing holds them; no reader of the watch checks where they
  are after the act). (2) noticing through the watch channel is one difficulty level harder than standing there,
  because the channel is not the precedence head (`epistemic.py:1043`); read, not run.
- **Architecture:** conforms as built. Holding a person for days is new state: section B.
- **Correction:** (2) in `epistemic.py::notice`, as #772. (1) is the time model's: a watch occupies days, and
  `_watches` admits the watcher only to events on days the watch covers. Test first: a watcher who leaves the place
  the day after is not admitted to a later event there.
- **Against #772:** agrees on the double roll; **adds** that the watch is already season-long in code and unheld.
- **Confidence:** high on class; medium on (2).

### reconstruct
- **Means:** put together what you already know and conclude who did a thing. The conclusion can be wrong.
- **Time:** OWN WORK, fixed: alone, no travel, nobody else. Start value 1 day. (The model does not say whether
  pure thinking takes a day; one day keeps it from being free and unlimited.)
- **Wiring today:** formed only where the actor's own ledger already names a doer for a hidden deed done to the
  question's subject (`options.py:741-747`: no doer, `continue`) -> listed under the `lead` occasion -> requires a
  claim on the subject -> draw at `demanding` -> writes nothing -> `conclusion.reached` deposited to the actor alone
  -> read by a later `utter`. [run] 0 acts in two seasons (also 0 in #770).
- **Faults:** the occasion and the offer exclude each other. `lead` is stamped for deeds whose doer the person does
  **not** know (`world_q.py:8079 leads_named`), and the act forms only where the ledger **does** name a doer
  (`options.py:746`). So the one prompt that lists `reconstruct` can never coincide with a formed `reconstruct`
  on that subject. Read; consistent with the zero.
- **Architecture:** conforms; the fix is data plus one small reader, in `world_q.questions_for` (the owner of
  stamps) and `occasion_answers`.
- **Correction:** remove `reconstruct` from `occasion_answers.lead`; add an occasion stamped from the existing
  reader `person_q.conclusion_cites` ("holds evidence naming a doer, has not concluded"). Test first: a person
  given two deed claims naming one doer forms and chooses `reconstruct` within one season.
- **Against #772:** agrees.
- **Confidence:** high.

### interview
- **Means:** question someone face to face; they may answer truly, lie, or keep silent.
- **Time:** MEETING, fixed. One of the asker's five; 1 day plus the road; the same day from the person asked, who
  may say no. Their answer is an ANSWER (no count for them). An office-holder may hear several askers a day.
- **Wiring today:** offered on a `Person` (`verb_table.yaml:2837`) -> `lead` occasion -> requires the
  person is `with` you -> contested draw against their Will and regard -> at `press` only, one stance row against
  the asker (`loop/effects_information.py:1133`) -> `interview.asked` raises an `asked` question for the person
  asked (`world_q.questions_for`) -> they may `tell` or `lie`. [run] 62 acts: **52 refused**, 7 declined on the
  dice, 3 asked.
- **Faults:** (1) five in six tries die on absence; nothing lets the asker go to the person. (2) "They may say no
  ... and it is remembered" is not what happens: a refusal for absence is in `undeposited_kinds`
  (`rosters.yaml:1948`), so nobody remembers it, and the same absent person is asked again next lap. (3) the
  person asked pays scene points to answer (shared fault). (4) `interview.disclosed` is a `told_on_kinds` member
  (`rosters.yaml:700`), so at Partial the asker's own claim is deposited as news; read, not run.
- **Architecture:** conforms. Travel and the met person's day belong to the time owner (section B), not this row.
- **Correction:** (4) as #772 (data). (1)-(3) are shared: A1, A2. Test first: an asker one road leg away reaches
  the person and the season log shows a journey, a meeting, and one of five spent.
- **Against #772:** agrees; #772's "change 1" (reach) is the same need seen without days.
- **Confidence:** high.

### survey
- **Means:** as built, compile a written sheet of what you know of a faction's strength. The word suggests
  walking the land.
- **Time:** as built, a desk job from one's own knowledge that produces a paper: OWN WORK, 1 day, no travel, no
  count. If it is ever rebuilt as going out to look at land, it becomes LONG WORK. The model cannot choose between
  these; the code decides it is the first.
- **Wiring today:** offered on anything the actor has heard of (`verb_table.yaml:2602`, `own_ledger` of subject)
  -> no occasion row -> task draw -> `loop/effects_information.py:1295 _eff_survey` mints a sheet
  Record -> `faction.surveyed` -> the sheet is a paper like any other (`research` reads it). [run] 4 acts: 1 sheet,
  2 failed, 1 refused.
- **Faults:** none run. Naming a place yields its holder's faction, not the place (#770; the effect's docstring
  `:1307` says the faction is resolved from the subject). The sheet does have a consumer: `rosters.yaml:
  record_sourced_operands.faction_sheet` supplies `to` (the head) and `subject` (the proposition) to acts formed
  on a held sheet; which verbs take it up was not traced.
- **Architecture:** conforms.
- **Correction:** none now. Time class as above.
- **Against #772:** agrees.
- **Confidence:** medium.

## Saying

### utter
- **Means:** say something openly to whoever is in the room, as a fact or as what ought to be.
- **Time:** depends on mode, and the row has none. Said where you already stand, to who is there: "a word in
  passing", no days, no count. Sent as a proclamation: WRITTEN (one of five). Calling people together to hear it
  is a gathering, which is `convene`, not this verb. **The model does not bound free speech**: with no count and
  no days, only the existing "ask once until something changes" rule limits it, and that rule is about requests.
- **Wiring today:** offered on any subject the speaker holds a claim on (`verb_table.yaml:3494`, `own_ledger`),
  on `claim_landed` and `need` questions only (`rosters.yaml:685 utter_mood_by_source`) -> contested draw ->
  `loop/effects_information.py:1857 _eff_utter` mints an immutable Proposition and the speaker's hold on it, at
  every band -> `proposition.uttered`, plus `proposition.believed` at the two top bands -> those present hear it;
  `commit`, `petition`, `covenant` form on the Proposition. No presence of any listener is required.
  [run] 23 acts, 23 uttered, 5 believed.
- **Faults:** (1) a WAR or a territorial CLAIM is also an `utter` with a mood (`loop/predicates.py:773`); those
  are proclamations and belong to a different time class than a remark, on one row. (2) what is chosen to say is
  mostly empty (#770: 53 of 146 "it exists"); owner `queries/person_q.py::said_of`. Not recounted.
- **Architecture:** conforms. Mood is an act operand already (`choice_sourced`), so mode can ride the same way.
- **Correction:** (2) as #772. For time: the class is read from the act's declared mode (section B), default
  "in passing"; a WAR or CLAIM mood is always WRITTEN. Test first: a war utterance spends a written piece and no day.
- **Against #772:** agrees on content; **#772 is silent** that one row carries both a remark and a declaration.
- **Confidence:** medium.

### tell
- **Means:** pass on something you know or believe to a person who is with you.
- **Time:** MEETING if you go to them to tell it (1 day, road, their day too; one of five). ANSWER if they asked
  you (`asked` question): no count. "A word in passing" if you are already together for another reason: free.
  It is **not** WRITTEN: a telling by letter is `create_record` plus delivery, which already exists, so `tell`
  needs no letter mode. Which of the three applies is decided by the occasion and by where the two people are,
  not by the verb.
- **Wiring today:** offered on a held claim, to each person believed present (`verb_table.yaml:2680`;
  `options.py:77`, `queries/person_q.py:3243 telling_hearers`) -> requires `to` is `with` the teller -> contested
  draw (`proceeds: conversation, abridged`) -> writes nothing -> `news.told` (+`confidence.broken`) or
  `news.untold` -> the hearer gets a `told_by` claim (`loop/witness.py`). [run] 19 acts: 6 told, 9 untold on the
  dice, 4 refused.
- **Faults:** (1) an answer costs the answerer scene points like any act (shared, A2). (2) #770: most tellings
  told nothing new; owner `said_of` / `opening_set`. Not recounted. (3) #772 says the row's skill (`copying`) and
  the roll disagree; not checked here.
- **Architecture:** conforms (one exchange, heard by presence).
- **Correction:** (1) in the price owner: a scene whose occasion is an `asked` question is an ANSWER. Test first:
  a person who answers three questions and starts five meetings is not stopped at five.
- **Against #772:** agrees; adds the ANSWER class, which #772's change 11 (a reason to answer) needs or the
  answer will be crowded out by the five.
- **Confidence:** high on class; low on (3).

### lie
- **Means:** tell someone present something false, at the risk of being found out.
- **Time:** exactly `tell`'s: MEETING, ANSWER or in passing by occasion. A written lie is a false paper (`forge`
  or a false account), not this verb.
- **Wiring today:** as `tell`, gated by `Fixtures.lie_offered` (True, `data/fixtures.py:1382`; `options.py:215`)
  -> draw with `move: argue` -> `news.told` carries the false value -> caught later through
  `queries/world_q.py:8448 contradicted_tellers`. [run] 9 acts: 6 told, 3 untold.
- **Faults:** `contradicted_tellers` starts from **fresh firsthand** claims landed since the hearer last
  deliberated (`world_q.py:8459`). A hearer who already saw the truth before the lie gets no fresh firsthand claim,
  so the lie is never compared and the liar is never caught. Read, not run.
- **Architecture:** conforms; the fix is in that one reader.
- **Correction:** also pair each newly **told** claim against firsthand claims already held. Test first: a person
  who watched a granary emptied is told it is full; next deliberation a `q:liar:` question names the teller.
- **Against #772:** agrees.
- **Confidence:** medium (read only).

## Papers

### create_record
- **Means:** write something down so it lasts and others can read it.
- **Time:** WRITTEN, fixed: none of your days, one of your five written pieces when started (R2 counts pieces
  *started*). It arrives only when carried or sent; that journey is the carrier's time, not the writer's. A paper
  written in reply to one received is a REPLY (first free). The model does not say whether a paper you write and
  keep counts; R2's wording ("start") says it does.
- **Wiring today:** offered on a held claim (`verb_table.yaml:433`) -> no occasion row -> task draw (`copying`) ->
  `loop/effects_information.py:74` mints an account Record held by the writer -> `record.created` -> read by
  whoever later holds it; `give` forms on a held paper that names an addressee (`rosters.yaml:3697
  delivery_sourced`, `options.py:290`). [run] 33 acts: 16 written, 14 spoiled, 3 refused.
- **Faults:** (1) **every success also emits `record.taken_up`** [run: 16 `record.created`, 16 `record.taken_up`].
  The account branch (`effects_information.py:114`) calls `_mint_document` without `earns=`, so both of the row's
  kinds are emitted; the plain branch (`:127`) passes `earns="record.created"`. This is 04 Part D row 5 (a success
  event for a write that did not happen). (2) An account names no addressee, so `delivery_sourced` never fires and
  no account leaves its writer (#770; read).
- **Architecture:** (1) violates row 5; fix in the effect. (2) data: an optional key on `record_kinds`.
- **Correction:** (1) pass `earns="record.created"` on the account branch. Test first: an account's events contain
  no `record.taken_up`. (2) as #772.
- **Against #772:** agrees; this pass ran (1).
- **Confidence:** high.

### forge
- **Means:** make a false copy of a paper so that a reader believes the wrong thing.
- **Time:** by R1 the form decides: it is a written piece, so WRITTEN (no days, one of five). That is a poor fit:
  it is never sent as itself and skilled forging plausibly takes days. The model gives no "careful paperwork"
  class. Recommended: WRITTEN, for one method across all papers; revisit only if forgery proves too cheap.
- **Wiring today:** offered on a `Paper` the forger holds, naming a known person (`verb_table.yaml:754`) -> task
  draw -> `effects_information.py:1396` mints a copy with `Record.forgery_quality` -> `record.forged` (a
  `covert_kinds` member, so harder to notice) -> `research` reads the quality as its obstacle. [run] 19 acts:
  13 forged, 4 failed, 2 refused.
- **Faults:** `rosters.yaml:1934 forge_quality` gives Overwhelming and Success the same value (1), so the best
  result is no harder to detect. Data, read.
- **Architecture:** conforms.
- **Correction:** one value in `forge_quality`. Test first: over many seeds `research` exposes a Success forgery
  more often than an Overwhelming one.
- **Against #772:** agrees; silent on time.
- **Confidence:** high on the fault; medium on class.

### conceal
- **Means:** hide your part in something by taking a false name.
- **Time:** OWN WORK, fixed: alone, 1 day, no count. Although it writes a paper (the cover is a Record), nothing
  is sent and R1's "paperwork" does not describe it; counting it as a written piece would be a method error.
- **Wiring today:** offered to **every** individual on every referent of every question
  (`verb_table.yaml:285`: no referent class, requires only `individual`), dropped only while the person already
  holds a cover (`rosters.yaml:3804 held_document_declines`, `options.py:249`) -> task draw ->
  `effects_information.py:419` mints a cover naming the **actor**, whatever the act's subject -> `cover.assumed`
  -> `state/attribution.py::anchor_of` hides the doer of later acts. [run] 21 acts: 7 covers, 13 failed, 1 refused.
- **Faults:** offered with nothing to hide, and the subject is ignored (docstring `:421-423`). In a 100-person
  realm 21 covers were tried in two seasons [run].
- **Architecture:** the offer filter must be a declared need on the row, read by `opening_set` (no branch on the
  verb's name; 04 Part D row 27).
- **Correction:** as #772 (offer only to someone holding a hidden deed of their own or in a live plot). Test
  first: a person with no covert deed and no plot forms no `conceal`.
- **Against #772:** agrees; adds the time class.
- **Confidence:** high.

### destroy_record
- **Means:** burn a paper you hold that would harm you.
- **Time:** OWN WORK of no length: no days, no count, no travel (you hold it). The model has no "instant" class;
  treat as OWN WORK at 0 days.
- **Wiring today:** offered only on a `Damning` paper (one the actor holds that names him; `verb_table.yaml:463`)
  -> contested "a task" draw -> `effects_information.py:1802` deletes the Record and closes every hold ->
  `record.destroyed`, or `destroy.seen` at Partial and Failure -> those present. [run] 0 acts (0 in #770).
- **Faults:** none in the verb. It starves because damning papers do not reach the people they name
  (`create_record` fault 2).
- **Architecture:** conforms.
- **Correction:** none needed.
- **Against #772:** agrees.
- **Confidence:** high on wiring; the zero is explained by reading only.

### seize
- **Means:** take a paper (or an occupied town) by authority, against the holder's will.
- **Time:** depends on who started it. Done on your own initiative: FIGHT ("force asks nobody"), one of five,
  1 day plus the road, and a day from the person dispossessed. Done because a warrant from above reached you: it
  is carrying out an ORDER, your own days and no count (it came to you). The issuing of the warrant is another
  verb. **Today the act asks no presence at all**: `requires_typed` is purview only (`verb_table.yaml:2421`).
- **Wiring today:** offered on a `Warranted` referent to a seat-holder whose grant carries `issue` -> no occasion
  row (the `warrant` occasion lists only `arrest`, `rosters.yaml:5678`) -> contested draw ->
  `effects_information.py:1573`: needs a warrant held or heard of and `may_seize`; moves the hold ->
  `record.seized` / `rung.seized`; Partial and Failure emit `seize.resisted` with no write. [run] 0 acts.
- **Faults:** (1) no prompt (above). (2) the warrant is checked in the effect, which runs only on a winning band,
  so an unwarranted try that loses the draw reads "resisted" instead of refused (rows `:2421`; read).
  (3) a paper is taken from any distance.
- **Architecture:** (2) is 04 §C.4 (refusal and lost draw differ); owner `loop/resolve.py::_fold` (one rule) or a
  typed conjunct. (3) needs `with`/`present_at` on the row, a use of an existing relation.
- **Correction:** add `seize` to `occasion_answers.warrant`; the fold rule as #772 change 4; a presence conjunct.
  Test first: an officer in another province with a valid warrant is refused for absence, not "resisted".
- **Against #772:** agrees on (1), (2); **adds (3)**, which #772's change 6 applies to `arrest`, `retain`,
  `conspire` but not to `seize`.
- **Confidence:** medium (nothing run; the verb never fires).

## Bonds

### commit
- **Means:** bind yourself to a cause, an offer or a faction.
- **Time:** depends on what it answers. Accepting terms a paper brought you: REPLY (first free), no days.
  Joining a cause or faction on your own initiative, spoken where its people are: MEETING if you travel to do it,
  otherwise in passing. The verb alone does not fix it; the occasion does (a held paper's terms versus a plain
  referent), and the code already tells these apart (`rosters.yaml:3509 terms_sourced`, `options.py:259-273`).
- **Wiring today:** offered on a `Proposition` (`verb_table.yaml:216`), or on the terms of a dispensation or
  petition addressed to and held by the actor; dropped where he already holds a live commit to it
  (`rosters.yaml:4042 held_edge_declines`) -> requires the Proposition exists and, for a faction's, that he is
  `admitted` -> task draw -> `effects_information.py:2041` opens his own `commit` edge with the band as strength
  -> `commitment.made` -> read by `covenant_in_force`, `at_war`, ambitions, faction membership.
  [run] 15 acts: 3 made, 12 refused.
- **Faults:** (1) four in five tries are refused, by #770 for want of admission, which the person cannot know
  beforehand (not re-derived here; the row has one refusal kind). (2) the effect has no guard against a second
  live commit ("it always moves", docstring `:2058`); only the offer filter stops it, so a hand-built or
  player-built repeat succeeds. Read, not run.
- **Architecture:** conforms. (2) belongs in the effect as a `NO_CHANGE`, `_eff_tie`'s own precedent (`:2112`).
- **Correction:** (2) as #772. (1) is #772's held change 12; nothing to add. Test first: a second commit to the
  same Proposition by hand emits `commitment.refused`.
- **Against #772:** agrees.
- **Confidence:** medium.

### covenant
- **Means:** draw up terms and offer them to another person; once accepted they bind both.
- **Time:** drawing up the paper is WRITTEN (one of five, no days), fixed. How it then reaches the other side is
  not this verb: handed over in person (`give`: a MEETING, or a treaty sitting of 3 days), carried by an envoy
  (an ORDER to someone under you, who spends the days), or sent as a letter (allowed for peace, ED-FA-0058).
  The other side's `commit` is a REPLY. So the three-day treaty in the model's start values has **no act to
  attach to**: no verb is "sit down and negotiate"; the row's `proceeds: negotiation, full` is a dice form, not
  a duration.
- **Wiring today:** offered on a `Proposition` to a seat-holder whose grant carries `issue`
  (`verb_table.yaml:389`) -> no occasion row -> task draw -> `effects_information.py:398` mints a dispensation
  held by the maker only -> `covenant.offered` -> the addressee can act only once he holds the paper (`give`),
  then forms `commit` on its terms -> `queries/world_q.py::covenant_in_force`. [run] 18 acts: 7 offered, 11 failed
  on the dice; none delivered that I observed (not traced).
- **Faults:** (1) the maker is not bound by his own offer (the effect opens no commit; `conspire` and `declare`
  do open the maker's, `:1980`, `:2027`). (2) in force on any live commit, however old (#770; `_covenant_strength`, not
  read here). (3) [run] 11 of 18 failed on the dice at merely writing terms down; whether that rate is wanted is not ruled.
- **Architecture:** conforms. (1) is one line in the effect, using `_commit_edge`.
- **Correction:** (1) and (2) as #772 changes 6 and 17. For time, the choice of letter or envoy is an act
  operand (`choice_sourced.covenant: [form]` already exists), read by the price owner. Test first: a covenant in
  force always has both parties holding its terms.
- **Against #772:** agrees; **adds** that the "treaty, 3 days" start value has no verb, so either `give` of a
  covenant paper is priced as a treaty sitting or the value is unused.
- **Confidence:** medium.

### oblige
- **Means:** as built, swear yourself into the service of an office. (The plain word means binding someone else.)
- **Time:** MEETING, fixed when self-started: you go to whoever holds the office, 1 day plus the road, their day
  too, and they may say no; one of five. When it answers a court's sentence or an offer of service, it is an
  ANSWER (no count). With nobody in the office there is nobody to meet.
- **Wiring today:** offered on an `Office` the actor's ledger names (`verb_table.yaml:1780`, `referent_named`)
  -> occasion `faction_seat` (`rosters.yaml:5678`) -> `loop/predicates.py:539 _req_oblige`: seat exists, its
  `binds` admits, not his own seat, no live oath, not banned -> contested draw -> `effects_governance.py:582`
  opens his `oblige` edge with a term -> `duty.taken` / `duty.probation` -> upkeep, obedience, the seat's
  establishment. [run] 36 acts: 3 sworn, 3 `duty.own_seat`, 30 `duty.refused`.
- **Faults:** (1) `_req_oblige` never asks that the office is held (`predicates.py:590-608`: five clauses, none
  on a holder). (2) **a lost draw and a refusal emit the same kind**, `duty.refused` (row: `Failure` and the
  `write`, `counterparty`, `sequence` clauses), so the 30 above cannot be split into "they said no" and "it
  could not be done". (3) no presence is asked.
- **Architecture:** (2) is against 04 §C.4's separation of refusal and lost draw; data fix on the row.
- **Correction:** a held-seat clause in `_req_oblige`; a distinct Failure kind (`duty.declined`); the screen word
  "pledge", no rename in code. Test first: a pledge to a vacant office is refused with its own kind.
- **Against #772:** agrees on (1) and the word; **adds (2)**.
- **Confidence:** high.

### retain
- **Means:** take someone into the service of your office, with their consent.
- **Time:** MEETING, fixed: the office-holder goes to the person (or receives them), 1 day plus the road, the
  person's day too, they may say no; one of five. An offer by letter would be WRITTEN with the oath as REPLY, but
  that needs the retained person to act, which this verb does not have (below).
- **Wiring today:** offered on a `Person` to a holder whose grant carries `confer` (`verb_table.yaml:2112`) ->
  no occasion row -> contested draw against the person's Will -> `effects_governance.py:633` opens an `oblige`
  edge **owned by the other person**, under the gate's `RETENTION` basis (`state/gate.py:1385`) ->
  `retain.accepted` -> same readers as `oblige`. [run] 0 acts (0 in #770).
- **Faults:** (1) no presence: the row asks only that the person exists and is an individual. (2) the person's
  consent is a throw of the asker's dice; they make no act and, if absent, are not told (#770; read).
  (3) no prompt.
- **Architecture:** conforms (the basis is Layer 1's own). The model's "they may say no" is met by the draw, as
  `interview`'s is.
- **Correction:** `with` on `to` with its own refusal kind; an occasion row for a held office with nobody sworn.
  **Not needed:** #772's "refuse a second oath to the same seat". The effect already declines it
  (`effects_governance.py:656-657`: a live `hold` or `oblige` on the seat returns `NO_CHANGE`).
- **Against #772:** **corrects it** on the second oath (already built); agrees on the rest.
- **Confidence:** high.

### conspire
- **Means:** draw someone into a secret plan against an office-holder.
- **Time:** MEETING, fixed: in person, 1 day plus the road, the invited person's day too; one of five. Not by
  letter: binding acts stay in person (A-21) and whispering is ruled out (ED-IN-0282), so bystanders may overhear.
- **Wiring today:** offered on a `Target` (`verb_table.yaml:2166`), regard sign -1 -> no occasion row ->
  requires target and invitee exist -> contested draw against the invitee ->
  `effects_information.py:1998`: with no plot held, mints the plot and the plotter's own commit (`plot.laid`),
  and the invitee is **not** joined (`:2027-2033`); with a plot held, opens the invitee's commit (`plot.joined`)
  -> a commit to an OUGHT is an ambition, so backers attend to the target. [run] 46 acts: 8 laid, 4 joined,
  34 `plot.refused`.
- **Faults:** (1) the first person won over is not in the plot [run: 8 laid against 4 joined]. (2) no presence
  of the invitee is asked. (3) a lost draw and every refusal share `plot.refused`. (4) the effect's declines
  (three distinct people, target holds a seat) run only on a winning band.
- **Architecture:** (3) as `oblige`. (1) is in the effect: open both commits in the first write; the invitee's
  edge needs the `RECRUITMENT` basis, which today requires the plotter to already hold the plot, so the write
  order inside one `Change` must satisfy the gate. **Check the gate before promising this as "S".**
- **Correction:** as #772, with that caveat. Test first: one successful first invitation leaves two commits.
- **Against #772:** agrees; **adds** the gate caveat and fault (3).
- **Confidence:** medium (the gate path for a same-write recruit was not run here; #772 reports a trial).

### forgive
- **Means:** let go of a wrong someone did you.
- **Time:** as built, a private change of heart: no days, no count, nobody else involved. Said to the person's
  face it would be a MEETING, but nothing in the code delivers it to them, so that mode does not exist.
- **Wiring today:** offered only on someone the actor holds a stance row against, or a known person he holds a
  wrong against (`rosters.yaml:3839 own_stance_declines`, `options.py:335-339`) -> no occasion row; regard sign 0
  -> task draw -> `loop/effects_combat.py:1308` scales his own rows against the person by the band's factor and
  appends a forgiveness mark -> `stance.moved` -> read by `deeds_judged`, `holds_dispute`, `reception`.
  [run] 0 acts (#770: 3 tries, none succeeded).
- **Faults:** (1) nothing prompts it; "amends" has no carrier. (2) #772 says the difficulty reads remembered
  deeds only (`seam/wrappers/sigma.py:1661 _grievance_of` sums `deeds_judged`); confirmed by reading: no
  `held_against` term there, while the offer and the effect both accept a stance row.
- **Architecture:** conforms; (2) is one reader.
- **Correction:** as #772. Test first: a large stance-only grudge is harder to drop than a small one.
- **Against #772:** agrees (its "with nothing to forgive it rolls and fails" is a hand-built case; in play the
  offer filter prevents it).
- **Confidence:** medium.

## Threadwork (held by Jordan; described only, no correction proposed)

### tie
- **Means:** form a one-sided bond with a person who is with you, which makes you trust their word more.
- **Time (as it would fall):** MEETING. Presence is already required.
- **Wiring today:** `verb_table.yaml:3071`; requires `with`, `known`, not already tied; contested;
  `effects_information.py:2094` opens the actor's own `tie` edge; `bond.formed`. [run] 16 acts: 12 `tie.refused`,
  4 lost on the dice, **none formed**.
- **Against #772:** agrees. **Confidence:** high.

### knot
- **Means:** a mutual bond (the other half of the original `tie / knot` row).
- **Time:** not classifiable; it has no effect.
- **Wiring today:** `verb_table.yaml:3131`; declared `writes: [Tenure.since]` with no effect registered, listed
  under `rosters.yaml bookkeeping_verbs` as declined; [run] `resolvable_verbs()` excludes it, so it is never
  offered in play. #770 says a hand-built one raises; not run here.
- **Against #772:** agrees. **Confidence:** high.

### thread_read
- **Means:** sense what was done at a place through the Thread.
- **Time (as it would fall):** OWN WORK at a place, as `examine`.
- **Wiring today:** `verb_table.yaml:3013`; in `Fixtures.withheld_verbs` (`data/fixtures.py:1476`) [run:
  confirmed], so nobody forms it; requires Thread Sensitivity >= 30.
- **Against #772:** agrees. **Confidence:** high.

---

## (A) Faults shared by several verbs, each with its one owner

| # | fault | verbs here | one owner |
|---|---|---|---|
| A1 | Presence is a yes/no precondition; nobody can go to the person or place, so most in-person tries are refused [run: `interview` 52 of 62, `tie` 12 of 16] | interview, tell, lie, tie, examine, research, surveil | the journey: `rosters.yaml: journey_verbs` + `decision/choose.py::pack_scenes`' `priced()` (`:1308`) + `Scene.cost`. It exists and ships off (`route_pricing`). The time model replaces the refusal with road days |
| A2 | Answering costs the same as starting; "what comes to you does not count" has no expression | tell, lie, commit, oblige, seize | `state/carriers.py::Scene.cost` (`:743`), the one price owner (04 §B.9, line 449). It can read `Scene.occasion.source` (`asked`) and the held-writ stamp without new state |
| A3 | No time class in data at all | all 23 | one column on the `verb_table.yaml` row (section B) |
| A4 | A lost draw and a refusal emit one event kind | oblige (`duty.refused`), conspire (`plot.refused`); also `give` in another group [run: a scan of the table found exactly these three] | the row (data): a distinct Failure kind |
| A5 | A check that lives in the effect runs only on a winning band, so an impossible act that loses the draw reads as a dice loss | seize, conspire, retain, forgive | `loop/resolve.py::_fold`, one rule (#772 change 4). Not a per-verb predicate |
| A6 | A bond or taking lands on someone who is not there | retain, conspire, seize, covenant (in force), oblige (no holder) | each row's `requires_typed` (`with`, an existing relation); `_req_oblige` for the vacant office |
| A7 | No prompt: of these 23 only the five inquiries (`lead`) and `oblige` (`faction_seat`) appear in `rosters.yaml: occasion_answers` (`:5678`); the other 17 have no prompt row (what then scores them was not traced) | 17 verbs | `occasion_answers` rows + stamps in `queries/world_q.py::questions_for` |
| A8 | What is picked to say or write is mostly empty (#770; not recounted) | utter, tell, lie, create_record | `queries/person_q.py::said_of` / `lie_said_of` |

## (B) What the time model cannot express for these verbs, and what the code would need

1. **The class is fixed by the verb for only about half.** Fixed: examine, reconstruct, survey, conceal,
   destroy_record (own work); surveil (long work); interview, retain, conspire, tie (meeting); create_record,
   forge, covenant (written). **Not** fixed: tell, lie, utter, commit, oblige, seize, research. For those the
   class comes from one of four facts the verb does not carry: what prompted it (an answer or reply), the declared
   mode (in person, letter, envoy), whether the other party is already where you are (in passing or a visit), and
   whether an order from above caused it.
2. **So a list of verb names is the wrong shape.** `rosters.yaml: management_orders` (`:1887`) is such a list. By
   R13 an order is defined by its recipient (someone under you), not by its verb; none of my 23 belongs in it.
   `journey_verbs` is the same shape and is right only because a journey is fixed by its verb.
3. **One data home.** A `time:` column on the verb row with a closed vocabulary (the class the act takes *when
   started by its actor*), validated at load like every other column (04 §B.13 item 10). The day lengths stay in
   `Fixtures` beside `extended_scene_cost`. Everything else is derived by the one price owner from what a Scene
   and its acts already carry: `Scene.occasion` (answer, reply), the act's payload (mode, through the existing
   `choice_sourced` mechanism that `covenant.form` already uses; the leg, `carriers.LEG`), and the counterparty's
   place. No second owner, no per-verb branch.
4. **`Scene.cost` returns one number; the model has three ledgers** (ninety days, five meetings or fights, five
   written pieces). The price owner must return all three, and `decision/budget.py::budget` must bound each.
   04 §B.9 (line 449, "summed `Scene.cost` <= `budget`") and Part D row 51 are written for one number: Layer-1
   amendments, which R14 approved in principle.
5. **A scene mixes classes.** `interactions_per_scene` is 3 and [run] most acts sit in three-act scenes, so one
   scene can hold a questioning, a forged paper and a change of heart. Either a scene is packed from one class
   (the packer already isolates management orders this way, `decision/choose.py:1364-1379`) or the price is
   summed per act. The first is the smaller change.
6. **Nothing holds a person.** Long work (`surveil`) needs "busy at this place until day N". No carrier says so;
   `Person.travel_leg` (read by `budget.py:54`) is the nearest precedent for an occupied person. Without it a
   watcher watches and acts elsewhere, as today.
7. **The other person's day.** A meeting takes a day from whoever is met. Nothing debits the counterparty. Since
   the budget is a Query (Part D row 51), this can be derived from the act store (scenes in which the person is
   the row's `counterparty`) and needs no new state; it does need the fold order to respect it.
8. **A refusal that costs nothing.** "They may say no, which costs you no count" contradicts Part D row 51 (a
   refused Scene counts). Already listed as owed in `time_part9.md` §5.
9. **Speech has no bound.** `utter`, and `tell`/`lie` between people already together, take no days and no count.
   The model limits requests ("answered once until something changes") but not statements. See question 1.
10. **Papers that go nowhere.** "Writing takes days to arrive" assumes a destination. `forge`, a kept account and
    `survey`'s sheet have none. Taken here: a paper counts when written (R2 says "start"), except `conceal`'s
    cover and `survey`'s sheet, which are own work. This is a call, recorded so it can be overruled.
11. **The treaty of three days has no verb.** See `covenant`.
12. **Instant acts.** `destroy_record` and `forgive` take no time; the model has no class for that. Own work at
    0 days is the plain reading.

## (C) Questions only Jordan can answer

Each survived the five tests: no later ruling, live subject, the design documents and precedents are silent or
split, and the code is workable either way.

1. **When you talk to someone who is already where you are, does that use up one of your five meetings?**
   *If yes:* news moves slowly; everyone chooses between talking and doing; a court or town is quiet.
   *If no:* word spreads through a place within days and only journeys limit it; we then need another brake so
   people do not chatter without end. *Recommendation:* no. Free, but the same thing is said to the same person
   only once, and going somewhere to say it is a meeting.
2. **When an order reaches someone and they carry it out, does that use up one of their own five?**
   *If yes:* a ruler who gives many orders leaves officers no room for their own business, and heavy orders get
   refused more (which you ruled should weigh). *If no:* officers are limited only by days, and a ruler can keep
   them busy all season at no cost to their own plans beyond time. *Recommendation:* no count, days only; the
   days are already the weight.
3. **To read a paper someone else is holding, do you need their leave?**
   *If yes:* evidence in private hands is reached only by asking, by a warrant or by taking it, and reading
   becomes a meeting. *If no (today):* being in the same place is enough, which makes forgeries and hidden
   papers easy to check. *Recommendation:* leave needed for a private person's papers, not for an archive; but
   this is new building, so only if the paper chain is wanted in the first plan.

## (D) What I did not verify

- **Ran:** one seed (0), two seasons, the built realm of 100, through `boot.realm.build_realm` and
  `harness.probes.chooser`; counts per verb, event kinds per act, scene costs; a scan of the verb table for
  shared failure/refusal kinds. Nothing else was executed. No test file was run.
- **Read only, not run:** the `examine` overshoot (`drifted`); the watch channel's extra difficulty; why
  `reconstruct` never forms; the uncaught lie; the second `commit` by hand; the vacant-office pledge; `seize`
  reading "resisted"; `forgive`'s difficulty; `covenant_in_force` on an old commit (`_covenant_strength` not
  opened beyond its docstring); the gate path for a same-write plot recruit.
- **Not checked at all:** #772's claim that `tell`'s row skill and its roll disagree; whether a hand-built
  `knot` raises; which verbs consume a survey sheet through `record_sourced_operands`; PR #770's and #772's figures wherever I quote them; what each of
  the 52 refused interviews was refused for (the row has one kind for every clause).
- **Not opened:** `01_AXIOMS.md` and `holonic_ARCHITECTURE.md`. From 04 I opened §B.9 (line 449) and Part D rows
  1, 5, 17, 21, 27, 41, 45, 51, 52; §C.4 and §C.6 are cited from #772's part 1 and from code comments.
- **The time classes are my reading** of the rulings in the brief and `time_part9.md` §2. None was tried; the
  days model has no code.
- Delivery of papers (`give`, `carry`, `dispatch`) belongs to another group and was not examined, though
  `create_record` and `covenant` depend on it.
