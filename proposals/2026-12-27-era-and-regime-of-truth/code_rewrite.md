# Rewriting the code for era, regime of truth and strife cards: what to edit

27 December 2026. Proposed; nothing built. Built top-down from the director's definitions (the regime of truth in `fable_unified.md` and `regime_of_truth.md`; the ruled era, ED-WR-0117; what a card is, said today), checked in six directions against the code at `origin/main` (`babcddcdf`), and held to the standing rule "build as small and simple as possible without losing robustness". Revised after two critics; the last section lists what changed. Input to plan v19, not a second plan; its cards are part 10 of that plan.

**Wrong before, corrected after a second and last critic:**
1. It said a regime of truth is today the government. In play it is not: under the Crown every court already uses its own rules of proof.
2. Its first measure read nought for every town. Measured between followers of the two faiths, 10 of 37 towns are divided.
3. One faith dispute could count three times and never end, and the rules for an open card contradicted each other.

## Words used

- **Regime of truth:** the institutions and habits that settle, for everyone they reach, what counts as true and who may say so. Not the government, not a camp of the like-minded, not a creed score.
- **Bench:** a court or other sitting that hears a matter. Each belongs to an **authority**: the Church, the polity (Crown, duchies), or the parties themselves. No guild has one.
- **Tenet:** one of the few fundamental questions the peninsula argues over (the faith, the Altonian order, caste, form of government). Each has **lines**; the faith has two, Solmund's and the Einhir's.
- **Era:** the space in which regimes of truth contend; always present; known by major changes of state in its tenets. A tenet is *given* (uncontested), *open* (contested), *closed* (was open, one side now rules) or *faded*.
- **Three readings.** *Contest of rule:* how far apart the regimes are in what they enforce. *Contest in the towns:* how divided townspeople are. *Strain:* how far what is enforced on people is from what they hold.
- **Crowd:** townspeople of one descent, stored as one figure; a town may hold two.
- **Occasion:** a named, visible reason to act that the game hands a person. They may decline.
- **Trouble:** one matter in one place between sides (a hunger, a rising).
- **Locus:** the place a card is about. **Rung:** a level of the world: person, hearth, community, settlement, territory, province, duchy, realm.
- **Strife card:** your words: "cards can occur once thresholds are hit, and these thresholds are summed game states"; a card is a way "to harness many things … such that a locus is triggered and orients the world accordingly to produce a narrative happening".
- **Card of the plan** (capitals): one piece of work in v19. LAWS: standing rules that forbid an act in a place. SWITCHES: settings shipped off are turned on. PARISH: a priest in each territory.

## Verdict

1. **The game already holds most of a regime of truth, in its benches.** Each kind of hearing has its own admitted proof, standard, rule on silence and sentence. One dial for the whole realm, the faction of whoever holds the throne, can change them all; under the Crown it leaves every rule of proof alone. It would bite only under a Church or guild ruler. What the code *calls* "regime" is a list of who held the throne, which the definition forbids.
2. **Giving each bench its own institution's rules is a guard against a Church or guild ruler, not a driver** (choice 1). Under the Crown it alters only the Church's two hearings. A Church bench reaches an accused only on Church and Varfell land; that stays.
3. **The era cannot be built as defined until three things exist:** each faction's stand on each tenet (only the Church's, against the Restoration, can be read, from its goals), what an institution enforces in a place (LAWS), and an event when a creed changes (none as shipped; SWITCHES).
4. **The whole strife deck is to be built: all 32 called cards and the drawn deck.** None of the 32 exists in code. Appendix E lists them and the order.
5. **Your definition of a card holds, and a plain count carries it.** An independent test found five holes in the adopted firing rule; all close with small changes and no weights. The trigger itself is the one being designed for scenes and cards together; this plan says only what cards need from it.
6. **The era acts, and is not only printed:** it withholds the ending, counts as one kind of trouble in a town, and calls *The disputation*.
7. **No change adds a term to a roll, but two move existing ones.** Choice 1 moves the standard, the severity and the weight of rank in the Church's hearings. Each faction's stand moves who joins or leaves a faction, and how hard a person is to take into service.
8. **First step:** print, for each town, how divided it is between the two faiths. A report only.

## The regime of truth, part by part

