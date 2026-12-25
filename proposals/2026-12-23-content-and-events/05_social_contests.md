# Social contests: what the world must supply

## Status: PROPOSED (2026-12-24). Lane: IN. Reference under CLAUDE.md §0.05; builds nothing.

"Observed" or [run] means seen in the running game, mostly at one world seed; other marks mean read in code or in a document. Anything marked PROPOSED INFILL is neither canon nor Jordan's statement. The Valoria wiki, the root of the lore (ED-WR-0081), has not been read, so a difference from early writing is a lead to check against it.

Research report, 2026-12-24. Nothing in the repository was changed (one `git fetch` of three proposal branches).
Marks: **[RUN]** seen by running code · **[CODE]** read in code · **[DOC]** read in a document · **[WEB]** web search summary, not page-checked.

## Main findings

1. **What a matter is about reaches nobody. [CODE][RUN]** `engine/season/seam/wrappers/sigma.py:2712` sets `bears = {}` for every sitting. So what a person wants and believes has no bearing on the matter in front of him. In computed play (2 seasons), `want` and `hold` stakes were zero at every build; only ties to the two parties counted. In forced runs, swapping the matter for the Church creed, or for nonsense, left conversation, interrogation, arbitration, inquisition, excommunication and negotiation 100% identical.
2. **Computed play holds almost only two-person talk. [RUN]** 4 seasons, seed 0: 135 sittings = 86 arguments, 23 tellings, 17 lies, 3 rallies, 6 covenant negotiations (all impasse). No judgment, speech to a room, or interrogation. In 2 seasons, 66 of 67 room builds held 2 people.
3. **The proof people bring is whatever paper they happen to hold. [RUN][CODE]** `sigma.py:2495` adds every Record a person holds to his evidence, whatever the matter. In play, arguments cite "accounts", building works, cover identities and faction sheets as proof.
4. **The hearing kinds exist; the world never chooses one. [CODE]** 15 rows in `engine/season/arrangements.yaml`. A case opened in play names none (`loop/effects_information.py:571`: "no source exists"), so it is heard as `arbitration`, whose only sentence is an oath of service.
5. **Attributes decide; content barely does. [RUN]** Shuffling attributes changes the verdict grade far more than changing convictions, stances, memories or traits.

## Method note on two kinds of run
*Computed play* = the populated realm left to run. *Forced runs* = sittings I built by hand from real people in that realm (`proceeding_input`, `verb='determine'`), to reach rows that play never reaches. Forced runs show what the machinery would do, not what happens.

## Experiments: does content change the outcome? [RUN, forced]
Realm seed 0. 150 real pairs per arrangement, automatic move choice, effort 2. Each line changes one thing and replays the same draws.

| change to the world | effect |
|---|---|
| matter replaced by the Church creed, or a nonsense string | conversation, interrogation, arbitration, inquisition, excommunication, negotiation: **100% identical**. Audience, trial, parliament and rally change only through who is in the room (inferred from `place_of(w, topic)`, not checked room by room) |
| every ledger (memory) emptied | identical in 132-150 of 144-150; moves and grounds 100% the same |
| every trait removed | 100% identical (under `determine`; traits only act on `argue`) |
| every stance removed | same verdict grade 135-149 of 144-150 |
| pursuit and conviction names swapped, strengths kept | same grade 118-146 |
| everyone given another's pursuits and convictions | same grade 123-142 |
| every skill removed | transcripts change a lot in bench rows; same grade 113-122 |
| **attributes shuffled** | same grade only **81-109** |
| a made-up "matter bears on these values" patched in | transcripts change heavily (arbitration identical 6 of 144). **The channel works; nothing feeds it** |

Same pair, compared with arbitration, gets the same grade in: legal trial 90%, inquisition 86%, parliament 81%, excommunication 65%, conversation 61%, audience 49%, negotiation 24%. The mix of argument grounds is nearly the same in every row (authority 0.32-0.46, solidarity 0.19-0.32, consequence 0.22-0.29, evidence 0-0.06; audience 0.26).

## Computed play [RUN]
Four seasons, one seed:

| verb, sitting, form | count | outcome |
|---|---|---|
| argue, conversation, full | 86 | resolved |
| tell, conversation, abridged | 23 | resolved |
| lie, conversation, abridged | 17 | resolved |
| covenant, negotiation, full | 6 | **all impasse** |
| argue, rally, full | 3 | resolved |

