# Failures: what did not merge, and why

## Status: WORKING RECORD (2026-12-25, about 04:45 UTC). Reference only (CLAUDE.md §0.05); builds nothing and queues nothing.

**What counts.** A **failed session** is one whose work was judged not mergeable as it stands: everything it
produced is unmerged and judged so. A **failed piece** is one such item from a session whose other work did merge.
Not failures: work waiting on a test run or the owner's yes, a proposal waiting for adoption, work on the
ninety-day branch (`claude/days-spine`) waiting for that merge, and a card that stopped because its own rule said
to. A session replaced before it produced anything is not a failure.

**Words used.** A *card* is a numbered work item of the plan (workplan v17). A card's *wrong-if* is the observation
it names in advance as showing the build is wrong. *The next plan* is workplan v18 in pull request 893, proposed
and not adopted.

**Scope.** The coordination round of 24 and 25 December 2026, with two design sessions of 23 December that fed it.
Every session named in the coordination record was found to have merged work, work waiting to merge, or a reading
or test run to deliver, except as below.

## Failed sessions

### Premise check: offers and what prompts action

- **Session:** `session_01Ub36iQTmKJ3mcd7a94j5uT`. Branch `claude/premise-offers` at `c274a260`; pull request 873, open.
- **Tried:** to test the offer and prompt cards by running them, and fix what departed from their premise. One fix:
  a person the actor had found absent was still offered `retain` and `tie`, and `tell` and `lie` on a question that
  person had asked.
- **Why it failed:** `test_task_draw.py::test_converted_verb_resolves_in_at_least_two_bands` fails on the branch.
  The test judges only a verb that resolves 10 or more times. Over seeds 0 to 2, two seasons, `forgive` resolved
  8 times on `main` (not judged) and 11 on the branch (judged), and succeeded 0 times on both. The change pushed a
  verb that never succeeds over the threshold. Why it never succeeds was not examined. The coordinator's record
  (`10_decisions.md`) holds that nothing merges with a new failing test and no exemption narrows a test, so pull
  request 873 stays out.
- **Salvage:** two faults the pull request lists and did not fix (`open_case` offered again on a case already on the
  docket; `restore` offered on fabric already seen whole) are the next plan's card OFFER/1. The absent-person fix
  itself is not carried. The branch also holds pull request 876's change, which reached `main` by itself.

## Failed pieces (their sessions are not marked)

### ARMY/4: whole armies at the start of a world

- **Session:** "v17 ARMY: units, orders, retreat", `session_01Ub36iLZo6BXGPyehh7cL6P`. Commit `1c2164ea`, reverted by
  `2dd55d98`; both sit in pull request 882's history and its net change has neither.
- **Tried:** to give every faction able to raise an army a complete one when the world is built.
- **Why it failed:** its wrong-if fired. As the session reported it, Crown attacks at seed 0, six field seeds
  against each of two targets: with the new armies, draws (6 of 6); the same attackers with no army, wins (6 of 6 and
  4 of 6); `main` as it stood, losses (6 of 6). The likely cause the session named (peasant levies hold back as a
  reserve and never engage) was not tested.
- **Salvage:** the work is kept at `1c2164ea`. Not carried into the next plan.

### WAR/3 (sieges) and WAR/4 (a march needs men): blocked

- **Session:** "v17 WAR: challenges and fronts", `session_01Ub36iPMz254sBMgW6bSSqH`. No branch or pull request.
- **Tried:** nothing was built. Both cards wait on ARMY/4.
- **Why:** ARMY/4 is held on its wrong-if (above). The session's other cards, WAR/1, /2 and /5, merged.
- **Salvage:** not carried. The next plan has cards also numbered WAR/3 and WAR/4; they are different work.

### PROMPTS/4: a reason to reason out a conclusion

- **Session:** "v17 PROMPTS: what moves people to act", `session_01Ub36iPDoPaNPKL9AqbCU9F`. Branch `claude/prompts-4`,
  no pull request.
- **Tried:** to make a conclusion within a person's reach a reason for them to use `reconstruct`.
- **Why it failed:** over three worlds, two seasons, `reconstruct` formed 0 times even with the occasion named. Three
  people held an open conclusion at seed 0, but not on the question they answered. A first version that classed the
  victim raised an error on a dead one.
- **Salvage:** not carried. `reconstruct` stays on the list of verbs never attempted (`31_next_steps.md`).

### PROMPTS/7a: a seat nobody is sworn to is a reason to retain

- **Session:** the same. Branch `claude/prompts-7a`; pull request 863, open.
- **Tried:** to give a lord with an unsworn seat a reason to `retain` someone standing with them.
- **Why it failed:** the version that made `retain` happen (classing the men as `Person`) broke five tests. The
  version that keeps the tests leaves `retain` attempted 0 times in three worlds, two seasons, as on `main`, so it
  would ship with no effect.
- **Salvage:** not carried. Pull requests 854 and 856, which it contains, merged.

### OFFER/3, the `conceal` requirement

