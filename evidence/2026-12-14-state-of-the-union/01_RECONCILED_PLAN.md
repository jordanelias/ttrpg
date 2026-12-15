# Reconciled plan: Opus's ten decisions and Fable's start-in-the-realm plan

Reference only (CLAUDE.md §0.05); feeds no tool. Written 2026-12-14 on `main` `81e389745` plus the session branch. Sources, both in this directory: `decisions.md` (Opus, ten decisions taken on Jordan's behalf) and `analysis_fable.md` (Fable: why mechanisms work when hand-fed and never start in a realm, scoped against v14, with a resolution plan). Where this file and either source differ, this file records which of them gave way and why. **Nothing here is applied** except the ledger row `ED-IN-0410`, which records that the decisions were taken.

## Verdict

The two records do not contradict each other on substance: Opus fixed the baseline, the deletions, what ships on and how pins are recorded; Fable explained why nothing starts and found the plan cannot see it. They compose into one sequence. Three real conflicts and two errors are resolved below. One question survives the ladder for Jordan: **flee**.

## What each found that the other did not

- **Opus only:** the tree is redder than the audit said (14 failing tests, and the blocking field-goldens CI job red on three modes); the audit's claim that hash-order nondeterminism escapes every gate is wrong (`test_go07_…_two_hash_seeds` runs two processes and passes); `ENDINGS_CLASSIFIED.yaml` and `vocab_store.py` are protected by earlier rulings and stay.
- **Fable only:** six root causes shared across the nine subsystems; v14's item gates certify hand-built worlds only, so a gate can pass while nothing starts; `oblige` takes about half of all folded acts at a best score of 0.033; ten breaks no position scopes; `accept` is priced and never paid; B51's head is stale (`occasion_steps` ships 4.5, not 0).

## Conflicts and how each was resolved

| # | conflict | resolution | precedence |
|---|---|---|---|
| R1 | **`choice_temperature` 0.5 now (Opus B52.07) against Fable's finding that `oblige` instances decide the draw.** H-96's rule reads gaps between scores. Raising the temperature flattens the draw, so a verb with about 30 instances on a median slate wins more often, which worsens the flood Fable measured. Opus's table was taken before the slate is repaired. | **Move the re-derivation from B52 to the close of G1,** after the `oblige` narrowing and the new occasion rows change the slates. B52 carries the one red (the "largest" clause of `test_cr17_odds_weighting.py`) by name, with its owner and date, as P17's carried-red rule allows. Opus's own caution ("re-derived only at group boundaries") points the same way. | Jordan's ruling (b) and H-96's own rule (re-derive on the tree it governs). [CONFIDENCE: medium] |
| R2 | **Pin policy.** Fable assumed v14's P15 only (one re-pin, at B99); Opus defined groups G0 to G4 for everything but the stored literals. | Opus's. The stored realm literals (`SHIPPED`, `BUILD`, `CENSUS`, `results.json`) wait for B99 as P15 says; every other record is re-recorded at the group boundaries below. Fable's "once at B99" is read as the stored literals. | the more specific rule; ruling (b) |
| R3 | **Mass battle's retreat.** Fable: build it in B22.29, or delete `field_aftermath` and `_withdrawal` "(Opus's list)". Opus's list does not name them. | Build. A beaten side that stays put contradicts the premise, and ruling (a) deletes only what has no justification. Dated test: if no cross-faction defender re-homes after a won field at G3's reading, both are deleted at G4. | ruling (a); Opus Decision 3's dated test |
| R4 | **Opus's "every waiting verb has a holder" against Fable's finding that several holders cannot start the verb** (`accept` to B28.07 stops a second accept; `determine` to B32.24 narrows it; `requisition` to B51.17 gates on a hand-built test). | Both stand, in sequence: the holders are *amended* (steps below) so their triggers are reachable; Opus's dated test then runs against the amended positions. Until amended, "waiting" is not credited. | Fable's evidence; Opus's principle |
| R5 | **Item gates.** Opus leaves B98a's flips gated on "closed gates"; Fable shows the gates read hand-built worlds. | Fable's S0 becomes a plan-text amendment recorded with the decisions: a position whose ADVANCES names a verb or mechanism *starting* gains the realm line (`aperture 2 --seeds 0 1 2`, attempted and executed above 0 in at least 2 of 3 seeds, with a named control arm), and its flip lands in the same position. Opus's B98a list is derived from gates *that carry that line*. | ruling (d), §0.1 pt 2 |