Moves: argue 169, rest 49, concede 8, press 1; nothing presented, nothing answered. Grounds: evidence 85 (the same beats that cite an item), consequence 34, solidarity 26, authority 25, none 57.
Items actually cited in two seasons: "account" records 19, works 5, cover 4, faction sheet 2, testimony 6, oath 3.

---

# (a) Every input a contest reads

Two resolvers. **Sitting** = `modules/social_contest/proceeding.py` (argue, tell, lie, speak, determine, interrogate, covenant). **Single roll** = `modules/social_contest/roll.py` (32 other contested verbs: arrest, confer, issue, revoke and so on).
State: **filled** (real and varied) · **thin** (real, rare or narrow) · **empty** · **uniform** (same everywhere).

## Sitting

| input | read at (under `engine/season/`) | supplied today by | state |
|---|---|---|---|
| which kind of sitting | `queries/world_q.py:1075 proceeding_row`; `verb_table.yaml:125, 415, 518, 816, 2524, 2688, 2903` | the verb row; the docket item may name one, computed cases do not | **uniform** per verb. `determine` → arbitration, `speak` → audience [CODE] |
| parties | `sigma.py:2630 proceeding_input` | the act's actor and counterparty | filled [RUN] |
| bench (who judges) | `sigma.py:2460 _bench_of`; `world_q.py:1366 judging_set` | seats granting `determine` | **thin**: 9 seats (3 Church, 6 secular). None for Guilds, Löwenritter, Restoration, Altonia, Schoenland [RUN] |
| whose authority the bench rests on | `rosters.yaml: authorities.by_faction`; `sigma.py:2421 _power` | row's `authority` (parties, polity, church, none) | filled. **No row has `guild`** [CODE] |
| venue | `world_q.py:1623 place_of` | the place of the matter, else of the speaker | thin: a place only; the building (court, church, market) is not read [CODE] |
| audience | `world_q.py:2517 presence`; `sigma.py:2476 _watchers` | whoever stands at the place; row's `floor` | **empty in practice** (rooms of 2) [RUN] |
| the age | `sigma.py:2359 AGE = "plain"` | a constant | **uniform**; `age_of_faith`, `mercantile` never read |
| constitution | `world_q.py:10914` | the world | **uniform**: `crown` [RUN] |
| strife | `world_q.py:10938` | era conditions | empty at boot (`None`) [RUN]; not traced over play |
| **what the matter bears on** | `queries/person_q.py:3848 bearing`; `sigma.py:2487 _holds`, `:2712` | nothing | **empty** [CODE][RUN] |
| wants (pursuits) | `_holds`; `person_q.py:3869 care` | authored people | values filled but small (0-0.12), 51 distinct vectors among 100 [RUN]; **cannot bear on a matter** |
| convictions | same | authored people | **thin**: 3 names cover 282 of 295 entries [RUN]; cannot bear on a matter |
| needs, goals, ambitions | `_holds` docstring | nothing | **empty** (marked `[HOOK]`) |
| ties and stance | `person_q.py:3826 tie` | `Person.stance`, debts, shared faction | thin: stance empty for 65 of 100 [RUN]; kin and patron read 0 [CODE] |
| six attributes | `sigma.py:2546 _present` | authored people | **filled**, 1-6 [RUN] |
| head-count weight | `_present` | cohort weight | filled (1, 2, 4) |
| skill rank | `sigma.py:2580 _rank_key` | `Person.capability` | thin: `argue` none for 81 of 100, `law` none for 87 [RUN] |
| office rank / presiding order | `sigma.py:2421 _power` | seats | filled for office-holders |
| what he knows of the matter | `person_q.py:3905 believes` (true/false claims only) | his ledger | **empty**: 96 of 100 hold no such claim about another person [RUN] |
| stable bias of a judge | `sigma.py:2573 bias=0.0` | nothing | **empty** (`[HOOK]`) |
| traits `moved_by_*` | `sigma.py:635 _backed` | authored people | thin: 18 of 100; only for `argue` [RUN][CODE] |
| evidence: documents | `sigma.py:2495 _items_of` | Records he holds | at boot 7 (5 building works, 2 army rosters) [RUN]; grows in play; **not tied to the matter** [CODE] |
| evidence: office title | same | seats he holds | filled; irrelevant to most matters |
| evidence: sworn oath | same | 7 sworn edges [RUN] | thin; not tied to the matter |
| evidence: testimony, deed, rumour | same; `person_q.py:1024 proof_kind` | claims on the matter | **thin**: 7 of 8,717 claims have a proof kind at boot [RUN] |
| evidence: debt, precedent, confession, state of realm | `_items_of` docstring | nothing carried | **empty** (`[HOOK]`) |
| evidence: law, treaty | `rosters.yaml: matters` | a decree or covenant Record | empty at boot; all 6 covenants in play failed [RUN] |
| false evidence | `person_q.py:3918 false_items` | the speaker's lie | thin; forged Records are a `[HOOK]` |
| filed case exhibits | `sigma.py:1022, 1069` | the case file | empty: no case sat [RUN] |
| strain carried in | `world_q.py:1183 rattled_since` | this season's sittings | supplied by play |
| declared lean (votes) | `sigma.py:2596 public_lean`; `world_q.py:1439` | commitments to a motion | not observed |
| time allowed | `sigma.py:2432 _rite_of` | row `turns` + effort + strife | filled; most sittings end at the budget [RUN] |
| moves, silence, issues | `arrangements.yaml: rites` | data | filled (no content needed) |
| sentence | `arrangements.yaml: disposal`; `loop/effects_information.py:788 _eff_determine` | the row | data filled; computed cases can only give an oath of service [CODE] |