| part | the code that carries it now | change | what a character then does differently |
|---|---|---|---|
| **What may be put forward as true** | Each hearing lists the proof it admits (an inquisition: testimony and confession; a royal trial: records, testimony, oaths). The throne's faction adds or drops kinds realm-wide. | The add-and-drop follows the bench's own authority (choice 1). LAWS adds what may not be said (heresy). | Nothing new: nobody can compare courts. Only the chance a person already weighs moves. |
| **How true is told from false** | A standard per hearing; silence admits in an inquisition, not in a trial; in memory, seeing outweighs being told. | Kept; same selector. | Refusing to answer is safe before one bench and fatal before another, so people appear, decline or flee accordingly. |
| **What follows** | Detention, ban, an obligation. Nothing marks the person found against. | A finding on a tenet marks the person named. | See "subjectified". |
| **Which ways of finding truth are valued** | Rites differ (inquisition, trial, debate, duel). | Kept. | Nothing. |
| **The standing of those who say** | Rank counts only between two people on one ladder of posts. Trust compares teller's and hearer's *private* creeds: a creed score, not standing. | Trust reads the teller's public standing: office held, cause sworn to. | Believes a priest as a priest. A secret convert in robes is believed. |
| **Subjected** (what can be required, said, done; directly, and indirectly by whose bench reaches the ground you stand on) | Writs, warrants, sentences, oaths; reach by land. | LAWS makes acts chargeable by place. A forbidden act stays on offer, marked with whose law forbids it. | Holds the rite and risks the charge, or goes where no such bench reaches. |
| **Subjectified, directly** (who one becomes by answering) | A creed can break after three marks, each from watching an act against it. Being named leaves none. | A finding marks the person named. | Named repeatedly, one hardens and another gives way. |
| **Subjectified, indirectly** | Believed descent colours regard. Nothing is taught in a household; nothing is unsayable. | PARISH's preaching moves a named listener. **Otherwise no code, and none proposed.** | Nothing yet: the definition's largest uncarried part. |

## The era, clause by clause

| clause | now | change | does it change what characters do? |
|---|---|---|---|
| The space in which regimes contend; always present | Always one era, cut by war and quiet. | Cut where a tenet's ruling side turns, or a closing holds two seasons. Built last. | Not by itself. |
| Known by major changes of state in principal tenets | No tenet in code. | States replayed from the record; the chronicle told by tenet, listing at a closing who stood against. | No: telling. |
| The absolute sum of difference; agreement not defining | Nothing measures it. | The three readings. Two equal, opposite regimes read two; agreement reads nothing. | Yes: a town divided or strained on the faith counts one kind. |
| From what is public and carried | Trust reads private creeds. | Readings use laws in force, what crowds hold, sworn causes, offices. | Yes, through cards. |
| Reaches every rung | Hearth and community exist; nothing reads them. | Appendix C, cell by cell. | Hearth, community: no. The rest: yes. |
| The ending (ruled) | Canon carries it; the code does not. | One term in the existing rule. | Yes. The winner must repeal, persuade or wait. |

## What a card is, in code

**Adopted and unbuilt.** Each kind of trouble has its own line, counted in seasons (hunger: two). A trouble past its line calls its card; three kinds standing in one place call one combined card. The office-holder and each side are handed an occasion, and people are told.

**Your definition: a sum of states crossing a line.** The coordinating session is designing one sum and one line to trigger both scenes (ED-IN-0600, an idea under test and not a ruling) and cards. This plan states only what cards need from it.

1. **What is counted at a locus:** each kind of trouble in the plan's table that stands there now *and is past its own line*, and, from the era, one kind per tenet, however many of its readings pass (choice 2). Each kind counts one. Read fresh, never stored or carried over. Nothing cancels, as in your measure of the era.
2. **Lines:** one kind calls a card in a town. Three add the holder's superior. The card names *everything* standing there, not only the kind that called it. Duchy and realm keep the plan's rule (most of their parts, at least two).
3. **Intensity, in one place only:** hunger may call early when more than half the need goes unmet. The game already works that amount out and discards it.
4. **When it opens and closes.** Each kind is written once, when it crosses its line. If a card is open there, that is news and hands out its own occasions under the same card; if not, it opens one. The card closes when its gathering has sat or its kinds have ended. A trouble still standing calls again only when a new kind crosses or the office changes hands.
5. **Never counted:** letters, askings, gossip, the card, its gathering or its refusal. What people then do (rise, refuse dues) is.
6. **Nobody in the seat:** the card goes to the next officer up.

From `firing_logic_test.md`, except point 4, which the second critic settled.

**Worked example. Every number is a placeholder.** A town has been hungry two seasons (its line: two); an army has stood there one season without leave (its line: one); a plea has waited one season (its line: two). The count is two. One card names all three, and the lord is handed the occasion. Under the adopted plan three kinds need only *stand*, so the same town calls *The failing town* and the duke over a fresh plea. With hunger and the army alone, the plan calls one card and the other waits. So this rule is the stricter for the duke and the fuller for the lord.

**What a called card turns, while it stands.**

| it turns | how | for whom |
|---|---|---|
| who is handed an occasion | the holder, each side, the holder's superior (as adopted); COURT's and PARISH's own rows already prompt a judge and a priest | those who have heard |
| what is noticed and travels | the card is news, carried by riders across its place; so is its ending | at riders' pace |
| which acts are worth more | acts that answer a state the card names, by occasion; always one that presses and one that settles | those who have heard |
| the gathering | the trouble is the item heard, with the other states standing on its list: the one scene where the asking, telling and petitions about it are played together | whoever attends |
| what comes first to mind | the existing nudge that puts a trouble's matters first for people living within it who have not heard | kept only if its test shows an effect |

