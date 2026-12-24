# Valoria workplan v17: the head

## Status: ADOPTED 2026-12-24 by the coordinating session, whose call Jordan made it (§1, instruction 3); `ED-IN-0519`, which retires v16. Its choices are the coordinator's and the drafting sessions', not Jordan's rulings, except where his words are quoted. Resolves nothing at runtime (CLAUDE.md §0.05).
## Lane: IN, covering all nine lanes. The one active plan for every lane (CLAUDE.md §2).
## Ends: 2026-12-25 07:59 UTC. All times are UTC and are targets.
## Parts: this file (rules) · `_part2` time · `_part3` verbs · `_part4` content and people · `_part5` instruments and repairs.

**If you are a build session, read §2, §3, your row in §5 and your card. Nothing else here is needed to start.**
v16 is retired: where this plan cites it, read `git show 806545a96:workplans/valoria_workplan_v16.md` (or `_part2` to `_part5`).

Marks: **[DEFAULT: Jn]** Jordan has not answered; this is what we do until he does (§8). **[I]** our inference.
`COORD/` means `proposals/2026-12-24-coordination/`. Paths starting `loop/`, `decision/`, `queries/`, `data/`,
`boot/`, `harness/`, `state/` or `tests/_realm` are under `engine/season/`; so are bare `rosters.yaml`,
`verb_table.yaml`, `epistemic.py` and the other season files.

---

## 1. Jordan's instructions, 2026-12-24, verbatim

Recorded in `COORD/00_register.md`, which owns them.

1. > This is the new coordinatiom season for all open sessions/branches/PRs. Once the open ones are individually complete in terms of proposals and findings, you will collate all that work into this session, using their scratchpad as reference as required, and organize it logically. Fable! will then carefully adjudicate reconcile unify and orchestrate all of that work to ensure it is logically coherent, and then Opus will plan out how to code everything required in a parallelized manner for a new workplan where we can fan out sessions for fast building for Sonnet to execute
2. > All open sessions are allowed to use Fable to carefully interrogate ideas/concepts/proposals as well as to unify/orchestrate/reconcile/design contents
3. On who adopts the plan: "nope. it's yours now."
4. > as soon as new workplan has been carefully written then reviewed for accuracy and quality, spawn all agents to work on it
   >
   > use workplan v16 as example for how to allow for many agents
   >
   > our goal is to work as much as possible across as many sessions as possible to maximize work with goal of using up all tokens by 23:59 December 24 PST
5. On merging the build sessions' pull requests into `main`: "yes, merge them into main yourself as they pass"