Forced-run check (300 random pairs per row): no evidence in any hand for conversation 530/600, interrogation 563/600, arbitration 499/566, legal trial 512/576. Parliament, council, election and succession show none **by design** (`admits: []`).

## Single roll [RUN, 1,120 random acts at boot, 28 verbs]

| input | state at boot |
|---|---|
| pool (actor's faculty) and opposition (the other person's) | filled |
| difficulty (verb row's level) | non-zero in 89% |
| rank gap · stakes · ceiling · watch | 34% · 7% · 3% · 2% |
| 25 other obstacle terms (standard, reception, grievance, scar, deference, garrison, cross-pressure, etc.) | **never non-zero** |
| leverage (effort, office, proofs, favour, regard) | **0 in all 1,120** |

This is boot state with random pairs and no chosen room, so it is a floor, not a picture of play. Body contests (fight, accept, capture, march) refused this builder, as they belong to other modules.

---

# (b) Contest content that was described and is not in the game

The owner's own statement of what should make contests differ, **[DOC]**, 2026-11-14 (recover with `git show 895dc0731^:proposals/2026-11-12-subsystem-audit-suite/proposals/2026-11-14-social-contest-jordan-rulings.md`):
> "proceedings ... have different types based upon what is at stake, what factions are involved, what the venue is, who the adjudicators are, who the audience is, how and what kind of arguments/speeches are presented and in what order, what what system is used to render a verdict, etc; from heresy trial to parliamentary debate to private negotiation to rallying a crowd etc"

Score against it: **order of speaking and verdict system are built**. Stakes of persons, factions, venue, audience and adjudicator character are empty or thin. Also ruled there: all influence verbs go through the contest (R3); simple telling is a short form (R6).

Status words: **ruled** (owner said it) · **designed** (written, not built) · **deleted** (written, then removed) · **none**.

| content | where written | status | should be owned by | what calls it up → what it changes |
|---|---|---|---|---|
| What each matter is about (tags on values) | `sigma.py:2712` hook; `proposals/2026-10-29-parliament-and-debate/2026-11-01-social-contest-matters-standpoints-and-fold.md` §3 | designed (18 families), no tag carrier; the position the code names (B27.05) is not in the current workplan files | a tag column per matter/charge in `rosters.yaml` | a case, motion or offer → who cares, which side they lean to, who must step down |
| Which court hears a case opened in play | `proposals/2026-12-07-strife-triggers-and-context-inputs/02_computed_case.md`; `2026-12-23-content-and-events/02_gaps.md` A | designed | `rosters.yaml` (by judge's seat) | `open_case` → sentence, proof rules, who attends |
| List of offences and a sentence for each | `2026-12-23-content-and-events/04_first_content.md` §2 | designed | `rosters.yaml` | a witnessed deed → a charge that can be tried |
| Reason to call a sitting; bench and accused learn the date | same, `02_gaps.md` A; `2026-12-23-verb-design` changes 8, 23 (branch `friendly-cannon`) | designed | `rosters.yaml: occasion_answers` | a waiting case → a sitting happens |
| Offence, custom or law as a thing that can be cited | `matters` roster has `law`, `precedent`; only Records can carry them | designed, no content | a new seeded Record set (charters, decrees) | a dispute → grounds to cite; a ruling → new precedent |
| Precedent, debt, confession, state of the realm as proof | `rosters.yaml: matters`; `_items_of` | designed, `[HOOK]` | carriers in `_items_of` | past sittings, oaths, strife → more to argue with |
| Six kinds of answer (deny, cite something incompatible, impugn motive, concede fact, concede harm, hand the error back) | `proposals/2026-09-05-proceedings-subsystem/03_PARAMETERS.md` §E.2; `arrangements.yaml:66` | **deleted** (B27.16, nothing read it); all six were courtroom only | `rosters.yaml` | an accusation → a real choice of defence |
| Every ruling announced to the world | same folder, `14_THE_WORLD_IN_THE_ROOM.md` §E.1a (owner: decisions "still get announced to the world"); key `disposal_reach` | **ruled**; key deleted. I did not check for another path that announces | `arrangements.yaml` + witness | a ruling → people it binds can react |
| Office gives extra acts and extra weight in some contests (king at a royal tribunal) | `2026-10-30-...primitives-and-kinds.md` R-31 | **ruled** ("both"); weight partly by `_power`, extra acts not seen | `offices.yaml` / `arrangements.yaml` | who sits → what he may do |
| Appeal to a different authority | same, R-34/35; `appeal_to: crown` on 8 rows | ruled; no computed case reaches it | `arrangements.yaml` | a lost case → second court |
| Judge's hidden leanings (Evidence/Consequence/Authority/Insinuation) | `registers/editorial_ledger.jsonl` ED-1062; `.designs/.../social_contest_v30.md` | **ruled** for the retired engine; live module has four other grounds and 4 traits | per-person data | who judges → which argument works |
| Judge types: expert, crowd, panel, none | `social_contest_v30.md` | designed; partly present (`close`) | `arrangements.yaml` | venue → which attribute matters |
| Faction styles and audience favour by faction | `social_contest_v30.md`; earlier table in `git show 803ece02f^:designs/debate_system_redesign_v1.md` §3.7 | designed, deleted from the live path | a faction column beside `constitutions` | factions present → which arguments land |
| Guild court, market court | content gaps A | none seeded; `commune` constitution weighs `guild` but no row has it | `arrangements.yaml` | a trade quarrel → a sitting |
| Heresy inquiry and excommunication as a staged process | `v30` §7.1, §7.3; `research/social_contest_procedures/02` | designed; two rows exist, no path in play | `arrangements.yaml` + offences | a preacher or rumour → inquiry → ban |
| Succession and election, each faction with its own electors | `v30` §7.2 | designed; rows exist, admit no evidence, matters doc reports every vacant seat in play is appointed | `offices.yaml` (electors) | a death → a contest for the seat |
| Parliament and council as fora | `arrangements.yaml`; see `08_orders_and_parliament.md` | rows built, never sat in my runs | — | a motion → a decree |
| Allies who speak or back you; envoys; advocates | `v30` §9.2; redesign §3.5; `03_PARAMETERS.md` "negotiation through envoys" | designed, not built (`interposed` deleted) | `arrangements.yaml` roles | a party's ties → help in the room |
| Preparation and investigation producing exhibits | `v30` §9.1 | partly built (case file) but no case sits | — | investigation → stronger case |
| Terms of a settlement, wagers, how long a duty lasts | `v30` §6.1; `term_required` | designed; key deleted; all 6 negotiations failed in my run | `arrangements.yaml: disposal` | a deal → obligations that expire or are broken |
| Asymmetric tribunal (accused has fewer moves) | redesign v1 §3.10; `03_PARAMETERS.md` | **built** (rites' `moves`) | — | listed so it is not rebuilt |

Proposals of 2026-09-04 (negotiation settlement, inquiry, consensus with unanimity; deleted 2026-10-06, `git show 75acd96cf^:proposals/2026-09-04-social-contest-branches/02_NEGOTIATION.md` and `03_`, `04_`) hold worked rules for splitting a bargain and for unanimous bodies that the live tree does not carry. [DOC, headings and openings only]

The first history (2026-03-25 onward) had ordinary social content the current head lacks: a named "resonant style" per important person, discovered by investigation (`git show f7d014a2a:compilation/stage9_social.md` §9.3); formal debate in four historical moulds (disputation, rhetoric, parliament, royal audience) with interruption and calling the vote (redesign v1 §2, §3.4). The first commit itself (`e2ab15477`) holds only a session log, with nothing on contests.

---

# (c) What nobody has designed

"Nobody" here means: I did not find it in the files listed in (d). Each line is **[DOC]** absence after search, not proof.

1. **Ordinary occasions.** No list of when people gather to argue: court days, market days, the lord's petition day, a sermon, a funeral, a feast. The design names Scene Slate triggers and a sermon once (`scale_transitions_v30.md:224`). The season-time proposal (branch `quirky-davinci`) imagines "a court day ... called at the market" but lists none.
2. **Local custom.** Nothing says how one place, people or trade argues differently from another: who speaks first, who may speak at all, what counts as proof there.
3. **Who counts as a witness.** No rule that a person's word weighs by rank, sex, faith, kinship or reputation.
4. **What a charter, title or law says.** No content for any document that could decide a dispute.
5. **What speakers argue about besides wrongs.** Disputes over land, water, inheritance, marriage, debt and price have family names (matters doc §3.3) and no way to arise.
6. **Why an onlooker attends**, and what a crowd wants.

## PROPOSED INFILL (historical practice; the owner has not asked for any of it)

| gap | proposal (data only unless noted) | analogue |
|---|---|---|
| matter tags | give each charge and motion 1-3 topics from a short closed list: revenue, war and peace, defence, supply, law, faith; for wrongs: what was done, against whom, why | Aristotle's deliberative and forensic topics, `research/social_contest_procedures/03_persuasion_mechanisms.md` §2.2-2.3 [DOC] |
| routine courts | each settlement holds a sitting on a fixed interval for small matters; a great sitting once or twice a year | English manor court about every three weeks, great courts and leet once or twice a year ([Manorial court](https://en.wikipedia.org/wiki/Manorial_court)) [WEB] |
| market court | a same-day sitting at a market or fair, merchants judging, quick rite | court of piepowders ([Court of piepowders](https://en.wikipedia.org/wiki/Court_of_piepowders)) [WEB] |
| settling without judgment | an appointed day where the parties try to agree before the court rules; success closes the case | loveday arbitration ([Loveday](https://en.wikipedia.org/wiki/Loveday_(arbitration))) [WEB] |
| proof by standing | a defendant with no document may clear himself by swearing with neighbours who vouch for him; they vouch for him, not for the fact. Uses ties, so it needs little new content | wager of law / compurgation ([Compurgation](https://en.wikipedia.org/wiki/Compurgation)) [WEB] |
| presentment | a body of sworn locals reports wrongs to the bench, giving cases a source that is not one accuser | manorial presentment juries (same as manor court) [WEB] |
| proof rules by forum | what each court accepts, and two witnesses for a church capital charge | `research/social_contest_procedures/02` §1 [DOC] |
| speaking order and secrecy | accuser first, reply until both rest; secret ballot in high councils | Venice, same folder `01` [DOC] |
| hostility to a court | changes whether, where and how fast it sits, not its rules | same folder `02` §3.5 [DOC] |
| appeal | always to another authority, never the same bench | same folder `02` "For the engine" [DOC]; already matches the owner's ruling |

---

## Order I would fill in (judgement, not measured)
1. Matter tags (one column; the channel is shown to work).
2. Which court a case goes to, and why a sitting is called.
3. Tie evidence to the matter.
4. Offences and a few seeded documents.
Faction and place flavour comes after these; today it would have nothing to act on.

---

# (d) What I did not check

- One world seed for all play runs; forced runs use one seed too. Nothing here shows what is impossible, only what did not happen.
- Forced runs use `verb='determine'` with the other person as the matter, rows play never reaches, and automatic move choice. A player's choices were not tested.
- Whether strife or constitution ever change during longer play.
- Why all six negotiations failed.
- Single-roll inputs during play (only at boot).
- `modules/social_contest/proceeding.py` was read; `evidence.py` corroboration effects were not experimented on.
- Design reading: `social_contest_v30.md` in full; infill and other `.designs` files by headings or parts; research files by their engine summaries and headings, not the 523-line rhetoric corpus or `by_lane/SC` in full; the deleted 2026-09-04 branches by openings only.
- History: searched by deleted and added file names and a few `-G` terms, not every revision of every file.
- Branch `verb-premise-check` showed no proposal changes against this one; `quirky-davinci` only by search terms.
- Canon: searched, found nothing on contest procedure beyond Hafenmark's parliamentary tradition (`canon/03_canonical_timeline.md:88`).
- Web sources are search summaries.
- Löwenritter, Risk Breakers and Parliament are in `08_orders_and_parliament.md`.
