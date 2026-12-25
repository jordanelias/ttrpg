# The shared changes

## Status: PROPOSED. Input to the next plan; nothing here is built.

Each change below serves several verbs and has one owner. The verb parts (`05` to `07`) refer to them by number and
do not repeat them. Paths are under `engine/season/`. "04" is
`architecture/meta/04_CODE_ARCHITECTURE.md`.

**Every change is designed, not run**, unless its entry says otherwise. The test files named exist; the cases
described do not. Each case is written first and must fail on today's code. All sit in the season-loop lane. Size: S = a row or a few lines; M = one
function and its test; L = several owners. "The fold" is the step that carries out acts
(`loop/resolve.py`).

| # | change | kind | size | must land after |
|---|---|---|---|---|
| 1 | Stop approaching someone already found absent | reason | S | |
| 2 | Someone an act is done to does not roll to notice it | correction | S | |
| 3 | A warrant or a charge reaches the person it names | correction | S | |
| 4 | An impossible act is refused, not "failed" | correction | M, then S a row | |
| 5 | Four false successes, and speeches that say nothing | correction | S each | |
| 6 | No bond on someone who was not there or came earlier | correction | S to M | 1 for its three rows |
| 7 | Tell a warrant from an errand | correction | M | 3 |
| 8 | A waiting case, a missing council vote, a person on trial | reason | M | 3; the `open_case` charge repair (`05_court_custody_seats.md`) |
| 9 | A refusal is remembered into the next season | reason | M | 4, and read alone |
| 10 | Liking counts only where it is a reason | reason | S | |
| 11 | Being asked is a reason to answer | reason | M | |
| 12 | Joining a faction starts with asking | reason | **held: half designed** | a design for the admitting side |
| 13 | An ignored order counts | correction | M | 3 |
| 14 | Who answers an order, and how they feel about the seat that sent it | reason | M | |
| 15 | Defiance is a reason to dismiss | reason | S | 13; the `revoke` repair (`05_court_custody_seats.md`) |
| 16 | The remaining prompt rows | reason | S each | a producer for most |
| 17 | Peace by letter or by envoy | reason | M | 3, 6 |
| 18 | A letter can be read on the way | reason | M | 17 |
| 19 | Armies at the start of a world | correction, then content | M | |
| 20 | Count people, not heads; fronts and sieges | correction | M | |
| 21 | The homeless can leave; common people move for a reason | correction (a, b); reason (c) | S and M | (c): ruled, `ED-SE-0076` (PR #773) |
| 22 | Only a head declares war | correction | M | read the war and peace changes first, or on worlds set up at war |
| 23 | The court's sentence follows from the charge | reason | M | 8 |

**Kind.** A *correction* removes something false or impossible and holds under any design of time or content. A
*reason* changes what people choose; its effect is read against chance (`03_order.md`) and read again when the
days-based season is built.

**What counts as evidence.** The test named under each change is hand-built. It can show the mechanism is wrong. It
cannot show a requirement moved: R-05.b counts only acts the people in a played world chose for themselves
(`engine/season/requirements.yaml`). The season lines under "Shows it failed" are read as present or absent against
the range of redraws; nothing here can measure a rate.

---

### 1. Stop approaching someone already found absent
- **Owner:** `decision/options.py::opening_set`; `queries/person_q.py::present_persons`.
- **Today:** a person known and believed elsewhere is skipped. A person only heard of is let through on purpose, and
  an `absent` claim about them is never read. They are approached and refused again and again.
- **Change:** one reader in `person_q`, used by both functions, giving the people this person's own newest claim says are
  absent. The claim stops counting once the person has travelled since, because it names no place. Someone never
  sighted can still be tried once: 04 §C.3 forbids an act only on a claim that contradicts it.
- **Test first:** `tests/test_vm_s1_a_formation.py`: with a fresh `absent` claim about a person only heard of, no
  `interview` forms; after a journey, one forms.
- **Shows it failed:** refusals for an absent person do not fall below the range of redraws.
- **Evidence:** a wider version of this was tried in an earlier part of this work: refusals over two seasons fell
  from 261, 208 and 199 to 181, 149 and 163. That version also skipped people never sighted, which 04 §C.3 does not
  allow, so expect less.

### 2. Someone an act is done to does not roll to notice it
- **Owner:** `epistemic.py::notice`.
- **Today:** it excuses from the notice draw only the doer, the named counterparty and ids listed as changed. A change
  to a seat or to custody lists the edge's id, so the dismissed officer, the freed prisoner and the holder a paper was taken
  from must each happen to notice.
- **Change:** also excuse anyone `epistemic.py::_public_edge_ends` returns for a changed edge. It already
  returns both ends for a seat, custody, an imposed bond and an obedience. `dispatch` changes a paper, not an
  edge, so it also takes `counterparty: subject` in its row.
- **Limits:** it removes a draw for people some channel already reached; **it reaches nobody new.** A dismissed officer in
  another town learns only when word reaches that town. It does not cover
  the residents of a razed town, whose `contain` edges stay private on purpose. `pardon` and `seize` need no edit of their own.
- **Test first:** `tests/test_notice_draw.py`: a dismissed officer gets no draw, where today they get a band.
- **Shows it failed:** in a season run, anyone dismissed, freed or robbed holds no claim of it.

### 3. A warrant or a charge reaches the person it names
- **Owner:** `rosters.yaml: read_to_addressee`, and `data/rosters.py::check_record_verb_rosters`.
- **Today:** delivery is listed by kind of paper and by verb, but the loader refuses any kind that also appears in
  `proclaimed`. Orders are proclaimed, so no order-like paper can be delivered privately.
- **Change:** the loader compares (kind, verb) pairs. Then one row: `dispensation: [warrant, open_case]`.
- **Say plainly:** a warrant's act is public, so those present notice that one was issued. Its text goes to the officer
  alone. A warrant delivered this way is not an order one can obey or defy, because those are recognized by the proclaimed verbs.
- **Test first:** `tests/test_fa_decree_binds.py`: an officer across the realm holds the warrant's text.
- **Shows it failed:** the accused holds the warrant's text too.

### 4. An impossible act is refused, not "failed"
- **Owner:** `loop/resolve.py::_fold`. For a few rows also the typed cell (`verb_table.yaml: requires_typed`), the
  grammar (`data/requires.py`) and its answers (`queries/world_q.py::WorldReader`).
- **Today:** the order is check, dice, effect. When the dice win and the effect finds nothing it can do, the fold
  already refuses the act under the row's write clause. When the dice lose, the effect is never asked, and the act is
  reported as a loss ("resisted", "the men shirked"). So an impossible act is refused on a good roll and "fails" on a
  bad one, and nothing stops a retry.
- **Change, in two steps.**
  1. **One rule in the fold.** On a lost roll, ask the effect what it would have done on a winning one. If it would
     have declined, emit the write clause's refusal, as a won roll does today. One edit, at the owner that already
     makes this judgment; it covers every verb resolved in the fold. The dice are still thrown, so no other draw moves.
  2. **A typed relation only where step 1 cannot serve,** each with its own refusal event:
     - the act goes to a fight before the fold, and a fight cannot be undone: `capture` (a seat able to hold the
       prisoner), and `arrest` where it is resisted;
     - the person stood beside the thing and should not try again: an empty store (`tend`, `requisition`), a building
       too ruined to work on. These leave the person with a belief (`01_architecture.md` §2).
     Reuse relations that exist first (`with`, `present_at`, `purview`, `held_by`). `forgive` has no check of any kind
     today and needs its first cell.
- **Why not a typed relation for every row,** as an earlier draft proposed: about ten new relations, each written
  again in the Godot port, to say what the effect already knows. Most would be facts the person cannot learn, so the
  person would decline no sooner than under step 1.
- **Not in** `loop/predicates.py`. That file answers only for verbs with no typed cell; `arrest`, `capture` and
  `seize` have one, so a check added there would never be asked.
- **Checked:** none of the 65 effect functions writes to the world outside its deferred write [run: a scan of their
  source; the helpers they call were not traced]. **Not run:** the rule itself.
- **Test first:** `tests/test_in12_seize.py`: an unlawful seizure on a seed whose dice lose is refused, not failed. Then one
  case that computes every effect without performing it and finds the world's hash unchanged, which is what step 1
  relies on.
- **Shows it failed:** any event of the `.failed` sort whose effect would have declined at Success.

### 5. Four false successes, and speeches that say nothing
04 PART D row 5: no success event for a write that did not happen. Four are a few lines each in their effect.

| verb | today | change |
|---|---|---|
| `succeed` | a half-won claim holds the throne for a term and also gives up the heir's title for good | keep the title when the win is provisional |
| `discharge_troops` | a named number is discharged in full on a half success | scale it, as the unnamed form does |
| `requisition` | a half success on one measure takes nothing and reports a levy | round up; `loop/effects_shared.py::_scaled` already offers it |
| `create_record` | every written account also reports an army roll taken up, and the writer believes it | earn only the account's own event |

**`speak` is different.** Every speech people make today cites nothing, writes nothing and announces that the matter
advanced (the effect's own note says so). Renaming the announcement would leave a scene that changes nothing, which
your standing rule forbids (A-81; R-05.c). The repair is upstream: a speech is formed only where the speaker has
something to cite. What may be cited is already worked out before the dice (`queries/world_q.py::filings`); stamp it
on the question so `decision/options.py::opening_set` can leave an empty speech out. M. Not traced further.

- **Test first:** one per row, band by band. `tests/test_u7_remit.py` for the levy; for `succeed`, run the gate too,
  since nobody has tried whether it admits a kept title.
- **Shows it failed:** any success event in a season log with no change behind it.

### 6. No bond on someone who was not there or came earlier
- **Owners:** `queries/world_q.py::_covenant_strength`; the rows of `conspire`, `retain`, `arrest`.
- **Today:** a covenant is in force when both parties hold any live `commit` to its terms, even one made long before
  it was offered. `retain` can swear in someone who is in another province and never hears of it.
- **Change:** a party other than the maker counts only if their `commit` is no older than the paper. The three
  rows gain the `with` relation, each with its own refusal event.
- **Watch:** a party already committed to the same terms can never satisfy this without a new act. For a peace, that act is
  `release` of the war (change 17), so the peace route must be tested separately.
- **Test first:** `tests/test_instruments.py`: an older commitment gives no force; a later one does.
- **Shows it failed:** a run that had covenants in force now has none.

### 7. Tell a warrant from an errand
- **Owner:** `rosters.yaml: warrant_sourced`, and one new helper read everywhere the question is asked.
- **Today:** any order that names a person licenses arresting them, so sending an officer on an errand is a warrant
  against that officer.
- **Change:** `warrant` marks the paper it writes with one optional key; the roster row says which mark counts. Readers to
  change, five in all: `queries/world_q.py::warrants_for`, `queries/world_q.py::warrants_heard`,
  `queries/world_q.py::papers_warranted`, the `warranted` narrowing in `decision/options.py::opening_set`, and
  `decision/options.py::_WARRANT_KINDS`.
- **Not taken:** reading which act made the paper. That scans the log, and `decision/` may not import it.
- **Test first:** `tests/test_proceedings_residue.py`: an errand paper licenses no arrest.
- **Shows it failed:** an arrest that cites an `issue` or `dispatch` paper.

### 8. A waiting case, a missing council vote, a person on trial
- **Owner:** `rosters.yaml: occasion_answers`; `queries/world_q.py::matters_awaiting`, `queries/world_q.py::rungs_lacking`,
  `queries/world_q.py::larders_to_requisition`.
- **Today:** a judge with a waiting case is given no reason to call a sitting. The prompt for it also mixes in places
  where a levy was once refused for want of a council's vote.
- **Change,** landed together:
  1. `matters_awaiting` returns persons' cases only, for a seat on that bench or above it. Council votes get their own term.
  2. Two rows, `matter` and `council`, both answered by `convene`, both limiting it to the places named. The limit works
     only if every row for a verb has it, and then the names are joined; one row alone would stop councils being called.
  3. `rungs_lacking` reads the votes a seat needs and lacks from its own papers. Today a lord learns that a vote is
     needed by being refused a levy, so the next step would silence it.
  4. A levy is not offered without the vote.
  5. The news that a sitting opens reaches the realm, as the news of docketing already does.
  6. One row, `party`, answered by `determine`, stamped only where that judge can rule on that person.
- **Evidence:** a trial of steps 2, 5 and 6 without the corrections called 2, 1 and 2 sittings in three
  worlds against none before; one judge chose to rule and was refused, because the accused had left. It also had a guild
  leader call a sitting without a place on any bench, which step 1 stops.
- **Test first:** `tests/test_authority_occasions.py`: the seat over a waiting case scores `convene`; a seat with
  neither case nor missing vote is not offered it.
- **Shows it failed:** councils no longer called, or sittings called at a bench with no case.

### 9. A refusal is remembered into the next season
- **Owner:** `loop/deliberate.py::_closed_by_refusal`; `queries/person_q.py::refused_before`.
- **Today:** the bar on repeating a refused act is wiped each season. Most repeats follow a refusal that gave no reason.
- **Change:** read the bar from the person's own refusal claim, until news of the target or until the claim fades.
- **Accept and state:** the claim does not record through which office the act was tried, so a refusal in one office also
  stops trying through another. Recording the office would change what WITNESS deposits, for a rare case.
- **After change 4, and alone.** Change 4 turns many losses into refusals, most with no reason the person can learn. This
  change then holds each for longer. Together they could quiet the world more than either shows alone.
- **Evidence:** keeping the present table across the year cut migration refusals from 86 to 55 and 81 to 65 on two seeds,
  against 74 to 89 by chance. The version proposed here was not run.
- **Test first:** `tests/test_vm_s1_c_persuasion.py`: refused in one season, not offered in the next; offered again after news of the place.
- **Shows it failed:** someone hears a gate has opened and still does not try.

### 10. Liking counts only where it is a reason
- **Owner:** `decision/choose.py::_stance_arm`; `verb_table.yaml: regard_sign`.
- **Today:** proud people score acts on themselves so highly that nothing else competes: in one world the king had a waiting case and
  trained instead. People `survey` whom they like and hide "about" a friend.
- **Change:** an act on oneself scores no regard, except on one's own wound or when one is on trial. `conceal` and
  `survey` take a sign of 0, as `forgive` does. The self-regard edit reverses a note in the code (CP-T05-02) for
  which no ruling was found.
- **Test first:** `tests/test_vm_s1_d_grievance.py`: a healthy person's regard for themselves adds nothing; a wounded one still
  tends the wound.
- **Shows it failed:** wounded people stop tending themselves, or the accused stop speaking.

### 11. Being asked is a reason to answer
- **Owner:** `queries/world_q.py::questions_for`, `queries/world_q.py::attention_key`; one row in `occasion_answers`.
- **Today:** a question put to someone is considered in its turn and gives no reason to reply.
- **Change:** it ranks just below a sitting one must judge, and answering is `tell` or `lie`. It ends when the person holds a claim of
  their own answer. Silence stays possible.
- **Test first:** `tests/test_vm_s1_a_formation.py`: a person asked last lap ranks `tell` to the asker in their first three.
- **Shows it failed:** people asked still answer no more often than people not asked.

### 12. Joining a faction starts with asking
- **Owner:** `decision/options.py::opening_set`, reading the person's own claim that they were admitted.
- **Today:** 45 of 50 oaths of membership were refused, because the faction had never admitted the person, and the person
  cannot know that beforehand.
- **Half a design.** The joiner's half is clear: without a claim of admission, offer a `petition` to someone who can
  admit, in place of `commit`. The other half is missing. Admission is a statement about the joiner that a member with
  the right to admit then commits to (`queries/world_q.py::admission_stands`): two acts, and nothing prompts either. A
  petition in hand is answered today by `transfer` or `open_case`, neither of which admits anyone.
- **Held** until the admitting side is designed: what prompts it, and whether admitting stays two acts. Landing the
  joiner's half alone would end joining.
- **Shows it failed** (when built): fewer people join factions than before.

### 13. An ignored order counts
- **Owner:** `loop/witness.py`, beside the block for ignored petitions (`queries/world_q.py::petition_ignored_by`).
- **Today:** silence costs nothing, so defiance is only a worse silence.
- **Change:** when an order's last stage falls due unanswered, and its text had reached the addressee, WITNESS leaves the
  person who gave it with a claim that it was withheld. `queries/person_q.py::suspicions` already counts such claims up and works
  them off with obedience (ED-IN-0047), and needs no edit. Counting silence there as well would count it twice.
- **It stays private.** It is a claim, not a public event: the issuer learns, the neighbours do not.
- **A call, not a ruling:** silence then weighs the same as open refusal in the count. The paper's own last stage is the
  deadline, so an order that arrives late in a season is not overdue until that stage falls due.
- **Test first:** `tests/test_vm_s1_b_documents.py`: an order never delivered leaves nothing; one delivered and ignored counts once.
- **Shows it failed:** anyone is dismissed for an order they never heard.

### 14. Who answers an order, and how they feel about the seat that sent it
- **Owner:** the typed cells of `comply`, `evade / defy` and `construe`; `decision/choose.py::stance_referent`.
- **Today:** anyone who heard an order can answer it, its author included. Regard toward the author plays no part.
- **Change:** (a) one relation, "addressed to you and unanswered", on all three rows. (b) `world_q` stamps the **seat**
  that issued the order on the question (`queries/world_q.py::issuing_seat` exists). `stance_referent` already regards an
  office through whoever the person's own ledger names as its holder; the same path then gives regard toward the lord
  as the addressee believes them to be. A wrong belief about who holds the seat stays wrong, which is right. (c) the
  sign of `evade / defy` goes from +1 to −1, or liking the lord would make defiance likelier. `comply` stays +1;
  `construe` is −1 today and is left.
- **Open:** whether the addressee can know which seat sent the order was not traced. An order comes from above in a
  chain the addressee is sworn into (A-22), so it should; if the text does not carry it, the text must.
- **Ruled:** ED-FA-0059, ratified on PR #773.
- **Test first:** `tests/test_fa_decree_binds.py`: the same order from someone liked and from someone hated ranks the two
  answers in opposite order.
- **Shows it failed:** defiance disappears. An earlier edit of this kind gave 0 defiances in 40 (quoted from the ruling, not re-run).

### 15. Defiance is a reason to dismiss
- **Owner:** `rosters.yaml: occasion_answers`, one row: `recall`, answered by `revoke`.
- **Today:** the prompt exists and has no row. It names an officer after three known refusals (`Fixtures`, `recall_suspicion`);
  the most seen in play was two.
- **Change:** the row only, at the common worth. **Keep three.** One would leave nothing to build up, which ED-IN-0047 asks for,
  and changing the number refuses every old save. Silence now counts, so three becomes reachable.
- **Not new, and a regression.** The row was a plan call, D-38, which `workplans/valoria_workplan_v16.md` lists as carried and
  open to your overrule; it is not in the roster. The same plan's search found `revoke` went from 4 tries to none at
  PR #704, which narrowed when it is offered. You ruled that a regression to repair (ED-IN-0515). Read that merge before
  building: the cheapest repair may be there.
- **First:** the `revoke` repair in `05_court_custody_seats.md`. Without it, each prompted dismissal tells everyone the
  dismisser's own seat is empty.
- **Test first:** `tests/test_authority_occasions.py`: after three seasons of ignored orders, `revoke` of that officer is
  in the issuer's first three.
- **Shows it failed:** still never tried. Then H-1222 stays open; do not lower the bar to hide it.

### 16. The remaining prompt rows
One row lands at a time, because rows compete and a joint run hides which displaced which. A row whose worth is already
paid by liking or disliking is not allowed (the roster's own rule D-8), and a prompt must come from what the person knows
(D-6).

| order | situation | answered by | waits for |
|---|---|---|---|
| 1 | a ruined building known here (`fabric`) | `restore` | nothing. **Shown to work** (see `04_choice.md` §2). A row `crossed → restore` already exists; say in the commit why two are needed, or widen the one |
| 2 | being asked | `tell`, `lie` | change 11 |
| 3 | an order (`writ`) | add `construe` | change 14 |
| 4 | a conclusion within reach | `reconstruct` | a producer |
| 5 | a seat with nobody sworn to it | `retain` | a producer; change 6 |
| 6 | an army's paper in hand (`record`) | the six army orders | change 19; **and the days-based season.** Orders to people under you are free there, and you ruled that "assign this" and "raise army" cost no scene (A-104). If they stop competing for a scene, this row may not be needed |
| 7 | a warranted paper heard of | `seize` | change 7 |
| 8 | a prisoner held (`detainee`) | `interrogate` | prisoners existing at all |
| 9 | away from home with no order pending (`home_away`) | `move` | a lighter weight than the common one |
| 10 | a front known | `marshal`, `surrender` | change 20 |
| later | amends made | `forgive` | a list of what counts as amends; not designed |

- **Test first,** per row: `tests/test_authority_occasions.py`: the person in the situation ranks the verb in their first three; the same person
  without it does not.
- **Shows it failed:** the verb stays unchosen where the situation is stamped, or displaces an act that had a reason.

### 17. Peace by letter or by envoy
- **Owner:** `instruments.yaml` (a `peace` form); `rosters.yaml: read_to_addressee`; `queries/world_q.py::side_in`; one occasion row for
  `release`.
- **Today:** a covenant stays in its maker's hands and reaches the other side only if carried by `give`. No form is a peace.
- **Change:** (a) a `peace` form made by `covenant`. (b) The act states letter or envoy, through the existing list of declared
  choices (`rosters.yaml: choice_sourced`). The maker chooses; distance does not decide. (c) A letter is delivered as in change 3,
  for the peace form only: homage, tribute and the rest still travel by hand. (d) An offer *heard* is a reason to `release` one's side of
  the war.
- **How a war ends:** as now, when every head still committed to it has released it.
- **An exception to an earlier ruling, stated:** A-21 keeps covenants in person. ED-FA-0058 is later and allows a letter,
  for peace. Only the `peace` form travels by letter; every other covenant stays in person, so A-21 holds for them.
- **Already true:** a letter written in one lap is read in the next, within the season. No same-season change is needed.
- **Test first:** `tests/test_instruments.py`: a distant enemy holds the peace terms after a letter; a letter of homage does not travel.
- **Shows it failed:** letters arrive and no war ever ends. An earlier trial ranked `release` about 1,560th, so
  the row matters more than the letter.

### 18. A letter can be read on the way
- **Owner:** the delivery step in `loop/witness.py`.
- **Change:** where the road crosses land held by an enemy of the sender, one draw decides **who learns the text**: the
  addressee, or the holder of that land. The paper does not move, so the interceptor can use and pass on what they read but
  cannot forge from it. The draw sits beside `epistemic.py::notice`, which already draws at this step and writes no state.
- **Not taken:** the paper itself being stolen. No gate rule lets a stranger take one at a distance, so that would need a
  Layer-1 amendment.
- **Cost:** one fixture for the chance, which refuses old saves; land it with change 19's.
- **Test first:** `tests/test_instruments.py`: on a seed that intercepts, the enemy holds the terms and the addressee holds nothing.
- **Shows it failed:** a letter that crosses no enemy land is ever intercepted, or one crossing it never is over many seeds.

### 19. Armies at the start of a world
- **Owner:** `boot/realm.py`.
- **Today:** worlds do start with armies, 2, 1 and 3 of them on seeds 0, 1 and 2 [run], where four factions could have one.
  They are installed by a module under `harness/`, which 04 PART D row 53 forbids a started game to import.
- **Change:** move the installer into `boot/`, first and alone. Then give each faction able to raise an army one, with units
  no larger than the army module accepts, asked through the module (`queries/world_q.py::ARMY`).
- **Test first:** `tests/test_b23_land.py`: no unit exceeds the module's ceiling on ten seeds. For the move, the test exists
  and fails today: `engine/season/tests/test_boot_module.py` reports that starting a game loads `harness/army_presets` [run]. No new
  test is needed; that one turns green.
- **Shows it failed:** a march raising an error, or an attack won less often *with* an army than without on the same ground.

### 20. Count people, not heads; fronts and sieges
- **Owner:** `queries/world_q.py::occupying_faction`; `queries/world_q.py::fronts_known`; `rosters.yaml: march_postures`.
- **Today:** an occupied town compares list lengths, so a population of thousands counts as one. A front known by name can be
  replaced by a later claim that names no attacker. A march can only storm, so there is nothing to surrender to.
- **Change:** compare the weights of the people; keep the newest claim that names an attacker; allow a siege posture.
- **Test first:** `tests/test_march.py`: three soldiers do not outnumber a cohort of hundreds; a front survives an unnamed later claim;
  a besieged seat can surrender without an error.
- **Shows it failed:** `marshal` and `surrender` still never offered in a world at war.

### 21. The homeless can leave; common people move for a reason
- **Owner:** `queries/world_q.py::WorldReader`; `epistemic.py::_ch_witness_key`; then a new term `uprooted` and its row.
- **Today:** when a town is razed its people are left with no location, and every attempt to leave is refused for
  want of a path. They also learn nothing of the razing: having no location, they stand nowhere the news can reach, and only the razer
  hears (recorded in `tests/test_in12_raze.py`). Elsewhere, common people migrate often with no stated need.
- **Change:** (a) a person with no location may set out for any place. (b) a person whose own location an event
  closed is a witness of that event. (c) `uprooted` is stamped on those hungry, homeless or in danger, and answered by `migrate`,
  which is then offered only to them.
- **Evidence** for (a) [run, one hand-built razing]: refused 8 of 8 today; with the edit refused 0 of 8.
- **Order:** (a) and (b) at any time. (c) last and alone, since it removes most of a quarter of all acts. Ruled by you on 24 December (`ED-SE-0076`, PR #773).
- **Test first:** `tests/test_in12_raze.py`: a razed resident's migration is drawn, not refused, and they hold a claim of the
  razing. The pinned test for H-228 stays true, because they are still left with no location.
- **Shows it failed:** hungry towns that never empty.

### 22. Only a head declares war
- **Owner:** `loop/effects_information.py::_eff_declare` and the three prompts for it (`queries/world_q.py::war_targets`,
  `queries/world_q.py::grievance_creeds`, `queries/world_q.py::claim_creeds`), all asking one new predicate beside
  `state/gate.py::may_wage`.
- **Standing:** a recommendation of the v16 plan, approved on 16 December; its row was left deferred. Your ruling of 24
  December on pardon, surrender and inheritance says nothing on who may declare. Four of the five wars in the saved runs
  were declared by others.
- **Change:** the declarer must hold the faction's head seat, in a faction where some seat can wage war.
  `queries/world_q.py::head` would prefer a graded `commit` over the seat if one existed; the seat must win. `may_wage` is
  unchanged, because it also decides who keeps a war alive.
- **What it does to each faction** [run, seeds 0 to 2]:

| faction | can its head declare? |
|---|---|
| Hafenmark, Löwenritter, Valorsmark, Varfell | yes |
| Church | yes under the rule above: the Confessor's seat cannot send troops, two other Church seats can. Requiring the head's own seat to wage would need a grant in `offices.yaml` or leave the Church unable to declare (a call; `00_head.md`) |
| Altonia | no head seat, so no. This agrees with the ruling that foreign powers use envoys and trade |
| Guilds, Schoenland, Restoration | cannot wage war today either |

- **Test first:** `tests/test_cp_t09_declare.py`: a jarl is refused, a duke is not, the Confessor is not.
- **Shows it failed:** any war declared by someone who holds no head seat.

### 23. The court's sentence follows from the charge
- **Owner:** `loop/effects_information.py::_eff_open_case` and `loop/matter.py::dock_petitions`, which put a form of hearing on the case.
- **Today:** no computed case names a form, so every sentence is the same service to the judge's own seat. The forms exist in
  `arrangements.yaml`: `legal_trial` and `examination` give custody, `tribunal` a ban, and the two church hearings a ban.
- **Change:** name the form. A crown bench takes `legal_trial` (custody); a church bench takes its own forms (a ban on office
  and oaths). PR #771's offence list replaces the default when it lands. This is a call (`00_head.md`). Two readings of the sentence for a half win exist (`rosters.yaml` and
  `data/arrangements.py::kind_at`); one must go first.
- **Test first:** `tests/test_proceedings_residue.py`: ten rulings under two forms give two different sentences.
- **Shows it failed:** a sentence of custody whose prisoner is still free to act through an office.

---

## Dropped, and why

| idea from the earlier draft | why it is dropped |
|---|---|
| a typed relation for each of about eighteen verbs' possibility | change 4: the fold already makes this judgment; one rule there, a relation only where it cannot serve |
| announcing an empty speech as "held" | it still changes nothing (A-81); do not form it |
| a new test that `boot/` imports nothing from `harness/` | one exists and is red |
| season thresholds such as "under a tenth" as pass marks | nothing can measure a rate on three seeds |
| rename `oblige` in code | re-keys its draws and leaves old logs naming an unknown verb, for a label. Change the on-screen word instead |
| teach `suspicions` to count silence | change 13 deposits the claim it already counts |
| a separate edit so the robbed holder of a paper knows | change 2 covers it |
| `counterparty` on `pardon` | change 2 covers it, and the column also changes who the dice are read against |
| finding a warrant by which act made it | see change 7 |
| widening the grounds for `recall`, or lowering its bar | see change 15 |
| moving razed residents in the act of razing | needs a Layer-1 amendment; change 21 does without |
| a letter taken bodily | see change 18 |
| a stamp for people standing near a teacher | change 1 does it |
| a second office of one kind at one place prevented in the prompt | nothing depends on it |