It never chooses or acts for anyone, writes no outcome, and touches no dice or obstacle. Telling, asking and petitions made in answer spend no scene budget (ED-IN-0600).

## Choices for the director

1. **Whose rules does a bench use?** *Its own institution's.* Under the Crown this changes two hearings, inquisition and excommunication: a standard one step higher, a graver case, oaths admitted, less weight on reason; Church officers in the room gain weight and Crown officers lose it; and excommunication starts to read silence as admission. Under a Church or guild ruler it keeps every other court as it was. A guild ruler would still close every inquisition, the Crown's too, and a Church ruler Parliament's debate and the council of state. It does not change who can be tried for what. *Or the throne's, as now:* nothing changes under the Crown. (*Recommended, unless you want the Church's courts harder and weightier now.*)
2. **Should the era's states be counted?** *Yes (recommended):* a town divided on its faith, or ruled against it, gets *The disputation*, and counts one kind towards calling the duke. *No:* cards come from material troubles only and the era acts through the ending.
3. **Which tenets count?** *The faith now, the others when they have data (recommended).* The Altonian order has one crowd for it, in one town, and none against; caste and form of government have nothing.

## Taken provisionally, on the cautious reading

- **A crowd's 1 of 5 means "no view"**; *For* a line is 3 or more. *Against* it is standing for the rival line; no crowd stores a 0.
- **Each faction's stand** is drafted from your November table, otherwise invented, marked and held on v19's list.
- **"By force"** is a standing law a bench can punish, or armed occupation.
- **Counting crowds** needs one sentence added to the architecture's rule on adding up.
- **A creed quarrel is not a major trouble**; the unused "schism" row in the courts' table is deleted.
- **A regime changes by reach** (benches, laws, posts, land), not by accumulated use.

---

# Technical appendices

Short names, under `engine/season/`: `WQ` queries/world_q.py · `PQ` queries/person_q.py · `WIT` loop/witness.py · `RES` loop/resolve.py · `SG` seam/wrappers/sigma.py · `RY` rosters.yaml · `ARR` arrangements.yaml · `FX` data/fixtures.py · `H` architecture/holonic_ARCHITECTURE.md · `A4` architecture/meta/04_CODE_ARCHITECTURE.md · `P8`, `P4`, `P9` parts of `workplans/valoria_workplan_v19`. [extract] and [reading] mark lines taken from `code_extract.md` and `regime_of_truth.md` that I did not open.

## A. Constraints, opened at source

| constraint | source | effect |
|---|---|---|
| No obstacle, pool, probability or draw touched by a flow reading | ED-IN-0352 (3) as quoted in ED-IN-0408; exception (1), the court reads the era's conditions through one map | No change adds a term to a roll. Change 3 changes which existing row a hearing reads: choice 1 |
| A person decides from what they hold | `architecture/meta/01_AXIOMS.md:106-107` | Occasions come from own ledger, office, sworn word |
| A weight inside a choice from what a person does not hold | ED-IN-0352 (4): only by the director's order after an on-against-off test [as quoted in `collated_ideas.md`] | None added. The one existing nudge (`FX flow_salience_gain`) orders questions and is under RETELLING's test |
| No hidden weight from the era; no adding up of private convictions | ED-WR-0117 ruling 3 | Era states reach a person only as news; change 5 stops reading a teller's private creed |
| Events carry no actor, target or subject | `state/carriers.py` `Event` docstring; A4:438 [extract] | "Bears on" is a Query |
| Nothing scripted or special-cased | CLAUDE.md §0; P8 §1.3: a card "carries no acts, no date, no outcome and no name" | Rows keyed by kind, authority or tenet |
| A threshold may change what can be chosen, never produce an outcome | `01_AXIOMS.md` T-b [extract] | A called card opens occasions; it resolves nothing |
| Aggregates are functions over live edges; a rung stores no social aggregate; no cross-holder tallies | H:773-783; A4:260 [extract] | The count is a Query, never fields. One clause to add for crowds |
| Era and regime HELD | P8:484-497 | These are the cards that section says are not written |

## B. The changes, in build order

### 1. The towns' figures (first step)
- **Edit.** `RY`: a block naming tenets and their lines as members of `affiliation_roster` (`references/descriptor_registry.yaml:266-280`). `WQ`: one Query per rung over crowds on live `reside` edges, by weight; *for* a line at 3 or more (`PQ.stands_for`, reading `stands`); contest is eight times one faith's share times the other's, so an even split reads 2 as in the specification. World 0's crowds: 10 of 37 towns divided (three each in Feldmark, Halvardshelm and Sigurdshelm, one in Grauwald). `harness/spans.py`, `harness/chronicle.py` print the figures. Not `decision/sheet.py::marker`: that page is built from the person's own ledger (`tests/test_strife_flows.py:1596`).
- **Depends on.** `cohorts.yaml` only. **Test.** World 0's real crowds, those ten and no other; then the six cases in the unified account's table by hand; control: convictions shuffled among towns.
- **Breaks.** No stored result. H §22.4: one clause for crowds. **Changes play?** No.

### 2. Each faction's stand
- **Edit.** `RY factions.creed.poles` (:3014-3018): exists, is loaded, and "no faction carries one yet". The Church's stand against the Restoration is already read from its goals (`goals.yaml:254-256`); nothing public says the Restoration stands for the old faith; `RY authorities.by_faction` (:5056-5064) gives it `polity`, as the Crown.
- **Depends on.** The director's November table; invented cells on v19's held list.
- **Test.** Loader refuses a non-member; `WQ::engaged_poles` returns the cells. **Breaks.** Fingerprints. Stands feed `WQ::opinion_of` (:5732), so they move who may join or leave a faction (:5837, :6183) and one obstacle, taking a person into service (`SG:1374-1388`, `tie_step` 1.0). **v19.** With MATTERS or CAST.

### 3. A bench applies its own institution's rules (choice 1; held)
- **Edit.** `WQ::constitution_in_force` (:12418) reads the throne-holder's faction; `SG::proceeding_input` (:2689-2690) applies that one row to every hearing. Change: a hearing row of authority `polity` or `church` selects the constitution whose `own_authority` it is; a row of `parties` or `none` (arbitration, negotiation, conversation, interrogation, rally) reads the crown row, which is neutral. Every key follows the bench: `admits_add/drop`, `silence`, `standard`, `gravity`, `reason_lean` (:2485), `power` (:2459), `floor` (:2715); only `unlawful` stays the throne's (`WQ::lawful`). No arrangement has guild authority, so `commune`'s proof cells become unreachable and are deleted. Reach stays `state/gate.py::sits_over` and `RY church_reach` (:5030).
- **Depends on.** COURT NAMED; COURT. Rows exist (`ARR:242-245`, `ARR:323-560`).
- **Test.** Under a crown throne an `excommunication_deliberation` reads silence as admitting and a `legal_trial` does not. (An inquisition already admits confession and reads silence so, unbuilt.) Control: under a Church throne a `legal_trial` is unchanged.
- **Breaks.** `tests/test_constitution.py`; fingerprints where a Church hearing sits; `harness/arms.py:380, :444`, which print the throne's row as the law in force. `FX default_constitution` keeps its reader, for `unlawful`.

### 4. Which tenet an event bears on; chronicle by tenet; told by side
- **Edit.** `WQ`: one Query. An event bears on a tenet when its causing act joins or leaves a cause with a stand on it, utters a creed, makes, breaks or charges a law on it (after LAWS), or sets against each other two parties whose factions' poles are opposed on it. It takes "who stands where" as an argument, so the record and one person's ledger use one rule. `harness/chronicle.py`: selection and grouping by tenet. `telling.yaml`: a second wording for the opposed side; `RY said_slants` (:4537) likely owns which a teller uses **[not opened]**.
- **Depends on.** Changes 1, 2; WORDS; CHRONICLE.
- **Test.** The Confessor's thread groups under faith once the Restoration's pole is written; his training her does not. Control: RETELLING's shuffle.
- **Breaks.** `test_span_report.py`, `tests/test_in37_chronicle.py`. A4:914 [extract]: a person's page uses the ledger form.

### 5. Standing: credit by public standing
- **Edit.** `WQ::commensurate` (:12053), `_held`: the teller's side from office authority and faction poles, not `Person.conviction`. `WIT::_credit` (:387) unchanged.
- **Depends on.** Change 2; SWITCHES. **Test.** A Church officer privately of the Restoration is credited by an orthodox hearer as a Church man. Control: `regime_gain` 0.
- **Breaks.** Symmetry: `tests/test_strife_flows.py:704`; `test_strife_credit.py`, `test_cr107_cohort_identity.py`; fingerprints.

### 6. What cards need from the shared trigger (no trigger designed here)
- **Owner.** The coordinating session's one sum and one line for scenes and cards (ED-IN-0600 (5), an idea under test). STRIFE DECK's caller uses it; this plan adds none.
- **Cards supply.** The states: TROUBLES' table (`WQ::troubles`, `RY strife_kinds`) already gives, per kind and place, whether it stands and since when, and P8 §1.1 gives each kind its line; changes 1 and 8 add the era's, one kind per tenet (choice 2). All are Queries; nothing is stored (A4:260).
- **Cards require.** The six points in the main body. P8 §1.4 rules 1, 2, 4, 6, 7, 8 unchanged. All 32 cards and their questions stand.
- **What changes in P8** (the test's five): three kinds must be *past their lines*, not merely standing (:145); a trouble that crosses while a card is open is written, told and answered under it, not held back (:147, :195); a missing holder passes upward (:88); one trouble is on one card at a time, at the smallest place that reaches the line, with dearth as hunger's name at the realm and a plea about a counted trouble adding nothing (:167-168, :185); hunger may call early (:95; the amount is beside `WQ:3228` [test's citation, not opened]). This amends an adopted part, on the director's words of today.
- **Also from the test.** The game's running total, "turmoil", hit its maximum in season one of all three worlds and stayed: count only what stands now. The Church's reach (five cards, P8:112) rose alike in all three whatever anyone did: recount it before its cards are built.
- **Test.** The example by hand, and the test's eight cases A to H. Then three worlds, twelve seasons, the adopted caller beside it as control. Wrong if more than one card stands in a place, a card is called every season, or every town calls the combined card.
- **Float contract.** A count needs none.

### 7. What a called card turns
- **Edit.** `RY occasion_answers` (:5782): STRIFE DECK's rows for the holder, each side and the superior (the superior at three kinds; the next officer up where the seat is empty). No row is added for other offices: COURT's and PARISH's exist. The gathering's list (GATHERINGS) and the card's telling (`telling.yaml`, CHRONICLE) carry the other states standing.
- **The nudge for those who have not heard.** `WQ::within_stamped` (:12398) and `FX flow_salience_gain` exist. P8 §0 records that it moved nothing in two seasons on three worlds; RETELLING tests it first and deletes it if it fails. Nothing is added to it.
- **Depends on.** Change 6; GATHERINGS, STRIFE DECK, NEWS, CHRONICLE, RETELLING. ED-IN-0600: the answering acts that are telling, asking or petitions spend no scene budget; `WQ::reach_query` still counts a word to an office-holder as a meeting at `babcddcdf` (that row's own note), which is that ruling's work, not this plan's.
- **Test.** One hand-built season with a standing card: the holder and each side hold occasions; a person outside the place does not. Then RETELLING's four arms on the occasion rows; undecided means not merged.
- **Breaks.** Fingerprints. P8 §1.4 rule 5: where an occasion on the matter is already open, raise it and add none.

### 8. What institutions enforce; rule and strain
- **Edit.** The Query of change 1 gains two readings. "Enforced" is laws standing in a place (LAWS) and armed occupation.
- **Depends on.** LAWS. **Test.** Conquest by hand: all crowds for, a law against: strain 2, both contests 0. Control: remove the law.

### 9. *The disputation* loads; a cause's followers may answer
- **Edit.** The row "a quarrel over creed" reads changes 1 and 8 on the faith as one kind (divided or strained), in place of the pair reader, which P8:113 records as "against" for 4,652 of 4,950 pairs. The card is loaded; the Church's head or a bishop may call a disputation, a lord may issue a law on worship; a law both keep (LAWS) closes it, though no crowd's creed moves, and only a new act bearing on the faith reopens it; a conversion that ends the division closes it too. `WQ::troubles` opens a matter on an event (:11804-11859), and a division at the start has none, so this kind has its own reader, dated from the build. With canon's starting law counted, 15 of 37 towns would stand: its line is set from TROUBLES' count, and DENSITY's rule gathers them. PARISH's occasion for a priest where a Church law is broken (P9:289-291) stands as PARISH writes it. One row is added to ANSWERS' "done to me or mine": a deed against the head or a member of a faction the person is sworn to.
- **Depends on.** Changes 1, 2, 4, 6; LAWS, MATTERS (P8:674), PARISH, ANSWERS.
- **Test.** World 0: the creed quarrel stands in Feldmark's towns and not Kronmark's, and a kept law closes it; control, shuffled convictions. The sworn follower holds the occasion; a stranger does not.

### 10. Replace the era cut (after 8 and SWITCHES)
- **Edit.** `WQ::_peace_cuts` (:11915) and the naming in `_eras`: cut on a turning, or a closing held `FX era_quiet_seasons`. Delete `ERA_WAR, ERA_PEACE, ERA_CHANGE` (`WQ:10937`), `telling.yaml: era_names`, `FX era_war_seasons`, `WQ::regimes` (one non-test caller, `harness/spans.py:168`), renamed "who rules". Keep `RY era_rule_standings` and TROUBLES' printed list of major conditions. `WQ::within_stamped` and `WQ::presented` (:12005-12022) read the open era and are given unconcluded realm strands directly. At a closing the chronicle lists who stood against. Saturation of the whole realm, which P8:155 leaves to this section, is the plan's rule for the realm under change 6.
- **Depends on.** Change 8, or no era turns. SWITCHES: under shipped `crisis_arm="rule"` (`FX:1802`) a creed is rewritten with "NOTHING EMITTED" (`RES:1339-1370`); crowds are not excluded (`RES:1219`); a creed in crisis folds whole into an incompatible one (`PQ:2077-2091`).
- **Test.** A ruling side changes and holds two seasons: one turn. A war stands three seasons under a law, no tenet moving: none.
- **Breaks.** `test_strife_flows.py`, `test_span_report.py`, `test_constitution.py`, `test_occupation_ends_by_cession.py`; three files under `engine/engine_params/`; fingerprints; the director's word to re-record. H:775 **[my reading: a replay counts nothing ended]**.

### 11. The ending term
- **Edit.** `WQ::_settled` (:4829): not settled while crowds standing for the line that law or occupation forbids outweigh half of those ruled (30 of 102 by weight stand for the Einhir, 62 for Solmund); the date that ceased joins `since` (:4840-4842). `WQ::endings_near` reports it.
- **Depends on.** Change 8; canon is done (`canon/04_game_design_constraints.md:27`). **Test.** A won realm under a punishing law against most towns: not reached; repeal: reached two seasons later; a mismatch with no law: reached. **v19.** ENDING.

### 12. The mark on the person named
- **Edit.** `RES::_scar_witnesses` (:1155), the one writer of marks: one on the named person's creed at issue. Not a disposal write, performed at WITNESS where marks are refused; not `affiliation_engagement` (keyed by verb, `data/affiliations.py:173-176`; marks watchers).
- **Limits.** Three marks make a crisis; one per creed per season (`FX scar_season_cap`); only creeds held at 3 or more (`FX scar_hold`). **Test.** The mark, on the person named only.

### 13. The forbidden option, shown
- One line on OFFERS or REFUSALS; page only; waits LAWS.

### 14. Removed
- `ARR:240-241` `age_of_faith`, `mercantile` (`SG:2389` fixes the age).
- `ARR strife.schism`, its `strife_of` line, `schism` in `WQ MAJOR_TROUBLES` (:11823), `tests/test_constitution.py:185-189`.
- `RY matters` `state_of_realm` (:5092): admitted by rallies and conversations with no carrier (`SG:2531`, "[HOOK]"). Filling it would put a flow reading into a contest; deleted unless the director orders that exception.

## C. Five scales by eight rungs: the code each cell would use, or none

| rung | regime of truth | era | strife | arc | story |
|---|---|---|---|---|---|
| person | changes 5, 12, 13; 3 if taken | bears-on (4); a cause's followers (9) | a side of a trouble; occasions from a card (7) | a reading (`harness/spans.py`); 12 adds the name borne | words by side (4) |
| hearth | **none.** Built (`boot/realm.py:1933`), unread | **none** | hunger is counted by town | **none**; no heir is born | **none** |
| community | **none**; built (`boot/realm.py:1929`), unread. PARISH's sermon is nearest | **none** | **none** below the town | **none** | **none** |
| settlement | which bench sits (3); what is forbidden (LAWS); SIDES | the town's share (1) | the town's count and card (6) | place arcs | chronicle line (4) |
| territory | reach (`church_reach`, `sits_over`); PARISH's post | strain (8) | DENSITY's card | a regime's hold on a place, from benches and laws (8) | change 4 |
| province | appeals [reading]; **otherwise none** | **none**: no province is built in world 0 | **none** | **none** | one chain recorded |
| duchy | a house's stand (2) | the largest blocks in 8 | DENSITY; war | **none** | **none** |
| realm | the highest benches; `WQ::lawful` | changes 10, 11 | the realm's cards; the Church's reach | the era as a course (10) | chronicle by tenet (4) |

## D. The other directions

**Bottom-up: can each existing owner carry the definitions?**

| owner | carries | verdict |
|---|---|---|
| `ARR` hearing rows, `rites`, `disposal` | parts 1 to 4 of a regime | yes, as written |
| `ARR context.constitutions` | the realm-wide dial | yes; keyed by authority only if choice 1 is taken (3) |
| `RY authorities`, `church_reach`; `offices.yaml` | who may say; whom a bench reaches | yes |
| `RY factions.creed.poles` | a public stand | yes; empty |
| `cohorts.yaml` conviction | what towns hold | faith and Altonian order yes; caste only as descent |
| `WQ::commensurate` | standing; the creed quarrel | no as written; replaced in 5 and 9 |
| `WQ::_eras`, `regimes` | era, regime | no; replaced (10) |
| `WQ::troubles`, `RY strife_kinds` | the states of a locus | yes: standing and since when is all the count needs |
| `RY occasion_answers` | what a card turns | yes |
| `deck/` and its loader | cards | three drawn files only; no called card |
| `Event` | what a deed bore on | no, by design; a Query |
| `PQ::conviction_after_crisis` | subjectified | partly; emits nothing as shipped |

**Vertical.** Down: a law made at a realm or territory bench is enforced on a town (8) and shown to a person (13); a card called at a territory reaches its holder and, by riders, each person. Up: crowds' holdings add to territory and realm figures (1); a kind standing in most of a place's towns calls the larger card; a person's sworn cause and office feed bears-on (4). **Not carried upward:** people ceasing to bring cases to a bench.

**Horizontal.** One set of rules reads a named person, an office-holder and a crowd. A card is handed to offices and sides, never to a faction, which does not act.

**Lateral.**

| system | does a regime, the era or a card apply? | code |
|---|---|---|
| economy, dearth | hunger and dearth are states | `WQ::troubles`; **no tenet reads dearth, and none should** |
| war, battle | occupation is a state and counts as enforcement (8); battle's dice untouched | `WQ::troubles`; change 11 |
| travel, news | a card and its ending are news at riders' pace | NEWS, `loop/post.py` |
| marriage, hearth | which rite marries, how children are raised | **none**; PACTS builds marriage as a pact only |
| parish | the regime's presence on the ground; an office handed occasions by a card | PARISH; change 7 |
| succession | an empty or disputed seat is a state; a change of ruler turns no era | `WQ::_rule_replay` kept |
| penalties | what follows; the name borne | PENALTIES; change 12 |

**Diagonal.**
- A duchy takes a territory (strife, duchy): the Church's bench stops reaching an accused there (`church_reach` is by whose land), so one person's case dies (regime, person). Exists today.
- Parliament makes a law (regime, realm): strain passes its line in three towns (era, settlement); one, already hungry, is past a line and a card hands its priest and bench occasions (strife, person).

## E. The strife deck: everything called for, in order

Checked against P8 section 1 and P4 sections 1 and 2. **`engine/season/deck/` holds only `grievance.yaml`, `sickness.yaml` and `weather.yaml`; no called card of P8 exists in code.** None of the older cards P8 section 5 refused is revived.

**The 32 called cards (P8 §1.3), all to be built in `deck/strife.yaml` and loaded:**

| kind | cards |
|---|---|
| hunger | *The empty granary*; *Bread at the gate*; dense: *The hungry province* |
| dearth | *The lean year*; dense: *The realm goes short* |
| war | *Terms sought*; *The council of war* |
| occupation | *Under another's banner*; dense: *A province held* |
| a town not given up | *The town not given up* |
| empty seat | *The vacant chair*; dense: *Seats unfilled* |
| disputed seat | *Two claimants* |
| pleas unanswered | *Petitioners at the gate*; dense: *The province unheard* |
| cases unheard | *The assize*; dense: *The circuit* |
| order or due refused | *The writ defied*; dense: *The dues withheld* |
| a grant broken | *The charter broken* |
| a rising | *The town in arms*; dense: *The province in arms* |
| soldiers kept too long | *The long muster* |
| captives | *The prisoners of the war* |
| sickness | *The fever town*; dense: *The fever road* |
| torn ground | *The spreading ruin* |
| the Church's reach | *The Church asks for ground*; *The Church takes ground* |
| creed | *The disputation*: written, **not loaded by v19**; loaded by change 9 |
| several at once | *The failing town*; *The failing province* |

**The plan cards that build it, in order, with their waits (part 1 section 3):**
1. Wave 1: WAR'S HEIRS; AIMS; OWN HUNGER.
2. Wave 2: NEWS, COURT, WORDS; then PLEA, TAKEN TOWN, DRAW; then RISING, FIRST QUARRELS.
3. Wave 3, prompts: STRAWS (waits RISING), then GATHERINGS (waits STRAWS, COURT, NEWS), which adds the loader.
4. Wave 3, orders: ORDERS (waits RISING, FORMS).
5. Wave 3, readers: RETELLING (waits MEASURE, WORDS, STRAWS).
6. Wave 3, strife: TROUBLES (waits GATHERINGS, STRAWS, WAR'S HEIRS, RISING, ORDERS, TAKEN TOWN), then STRIFE DECK (waits TROUBLES, GATHERINGS, RETELLING, NEWS, COURT, ORDERS, STRAWS), then DENSITY. *The disputation* waits besides on SWITCHES, MATTERS and LAWS. **Changes 6 and 7 are written into STRIFE DECK.**
7. Wave 3: CLOSINGS (waits SWITCHES, TROUBLES, AGREEMENTS, FORMS, WAR AND PEACE), so every kind can end; CHRONICLE (waits PAGE, ENDING, TROUBLES, WORDS, RETELLING).
8. **The drawn deck** (cards nobody in the realm causes): DRAW, FIRST QUARRELS (wave 2); QUARRELS (waits PLEA, FIRST QUARRELS), SITES (waits DRAW, FIELDS), ROADS (waits DRAW), TORN GROUND (waits SITES). *The spreading ruin* cannot be read before TORN GROUND; *The long muster* and *The charter broken* not before STRAWS; *The writ defied* not before ORDERS; *The town in arms* not before RISING.
9. Wave 4: ANSWERS; change 9's row with it.

**Kinds with no card, stated openly (P8 §1.1, §1.3):**
- *A plot* and *foreign pressure:* none **by design**; a card would tell people what they do not know. Neither is counted.
- *An old quarrel:* planted at the start and never called.
- *A child on a seat:* **not designed.** It needs the age of majority set (16 is the plan's guess, yours to correct) and a design. Its reader, the ruler replay's `minority` standing, is kept by change 10.
- *A quarrel over caste:* **not designed, and under your definition a real gap:** caste is one of the three contests you named. **This plan calls for it to be designed.** It needs: (a) a stand on caste for each crowd and faction, where today there is only descent (`cohorts.yaml` `heritage`); (b) change 1's reader on a caste line; (c) what "held lower" is in code, which is LAWS (a rule that bars by descent); (d) its sentence, its question, who is handed the occasion, and how it ends (a bar lifted, or a law both keep). ENDING already gains the one caste reading the ending needs (P8:114).

**Against the director's strife study** (from `strife_coverage.md`, a separate reader's work; its card marks are that reader's judgement, not re-checked here). The study is the source of the 4 November strife proposal and itself proposes nothing for a game.
- **Moves.** Of its 40 kinds of move, 30 are met by a called card (five only in part), 7 only by another plan card, 2 are only read as endings, and 1 (a follower changing sides) by nothing.
- **Acts no plan card builds, stated openly:** setting up a rival government; buying a leader off; changing sides; executing a leader (SENTENCE and PENALTIES list no death sentence, so the study's sturdiest link, capture then execution, cannot happen); a penalty laid on a whole place; a natural death. These belong on v19's list of content gaps (P8 section 6).
- **Links from one move to the next (16 sturdy, 24 fragile): no plan card builds them, and none should.** A card that made one move follow another would be a script. The simplest form that meets "ripple and cascade" is already in changes 6 and 7: answering one card leaves new states (force sent, a rising put down, captives held), which join the count and the open card, or call the next. The 16 links are already in code as a measure, not a mechanism (`harness/strife_moves.yaml`, read only by `harness/strife.py`, which compares play against a shuffled order). **That reading is change 7's test of cascade:** wrong if, with cards on, the sixteen appear no more often than in the shuffled control.

## F. Held to "as small and simple as possible without losing robustness"

| part | smallest form taken | heavier form not taken, and what it would add | or: why the larger is kept |
|---|---|---|---|
| calling a card | no trigger of its own; a count of kinds past their lines, hunger alone by amount | a weighted sum: fires one season sooner for two middling troubles; needs twenty invented strengths | |
| up the rungs | the plan's DENSITY rule | rows averaged by population: a large town counting for more | |
| the era's measure | | | three readings per tenet are kept: it is your ruled measure, and one figure cannot tell a divided town from a conquered one, which the ending needs |
| standing | | | deleting the creed term from trust is smaller, but loses the other side doubting a partisan's news; the same function is edited instead |
| a bench's own rules | held: one existing table, keyed two ways, with a neutral row for the parties' own talk | a table of rules per institution per place | |
| ripple and cascade | new troubles joining the count; the existing measure as its test | a card or rule per link between moves: a script, and forty new rows | |
| tenets | one from the start, the faith | all four; the others have no data | |

## G. Not verified

- Which stored results move. World 0's tables were read by script; no season was run.
- `strife_coverage.md` and `firing_logic_test.md` are other readers' work, taken as given; their citations and runs were not re-checked. The shared trigger for scenes and cards is not designed here and may differ.
- `said_slants`, `notice.py`, the body of `questions_for`, and whether ANSWERS' "mine" covers a sworn faction were not opened.
- The 32 cards were counted from P8's table; each plan card's waits are from part 1's tables.
- Whether a Church or guild ruler can arise in play. Whether hearth and community hold anything a reader could use.
- That replaying creeds from `conviction.moved` receipts rebuilds past values.
- ED-IN-0352 (4) and the 8 November words are from `collated_ideas.md`, not the ledger row itself.
- Caste has no stand data; the code's forms of rule are not the director's three.

## H. What changed

**After the first critic.** The era cut moved after LAWS and SWITCHES and made to act; the ending given a definition of force and a clock; deletion targets and line numbers corrected.

**After the second critic** (all twelve findings opened at source and held; two small additions of mine). Change 3 is no longer the driver and is held; its true effect is in choice 1, with severity, which the critic did not list. Contest is measured between the two faiths. The creed trouble is one kind, dated from the build, closed by a kept law, and serves strain too. One rule opens and closes a card. The worked example is put right. Stands are shown to move loyalties and one obstacle. The promise of choosing a court is gone.


