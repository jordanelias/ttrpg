# Valoria workplan v18: the head

## Status: PROPOSED (2026-12-25). Not adopted. `workplans/valoria_workplan_v17.md` stays the active plan until the coordinating session adopts this one, which retires v17 in the same commit (§9). Resolves nothing at runtime (CLAUDE.md §0.05).
## Lane: IN, covering all nine lanes.
## Parts: this file (rules, approvals, tracks, order, launch) · `_part2` (the cards).

Written at Jordan's request, relayed by the coordinating session on 25 December: *"Fable will then identify all code
changes required in a manner that it is interdependently valid all directions such that there are no conflicts and
then produce a workplan that will spawn sessions to execute those fixes"*. The findings it answers are in
`proposals/2026-12-24-coordination/31_next_steps.md` (called `31` below), which this plan does not repeat.

**What this plan is for.** Five sentences a player would say, each made true in the played realm and shown by a run:
*a starving town gets fed · a wrong gets judged · a war ends · an order defied gets its giver's answer · what I am
told can be doubted.* Around them: one settled base, instruments that run, and nothing left built and unread.

**What it is not.** It adds no verb, building, person, card or office. Where a thing is built and unread it is
wired to the caller already planned or deleted (CLAUDE.md §0.2).

**Reviewed once.** One read-only critic checked the plan against both trees for owners, conflicts, order, undoing,
rule compliance and buildability; its twenty findings are applied in this text and were not themselves reviewed. It
ran nothing, and did not open pull requests 769, 775, 799 or the code behind WAR/3, WAR/4, CHOICE/1, PEOPLE/1 and
COUNCIL/2's chain.

**Evidence behind the cards.** Function names, roster keys and line numbers were located by four read-only
sessions on `main` `5bb1a1fe` and `claude/days-spine` `9df45413` and reported to me; I did not open each. A card's
first step is therefore always to confirm its owner exists as named; if it does not, `STOPPED`.
`[CONFIDENCE: medium — owners located by grep and partial reads, not by running]`

---

## 1. Approved for now

Jordan, 25 December, relayed: *"For all sessions requiring my approval: yes, approve for now so long as it is
rational and complies with premise"*. Each row is built as stated and can be reversed by him; a card that rests on
one says so. The ruling lifts no test, gate or CLAUDE.md rule.