Two errors corrected: (i) **Fable's attribution** of the `field_aftermath` deletion to Opus was wrong, as R3 shows. (ii) **My audit address** stated ten failing tests, and that hash-order nondeterminism escapes every gate. Opus re-ran and found 14 failures plus the red field-goldens job, and found the two-process test. The address is corrected in this commit.

## Groups and sequence

Opus's groups G0 to G4 gain one at the front, because the slate must be repaired before any flip is read. Every step names the lane to run (CLAUDE.md §0.4, ruling (c)), never the whole suite. Hash status: E equal, M mover.

**G0, a green baseline (B52, lane IN, gates B22, B26, B28, B45 and B50).** B52.01 finish the shipped-pin marker (E); .02 hole register: renumber B25's four duplicate ids to H-952 to H-955 and fix the nine citation findings (E); .03 `test_cr27_lie` fixture (E, `-m sc_season`); .04 `test_cr37_deposition` bisect, then a rate read or a revert (`-m fa_season`); .05 contact table re-measured and exported, `export_mb_contact.py --check` added to CI (M fields); .06 field goldens re-recorded after bisecting the mover (`-m mass_battle`); **.07 deferred to G1 (R1)**; .99 one run over the union of the items' lanes. Stop: no red outside the deselected `shipped_pin` set except the named `test_cr17` clause.

**G1, the slate (the realm can start things).** In order, because each changes every slate:
1. **Plan text (Fable's S0, Opus's step 1):** the realm line on starting positions; flips land with their positions; v14 §8.1 and §8.2 gain B52; P15 gains one sentence naming the groups; B51's head corrected (`occasion_steps` is 4.5; its rows are movers). Recorded by `ED-IN-0410`. E.
2. **B43.11 (FA): the writ row lists `comply` only** (Opus Decision 4). M. `-m fa_season`. Falsifier: 8 spine worlds, no man gives both answers (control: the reverted row, 8 of 8); realm seeds 0 to 2, `compliance.withheld` above 0 in at least one (if 0 everywhere, defiance has died and B43 adds a regard-toward-issuer term).
3. **S1 in B45, with H-493 (the `oblige` flood):** a READING of what fans `oblige` to about 30 candidates on a median slate of 60, then at most one edit at the owner (`decision/options.py` `OCCASION_NARROWS`, the B49.02 precedent) so `oblige` forms only on a named occasion; `duty.refused` leaves `emits_on_refusal`. M. `-m "in_season or ch_season"`. Falsifier: `oblige` share of acts at or below the pre-B48 24% and the distinct verbs attempted above today's 36 of 72, in 2 of 3 seeds (control: the parent sha).
4. **S2 in B45.05, widened:** `occasion_answers` rows for `challenge → accept`, `works → found, build, work`, `tend`, `retain`; **B51.17's `requisition` row moved here** (Fable: its DEPENDS ON is all in tree; [ENTRY: confirm at B45's open]). Values drafted under D-19, `[ASSUMPTION; Jordan to correct]`. M. `-m "in_season or ch_season"` and `-m se_season`. Falsifier: each verb attempted and executed above 0 in 2 of 3 seeds (control: the `occasion_steps` 0 arm).
5. **B45's other carried items:** H-317, H-456, H-952, H-676 (Opus Decision 9).
6. **`choice_temperature` re-derived** on the G1 tree by H-96's rule (R1). M. Closes B52's carried red.
**G1 close:** the aperture readings above, WT-7 re-read, one commit naming every mover.

