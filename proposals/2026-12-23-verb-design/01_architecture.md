# Architecture: where each behaviour lives, and what the changes cost

## Status: PROPOSED. Input to the next plan; nothing here is built.

Read at branch head `8e1917fd` (its game code is the same as main `806545a9`). Paths are under
`engine/season/` unless they start otherwise. "04" is `architecture/meta/04_CODE_ARCHITECTURE.md`; "holonic"
is `architecture/holonic_ARCHITECTURE.md`. **[run]** marks what was executed; everything else was read.

**Short answer.** No new subsystem, state collection, clock or save format is needed. Every change is a data
row or an edit to the function that already owns the behaviour. This part was written before the days-based season
was accepted; it adds no clock and assumes none, so it stands under either. One item needs a Layer-1 amendment (pardoning a
sentence of service); it is on hold, and there is a way to do without it.

## 1. One owner for each behaviour

| behaviour | owner | kind of change |
|---|---|---|
| which situations give a reason to act | `rosters.yaml: occasion_answers` | data rows |
| producing a situation (a waiting case, a missing vote) | `queries/world_q.py::questions_for` stamps ids on the question | small readers |
| which acts are offered | `decision/options.py::opening_set` | edit; reads only the question and the person's own claims |
| how much an act is wanted | `decision/choose.py::score_terms` | edit; reads a row or the question, never a verb's name |
| whether an act is possible | the effect itself, judged in `loop/resolve.py::_fold` under the row's write clause; for a few rows the typed cell in `verb_table.yaml: requires_typed`, answered by `queries/world_q.py::WorldReader` | one rule in the fold; three or four relations |
| what an act writes | the effect functions in `loop/effects_information.py`, `loop/effects_army.py`, `loop/effects_founding.py` | four small corrections |
| who may write an edge | `state/gate.py::tenure_write_basis` | none, except the item on hold |
| who learns of an act, and by what channel | `epistemic.py::observers_for`, then `epistemic.py::notice` | one edit |
| whose hands a text reaches | `rosters.yaml: read_to_addressee`, read by `loop/witness.py` | data rows and one loader check |
| whether two factions are at war | `queries/world_q.py::at_war` | one edit |
| army arithmetic | the registered module, reached through `queries/world_q.py::ARMY` | none in the loop |

Two rules follow from the last column.

- **A possibility check is not written twice.** Of 75 verbs, 64 have a typed cell; the other eleven have none,
  and nine of those have a function in `loop/predicates.py` instead [run]. `loop/resolve.py::_admits` asks one or
  the other, never both. A check added to `loop/predicates.py` for `arrest`, `capture` or `seize` would
  therefore never be asked.
- **"Impossible" has one method.** The fold already refuses a won act whose effect declines. Change 4 extends that
  same judgment to a lost roll, so no second way of deciding possibility is added. A typed relation is added only
  where the act reaches a fight before the fold, or where the person should learn the reason.
- **A filter on what is offered is a row's declared need, not a branch.** Several verbs below ask that an act be
  offered only to someone in a given situation (`release` of kin, `conceal`). Each is written as a need on the verb's
  row, read by the one filter in `decision/options.py::opening_set`. A branch naming the verb would be scripting.
- **Army arithmetic stays in the module.** It takes typed input and returns a typed outcome, holds no token and
  keeps no game state (holonic §43, §45; 04 §A.2). Effects compose it and never recompute it.

## 2. Data against code

In order of preference, cheapest to port first:

1. **A data row**, for a situation and the verbs that answer it, for text that reaches its addressee, for a sign
   on regard. The loader rejects unknown keys (04 §B.13 item 10).
2. **A new use of a relation that exists**, such as `with`, `present_at` or `admitted`.
3. **A new typed relation.** The grammar is closed (04 §F.24a), so each addition is a deliberate edit to
   `data/requires.py`, with its own refusal event (04 §B.13 item 4).
4. **A new way for the gate to admit a write.** This is Layer 1. Avoid it.

**Each new relation must say whether a person can know the answer.** Reasons listed in
`data/requires.py::WORLD_ONLY_STEMS` are refused honestly, but the person never learns the reason and will not
decline next time. Any other reason is left with the person as a belief, and a stale belief can then stop an act
that has become possible. The rule used here: facts about other people's rights or whereabouts stay world-only;
the state of a thing the person stood beside becomes a belief.

## 3. Conformance, row by row