| # | question | option taken | cards |
|---|---|---|---|
| A1 | The ninety-day season and its architecture wording (pull requests 775, 813) | merge; one base | all of wave 2 |
| A2 | Should the realm feed itself in an ordinary year? | yes: with no war and no card, no settlement starves | FOOD/1, FOOD/2 |
| A12 | (withdrawn after the critic's pass; see O6) | | |
| A3 | Who may declare war? | only the holder of a faction's head seat, where some seat of that faction can wage it (`10_decisions.md` V6) | WAR/1 |
| A4 | How far does Parliament bind the sovereign? | the built rule: a cession or a levy needs a council's recorded vote | COUNCIL/2 |
| A5 | Should armies whose roads cross meet? | yes | WAR/2 |
| A6 | Should an army's soldiers count as heads for holding a town? | yes | WAR/3 |
| A7 | Should public news travel at a rider's pace? | yes | KNOW/3 |
| A8 | Should a claim record when it was observed? | yes | KNOW/1 |
| A9 | May a report from a hated teller be disbelieved with nothing to the contrary? | yes | KNOW/2 |
| A10 | How far should regard move obedience? | graded across the opinions seen in play, by the three existing values | CHOICE/1 |
| A11 | Should a drought cut the sea catch? | no | FOOD/5 |
| A13 | Must a judge be at the court; is an ordered meeting one of the officer's five; is an office-holder out of reach of a passing word | the defaults built on the ninety-day branch stand | none |
| A14 | Three added requirement conditions (`31` §3) | added, beside the existing ones; none is removed or loosened | REQ/1 |
| A15 | Which treaties count as control; castes; the cast of 46 | the recorded defaults (`20_reconciled.md` §6 rows 3, 6, 7) | none |
| A16 | Should a beaten commander be able to be hurt? | yes, through the body path a fight already uses; no new way to die | WAR/4 |

**Left open, with why.** No card depends on any of these.

| # | question | why it is not approved by the ruling above |
|---|---|---|
| O1 | Requirement 5 counts 75 verbs, two of which (`knot`, `thread_read`) Jordan holds back | counting only verbs in the game narrows a gate, which the ruling does not lift; bringing them back reverses his hold of 18 December. Neither is mine to take. Requirement 5 cannot read met until he chooses. |
| O2 | May an office-holder die in a duel in the first season? | a standing test forbids it (`test_cr87`); allowing it edits the test, and forbidding it by rule would special-case season zero. Left red on the ninety-day branch, as it is. |
| O3 | May a second army march into a territory in the same season? | the cap of one is ruled (`ED-IN-0317`). Armies cannot converge until he lifts it. |
| O4 | `test_cr17_odds_weighting` (no value of the choice temperature satisfies it) | either the test's "largest" goes or choices become more random; both change a test or play he has not been shown. CHOICE/1 does not touch it. |
| O5 | Canon `GD-1` names two numbers the game no longer has | canon is his to amend. |
| O6 | Where does a petition about the holder of the realm's highest seat go? | nowhere today: no bench may judge its own holder, and no body over the King is built (the Court Parliament is recorded as unbuilt, `H-90`). Any answer builds a new body, which this plan does not do. The authored case ARC-47 stays a recorded gap; INST/1 lets the instrument finish past it. |

---

## 2. One base

**The ninety-day branch is not ahead of `main`: each holds work the other lacks.** `main` has 174 commits the branch
does not (peace by letter and envoy, the accord, the weather and grievance decks, pull request 885's rule that a
charge names an offence, the hunger that ends when a town empties). The branch has the day season. `git merge-tree`
of the two exits 1.

- **DAYS/1 is the first card of the plan** and is the coordinator's or the days session's: bring `main` into the
  branch, resolve, show two seasons at three seeds finish, merge into `main`. Its card lists what must survive.
- **Wave 1 starts at once on `main`.** Its cards edit only functions, rows and keys that are identical on both
  branches, so they merge either side of DAYS/1.
- **Wave 2 and later start from `main` after DAYS/1 and PINS/1.**
- **If the ninety-day season does not merge:** wave 2 starts from `main` as it is; WAR/2, KNOW/3 and DAYS/2 are
  dropped (their owners exist only on the branch); every other card stands, and COUNCIL/1 reads "once a season"
  where it says "the day it falls".

---

## 3. Rules for a build session

Carried from v17 §2 to §4, which this plan retires on adoption; changed where marked **(new)**.

**Start.** Put `/usr/bin/python3.11` first on PATH as `python` and `python3`; run `python tools/session_provision.py`;
check with `python -c "import numpy, yaml, xdist, pytest_timeout"`. Read CLAUDE.md §0, §0.1, §0.4 and §10, then your
card. Branch `claude/<track>-<n>` from the base your card names. The first commit's body names each function, roster
key or row you will edit: that is your write set, and it always includes your test file and any generated file your
edit changes, re-derived by its exporter.

**Build.** Confirm the card's owner exists as named. Write the test first and see it fail; it must observe game state
and sit in one lane. Edit only the write set; anything else is `STOPPED`. What you build ships switched on. No special
case for a named person, place or outcome. A value the card leaves to you is drafted and marked
`[ASSUMPTION; Jordan to correct]`; a missing decision is `STOPPED`. While working, run only your test file; one season
shows whether a thing happens. Commit and push at least every 30 minutes, `[skip ci]` on work in progress.

**Never.** Edit `CLAUDE.md`, `CURRENT.md`, `workplans/`, a handoff or ledger, `references/id_reservations.yaml`,
`engine/season/requirements.yaml`, `engine/season/tests/_realm_goldens.py`, `references/test_lane_caps.yaml`,
`runs/results.json` or `engine/engine_params/oracle_pins.json`, unless your card is the one that owns it. Skip, delete
or loosen a test, or re-record a stored result. Hand-merge `season_registries.json` or `sim_params.json` (take a side,
re-run the exporter). Rebase, force-push, `--no-verify`, merge your own pull request. Arm a timer, poll, subscribe to a
pull request or read CI. Start a second review or an audit nobody asked for. Set any value but the one your card
names.

**Finish.** Merge the base in. One `methodology-close` over the diff against the card (`ED-IN-0502`), sized to the
change; its fixes are not themselves reviewed. Its one test run is `python tools/tests_for_diff.py --suite <suites>
--run`. Open a pull request into `main` whose body opens with the PASS block. Send the coordinator one line and end
the turn.

**The PASS block:** `base:` · `files:` · `tests:` (command and last line) · `failing:` (each id, and the same test on
base) · `hash:` (`PYTHONHASHSEED=0 python -m engine.season.harness.arc --seed 0 --seasons 2 --threads`, before and
after, EQUAL or the mover) · `played:` (the card's command beside the same on base) · `close:` · `rests on:` ·
`assumed:` · `for others:` · `undone:`.

**(new) The `played:` verdict is a reader's, not the builder's.** For a card that changes play, the coordinator
hands the branch and the card's *Wrong if* sentence to a READ session, which writes what it expects first, runs the
built realm at seeds 0 to 2, and reports only whether that sentence holds. It reviews nothing else and is not a
second review (CLAUDE.md §0): it is the one observation of the card's own falsifier, made by someone who did not
build it. One read per card.

**Messages** to the coordinator, one line and a link, beginning with one of: `COMPLETE <branch> <PR> <head sha>` ·
`STOPPED <branch> <the one question>` · `RED <test id> <first bad merge sha>` · `REPORT <track> <one line>`.

**Merge checks** (the coordinator's; no CI is read): the session is on the claims table; `git merge-tree` exits 0 and
no function the item edits has changed on `main` since `base:`; the diff is inside the write set; every `failing:` id
fails on base or is a stored result whose mover is named; no test was weakened; `hash:` and `played:` are filled;
it rests on a ruling, a row of §1 or a `COORD/` file; one close ran; **(new)** the reader's line is attached.
A new red on `main` goes to the session that merged it, ahead of its next item; unrepaired in 90 minutes, the merge is
reverted.

---

## 4. Tracks, and what each alone may edit

A track is one session's ordered line of work. **Sharing a file is normal; sharing a function, a roster key, a
fixture key or a table row is not.** Where a card needs something another track owns, it asks that track by name
through the coordinator (`STOPPED`), and does not edit it.

| track | owns (no other track edits these) | lane |
|---|---|---|
| DAYS | the merge of `claude/days-spine`; `loop/driver.py`; `loop/calendar.py` but `due_days`; `loop/post.py` but `send`; nothing in `loop/encounter.py` | IN |
| PINS | `tests/_realm_goldens.py`, `runs/results.json`, `engine/engine_params/oracle_pins.json`, `references/test_lane_caps.yaml`, the stored constants in the test files listed on its card | IN |
| READ | nothing; READ/1, REQ/1 and READ/2 alone edit `engine/season/requirements.yaml`, in that order | IN |
| INST | `harness/corpus_run.py`, `harness/chronicle.py`, `harness/play_surface.py`, `decision/sheet.py::offer` | IN |
| PROMPTS | **`rosters.yaml: occasion_answers`**, **`queries/world_q.py::questions_for`** and `OCCASION_TERMS`, whole | IN |
| OFFER | **`decision/options.py::_opening_set`** and **`_derive_operand`**, whole | IN |
| FOOD | `rosters.yaml: site_yield`, `subsistence_weight`; fixture keys `famine_loss`, `regrow_seasons`, `stakes_ob`; `loop/matter.py::matter` (the weight blocks) and `_hardship_crossings`; `world_q.py::produce_input`, `modules/settlements/produce.py::produce`, `queries/inputs.py::ProduceInput`, `places_in_need`, `larders_to_requisition`, `failed_harvest_at`; `_eff_requisition`, `_eff_transfer`, `_eff_exchange`; the `requisition`, `transfer`, `exchange` rows | SE |
| COUNCIL | `_eff_convene`, `_eff_determine`, `_eff_speak`; `world_q.py::sittings_before`, `parties_before`, `docket_question`, `courts_of`, `matters_awaiting`, `consented`, `confirming_resolutions`, `members_of` (new, from pull request 799); `rosters.yaml: consent_acts`; `offences.yaml` and `data/content.py::offences`; `arrangements.yaml` | SC |
| JUSTICE | `world_q.py::petition_venue`, `carried_matter`, `accusables_held`; `loop/matter.py::dock_petitions`; `person_q.py::charge_offence`; `_eff_carry`, `_eff_open_case`, `_eff_petition`, `_eff_dispatch`; `state/gate.py::scope_reaches`, `may_determine`; `order_kinds.yaml` and its loader | SC |
| WAR | `_eff_declare` and the `declare` row; `state/gate.py::may_wage` and the new predicate beside it; `world_q.py::at_war`, `war_targets`, `grievance_creeds`, `claim_creeds`, `occupying_faction`, `marching`, `withdrawal_rung`, and WAR/5's new query; `loop/effects_combat.py::_eff_march`, `_army_aftermath`; all of `loop/encounter.py`; `loop/calendar.py::due_days`; `_eff_covenant`, `_eff_commit`, `_eff_surrender`, `_eff_release` | FA |
| KNOW | `state/carriers.py::Claim`; `world_q.py::contradicted_tellers`; `loop/witness.py::witness`; `epistemic.py::_ch_reach`; `loop/post.py::send`; `rosters.yaml: witness_channels` (but the two reach rows for `hunger.began` and `dearth.began`, which are FOOD/3's); `person_q.py::teller_weight`, `refracted_confidence` | WR |
| CHOICE | `decision/choose.py`; fixture keys `choice_temperature`, `stance_gain`, `stance_scale`, `hostile_stance_gain` | IN |
| PEOPLE | `boot/realm.py::build_realm` (the placement block), `seed_grievance`, `draw_tension` | IN |
| ARCH | the text of `architecture/` | IN |

**The four single owners that most cards meet.** `questions_for` stamps every occasion; `occasion_answers` names
what answers it; `_opening_set` forms every offer; `DEFAULT_FIXTURES` is one literal. So: a card that needs a new
prompt writes its *producer* (the query that finds the people it applies to) and hands PROMPTS the row and the stamp
line by message; a card that needs an offer changed hands OFFER the change; a fixture key is edited only by the track
that owns it above, one key a commit.

**Shared files, and the order inside each.**

| file | order |
|---|---|
| `queries/world_q.py` | by function, per the table above. Two cards never hold one function at once. |
| `rosters.yaml`, `verb_table.yaml`, `data/fixtures.py` | by key or row. After a row edit, re-derive `season_registries.json`; on a merge conflict in that file, take a side and re-derive. |
| `loop/effects_information.py` | `_eff_declare`, `_eff_covenant`, `_eff_commit`, `_eff_surrender` WAR · `_eff_carry`, `_eff_open_case`, `_eff_petition` JUSTICE · `_eff_determine`, `_eff_speak` COUNCIL |
| `loop/effects_governance.py` | `_eff_convene` COUNCIL · `_eff_requisition` FOOD · `_eff_release` WAR · `_eff_revoke`, `_eff_confer`, `_eff_pardon` nobody in this plan |
| `loop/matter.py` | `matter` and `_hardship_crossings` FOOD · `dock_petitions` JUSTICE |
| `rosters.yaml: occasion_answers` | PROMPTS only. A new occasion's name also goes in `OCCASION_TERMS`, or the loader refuses it. What decides which prompt a person answers is the position of its stamp in `questions_for`, not the order of rows in the file. |
| `state/gate.py` | `may_wage` and its neighbour WAR · `scope_reaches`, `may_determine` JUSTICE |
| `loop/effects_combat.py::_eff_march` | one function: WAR/4 only; WAR/2 edits `loop/encounter.py` |
| `loop/witness.py::witness` | one function: KNOW/1, KNOW/2 in that order |
| `engine/season/requirements.yaml` | READ/1, then REQ/1 |

**Stored results.** Almost every card moves the seeded hashes. Nobody but PINS re-records. A card lists the stored
results its change moves under `failing:` with itself as the mover. PINS re-records once per closed wave (§5).

**Ids.** Build sessions allocate none. Hole rows and ledger rows a card would have written go in its pull request
under `for others:`; the coordinator writes them from v17 §5.3's blocks, which stand.

---

## 5. Order

```
now        DAYS/1 ─────────────────────────────┐
           wave 1 (on main): INST/1  FOOD/1  WAR/1  READ/A  ARCH/1 (after 775)
                                               │
merge      DAYS/1 lands ── PINS/1 ── READ/1 ───┤
                                               │
wave 2     PROMPTS/1   JUSTICE/1   COUNCIL/1   FOOD/2   FOOD/5   WAR/2   KNOW/1   PEOPLE/1   OFFER/1   INST/2
           then PINS/2
           (each track then runs its own cards in order)
                                               │
wave 3     COUNCIL/2  COUNCIL/3  JUSTICE/2  JUSTICE/3  FOOD/3  FOOD/4  WAR/3  WAR/4  WAR/5  KNOW/2  KNOW/3
           PROMPTS/2..5  PEOPLE/2  DAYS/2
                                               │
last       CHOICE/1 ── INST/3 ── PINS/3 ── REQ/1 ── READ/2 (the nine, and the five sentences)
```

**What waits on what** (every input a card needs is made by a card before it):

| card | waits on | because |
|---|---|---|
| PINS/1 | DAYS/1; wave 1 merged or returned | every stored result moves at the merge |
| PINS/2, PINS/3 | wave 2 closed; wave 3 and CHOICE/1 closed | one re-recording per closed group |
| READ/1 | PINS/1, INST/1 | reads the nine on the settled tree; five conditions need `corpus_run` |
| every wave 2 card | DAYS/1 | its owner differs between the two branches |
| PROMPTS/1 (dismissal) | nothing more | its producer `world_q.recalls` exists |
| PROMPTS/2 (relief) | READ/A's first finding; FOOD/3 if the finding is "the lord does not know" | the row `needy` exists; what is missing is not yet known |
| PROMPTS/3 (peace) | WAR/5 | WAR/5 writes the producer |
| PROMPTS/4 (dearth) | nothing more | wires `failed_harvest_at`, which exists |
| PROMPTS/5 (withdrawal) | WAR/2 | the stamp exists; the day it reads comes from WAR/2 |
| JUSTICE/1 | DAYS/1; READ/A item 2 | the cause is not established |
| JUSTICE/2 | JUSTICE/1, DAYS/1 (brings pull request 885), READ/A item 3 | the same queries |
| JUSTICE/3 | PROMPTS/1 | an order's answer must have a consequence before its kind matters |
| COUNCIL/2 | COUNCIL/1 | a council must be able to decide before its decision can license |
| COUNCIL/3 | COUNCIL/1, JUSTICE/2 | a sentence needs a determined case |
| FOOD/2 | DAYS/1; READ/A item 4 | `matter` differs between the branches; the cause is not established |
| FOOD/3 | READ/A item 1 | the cause is not established |
| FOOD/5 | DAYS/1 | the weather deck is on `main` only |
| FOOD/4 | COUNCIL/2 | tuning a roll nobody is licensed to make shows nothing |
| WAR/3, WAR/4 | WAR/2, then WAR/3 | one session, in order; WAR/2 is skipped if the ninety-day season does not merge |
| WAR/5 | WAR/1; DAYS/1; READ/A item 5 | reads who heads a faction; peace is on `main` only |
| KNOW/2 | KNOW/1 | one function |
| KNOW/3 | KNOW/2; DAYS/1 | one session; `loop/post.py` is on the branch only |
| PEOPLE/2 | PEOPLE/1; DAYS/1 | one session; the grievance deck is on `main` only |
| CHOICE/1 | every card that changes what is offered | tuning before that is wasted (v17's rule, kept) |
| INST/3 (the player's offer) | OFFER/1, PROMPTS/5 | groups what those settle |
| REQ/1 | READ/1; COUNCIL/2, JUSTICE/2, WAR/5 | same file; its conditions read what those cards make happen |

**Nothing undoes anything.** Checked pair by pair: FOOD/1 raises a yield and FOOD/2 lowers growth, both toward A2;
WAR/1 narrows who declares and WAR/5 prompts only those it leaves; JUSTICE/2 narrows who is offered a case, and leaves who may be challenged
to a duel as it is; KNOW/2 lowers belief and CHOICE/1 does not read belief; COUNCIL/2 keeps the licence
that GOODS/2 (merged) and `10_decisions.md` O6 kept. No card removes an assertion: where a test states an old rule
the card names it under *Tests that change*, and there are four (FOOD/1, FOOD/5, WAR/1, KNOW/1).

**PINS groups.** PINS/1: DAYS/1 and wave 1 · PINS/2: wave 2 · PINS/3: wave 3 and CHOICE/1.

**Sessions at once.** Wave 1: six. Wave 2: ten build, two READ. That is the ceiling; a track never has two
sessions.

---

## 6. First launch wave

Base for all: `main` at its tip. Each is one session. Cards are in part 2.

| session | card | model | size | first message |
|---|---|---|---|---|
| days | DAYS/1 | Opus | L | the card; it is the existing days session if that is still open |
| inst | INST/1 | Sonnet | S | the card |
| food | FOOD/1 | Sonnet | S | the card |
| war | WAR/1 | Opus | M | the card |
| read-a | READ/A | Sonnet | M | the card; changes no file |
| arch | ARCH/1 | Sonnet | S | the card; starts when pull request 775 is on `main` |

---

## 7. The launch prompt

Paste, with the four fields filled. The card goes in whole, because `main` may not hold this plan.

```
You are a build session for Valoria (jordanelias/ttrpg), working one card of workplan v18.
Coordinator: session_01Ub36iMCum4EvtmubSDHb6d. Report only to it, with send_message.

TRACK AND CARD: <track>/<n>
BASE: <branch or sha>
BRANCH TO CREATE: claude/<track>-<n>
MODEL NOTE: <Sonnet | Opus>, effort high.

Read CLAUDE.md §0, §0.1, §0.4, §10 first. Then follow these rules exactly:
<paste §3 of workplans/valoria_workplan_v18.md>

What your track alone may edit, and what belongs to others:
<paste your track's row of §4, and the "four single owners" paragraph>

YOUR CARD:
<paste the card from workplans/valoria_workplan_v18_part2.md>

Approved-for-now choices your card rests on:
<paste the rows of §1 the card names>

First step: confirm each function, key or row your card names exists on your base (git grep -n). If one does not,
send STOPPED with what you found and end your turn. Do not arm a timer, subscribe to a pull request, or read CI.
When the pull request is open, send COMPLETE and end your turn.
```

For a READ session, replace the rules paragraph with: *"You change no file. Write what you expect to see before you
read any code or note. Then run. Report what you saw beside what you expected, with the command."*

---

## 8. What is not in this plan, and why

- **Anything new:** verbs, buildings, people, cards, offices, the threadwork verbs, castes, a treaty record.
- **The words of an authored aim.** They are shown to the player and read by no decision; the aim acts through the
  person it is tied to. That is a label, not an inert mechanism. Whether an aim should name its object is content.
- **What an interview says.** It is read (as a term of the obstacle); only two comments are stale. The owner fixes
  them in passing.
- **A second march into a territory; an office-holder's death in season one; `test_cr17`; requirement 5's count;
  `GD-1`; a room for a petition against the King.** Open (§1).
- **Pull request 873** (a man found absent is named in no `with` operand). Recorded as staying out
  (`10_decisions.md`: "no exemption narrows a test").
- **The battle module's ordering by numbers** (6,000 against 3,000) and the two mass-battle tests recorded as
  Jordan's (`H-1523`, `test_per_cell_break_subsumes_the_body_level_one`). They need his values.
- **The Godot client.** The other repository.
- **The season's cost on the ninety-day branch** beyond DAYS/2's one reading. No hot spot is known; a card without
  one would be a search.

---

## 9. Adoption (coordinator only)

In one commit: this plan's status line and a new `ED-IN` row; v17's five files deleted, each with an exact `FORK:`
row, after each card v17 still holds open is on a card here, in §8, or dropped with its reason in the commit body;
`CURRENT.md` and `HANDOFF_IN.md` point here; `skills/methodology-execute` and `methodology-close` point here;
`COORD/claims.md` given a row per card. v17 §5.3's id blocks are carried into this file's §4 at that commit.
