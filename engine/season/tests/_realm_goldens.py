"""The realm goldens: one literal per (seed, seasons, arm). Every hash test imports from here.
A re-record is one edit to this file, in the commit that moves the world, with the mover named in
that commit's message (CLAUDE.md §7).

An item that moves the realm proves in its own commit that its revert reads the previous pin, and
records that in the commit message; the proof is not kept as a test.

Read with `build_realm(s)` and `populated.run(k, s, w=w)` at `PYTHONHASHSEED=0`, seeds 0, 1, 2, one and
two seasons, on the tree of B05.64 (`e075e511b`), RE-PINNED ONCE at B05.99 and ONCE at B14.99 (the B14
movers: `prevailed` B14.02, `fell_to` B14.03, the scene's shape B14.15, the hand B14.16; the believed price
B14.24 and the drawn mark B14.23 read equal at one season; the build hash did not move). The movers since B04.99,
each a declared B05 item, each segment between two of them read equal at seeds 0, 1, 2: the one sampler
(B05.02), the skill score without the attribute (B05.09), the averaged governing score (B05.25), the
opposition is the opponent's score (B05.11), the one obstacle form (B05.14), `Event.ending` carries the
margin tuple (B05.18), `Office.modifier` (B05.20, by encoding: the build hash too), the calibrated arm
(B05.23, the bench seats' `modifier: minor`: the build hash too), the `wounds` row in every roll's
`levels` (B05.60), the believed prior (B05.62), one spacing of remove (B05.64). Earlier: B03 by
encoding (`Office.body_function`, B03.28), B04 by encoding (`Claim.lap`, B04.01; `Person.traits`,
B04.07). RE-PINNED ONCE MORE AT B06.99 (every value below): the uniform's source changes from CPython's
generator to the keyed mix (B06.04, A-30), a stream change and not a balance change (seed 0, one season,
read equal at B06.04, B06.05 and B06.06: `7ccf4abe89d508d4221e0a0c7cbcbfaf`). RE-PINNED A SECOND TIME AT THE
B06/B14 MERGE (every value below except BUILD): B14's combat record (the scene's shape, the hand, `prevailed`,
`fell_to`) had been pinned against the old stream, so the merged tree reads a third value (seed 0, one season:
`7ccf4abe89d508d4221e0a0c7cbcbfaf` -> `10934f0f516cad26f9c85625268d971e`; the build hash did not move; each
reading equal under `PYTHONHASHSEED` 0 and 1). RE-PINNED A THIRD TIME AT B07.99 (every value below except BUILD): the task draw ships on (B07.05), a refused task act carries no band (B07.10) and `reconstruct` reads the inquiries' `routine` level (B07.11); seed 0, one season: `10934f0f516cad26f9c85625268d971e` -> `88224913106d91e81ed815cd6114497c` (arm on; with `task_draw_arm` swept off the world reads the previous pins, gate 2), read at `PYTHONHASHSEED=0` and equal under `1` at seed 0. The shipped world, `DEFAULT_FIXTURES` as they stand, with no revert applied. A test support
module beside `_scar_helpers.py`, not a registry: nothing but tests reads it.

THE B07 CLOSE'S ONE FURTHER MOVER (B07.02's `_reached`, found by the close's CORRECTNESS pass): a `move` or `migrate` drawn Partial seated its
mover at the rung one leg short of `dest`, and every settlement sits directly in a territory, which is arrival-only; `_reached` now reads
`_arrival_only` at that rung too. Seeds 0 and 1 moved (one season `88224913..` -> `c5cbd61a..`, `a7b49d60..` -> `ef37fc05..`; two seasons
`f39e02de..` -> `5b2b3c93..`, `33bf9f9b..` -> `94a4896b..`), seed 2 read equal at both spans, the arm `off` is unmoved (`ARM_OFF_PINS`).

RE-PINNED AT B09.99 and read again after the `scar.taken` id was minted as the fold mints it (`f0821359c`; it moves the hash, not the census) (every value below except BUILD, which read `d691552f..` unmoved): the batch's movers, each declared at its item and
read once here on the closing tree (`PYTHONHASHSEED=0`; seed 0 one season also equal under `1`): fewer Events (B09.01), a filled
`Receipt.delta` and `scar.taken` Events (B09.10, B09.11), the opening Event in `causes` (B09.12), the shipped `refusal_memory` and
`weigh_confidence` (B09.05, B09.08), the re-pointed belief readers (B09.07), no zero-wear `condition.worn` (B09.21: seed 0, two seasons,
644 -> 148 of that kind, log 27040 -> 26228), a seat's closing names its holder (B09.22). The B07.99 values these replace are in `git log`.

RE-PINNED AT B10.99 (every value below, BUILD too): encoding (`Person.manner_offset`, B10.58: the build hash moves, the acts and
Events read identical) and behaviour (B10.60 cohorts take no individual acts, B10.65 the seeded `self:` claims, B10.72 a want can be laid
down, with its `release` no longer forming on a faction membership: `4aac919e3`; B10.73 ARC-47's stage row); B10.59, B10.66, B10.70 and B10.71
measured equal at the shipped data and the first half moved nothing.
Read once on the closing tree (`PYTHONHASHSEED=0`); seed 0, one season, each mover in order: `6e3a066a..` -> `5f2b9826..` (B10.58) ->
`576272fd..` (B10.60) -> `39d7c1bc..` (B10.65) -> `3ed14dad..` (B10.72, before the release fix) -> `faf327b7..` (B10.73, before the release
fix) -> `c8e57653..` (B10.72's release fix, on the closing tree). The B09.99 values these replace are in `git log`.

RE-PINNED AT BA1.99 (every value below, BUILD too), ONCE for the batch BA1-cast-content, a SECOND time after BA1.02's ten `manner:` rows were held back (`8d32955b1`: they moved R-06.d's strict-top share to exactly one half). The movers are BA1.01 (the cast's `stats:` and `capabilities:`), BA1.08 (the six `relations:` rows) and BA1.12 (the two `unaware:` marks, which remove seeded `self:` claims); BA1.03, BA1.04, BA1.06 and BA1.09 read equal to their predecessors. Seed 0, one season, each on its own tree (`PYTHONHASHSEED=0`), hash (BUILD) acts/log: `c21e451f1` (the B10.99 tree) `c8e57653..` (`4c6a3a99..`) 563/12966 -> BA1.01 `f5ed8eba..` (`a621787d..`) 563/13238 -> BA1.08 `08466028..` (`17094d3d..`) 570/13315 -> BA1.12 `e279b27a..` (`f8f4cb23..`) 570/13315, the census digest moved = the closing tree. BA1.02's ten `manner:` rows are held back (the IS-A-11 draft's table (a) `manner:` column keeps them) and these pins exclude them; the BA1.08 and BA1.12 readings are the closing tree with the later mover's rows taken out, since the item commits carry the manner rows. Seeds 1 and 2 and the two-season spans were read on the closing tree only. The previous pins (recorded with the manner rows in) are in `git log`.

RE-PINNED AT B15.99 (main, after BA1.99; every `SHIPPED` and `CENSUS` value; BUILD unmoved): the fight's calibration (B15). Its readings are in `git log`.

RE-PINNED AT B24p.99 (every `SHIPPED` and `CENSUS` value; BUILD read `4c6a3a99..` unmoved at seed 0, on the B24p tree before the merge): the batch's movers, each declared at its item: the five influence
verbs `argue`, `lie`, `speak`, `tell` and `interrogate` rest on the proceeding entry (B24p.19), each hearer is moved for himself (B24p.20), what the beats
show is deposited with those who saw it (B24p.22), the six roles (B24p.23); the docket item's `arranger` and `rig` (B24p.24) move the realm's hash by their encoding, the item's two keys. Read once on the
closing tree (`PYTHONHASHSEED=0`, twice equal, the six readings); seed 0, one season, each mover in order: `c8e57653..` (batch open) -> `ae2019b6..` (B24p.19) ->
`4b7d0ca5..` (B24p.24) -> `aae24e2a..` (B24p.20) -> `ce07cfb4..` (B24p.22) -> `a0000b5e..` (B24p.23, the closing tree). The B10.99 values these replace are in `git log`.

RE-PINNED AT THE B24p.99 CLOSE (the six `SHIPPED` hashes; `BUILD` and every `CENSUS` value, acts, log and digest, read unmoved on the B24p tree): the close's fixes to the proceeding. `heard` is
read against the man opposite again (`lead(inp, other side)`, as `esteem` is), not against the one addressed in an abridged act: that is the one that moves the realm (seed 0, one
season, reverted alone it reads `a0000b5e..`; each of the others reverted alone, one at a time, leaves the new hash, so they are inert at that reading). The rest: an abridged
close reads the addressed man's own `Margin`, not the last hearer's; `believes` and `false_items` read claims at the world's tick and only truth-valued ones; the chooser's
believed path filters claimants to persons and raises the fold's data defects; `View.odds` signs the mood toward `for`; `odds_of` is `None` for a verb that proceeds. Read
once on the closing tree (`PYTHONHASHSEED=0`, twice equal); seed 0, one season: `a0000b5e..` -> `acdee97d..`.

RE-PINNED AT THE B24p MERGE WITH MAIN (BA1.99 and B15.99 landed on main while B24p was open; every `SHIPPED` and `CENSUS` value, BUILD unmoved: `f8f4cb23..`, main's, at seed 0): the merged realm is a third state. Seed 0, one season,
read twice equal at `PYTHONHASHSEED=0`: main `4aab36db..` (B15.99) and the B24p tree `acdee97d..` -> `1e3cd6db..`.

RE-PINNED AT B21.99 (every value below, BUILD too), ONCE for the batch B21-fa-governance (57 commits since `c21e451`, 144 files; `git diff --stat c21e451..a390628` reaches `engine/season/loop`, `queries`, `state`, `data`, `decision`, `boot/realm.py`, `offices.yaml`, `rosters.yaml` and `verb_table.yaml`, which every pin below reads). The movers are the batch's declared behaviour movers (B21.51 to B21.57, B21.63, B21.65, B21.66, B21.69, B21.73, B21.79, B21.80 to B21.83) and the first half's (B21.02 to B21.23). Seed 0, one season, hash (BUILD) acts/log: `c8e57653..` (`4c6a3a99..`) 563/12966 at `c21e451` (the B10.99 tree, before the batch) -> `e279b27a..` (`f8f4cb23..`) 570/13315 at the BA1.99 pin (`ce61cbf`) -> `fbc82e79..` (`7eb6293a..`) 425/9290 at `a390628` (the closing tree). Seeds 1 and 2 and the two-season spans were read on the closing tree. The BA1.99 values these replace are in `git log`.

RE-PINNED AT THE B24p MERGE WITH B21 (B21-fa-governance landed on main while B24p was open; every `SHIPPED` and `CENSUS` value, BUILD unmoved: `7eb6293a..` at seed 0): the merged realm is a fourth state. Seed 0, one
season, read twice equal at `PYTHONHASHSEED=0`: main `fbc82e79..` (B21.99) and the B24p tree `1e3cd6db..` -> `38044624..`. The B24p tree's shipped values are in `git log`.

RE-PINNED AT THE B11 MERGE WITH MAIN (B24p and B21 landed on main while B11-fi-readers was open; every value below, BUILD too: B11's encoding movers B11.08, B11.17 and B11.74 move the build hash, `7eb6293a..` -> `08a3ac1534672c8c4f1f0576a11dc1e7` at seed 0): the merged realm is a fifth state, read twice equal at `PYTHONHASHSEED=0` on the merged tree: main `380446248fd513..` (B24p merge with B21, seed 0, one season), the B11 tree `793f29fd..` (this branch before the merge) and the merged tree `94dc5293c35bb143d905e35098a0319d` (acts 392, log 9320). The merge also needed `rosters.yaml: seat_founding_kinds`: B11.08's ledger-sourced vacancy left a seat nobody has held unnamed, so B21's founded office was never offered to the man who founded it; it now reads as vacant from its founding. The B11.99 values are in `git log`.

RE-PINNED AT B08.99 (every `SHIPPED` and `CENSUS` value; BUILD read `08a3ac15..` unmoved, as at the S13 base `8142371`), ONCE for the batch B08-scene-order. The movers are B08.03 (a scene is folded in its own order) and B08.04 (the chooser sets `after` from the row, so a skipped second interaction logs a refusal at clause `sequence`); B08.05 (the precedence draw) reads equal here, since no rivalry group forms at seeds 0, 1, 2 in two seasons; B08.01, B08.02 and B08.06 are EQUAL. Seed 0, one season (`PYTHONHASHSEED=0`), hash acts/log: `94dc5293..` 392/9320 (`reading @8142371`, the S13 base) -> `0f7f42a3..` (B08.03, that item's reading) -> `6a394d86..` 377/7804 (B08.04, which B08.05 and B08.06 leave; `reading @ce09a54`). Seeds 1 and 2 and the two-season spans were read on `ce09a54` and on `8142371`. The B11 merge values these replace are in `git log`.

RE-PINNED A SECOND TIME AT B08.99 (every `SHIPPED` and `CENSUS` value; BUILD unmoved), after the batch's close applied an antagonist's ruling (`44cdf60`): `decision/choose.py::hangs_on` also requires the same counterparty, so an `argue` to one hearer no longer hangs on an `argue` to another. That removes every hang in the realm over two seasons at seed 0 (acts with `after` set 238 -> 0, skipped at clause `sequence` 230 -> 0): the realm reads B08.03's value again at seed 0, one season (`0f7f42a3..`, which c32da4e's body records for B08.03), and no longer carries the B08.04 values above. Seed 0, one season (`PYTHONHASHSEED=0`): `6a394d86..` 377/7804 (`reading @c32da4e`) -> `0f7f42a3..` 392/9319 (`reading @000d177` plus this edit). The values above are in `git log`.

RE-PINNED AT B12a.99 (every value below, BUILD too), ONCE for the batch B12a-world-motion-and-ground (37 commits since the open commit `8142371d0`, the B11-fi-readers close: B08-scene-order merged to main while this batch was open, so the values below are read on the MERGED tree (`ce20d65e0`: this batch on B08's main) and the pre-B08 chain here is the batch's alone). The movers that moved the shipped realm are three, each read on its own tree at `PYTHONHASHSEED=0`: B12a.15 (a `move` to where the mover stands is refused, H-140), B12a.54 (`endowment_mode` `uniform` -> `ground`: the Site set and the starting stores) and B12a.55 (`granary_seasons` 0 -> 4: the treasuries' starting stores). Seed 0, hash build / one season / two seasons: `08a3ac15..` / `94dc5293..` / `ba502b30..` (open) -> `08a3ac15..` / `6671e3c6..` / `a5182a4e..` (B12a.15) -> `a241435e..` / `3c86e3a6..` / `09f8202f..` (B12a.54) -> `ba0ecd0e..` / `6a39e62c..` / `404a6137..` (B12a.55, and the closing tree: B12a.56 to B12a.99 read equal at the shipped realm). Seed 1 one season `f2b715d1..` -> `3557c4c7..` (.15) -> `24b33bce..` (.54) -> `b0473a33..` (.55, the closing tree), two seasons `6703a00f..` -> `9f6cb705..` -> `e8c0be9b..` -> `adc54867..`; seed 2 one season `c30707ca..` -> `df0e620a..` -> `8d6dba9a..` -> `1dc0d1c7..`, two seasons `2b121693..` -> `6492bbf1..` -> `d905acea..` -> `65fd9e7e..`; the build hash reads `ba0ecd0e..` / `a8ebd0f1..` / `c9a8221e..` at seeds 0 to 2 (it moves at .54 and .55 only). Declared movers that read INERT at the shipped realm (hash equal, seeds 0 to 2 or 0 to 3, their commit bodies say why): B12a.05, .06, .08, .14, .56, .62, .66, .69; B12a.03 built nothing. The values these replace are in `git log`. The merged-tree values (B08 and this batch together), read once at `PYTHONHASHSEED=0`, seed 0: build `ba0ecd0e..` (B08 does not move it), one season `56d183c1..` (the batch-only tree read `6a39e62c..`), two seasons `a2e6baef..`; the six `SHIPPED` and `CENSUS` values are those.

RE-PINNED AT THE B21b PARTIAL CLOSE, on the merge with main's B08 and B12a (every value below, BUILD too; a partial batch, so B21b.99 re-pins the rest later): B21b.02's `guards` default flip (the three guard cohorts are seated at build: BUILD `ba0ecd0e..` (B12a.99) -> `bc0df867..`, seed 0 one season `56d183c1..` (B12a.99) -> `78be13f7..`), B21b.01's march cap (every march event now carries its `march.nth` and `march.cap` reads in `observed`, so a world with a march moves; no march formed at seed 0, one season, and the hash with the cap off is the hash with it on) and B21b.04's plurality licence. Read once on the merged tree (`PYTHONHASHSEED=0`). The control: `build_realm(0, guards=False)` at seed 0, one season reads `56d183c1..`, B12a.99's value, so the flip alone moved it; the other cells have no cap-off or guards-off control.


RE-PINNED AT B16.99 (every `SHIPPED` and `CENSUS` value but seed 1 at both spans; `BUILD` unmoved, main's), ONCE for the batch B16-pc-round (a partial batch: B16.01 to B16.04), on the merge with main at B21b's merge (`ac899f123`, which holds the previous pins; B08's `842026ea3` and B12a's `602d737a2` were merged before it). The one mover is B16.03 (PB step 2, A-30): every fight's rounds draw from `H2(fight_key, "round:<r>")` and not from one sequential stream, a stream change and not a balance change; B16.01, B16.02 and B16.04 read equal (seed 2 one season on the S13 base `c30707ca..`, before B08 and B12a). Read once on the merged tree (`PYTHONHASHSEED=0`), one season: seed 0 `78be13f7..` -> `bd82f41c..`, seed 1 `891221f8..` (equal: no fight), seed 2 `249e63ee..` -> `4eb478f8..`; two seasons: seed 0 `131f0afc..` -> `709bcbbb..`, seed 1 `b9e5f6e5..` (equal), seed 2 `d1cdb411..` -> `3af84a38..`. The previous pin of each reads back on main (B21b's tree).

MERGED WITH B12b (#649) AFTER B21b.99: `BUILD` is B12b's (`5f180996..`, B21b moves none); the `SHIPPED` and `CENSUS` values below are B21b.99's, read BEFORE that merge, and read RED on the merged tree (seed 0, one season: `afe03452..` against `51a7fe08..`, `PYTHONHASHSEED=0`). Not re-recorded here: the shipped-output pins are re-recorded once, at the workplan's B99 (`proposals/2026-11-26-defer-pins.md`, `shipped_pin`).

RE-PINNED AT B21b.99 (every `SHIPPED` and `CENSUS` value; BUILD unmoved, `bc0df867..`), ONCE for the remainder of the batch B21b-fa-war (B21b.05 to B21b.25; its first part, B21b.01 to .04, re-pinned at its own close above). Seed 0, one season, each mover in order: `2bd6991c..` (the clean tree at the batch open; main's B16.99 record `bd82f41c..` did not match its own tree) -> `be52c3aa..` (B21b.08, the join filter, the leave body and the founder stamp) -> `51a7fe08..` (B21b.10, the sworn man's land as plain referents) -> `b8b82988..` (B21b.11, the `declare` row) -> `51a7fe08..` (the close's fixes: `declare` no longer forms on a creed its declarer holds a `commit` on (`held_edge_declines`), which removes the five own-faction `declare.refused` and so B21b.11's whole move at this cell: the value EQUALS B21b.10's; and `plot_targets` reads the claims `holders_named` names, not the live `hold`s, R-7); B21b.05, .06, .12 to .14, .16, .18, .21, .22, .23 and .25 read equal there. The other cells were read once on the closing tree (`PYTHONHASHSEED=0`), after the close's fixes.

RE-PINNED AT B16.99 (every `SHIPPED` and `CENSUS` value; `BUILD` unmoved), ONCE MORE, on the tree after B24's merge (`fdfd350b6`): the first re-pin of the batch (#640) was taken on B21b's tree and B24 was merged into the branch without the realm being re-read, so `main` carried pins that read red. The movers are B16.03 (PB step 2, A-30: every fight's rounds draw from `H2(fight_key, "round:<r>")`) and, together with it, B24's hearing, which meets fights at seed 0 and 1 too; B16.01, B16.02 and B16.04 read equal. Read once on this tree (`PYTHONHASHSEED=0`), one season: seed 0 `bd82f41c..` -> `2bd6991c..`, seed 1 `891221f8..` -> `b1e29963..`, seed 2 `4eb478f8..` -> `4ffb39de..`; two seasons: seed 0 `709bcbbb..` -> `661aa7a5..`, seed 1 `b9e5f6e5..` -> `1418e4e9..`, seed 2 `3af84a38..` -> `d5c594ce..`. The earlier of each is #640's.

RE-PINNED AT THE B12b PARTIAL CLOSE (`BUILD` and every `SHIPPED` and `CENSUS` hash and census digest; acts and log lengths UNMOVED, read on the tree merged with main's B16.99, `PYTHONHASHSEED=0`): B12b.18 (`Rung.envelope` deleted, an encoding mover: every world's encoding moves, no act: BUILD seed 0 `bc0df867..` -> `5f180996..`) and B12b.42 (every `tend` fold carries the two `ration.*` Observations in `Event.observed`: the Event log's bytes move, its count does not). One season, seed 0 `2bd6991c..` -> `ccf4a237..`, seed 1 `b1e29963..` -> `18daa0b6..`, seed 2 `4ffb39de..` -> `fcf104d5..`; two seasons, seed 0 `661aa7a5..` -> `c3c4330a..`, seed 1 `1418e4e9..` -> `8440fd10..`, seed 2 `d5c594ce..` -> `bd5115ce..`. The control: acts 417, 896, 465, 928, 439, 965 and log lengths 9460, 21553, 10170, 25520, 9746, 21909 equal main's pins cell for cell. The B12b movers that read hash-equal at the shipped realm (B12b.25, .28, .33, .40, .41, .47) moved no pin.

RE-RECORDED ONCE AT B52.01 (workplan v16, track T0.in/1; every value below: BUILD, SHIPPED, CENSUS, ARM_OFF, ONE_INTERACTION_SEASON_1; `ARM_OFF` and `ONE_INTERACTION_SEASON_1` moved here from
`test_task_draw.py` and `test_scene_sequence.py`), read on the adopting commit `74607db` plus the hole-id fix, at `PYTHONHASHSEED=0` under PYTHON 3.11, the interpreter CI pins. The seed-0 hashes of SHIPPED and ARM_OFF at one and two seasons
read differently under 3.13 (BUILD, every CENSUS value, seeds 1 and 2 and `results.json` read the same under both). The movers since the last re-record (`8f317ec02`, 2026-11-27) are the game-code PRs
#647, #652, #653, #654, #656, #657, #659, #662, #663, #664, #665, #671, #672, #673, #675, #677, #682 and the B18 batch; which of them moved which pin was NOT bisected one by one. The values these replace are in `git log`.

RE-RECORDED AT S-R03'S CLOSE (workplan v16 §1.3 (b); BUILD, SHIPPED, CENSUS, ONE_INTERACTION_SEASON_1, and ARM_OFF at seeds 0 and 1) on `main` at `7c628262` under PYTHON 3.11, `PYTHONHASHSEED=0`. Seed 0, one season: BUILD `5f86aba7..` -> `3f30ee6e..`,
SHIPPED `e0de1d83..` -> `1393a0a6..` (515 acts / 13160 log -> 259 / 7418). The movers since B52.01 (`f8825891`) are the game-code PRs #696 (R07.ch), #697 (R09.engine), #698 (T0.obs), #699 (R04.c5g), #700 (R04.c3j/1), #701 (R04.c4/1), #702 (R07.fi),
#703 (R02.ch), #704 (R04.c2), #706 (R08.in/1), #707 (R04.c2d/1), #708 (R05.del/1), #709 (R01.era/1), #710 (R04.c4w), #711 (R04.c3/1), #712 (R03.in), #713 (R04.c1/1), #714 (R04.c6/1), #715 (R09.mb), #716 (R01.motion/1), #717 (R04.c5),
#718 (R01.readers), #722 (T0.mb), #724 (R06.ch), #725 (T0.obs), #729 (R02.ch), #730 (R07.fi), #734 (R01.motion), #735 (R01.era/2), #736 (R08.in/2), #737 (provisional content), #738 (R04.c1/2), #740 (R04.c3j/2), #743 (R04.c6/2), #744 (R09.mb/2),
#745 (R04.c2d/2), #748 (R01.era/3), #749 (R01.motion/2), #750 (R04.c4/2), #752 (R04.c3/3), and #728, #741, #742, #747, #751 (branch `claude/epic-archimedes-myqiqc`, no track named). Which of them moved which pin was NOT bisected one by one.
The one mover read alone is R03.in (#712, `5387700b` against its parent `9aa16d6b`, seed 0, four seasons, `PYTHONHASHSEED=0`, python 3.13): hash `9cdfa307..` -> `efa38b35..`, acts resolved 1755 -> 1788.
ARM_OFF at seed 2 is NOT re-recorded: `task_draw_arm: off` at seed 2 raises in `modules/mass_battle` (hole H-1182), so the two stale values stay until that run completes.
"""