**G2, settings on and dead things gone (Opus's G1; B98a).** The deletions (Opus Decision 2) with their `FORK:` rows and re-pointed citations; the register trim; the B98 flips whose gates carry the realm line; the drafted content values; `withheld_verbs` stays until its holders empty it. M (encoding and behaviour). Read at the HZ command (8 seasons × seeds 0 to 2), all-on against a control arm. A flip that fails its rule is deleted, not shipped off.

**G3, each lane starts (Opus's G2; parallel by lane per §8.2, roster appends keep both rows).** SC: **S3** B28 owns "a matter is docketed for a judge who may decide it" (H-944's second row), B28's gate on B27 reads B27's partial close, B28.31 becomes the batch gate, B27.13, .18, .26, .28, .29, .33, .34 and B33.51 un-hold after it; the warrant row, self-case refusal and confession rules (Opus Decision 3); **S4** B28.07 gains the realm line (`accept.declared` above 0, then a duel ends). MB: **S5** B22.33 and .34 as written, plus the army verbs' cells so their falsifier has an owner, plus the retreat (R3). FA: **S6** B43.08 widened under D-19 (one landed faction hostile to one reachable neighbour, members resident at the defended settlements), `dispatch` rides B43.04's reading. SE: **S7** B11F1.08 to .10 gain the realm line; one READING of why 80 of 82 `move` attempts do not execute. IN: **S8** B37.10 reads `person.died` above 0 across seeds 0 to 2 at four seasons (control: `illness_rate` 0); B37.13 and .14 ship `enmity_floor` in B98.50's band. FI: **S10** B26: the Overwhelming band's product or its removal; `destroy_record`; `interrogate`'s dated test. Close: **HZ-B** with a named carrier (the last of S3 to S8 to close) and bars equal to those steps' falsifiers.

**G4, the world and the story (Opus's G3).** B35, B36, B39, B38, then B51 built on (ED-IN-0408's switches are built on; "listed for overrule" means a revert commit); **S9** each B51 dial at its drafted value with a realm line. Dated tests read here: `construe` at M5, the retreat.

**G5, the remainder.** B98's residue, HZ-C, then B99 re-records the stored literals and re-takes THE NINE.

## What the realm does after each group (plain words)

G0: the tree is green and each later close starts on a base it did not break. G1: people stop spending half their season pressing duties on one another; a challenged man answers; a holder builds his works; a ruler levies a full larder; a writ's recipient obeys or refuses, not both. G2: scars, danger and grudges weigh in choices; dead settings are gone. G3: a petition reaches a room and a judge rules; a challenge becomes a duel; lords raise armies, a war is declared against a neighbour who has defenders, a field is fought and the beaten side leaves; grain moves to a short town; people die and heirs claim. G4: grievance becomes petitions and gatherings; hunger and weather touch the story. G5: THE NINE is re-read on a world that runs.

## Decisions recorded, plan edits owed (none applied)

Ledger: **`ED-IN-0410`** (recorded now; `next_free` 410 to 411). Lane rows (`ED-FA-0059`, `ED-SC-0057`, `ED-FI-0016`) are written by the batches that build their items, each citing `ED-IN-0410`: one home for the ruling, no copy. Plan: v14 §8.1 IN row (B52, then B98a), §8.2 edges, P15 sentence, B98 split with B98.47 retired, B43.11, B28's supply item, B45's items, B51's head. Register: the renumbering and the trim, at G0 and G2. `references/restructure_ledger.md` `FORK:` rows for each deletion at G2. `CLAUDE.md`: no edit (Opus conflict 15; the cap holds).

## For Jordan

**Flee.** The premise "a wounded fighter can yield, flee or die" has yield and death; flee exists only as a player-host `withdraw`. Computed flight changes who survives a fight and so what a fight means, so two defensible games differ. The conservative default, taken: not built, and no setting is inert because nothing is switched off. It gets a DESIGN-FIRST line in B42 so it has an owner. Rule on it when B42 next opens.

Nothing else survives the ladder. `dispatch`'s occasion (Fable) and `arrest` (H-951) are answered: the first rides B43.04's reading, the second is Opus's warrant row in B28.

## Not verified

Fable read plan positions at their INSTRUCTION, FALSIFIER and GATE lines, truncated; a realm line past the cut would change a verdict, and B22.32, B50.02, B27's inserts and B38 were not opened. Opus did not verify the cause of `test_cr37_deposition`'s failure, which commit moved the field goldens, whether Layer 1 §B.9 lists `Act.changes`, `.contests` and `.stratum`, or which validators' subjects died. Every count is seed 0 over one to four seasons; each falsifier is a count above zero, not a balance claim (CLAUDE.md §7). R1 rests on reasoning about the draw, not on a run at the post-S1 slate [CONFIDENCE: medium].