- **Session:** "v17 OFFER: what a person is offered", `session_01Ub36iLG9x3myKRHNBvJdLT`. Branch `claude/offer-3` at
  `03feee584`, no pull request.
- **Tried:** to offer `conceal` only to a person with a hidden deed or a live plot.
- **Why it failed:** five tests that pass on `main` fail with it: two in `test_scene_store` (the realm season released
  20 acts against a floor of 25), two in `test_storybar` (a success appears under the arm that pins every graded
  contest to failure; cause not traced) and `test_offer::test_a_cohort_forms_none_of_the_individual_rows`. The
  coordinator's condition was to drop it if meeting it would change what a test asserts.
- **Salvage:** the branch holds it. Not carried. The `release` half of the card merged.

### COH-1: crowds belong to sides

- **Session:** "v17 content: people, aims and seats", `session_01Ub36iPKqXpydZjqb8RYf4i`. Never pushed.
- **Tried:** to give each authored crowd a side, so it counts as a member without fighting.
- **Why it failed:** the first version broke 45 tests that pass on `main`; the narrowed one still broke 20 (squad
  field, march, leaving a fight, territorial subsistence, field scene and others). Those tests assume crowds belong
  to no faction, or count the guard crowds. Making a side mean membership was judged larger than the card, and the
  coordinator dropped it.
- **Salvage:** none; the code existed only in the session's container. Not carried.

## Cards that stopped by their own rule (not failures)

| card | session | what stopped it |
|---|---|---|
| PAR-1, who sits in Parliament | `session_01Ub36iM96a9MdUHMaVj7zL8` | Its second half waits on the unbuilt council row (verb design, change 8). Pull request 799 is open, conflicts with `main`, and alone changes nothing in play: only its test calls `members_of`. The next plan's card COUNCIL/2 takes that function and test. |
| SEA-1, a Crown magistrate | `session_01Ub36iPKqXpydZjqb8RYf4i` | Its own rule removed it: nothing acted through the seat. |
| CLM-3, charters and clues | `session_01Ub36iMk3mVW7xt4fMxi7Ek` | A test clue showed nobody is ever offered research on a paper nobody holds. |
| ORD-1, order kinds | `session_01Ub36iPYqt1jrtQPtDdAaRk` | Held: no record carries an order kind. |
| DEC-4, two outside cards | `session_01Ub36iLRCfg4FysG35SuX79` | Nothing in the game ships goods in, and its other half waits on delivery work. |

## Unmerged and not counted as failures

- **Pull request 768** (time brief and a draft next plan). The owner's own session, `session_01Ub36iLQxGv3Y1g9DwgCNZ2`,
  not renamed; it also holds three commits it has not pushed. Recorded "not approved". As it stands it conflicts
  with `main` and would add a second `ED-IN-0516` ledger row, marked proposed, beside the ruled one. Its draft plan
  was overtaken by workplan v17. Parts 2 to 12 of the time model are on `main`; the brief in this pull request is not.
- **Pull request 770** (premise check of all 75 verbs). The owner's own session,
  `session_01Ub36iQcp1wZNgZd9oBpN4q`, not renamed; its other pull request, 772, merged. Recorded "not approved".
  It adds 12 report files under `engine/season/`; that this is why it is unmerged: reason not verified.
- **Pull request 802** (verb reach and days). Closed unmerged, but its content reached `claude/days-spine`.
- **ARMY/3.** Its first version hit its wrong-if (a fall-back order that never fired). An earlier fall-back point
  was then approved; the rebuilt version is pull request 894, open.
- **Waiting:** pull requests 775, 801, 813 and 893 to 899.

## Added at the deadline (2026-12-25, about 07:35 UTC)

Since the record above: pull request 920 put the goods, content, offices/law/courts closes and pull requests 894,
896 to 899, 906, 908, 910, 913, 914, 916 and 918 on `main`.

**Failed.**

- **GOODS/4** (`session_01Ub36iNGGCxiVXwvV8UQ9YD`, pull request 909). The new craft act passes its tests and forms
  0 times over 4 seasons at seeds 0 to 2: no individual stands at a workshop, and no workshop at floor holds ore and
  timber. Shipping it would be inert. The fix is content (homes, stocks) outside the card's files.

**Held, not failed.**

- **War declarations** (pull request 907, v18 WAR/1). Departs from ruling A-20; the question is at the top of its
  body.
- **People and offers close** (pull request 915, thirteen fixes). On the combined tree every attempt to forgive is
  lost, which turns `test_task_draw`'s two-band test red. Odds are the owner's; nothing was loosened.
- **News and notice close** (`claude/close-news`). Its report did not reach the coordinator before the last run.
- **Ninety-day spine** (pull requests 813 and 775). Most season files have not run since `main` was merged into it.
- **Army units** (pull request 919) and the **mass-battle movement** work: finished too late for a combined run.

**Owed to PINS, not re-recorded:** the stored hashes and oracle pins already red on `main`, and
`test_cp_t03_08_tend_on_the_wounded.py`, whose reading moved from (54, 30) to (54, 32).