| requirement | where | how the changes meet it |
|---|---|---|
| `decision/` does not import `state/`, `world_q` or `loop/`; an act is left out only where the person's own claims show it false | 04 §C.3 | every id a choice needs is stamped on the question by `world_q`; nothing in `decision/` reads the world |
| a refusal and a lost draw are different | 04 §C.4 | a lost draw on an impossible act is reported as the refusal it is |
| no success event for a write that did not happen | 04 PART D row 5 | change 5 in `02_changes.md` |
| what each channel conveys | 04 §C.6 | no channel gains a claim shape; two gain recipients |
| no fourth clock; the season advances once | 04 PART D rows 17, 21, 45 | silence is read when a paper's own stage falls due |
| nobody's choice depends on the order people are asked | 04 PART D row 41a | stamps never read what another person chose in the same lap |
| no list of verbs typed into a function | 04 PART D row 27 | pairs and signs stay in rosters |
| a new draw moves no other draw | 04 PART D row 35 | each new draw has its own purpose string |
| a game is started by `boot/`, which imports no instrument | 04 PART D row 53 | **already broken, and its test is red today** [run: `engine/season/tests/test_boot_module.py`]: `boot/realm.py` imports `harness/army_presets.py`. Change 19 moves it |

## 4. Layer-1 amendments

| item | needs | lighter alternative | recommendation |
|---|---|---|---|
| pardon of a sentence of **service** | 04 §C.2 admits a judging seat *opening* an `oblige`, not closing one. All 531 closings tried were refused [run in the grounding pass]. The narrow form: a judging seat may close an `oblige` that a court imposed on that same seat | pardon already lifts custody and a ban | wait. If courts default to custody (`00_head.md`, decision 1) the gap is small |
| homeless people after a town is razed | moving them in the razing itself needs a new basis in 04 §C.2 and an exception to §B.8, which lets a destruction close edges "and nothing else" | let a person with no location set out for any place, by one answer in `queries/world_q.py::WorldReader` | **take the alternative; no amendment** |
| a sitting called and held in the same season | 04 §C.1 and PART D rows 17, 21, 45 | hold it next season, as now | belongs to the time proposal, which already owes amendments there |

**The razing alternative was tried** [run, one hand-built razing on seed 0]. A town of eight, including the
razers standing in it, was razed. Today all eight were then refused when they tried to migrate, because a
person with no location has no path to anywhere. With `contain.path` answering yes for such a person, none was
refused: all eight took the ordinary journey draw, and at least one arrived. The script patched the reader in
memory; it did not run a season.

An earlier draft recommended leaving the homeless placeless and relying on the new `uprooted` prompt to move
them. That fails as it stands: they would be prompted and refused every time.

## 5. Determinism and the content hash

- Draws are keyed by seed, season, subject and purpose. One new draw is proposed: interception, with purpose
  `intercept:<record id>`. It is made where letters are delivered, as `epistemic.py::notice` already draws there,
  and it decides only who learns the text. It writes no state and moves no paper.
- An act's id contains its verb's name, so renaming a verb changes that verb's draws. This is one reason not to
  rename `oblige` in code; its label on screen can change freely.
- `state/world.py::content_hash` covers every collection, every edge and the log, so almost every change here
  moves it. The pins live in one file, `tests/_realm_goldens.py`. **Re-pin as the plan's groups close, never per change, and
  name what moved it** (`CLAUDE.md` §2, §7).

## 6. Saves

A save records a digest of the fixtures and the scenario's name, and no digest of the rosters or the verb table
[run in the grounding pass]. So:

| change | an old save |
|---|---|
| a roster row or a verb-table edit | loads, and silently plays by the new rules |
| a changed or new **fixture** | is refused, by design |
| a new **required** key on a kind of record | is refused as malformed |
| a new **optional** key | loads |
| a renamed verb | loads, with acts in its log that the table does not know |

Rules used in the parts that follow: new record keys are optional (`rosters.yaml: record_kinds`); no verb is
renamed; the two fixture changes (interception and starting armies) land together. One
case needs stating to players: a warrant issued before the mark in change 7 carries no mark, so in an old save
it stops licensing an arrest.

There is no save migration step, and this proposal does not add one.

## 7. The Godot port

04 §C.12 maps rosters and the verb table to data read by one loader. Rows therefore cross for free; every new
relation, reader and rule is written again in GDScript. The whole proposal adds:

- data: about a dozen prompt rows, two delivery rows, one paper form, two regard signs, one optional key;
- code to port: one rule in the fold and three or four typed relations (`02_changes.md`, change 4), six small readers
  in `world_q` or `person_q`, one draw;
- gate rules: none.

Nothing goes in an autoload, and `World` stays a parameter (holonic §47; 04 §C.12, first rejection). No engine
type or scene is touched. The port itself waits as the plan says.

## 8. What is not verified

- No season was run with these changes, and no test suite.
- The fold rule in change 4 was not run. A scan found no effect function writing to the world outside its deferred
  write; the helpers they call were not traced.
- The count of new relations is an estimate; it is settled row by row as change 4 is built.
- The figures marked "grounding pass" were run by another pass this session and not repeated.