Instruction 5 covers build pull requests only, not the design ones (#768 to #774) [DEFAULT: J1]. Work means items in this
plan or real defects in the tree, never findings made up to spend tokens (CLAUDE.md §0). His rulings on the game are quoted on the cards that use them;
the full list is `COORD/01_rulings.md`, and his short answers relayed by other sessions are tabled in `COORD/00_register.md`.

---

## 2. Rules for a build session

**Words.** A *track* is one session's line of work, with one set of functions it owns. An *item* is one card: one change, one
branch, one pull request, a few hours at most. A *reader* session runs things and changes nothing.

### 2.1 Start

1. Put `/usr/bin/python3.11` first on PATH as `python` and `python3`, then run `python tools/session_provision.py`. Hashes read under
   3.13 differ and do not count. Check with `python -c "import numpy, yaml, xdist, pytest_timeout"`: the script reports nothing when it fails.
2. Read CLAUDE.md §0, §0.1, §0.4 and §10, then your card.
3. Branch `claude/<track>-<n>` from `main`'s tip. If the item needs your own previous item and that is not merged yet, branch from it and
   merge `main` in once it lands.
4. The first commit's body names each function, roster key or table row you will edit. That is your write set. It always includes your track's hole rows,
   your item's test file and the generated files your edit changes, re-derived by their exporters.

### 2.2 Build

5. Write the test first and see it fail. It must observe game state and belong to one lane (CLAUDE.md §0.1 pt 3).
6. Edit only your write set. If you need anything else, send `STOPPED`: do not edit it.
7. Whatever you build ships switched on (CLAUDE.md §0.2). No special case for a named person, place or outcome.
8. A missing value that the card leaves to you is drafted, marked `[ASSUMPTION; Jordan to correct]`, and listed in the pull request. A missing
   **decision** is `STOPPED`.
9. While working, run only the test file covering your edit. For whether a thing happens at all, one season is enough.
10. Commit and push after each step, and at least every 30 minutes, with `[skip ci]` in work-in-progress subjects. Only pushed work survives.
11. If the item still fails after one repair, push it, say why, and send `STOPPED`.

### 2.3 Never

- Edit: `CLAUDE.md`, `CURRENT.md`, `workplans/`, any handoff or ledger, `references/id_reservations.yaml`, `requirements.yaml`,
  `tests/_realm_goldens.py`, `references/test_lane_caps.yaml`. Put the line you would have written in the pull request.
- Skip, delete or loosen a test to get green, or re-record a stored result to hide a change.
- Hand-merge `sim_params.json` or `season_registries.json`. Take either side, then run `python tools/export_sim_params.py --build` or
  `python tools/export_season_registries.py --build`.
- Edit `modules/combat/*.py`, `engine/dice_engine/*.py` or `combat_engine_v1.json` without saying so in the pull request: after L2 merges, any such edit makes the battle contact table stale again.
- Rebase, force-push, use `--no-verify`, or merge your own pull request.
- Arm a timer, poll, subscribe to a pull request or read CI (CLAUDE.md §11). This includes `methodology-execute`'s checkpoint timer: rule 10 replaces it here.
- Start a second review, or an audit nobody asked for.

### 2.4 Finish

12. Merge `main` into your branch.
13. Run **one** `methodology-close` over the item's diff, against its card. This is Jordan's ruling `ED-IN-0502` (a full close on every
    build session's pull request): one close per pull request, none after it, and its fixes are not themselves reviewed.
    Skip its CI steps (rule: no session reads CI).
    The close's one test run is your suites: `python tools/tests_for_diff.py --suite <your suites> --run`, not the whole season lane.
    A card's suite `X` means `X_season`; `mb` adds `mass_battle` and `sc` adds `social_contest`. If a fix follows, re-run
    only what the fix reaches.
14. Open a pull request into `main` whose body holds the PASS block (§3.1). If `gh pr create` is refused, use
    `gh api -X POST repos/jordanelias/ttrpg/pulls`.
15. Send the coordinator one message (§4.2) and end your turn. The reply brings your next item.

---

## 3. What "pass" means

### 3.1 The PASS block, at the top of the pull request body

| line | holds |
|---|---|
| `base:` | the `main` sha you merged in |
| `files:` | output of `git diff --name-only <base>...HEAD` |
| `tests:` | the exact command and its last output line |
| `failing:` | every failing test id, each with the result of the same test on `<base>`; or `none` |
| `hash:` | the `hash=` value of `PYTHONHASHSEED=0 python -m engine.season.harness.arc --seed 0 --seasons 2 --threads`, before and after, and EQUAL, or the change in this item that moved it |
| `played:` | `PYTHONHASHSEED=0 python -m engine.season.harness.aperture 2 --seeds 0 1 2` (or the card's command), beside the same command on `<base>` |
| `close:` | that the one `methodology-close` ran, on which sha, and what it changed |
| `rests on:` | the ruling id, or the row of `COORD/20_reconciled.md`, `11_time.md` or `13_content.md`. Cite a ruling not yet on `main` here, never in a file |
| `assumed:` | every `[ASSUMPTION; Jordan to correct]` |
| `for others:` | the caps, handoff, requirement or ledger lines you did not write (§2.3) |
| `undone:` | what is not done or not checked |

An item that is text, data or a reading writes `n/a: <why>` for the test written first, `hash:` and `played:` where they cannot apply.

### 3.2 The coordinator's checks

The coordinator merges when all eight hold. It reads no CI.

1. The pull request belongs to a session on the claims table, and the message's sha is its head.
2. `git merge-tree --write-tree origin/main origin/claude/<branch>` exits 0, and no function the item edits has changed on `main` since `base:`.
3. The files, and the functions in shared files, are inside the card's write set.
4. The tests ran, and every id under `failing:` also fails on `base:`, or is a stored result whose mover this item names under `hash:`.
5. No test was weakened: the diff of its test files is read for removed asserts, new `skip`, `xfail` or `approx`, and looser bounds.
6. `hash:` and `played:` are filled. The act the card names happens in at least 2 of 3 seeds and more often than on the base, or the line names the unmerged item
   the reading waits for. A repair gives the test's result before and after, and the cause.
7. What it rests on is a ruling or a row of `COORD/20_reconciled.md`, `11_time.md` or `13_content.md`.
8. One close ran.

Then: `gh api -X PUT repos/jordanelias/ttrpg/pulls/<n>/merge -f merge_method=merge -f sha=<head>`. A merge commit, never squash or rebase.

If a check fails, the pull request goes back with that one reason. Checks 4, 6 and 8 rest on the session's word; the readers (READ-1, READ-2) test it on `main`. A
session whose result does not reproduce has its next pull request re-run before it merges.

**After a merge.** A new red on `main` goes to the session that merged it, ahead of its next item. Not repaired in 90 minutes, the merge is reverted and the item
returns to the queue. The season lane is run by READ-1 on `main` and not by each session, so a break outside a session's suites is seen after its merge.

---

## 4. How tracks are claimed, run and reported

### 4.1 Claims

Two files on the coordinating branch `claude/ecstatic-meitner-s2rpsu`, written only by the coordinator:

- `COORD/claims.md`: one row per item: track, item, session, branch, base sha, state, pull request, merge sha.
- `COORD/known_reds.md`: test id, owner, since which merge (§7).

A session's first message from the coordinator is its claim. It carries the whole card, because `main` may not hold this plan [DEFAULT: J1]. No session
claims for itself, and none works an item the coordinator has not given it.

### 4.2 Messages

Sent with `send_message` to `session_01Ub36iMCum4EvtmubSDHb6d`. One line and a link:

| message | when |
|---|---|
| `COMPLETE <branch> <PR> <head sha>` | the pull request is ready to be checked |
| `STOPPED <branch> <the one question>` | outside the write set; a missing decision; a failed repair; an id block used up. Push first |
| `RED <test id> <first bad merge sha>` | a reader found a new failure on `main` |
| `REPORT <track> <one line>` | a reading, or a notice another track needs |

A message begins with one of these words, never with `/`. After sending, end the turn.

### 4.3 The coordinator's round

It acts only when a message arrives, and does the whole round each time, then ends its turn. It arms no timer.

1. Fetch. Check every `COMPLETE` waiting (§3.2). Merge what passes, first the items others wait for.
2. Tell each session whose wait has ended.
3. Answer each `STOPPED` from this plan or its adjudication file; if neither answers it, drop the item to the queue as "not ready".
4. Give the sender its next item: its own track's next card, else the first in §6 whose write set nobody holds. After about three items, or if it repeats itself, use a fresh session.
5. Look at last pushes: `git for-each-ref --sort=-committerdate refs/remotes/origin/claude`. A claimed branch silent for 90 minutes gets one message; still silent at
   the next round, its item goes to another session, starting from the last push.
6. Update the two files, and push.

**If the account's limit stops everything** [DEFAULT: J2]: nothing here can wake itself. On resuming, read the claims table and wake sessions in this order: READ-1,
OFFER, REFUSE, DAYS, then the rest. If limits return, stop GOODS, EVENTS and PEOPLE first.

---

## 5. The tracks, what each owns, and its ids

A **bold** name has one owner: no other track edits it, whatever its card needs. An owner's card may be asked for by name: "OFFER, please add X" is a `STOPPED`
message. Sharing a file is normal; sharing a function, a roster key or a table row is not. A new helper goes beside the function it serves, not at the end of the file.

This table is provisional [I]. `COORD/20_reconciled.md` settles any function claimed twice; the cards follow it, and a card wins over this table.

| track | part | lane | owns | its first merge waits on | hole ids |
|---|---|---|---|---|---|
| DAYS | 2 | IN | its own branch `claude/days-spine` (below) | J6, and the 22:00 test (§9) | H-2321..2360 |
| SPANS | 2 | WR | L8's module, `harness/chronicle.py`, `arc.py`, `strife.py`, and the era, trouble and ending functions of `world_q.py` | L8, its first item, running | H-2281..2300 |
| PROMPTED | 2 | IN | `state/attribution.py`; `loop/resolve.py::_occasion_ids` and `_act_events`; `rosters.yaml: standing_occasion_opened_by` | nothing | H-2301..2308 |
| HARDSHIP | 2 | SE | the hunger and dearth crossings in `loop/matter.py`; their two rows in `world_q.py::ERA_CONDITION_READERS` | SPANS' first | H-2309..2320 |
| ARCH | 2 | IN | the amended text in `architecture/` | J6 (merge held) | none |
| OFFER | 3 | IN | **`decision/options.py::opening_set` and `_opening_set`** | L4, then L5's second | H-1721..1760 |
| PROMPTS | 3 | IN | **`rosters.yaml: occasion_answers`**; its stamps in **`queries/world_q.py::questions_for`** | L4; each row's producer | H-1761..1800 |
| REFUSE | 3 | IN | **`loop/resolve.py::_fold`**, **`queries/world_q.py::WorldReader`**, `data/requires.py` | L4, then L5's second | H-1801..1840 |
| NOTICE | 3 | WR | **`epistemic.py::notice`**; delivery in **`loop/witness.py`**; `rosters.yaml: read_to_addressee` after L5 | L4 for its first; L5's first for its second | H-1841..1880 |
| CHOOSE | 3 | IN | `loop/deliberate.py`, `decision/choose.py` | L5 | H-1881..1920 |
| COURTS | 3 | SC | the court effects in `loop/effects_information.py` and `effects_governance.py`; the venue functions of `world_q.py` | REA-1 | H-1921..1960 |
| ORDERS | 3 | FA | the order and seat effects | nothing | H-1961..2000 |
| NEWS | 3 | WR | `queries/person_q.py::said_of`, `lie_said_of`, `lossy_copy`; `_eff_argue`, `_told_items` | nothing | H-2001..2040 |
| BONDS | 3 | FA | `world_q.py::_covenant_strength`; the bond effects; `_eff_commit`, `_eff_covenant`, `_eff_conspire` | nothing | H-2041..2080 |
| ARMY | 3 | MB | `modules/mass_battle/`, `loop/effects_army.py`, `boot/realm.py`; `field_input` | nothing | H-2081..2120 |
| WAR | 3 | FA | `loop/sides.py`, `loop/effects_combat.py`; the war functions of `world_q.py`; `_eff_challenge`, `_eff_declare`, `served_at` | nothing | H-2121..2160 |
| GOODS | 3 | SE | `venues.yaml`; the work and care rows of `verb_table.yaml`; `_eff_requisition`, `_eff_tend`, `contest_input` | nothing | H-2161..2200 |
| PEOPLE | 4 | IN | `goals.yaml`, `cohorts.yaml`, `offices.yaml`, `references/npc_registry.yaml`, `references/names_index.yaml` | X, except NAM-1 and PAR-1 | H-2201..2240 |
| EVENTS | 4 | WR | `tensions.yaml`, `data/tensions.py`, `loop/matter.py`, `arrangements.yaml`, `instruments.yaml` | X, except NAM-1 and PAR-1 | H-2241..2280 |
| READ-1, READ-2 | 5 | none | nothing: they change no file | | none |
| PINS | 5 | IN | **`tests/_realm_goldens.py`**, **`references/test_lane_caps.yaml`** | a closed group (§5.2) | none |
| L1 to L6, L8, B1, X, and the six repair sessions | 5 | none | already running; write sets in `COORD/claims.md` | their own checks; L4 to L6 also wait for the adjudication to confirm the design | none |

Content roster rows (offences, kinds of order and the like) go under new keys of `rosters.yaml`, each key owned by the one card that adds it. `COORD/13_content.md` supplies the split.

**DAYS.** The ninety-day season changes how often everyone acts, so it is built on one branch and merges once. One session holds `loop/driver.py`,
`deliberate.py` and `calendar.py` there; up to three others open their pull requests into `claude/days-spine`, and the holder merges those. Adoption does not create that branch: the DAYS-CORE session creates it from `main` when it starts. CHOOSE's edits to
`deliberate.py` go to `main` as usual; the DAYS holder takes `main` in every few hours.
Until DAYS merges, nobody tunes what a reason is worth: a prompt that is offered and outscored is recorded, not re-weighted.

### 5.1 Which file supplies what this head leaves open

| subject | file under `COORD/` | used by |
|---|---|---|
| the shared calls between sources | `10_decisions.md` | all |
| time, seasons, spans, endings | `11_time.md` | part 2 |
| verbs: courts, orders, seats · news, papers, bonds · force, land, goods | `12_verbs.md` | part 3 |
| content, people, institutions | `13_content.md` | part 4 |
| one function or prompt claimed by two of them | `20_reconciled.md` | all |

A file not yet written when a card needs it means the card is "not ready". It joins §6 and holds up nothing else.

### 5.2 Groups for re-recording stored results (CLAUDE.md §2)

(1) repairs, L1 to L6, L8, B1 and X · (2) the corrections: OFFER, REFUSE, NOTICE, NEWS and the effect repairs · (3) the prompts · (4) DAYS · (5) content.
The coordinator closes a group. PINS then re-records once on `main`'s tip, naming each change that moved a result. In between, a stored realm result or the
lane-count check may read red; that is expected and nobody chases it. A stored result that a session's own suite reads is listed
under `failing:` with its mover, and stays red until its group closes.

### 5.3 Ids (from `references/id_reservations.yaml`, landed there by the adopting commit)

Read at 05:45: `hole_register_next_free` is 1702, and the highest hole row is H-1688.

- **Hole rows.** A track uses only its block above. The adopting commit puts one comment line per track in `hole_register.yaml` (`# block ORDERS`), and a track adds rows only under its
  own line. H-1702..1720 are the coordinator's. A used-up block is `STOPPED`; the coordinator gives a new one from H-2361.
  `hole_register_next_free` becomes 2361.
- **ED numbers.** Build sessions allocate none. The coordinator writes every ledger row, from these blocks, so two sessions never edit a ledger. Each lane's `next_free` becomes the number after its block.

| IN | FA | SE | WR | SC | MB | PC | FI | GO |
|---|---|---|---|---|---|---|---|---|
| 0519..0558 | 0081..0100 | 0077..0096 | 0082..0101 | 0077..0096 | 0145..0164 | 0084..0103 | 0036..0055 | 0041..0060 |

Already taken on branches not yet on `main`, so skipped here: `ED-IN-0516` (#768), `ED-IN-0517` and `ED-WR-0076` to `0081` (#771), `ED-IN-0518` (owed to #769), `ED-FA-0080` and
`ED-SE-0076` (#773). Never renumber to escape a collision.

---

## 6. The queue: what follows

Taken in this order when a track has no next card. An item is taken only if it still holds when read.

1. Cards marked "not ready" at the review, and late hand-backs, once a card is written.
2. New reds from READ-1; then failing season tests the repair sessions left.
3. Requirement conditions 4.a, 4.c2 and 4.c5: already traced; what is left is part 3's cards. 4.c4: part 5's INST-3.
4. Content that is data only (`13_content.md`), shipped on and marked `[ASSUMPTION; Jordan to correct]`.
5. Work held for want of a design: who admits a joiner to a faction, flight from a fight, a council's grant of a levy. Opus or Fable writes one page; it is built only if Jordan answers.
6. Readings v16 left unrun: `H-1596`'s dose grids and the settings' sweeps. Machine time, few tokens.
7. Part 5's FIX-1. The other recorded mass-battle red goes to Jordan (part 5 §9).
8. Constants still read from `systems/` (rows of `sim_params.json`), leaving threadwork, which is held.
9. The Godot kernel and view client, only if Jordan adds that repository [DEFAULT: J3, left out].

**When the list is empty the work is finished.** No audit, second review or new proposal is started to use up tokens (CLAUDE.md §0).

---

## 7. Known reds

A red on `COORD/known_reds.md` belongs to the owner named there; nobody else chases it. A red in your suites that is not on the list is yours, unless it is also red on your `base:`.

Starting list, read at v16's final count on 2026-12-18 (`v16_part3` §8, "Gates") and **not re-run since**. The repair sessions' reports replace it.

| where | red then | what is known |
|---|---|---|
| `engine/season/tests` | 78 of about 4,090 | most have no traced cause; #768 counts 52 |
| of those, traced | `test_vm_mat_a_mending`, `test_cp_t01_05_npc_effort`, the test of condition R-07.d | first red at #751 |
| | `test_boot_module`, `test_sc01_the_bar` | first red at #750. `test_boot_module`: 2 of 3 fail on 24 December |
| | `test_kin`, `test_vm_mil_c_muster` | red before v16's first merges |
| | `test_in62_decision_spread` ×4, `test_cr17_odds_weighting` ×3, `test_governance_build` (h2, 24d_i) | known before the count |
| `tests/valoria` | `test_export_mb_contact` ×3, and `export_mb_contact.py --check` | L2 is re-measuring the table |
| | `test_names_chain` ×3, `test_mass_battle_partition`, the contact-draw tests | known before the count |
| | `test_engine_does_not_import_systems` ×4, `test_degree_ladder_single_owner`, `test_import_cycle_game_state_npe`, `test_oracle_pins` ×5 | new at the count |
| `engine/tests` | none | 886 passed |
| in play | `restore` (since #716) and `revoke` (since #704) no longer happen | `ED-IN-0515`: repair them, keep all verb rows |

---

## 8. Where Jordan has not answered

We build on the default. His answer, when it comes, overrides it and reaches the sessions it touches by message.

| # | question | [DEFAULT] |
|---|---|---|
| J1 | May the coordinator also merge #768 to #774? | no: they stay open, and each brief carries its card and rulings |
| J2 | Will he write "continue" if the account's limit stops everything? | assume not: the state must be readable from the branches |
| J3 | Add `jordanelias/valoria-game` to the sessions? | leave Godot out |
| J5 | Only a faction's head may declare war: is that his? | WAR builds it last, as one change that can be removed |
| J6 | May the ninety-day season merge before he has read its amended architecture text? | no: build on the branch, hold the merge |
| J7 | Judge requirement 1 on two runs of three, not one? | leave the condition as it is; report both readings |

J4 (does a full close bind this run?) is settled: `ED-IN-0502` stands. Questions about the game's content or endings are not listed here: `10_decisions.md`, `11_time.md` and `13_content.md`
give each its default, and the card marks it. Where one of those files says "build nothing on it", no card may.

---

## 9. The clock

| UTC | |
|---|---|
| 09:15 | the plan is reviewed once: one reader for accuracy, one for whether a Sonnet session could build from it |
| 10:00 | plan adopted; every ready track starts. Only merges wait |
| 16:00 | group 1 and most of group 2 on `main`; first re-recording; first reading of requirement 5 |
| 22:00 | DAYS: if two seasons finish at three seeds, its tests pass and J6 is answered, it merges by 01:00. If not, it stays a branch and the game keeps five laps |
| 22:00 | prompts: if requirement 5 has not moved beyond the spread between re-runs, no more prompt rows; those sessions go to §6 |
| 23:00 | nothing longer than two hours starts after this |
| 01:00 | last new item handed out |
| 04:00 | build merges end. Unmerged work is pushed as a draft pull request with its state written |
| 04:00 to 07:00 | final reading on one frozen `main` sha: the nine requirements, and the season lane split by file over four to six sessions |
| 07:00 to 07:45 | handoff: what holds, what does not, every draft, every assumption for Jordan |
| 07:59 | stop |

The plan will probably not be finished by then; v16 took about 40 hours to its last track. Every merge must therefore leave `main` usable.

---

## 10. The adopting commit (coordinator only)

Done in the commit that carries `ED-IN-0519`; kept as its record. On the coordinating branch, in one commit:

1. This plan's status line and `ED-IN-0519`, with Jordan's words from §1.
2. v16's five files deleted, each with an exact `FORK:` row. First, each row v16 still holds open is on a card, in §6, or dropped with its reason in the commit body.
3. `CURRENT.md` and `HANDOFF_IN.md` point here. Any other live reference to v16's path is found with `git grep valoria_workplan_v16`.
4. The blocks of §5.3 in `references/id_reservations.yaml`, and the comment lines in `hole_register.yaml`.
5. `skills/methodology-execute` (its TRACKS section and resume check) and `methodology-close` (its v16 slice-close lines) point here.
6. `COORD/known_reds.md` created, and `COORD/claims.md` given a row per track.
7. In `registers/editorial_ledger_in.jsonl`: `ED-IN-0518` records R1 to R29, and `ED-IN-0516` becomes ruled, `needs_jordan: false`, its open days and budget items citing R8, R14 and R23 (`10_decisions.md` C14).
   Both before anything on `main` cites an R number. `claude/days-spine` is not created here: the DAYS-CORE session creates it from `main` when it starts (§5).
