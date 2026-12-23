# Premise check of the season loop's verbs

## Status: IN PROGRESS. Reference only; it changes no game behaviour and creates no queue.

Measured at `806545a9` (`main`), 2026-12-23, with the `premise-check` skill. The subject is the 75
rows of `engine/season/verb_table.yaml`. For each verb: what an ordinary player would expect from the
word, what the act reads and writes, who reads the result, and what running it showed.

**Done:** 29 of 75 verbs (court and hearing; bonds and handovers; material and movement).
**Not in yet:** office and authority, violence, armies, speech and inquiry,
and the seeded-run counts of how often each verb is tried, succeeds and is refused.

**How to read a finding.** "Executes" means an act built by hand produced the effect. "Forms" means
the decision layer offered it to someone. Neither says how often it happens in a played season. The
probe scripts were run once and are not kept, so their names in the parts are not files in this
repository.

## Verdicts so far

| verb | verdict |
|---|---|
| argue | moves the hearer, but what is argued has no effect on what moves |
| petition | holds |
| carry | the room is chosen from where the carrier stands, not from whom the paper names |
| open_case | holds |
| convene | a date is set; when it comes, the bench usually does not learn of it |
| determine | a ruling closes the matter; the sentence restricts nothing |
| construe | the construer gets a reading that applies to nothing |
| pardon | the pardoner's own grace is a die roll against the prisoner |
| commit | holds |
| covenant | can be in force against someone who never saw it |
| conspire | a successful first approach makes a plot of one |
| oblige | binds only the person doing it (known: H-298) |
| retain | the man can be sworn while elsewhere and never learn of it |
| forgive | holds |
| tie | holds, one-sided |
| knot | does nothing; a hand-built act raises an error (known: H-182) |
| give | holds for a paper or land, not for goods |
| transfer | the amount is conserved; no authority over the store is asked |
| exchange | the other side is never asked, and no authority over either store |
| work | raises only a building a works paper names, and can be done from anywhere |
| craft | offered to nobody as shipped; turned on, it would ask to make grain, which has no recipe |
| tend | holds; in one realm season it was offered only to a person tending themselves |
| restore | repairs, at no cost in materials |
| build | builds, with no right to the site and no need to be there |
| found | a place is founded, with no right to the site asked and nobody living in it |
| create_record | writes, and also wrongly reports an army roll taken up |
| destroy_record | holds |
| move | holds, though a walk from one's own hearth to one's settlement often fails |
| migrate | moves; in play, mostly whole cohorts moving again and again with no stated need |

## Worst findings so far

Items 1 to 3, 5 and 6 were re-run by the orchestrating session and reproduced.

1. **A sitting's own bench does not hear it.** `date.fired` reaches only those standing directly at
   the venue. A sitting at a seat's rung with four on the bench was heard by none of them, so
   `determine` is never offered to them (part 2, convene 1).
2. **A covenant can be in force against someone who never saw it**, whenever both parties happen
   to hold a `commit` to its terms. In a built realm after two seasons 4 of 7 covenants were in
   force and no counterparty held one; the 4-of-7 figure is the agent's, not re-run (part 3,
   covenant 1).
3. **A person holding nothing can move a settlement's grain** (`transfer`, `exchange`), and `retain`
   swears a man in another province into service without telling him (part 3).
4. **No computed court sentence restrains anyone.** Every one is an oath of service or a council
   count, which `pardon` cannot lift (part 2, determine 1).
5. **Every written account also emits `record.taken_up`**, the event for a leader taking up an army
   roll, and people come to believe it (part 4, create_record 1).
6. **`work` can be done from anywhere.** A king elsewhere raised a settlement's harbour from 300 to
   1000; `restore` refuses the same absent person (part 4, work 1).

## Parts

| part | family |
|---|---|
| `verb_premise_check_part2.md` | court and hearing: argue, carry, petition, open_case, convene, determine, construe, pardon |
| `verb_premise_check_part3.md` | bonds and handovers: commit, covenant, conspire, oblige, retain, forgive, tie, knot, give, transfer, exchange |
| `verb_premise_check_part4.md` | material and movement: work, craft, tend, restore, build, found, create_record, destroy_record, move, migrate |