BUILD = {0: "3f30ee6e7134d2ef2daf7588464b81bd"}                      # build_realm(seed), unplayed

SHIPPED = {(0, 1): "1393a0a607cfd7f589b799d580e7a2fb",
           (0, 2): "3650d46f67ddfb785ff89a4047169509",
           (1, 1): "7e55e668464407bb5a2a573acea33724",
           (1, 2): "77a0c0555e511fe2a609301136fc06c3",
           (2, 1): "b4ba83b832eb4b925abc4df133de3252",
           (2, 2): "4e1a40202e63ae91e4bebaefcee628cb"}    # B52.01 re-record (python 3.11, `PYTHONHASHSEED=0`); the earlier values are in `git log`

#: What the run leaves, beside its hash: `acts` is `populated.run`'s act count, `log` the
#: length of the world's Event log, `census` the sha256 of `populated.run`'s return value as sorted
#: JSON (the census plus `acts`, `actors`, `act_subjects` and `claim_sources`).
CENSUS = {
    (0, 1): dict(acts=259, log=7418,
                 census="01a97f77c8613f227dd563bbbba9e5db72b18a17f04d72ff87a3019131eba431"),
    (0, 2): dict(acts=475, log=14541,
                 census="8c7d669b7cd73341ef56a896e9503f53d8f98a0cb3b9128e4b4d7213c9fae07d"),
    (1, 1): dict(acts=259, log=5543,
                 census="f5308b2aa21a131337ab1b84d0f4e9ac2083957e4e7a2a30559b7bdce88a95ca"),
    (1, 2): dict(acts=499, log=12103,
                 census="8046c9faa5ec3dccbd212ef259822a1705696910bd3e3ce7977260c9ac14cd82"),
    (2, 1): dict(acts=252, log=6422,
                 census="fdf74c744d7f2417c6051683b15f796e360cc1c4afb2ad150ad83028ab3eb768"),
    (2, 2): dict(acts=484, log=13510,
                 census="eab10e08c1896751c4abfb64df99b924537b84bca092d1c8e72bad9b35760aa8"),
}

#: The world with `task_draw_arm: off` (`test_task_draw.py`), per (seed, seasons): the arm-off realm, a stored realm pin beside `SHIPPED`.
ARM_OFF = {(0, 1): "3c126b4e90205fb4e3d8650cb1429288",
           (0, 2): "8100624897cd3178f39b163ae2808ad0",
           (1, 1): "bed48b7449439d7fcb08571b909a64f9",
           (1, 2): "460d22eccdca42156d38551cdc07d30e",
           (2, 1): "4ea89ba6b2492d33a4ccb901b4a729b9",
           (2, 2): "61790a30dd7ed19e7aba472352e7029b"}

#: `build_realm(0, fixtures=DEFAULT_FIXTURES.sweep("interactions_per_scene", 1))` after one season (`test_scene_sequence.py`), `PYTHONHASHSEED=0`.
ONE_INTERACTION_SEASON_1 = "39576a4d35db1c4e973ae7c0d101d0bb"
