# What must land before what

## Status: PROPOSED. An input to the next plan, not a plan. It schedules nothing.

Numbers are the changes in `02_changes.md`. This part states dependencies only; the plan decides packages and
dates. Where no dependency is stated, there is none known.

## 1. Rules for every change

1. **Fail first.** Each change's own test is written before it and seen to fail.
2. **Compare with chance.** Redrawing a season with nothing changed brings in three to five verbs and drops up to
   four (quoted from the trials in `04_choice.md`). A verb appearing once proves nothing. A count must leave the range
   of at least three redraws, on seeds 0, 1 and 2, over two seasons.
3. **Played, not hand-built, for a requirement.** A hand-built test can show a mechanism is wrong. Only acts that
   people in a played world chose count toward R-05 and R-04
   (`python -m engine.season.harness.aperture 2 --seeds 0 1 2`).
4. **Re-pin** the realm hashes in `engine/season/tests/_realm_goldens.py` as the plan's groups close, naming what
   moved the world, never per change.

## 2. Dependencies

"A → B" means A must land before B.

**Being told**

- 3 (text reaches its addressee) → 7 (warrant against errand) → the `seize` row of 16.
- 3 → 8 (courts called), 13 (ignored order counts), 17 (peace by letter).
- 2 needs nothing. It is first for every verb whose entry says the person "is not told".

**Courts**

- The `open_case` charge repair (`05_court_custody_seats.md`) → 8. Otherwise the first courts that sit try people
  for deeds that are no wrong. In one saved run a judge opened three cases against people for finishing a journey.
- 8 → 23 (the sentence follows the charge) → the pardon of a prisoner being seen in play.
- The `determine` repair for an accused who has left → any reading of whether courts rule.
- Courts ruling in play → a lie about who did a deed (`06_information_papers_bonds.md`, `lie`).

**Orders**

- 13 → 15 (the dismissal row).
- The `revoke` repair (it announces the dismisser's own seat empty) → 15.
- 14 depends on nothing here. Read it with 13 in place, since the ruling asks for both feeling and consequence.

**Possible and refused**

- 4 lands alone: it changes which acts happen more than any other correction.
- 4 → 9 (a refusal remembered), and 9 is read alone. Together they could quiet the world; apart, each can be judged.

**War and peace**

- 6 (no bond without consent) → 17, because a peace accepted by `release` must be tested under the new rule.
- 17 → 18 (a letter read on the way).
- 19, first half (move the army installer out of `harness/`) needs nothing, and an existing test is red until it is
  done. 19, second half (an army for each faction able to raise one) → the army rows of 16.
- 20 → the `marshal` and `surrender` rows of 16. `surrender` also needs a siege that can begin
  (`07_force_land_goods.md`).
- 22 (only a head declares) needs nothing, but it removes four of the five wars seen in play. Read 17 to 20 on
  played worlds before it lands, or accept that they are read only on worlds set up at war.
- The fixture changes in 18 and 19 each refuse old saves. Land them together.

**Reasons to act**

- 16 lands one row at a time; rows compete, and a joint run hides which displaced which. Each waits for its own
  producer.
- 21 (c) (common people move for a reason) is ruled (`ED-SE-0076`, PR #773). It should land and be read **before** the `restore` row
  is judged: the plan's own search found mending stopped at the change that let common people move.
- 12 is held (`02_changes.md`).

**The days-based season (PRs #768, #769; accepted 24 December as the one to design around)**

- Nothing marked *correction* in `02_changes.md` waits for it.
- Every *reason* is scored in today's season of five laps and one scene a lap. When days replace that, repeat
  each "offered but outscored" reading. Do not tune a row's worth before then.
- The army rows of 16 and the row for `revoke` may not be needed once free orders stop competing with meetings.
  Build the producer; hold the worth.
- The repair to `move` (a bad throw slows, does not turn back) lands with it, since it makes distance cost days.

**Content (PR #771)**

- Its prompts are rows in the same table as change 16. Only the first matching row counts, so one situation must
  not have a row from each proposal.
- Change 23 takes its offence list when it lands; `dispatch` takes its kinds of order.

## 3. The stop

After the reasons-to-act changes that need no decision (8, 10, 11, 13 to 16, 23), take R-04 and R-05 again and
compare with the reading before any change. **If R-05 has not moved beyond the redraw range, stop.** The shared
causes were then not the reason, and further work on single verbs is not justified by this proposal. The next
question would be how people choose (`00_head.md`, objection 2).

## 4. On the package order reported for the draft plan

A draft plan in another session is reported to order work as: groundwork, facts, first repairs, armies; then
courts, orders, news, war, people. It was not read. Against the dependencies above:

- If "news" holds the being-told changes (2, 3, 7), it cannot follow courts and orders. Both depend on 3.
- Armies before courts and orders is sound only for the first half of 19. The army rows should wait for the
  days-based season.
- "People" last is right if it holds migration, with one caution: `restore` should not be judged before it.

## 5. On hold

| item | until |
|---|---|
| pardon of a sentence of **service** | a Layer-1 amendment (`01_architecture.md` §4). Pardon of a prisoner needs none |
| a sitting called and held in one season | the days-based season's amendment |
| `tie`, `knot`, `thread_read` | your word; threadwork is held |
| joining a faction (12) | a design for the admitting side |
| `forgive` prompted by amends; `craft`; a sheet for a place (`survey`) | a design; see each verb |
| how far character should outweigh circumstance | the reading at the stop |
