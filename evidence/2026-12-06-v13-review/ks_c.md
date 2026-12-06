KS-C, the antagonist pass on s6 (/tmp/claude-0/s/820534643000/scratchpad/s6.md). I only read files, edited nothing in the repo and ran no pytest. Plan parts are cited the way s6 cites them (pNN = workplans/valoria_master_workplan_v12_partNN.md, c = _cont, v13pN = v13_partN.md).

**Bottom line**
- The premise index and the conjunct list mostly hold: about 80% of the cited lines say what s6 claims.
- Three of s6's ten gaps should be overturned or largely rewritten (gap 6's fix, gap 10, and most of gap 1's fix). Several more need softening.
- s6 under-reports what the plan's own gates can see.
- The biggest new problem: s6's cheapest fix for gap 1 breaks a Layer 1 rule (`decision/` may not import `world_q`).
- One sharpening: B12c's own gate (not a silent gap, as s6 says) already requires the upkeep verbs to be chosen and executed. Today that gate would fail, and B12c sits on the critical path.

## 1. Premise table (premise | what s6 says carries it | my ruling | evidence)

**Rows I confirm without change.** These are the premises that hold and need no work: A1 P1 reach/answer/recall, P3 draw, P5 formation, P6, P7 pipeline; A2 S1a mechanism, S3a channels, S4a; A3 PC-1, SG-1, MB-1 module, XS-1, CH-1 live scar; A4 S1, S4, S7, S8. I sampled them and none needs work.

**A1 (governance)**
- **P1 link 7 (obeying does what was ordered).** s6: B28.03 + B43.04(b). **Upheld, incomplete.** B28.03 writes an `oblige` and the terms fall back to a default pool because a Proposition has no verb field (p35:173-174). s6 leaves out B32.05 (an `issue` names a form with a due date) and B28.02 (links 4-5) (s3.md:22,57,161).
- **P1, about 60% of writs fail.** s6: none. **Upheld as no-carrier**, with 0 plan hits for `dispensation.ignored`. But this is a draw's odds, not a defect claim, and B98.20 raises governance obstacles, which pushes the other way (p44:496).
- **P1 answers formed, attempted 0.** s6: B47.07 → B43.04. **Confirmed** (v13p3:61-62 lists comply and evade/defy). s6 misses that B28.03's gate also needs `compliance.given/withheld` above 0 (p35:203).
- **P2 links 1-4 (vacancy heard and offered).** s6: B38.61 / B98.77. **Softened, observation.** B38.61 intersects `vacancies(w,p)` with `may_claim` (p41:253). `vacancies` only returns seats for people whose seat grants `confer` (world_q.py:4672-4676, 4692-4695). A throne that passes by inheritance refuses `confer`, so its heir is probably never given the mandatory question. I did not run this.
- **P2 link 5 (the heir chooses `succeed`).** s6: none. **Gap upheld; s6's reason is wrong.** B43.04's reading list leaves out `succeed` (v13p3:37, 61) even though its source H-615 lists it (:54), and §3.2 leaves it out too (v13:611, 613). But (d)'s phrase "a vacancy in a seat the holder fills" means exactly `world_q.vacancies`, the appointer's view. It does not mean "held seats (duty)".
- **P2 refill by confer/establish.** s6: B43.04, B98.01. **Confirmed.**
- **P2 occasion (deaths).** s6: B37.10, with K1 #3 not applied. **Upheld, misread cited.** B37 has no gate on B43 or B44w (p32:18-28). s6's "v13p4:268" is really :263, and that line says B44 does not wait on B37 — it does not reject K1 #3. The plan's real position is A-15, v13:613, and B37.10 step 4, which names B43.04 as the refill owner (p32:262).
- **P2 link 7 (legitimacy: lawful heir over usurper).** **s6 omits this premise.** Carriers: B32.07 and B98.60 (presumption gain), B44.R1, B32.14, B27.19 (s3.md:24, 31; s5.md:228, 270). None of them reaches the choice.
- **`revoke` (A1 cut table, R-04.a).** **Missing from s6 §1.** It appears only in §2 (v13:275; H-207 (A) at hole_register.yaml:4591).
- **P3 holds.** s6: B44.07. **Confirmed** (v13p4:210-220).
- **P3, the card moves no behaviour.** s6: B98.28 gates on formation. **Upheld** (p44c:64, rule (a)). s6 omits that B39.15 re-aims the tension draw into a second card schema (p42:521; s5 F8).
- **P4 strife instrument, strands half, escalation.** **Confirmed.**
- **P5 goal lean is about zero.** s6: B98.14 plus a conditional (d)/B44.05 edit. **Confirmed** (p44:411-415).
- **P7, the score values nothing.** s6: (d) and B44.05. **Confirmed.** The (d) form is bound by Layer 1 AX-2 (04_CODE_ARCHITECTURE.md:656).

**A2 (social, fieldwork, telling, memory)**
- **S1a, a Partial "win" moves nothing and losing costs nothing.** s6: B27.07, B27.08. **Confirmed.**
- **S1a, 79% of `argue` refused (H-270).** s6: uncarried. **Overturned.** B22.09 (p33:362-370) makes a refusal on `with` teach the actor, and it works at stem level. `argue`'s `to` is a `with` operand (verbs.py:309). B98.89 flips `telling_hearers` to `seen_since_move` (p44c2:306), which restricts `argue`'s `to` to people actually present (options.py:1752; person_q.py:2728-2734). That flip is conditional on a two-hop gate. s6 grepped the hole id instead of the mechanism.
- **S2a, using a finding (H-317).** s6: none. **Confirmed**, 0 hits.
- **S2, cull the fieldwork indirection.** s6: B35 contradicts the cull. **Confirmed.** B35.17 adds an `inquiry_modules.findings."thread.read"` row on fieldwork's pattern (p36c:154-163).
- **S3a, named teller.** s6: uncarried, with weights built on a 0.2% path. **Upheld.** `teller_weight` returns 1.0 whenever the chain is empty (person_q.py:3218), and v13:613 says the named teller has no carrier.
- **S4a, grudge polarity (H-337).** s6: none. **Upheld**, 0 hits. But see the fix caveat under gap 9.
- **S4a, stance ≈ 10× pursuit.** s6: B98.07. **Confirmed** (p44:316-319).

**A3 (combat, mass battle, characters, threadwork, dice)**
- **PC-1b, dominant kit.** s6: none. **Confirmed.** s6 omits B98.38 (s5.md:203).
- **PC-2, H-263 text stale.** s6: none. **Confirmed.**
- **PC-3, challenge accepted twice.** s6: B28.07. **Confirmed** (p35:289-292).
- **PC-3, yield not told and no regard.** s6: B42.01, B98.10. **Upheld.** s6 omits B38.67 and B23.18 (s5 F7; s4.md:39).
- **SG-1 Ob-shift display functions.** **Confirmed** uncarried.
- **MB-1 season, levy → field.** s6: a reading in B22.33(ii). **Confirmed** (p33c:258). B31.13's premise is stale: p39c:298 says provisioning ships off, but fixtures.py:2094 turns it on for the realm.
- **MB-2, casualties → weight.** s6: B22.33(i), conditional. **Confirmed.** If the count reads 0, nothing needs editing: the army-Record path already scales fielded troops by body (seam/wrappers/mass_battle.py:235-238, 247-248). s4.md:59's "no position" is stale.
- **Graded walls leftover (terrain.py:190).** **Confirmed** no owner (s2 B22.11).
- **CH-1, `conviction.py` cull.** s6: B25. **Confirmed** (p30c:92; knots.py:351-352).
- **TW-1, integer pool vs continuous pool.** s6: deferred. **Confirmed** (s3.md:14).

**A4 (settlements)**
- **S2, the year is flat.** s6: B98.30 BLOCKED. **Confirmed** (p44c:84-89).
- **S3, upkeep chosen.** s6: no choice carrier, silent. **Sharpened.** B12c's REQUIREMENT treats any of restore, work, sabotage, requisition, found or build not built out as a failed gate (p28:22, 25).
- **S5, migrate.** s6: B47.07 → B44.04/05. **Confirmed** (v13p4:194-240).
- **The rest of A4.** Confirmed.

**A5 premises s6 has no row for**
- G9: the court opens and never resumes. Carriers per s2/s3: B25.03, B27.01, B27.18, B27.28 step 5, B32.24, B28.36.
- Pardon and give formed on the wrong class or an absent party (A5:193): B32.25, B28.02.

## 2. Mismatches between s6 and s1-s5

**s6 names a carrier the bottom-up passes deny**
- R-04.c1: s6 lists B22.13 and B45.01 for `train`. s2.md:126 says `train` is already built out (at 4 seasons), so neither adds reach.
- K1 #4a: s4.md:59 says casualties → weight has no position. s4 is the stale one (it grepped v13 only); B22.33 is in p33c, amended by PR #661. s6 is right.

**s1-s5 name carriers s6 leaves out**
- A1.P1 link 7: B32.05, B28.02.
- A1.P2: B32.07, .12, .13, .14, .19; B98.60; B44.R1; B39.05/.06; B37p.03; B22.22.
- A1.P3: B39.15.
- A1.P6 / G9: B25.03, B27.01/.18/.28, B32.22-.24, B28.31/.36.
- A2.S1 H-270: B22.09, B98.89.
- A2.S3 `tell` formation: B44.01, B98.17, B25.06, B28.11, B25.19.
- PC-1b: B98.38.
- PC-3 / XS-1: B38.67, B23.18, B28.05, B37.13 / B98.50.
- A4.S5: B22.06/.07/.08, B98.25, B98.27.
- G7 refill instrument: B37.05 and B37's batch gate (DEATH CENSUS has a `refilled` column, p32:34).
- G10 petitions: B38.08-.13, B25.05, B27.24.

Most of these reach the break only partially or not at all. So s6's "uncarried at the choice" verdicts mostly survive, but its §1 is not a complete index.

## 3. Can the named gate see the conjunct?

- **R-04.a.** B43's gate quotes `aperture` att/ex/via before and after (v13p3:26; aperture.py:1015, 1053), and B43.04's test requires an attempt through a seat (v13p3:65). **Yes.**
- **R-04.c1.** `chronicle`, plus `train` built out. **Yes.**
- **R-04.c2.** The `loop:` line counts ordered, answered, responded, vacated, filled (governance_spine.py:557-569). **Yes, sharpened two ways.**
  - `responded` needs `revoke`, `open_case` or `arrest` attempted against someone who withheld (:563-564). `revoke` is undriven by ruling and `arrest` has no carrier, so `open_case` is the only route.
  - `filled` counts any opened seat-hold (:567), so `confer` counts. s6 ties this link too tightly to `succeed`.
- **R-04.c4 / R-07.c.** The FOUGHT FIELDS line (requirements.yaml:569, 578). **Yes.**
- **R-04.c5.** **Yes.**
- **R-04.c6.** `valley` plus BUILT OUT, and B12c's gate asserts it (p28:25). **Yes**, and it will probably read red.
- **R-04.c7.** The pytest observes, but by B44.02's own figure only 4 of 20 runs end (v13:596). The 20-run test stays red (requirements.yaml:625). **Yes — the gate sees it, but the carrier is not enough.**
- **R-05.a, b, c.** corpus_run's class line, the BUILT OUT block (which counts only acts the chooser formed, requirements.yaml:657-668), and NULL SCENES. **Yes.**
- **R-06.a / R-08.a.** corpus_run reads only `p_a`'s first question in each case world (corpus_run.py:1150-1154, 1167-1170). **Partial, confirmed.**
- **R-06.b / R-06.c.** Recorded only / deleted. Agree.
- **R-07.d.** Passes; its status is edited at B99. Agree.
- **R-09.b.** Prints "yes", but the conjunct's default-pool control has never been run (requirements.yaml:1102-1106). **Yes, sharpened:** B99 owes that control.
- **R-03.c.** **Overturned (s6's runner-up claim that this red pin collides with B28's gate).** The red test compares a stored hash constant on a built realm (test_scene_sequence.py:247-251). conftest.py:64-72 and 133-137 therefore mark it `shipped_pin`, and P15 deselects such tests until B99 (v13.md:112). P17(1) also reads "green" as "green but for carried reds" (v13.md:114).
- **R-09.a.** Read at B99. Agree.
- **R-06.d flag.** **Confirmed, sharpened.** Its argv scores a built realm with no season played (decision_spread.py:468), so it cannot see the stance term that only builds up in play. Its "holds: yes" rests on one seed clearing 0.5 by 6 of 516, with seeds 1-2 and the control arm not re-read (requirements.yaml:793, 802).

**K1 conclusions (s6 §3)**
- **#1 (response side).** Upheld. But B12c's gate does observe the restore/work verbs, so s6's "silent" is wrong at the gate level.
- **#2 (regard or draw).** Confirmed: B98 gates on B43 and B44w (p44:80-82).
- **#3 (gate deaths on the motive build).** Not applied. But the failing link *is* observed: B37's batch gate reads `refilled` per death (p32:34) and B37.10 quotes `filled` (p32:262). s6 says no gate sees it.
- **#4a (casualties → field size).** The body scaling s6 calls "not stated" is stated in code (mass_battle.py:235-238).
- **#4b (challenge spent).** Yes.
- **#5 (levy → field).** A reading only. Confirmed.
- **#6 (whole game).** **Softened.** There are gates that read chains, though each is conditional on its flip:
  - B38.13 rows 4 and 6 compare executed acts against the control and require a "kept waiting, then …" chain (p40:478-479).
  - B98.06 gate 4 (p44:306).
  - B98.77's C7 a→b lift (p44c2:189).

## 4. The ten gaps

1. **`succeed` has no carrier — gap upheld, fix rejected as written.**
   - The (d) phrase is misread (see P2 link 5).
   - Reading `world_q.vacancies` from `choose.py` breaks Layer 1: `decision/` "does not import `world_q`" (04_CODE_ARCHITECTURE.md:656, :1027 row 2; choose.py:50 imports only `person_q`).
   - `vacancies` returns nothing for anyone not granted `confer` (world_q.py:4675), so it would never name an heir's seat anyway.
   - Conformant cheapest form: add `succeed` to B43.04's reading and after-reading. In the (d) reader, test person-side whether the candidate's subject is a seat his own ledger names vacant (`person_q.vacant_named`, world_q.py:4673, 4698), matched on the row's shape and never the verb's name (choose.py:451). No new term, no new query.
2. **Four B98 flips gate on formation — upheld for B98.28 and B98.14; sharpened for B98.50; softened for B98.61.**
   - B98.50's rule counts `fight` formed (p44c:280), but its own source band says "attempt per seed-season" (p32:46; p44c:278). The plan contradicts itself there.
   - B98.61 is an occasion dial, so formation is the right thing for it to observe.
   - Fix softened: `aperture` prints per-verb columns only (aperture.py:1015-1053). It cannot attribute an attempt to a card's goal object or to an enmity/grievance occasion. The cheap sufficient form is the difference in verb attempts between the control arm and the flipped arm, which B98's control-arm rule already runs (for B98.28, A1's act-count diff).
   - This edits the items' own "quoted, not asserted (V2)" lines (p44:318, 414). That is allowed: V2 (v13.md:117) binds tests, and B98.15 already reads attempts (p44:426).
3. **B47.07 routes only governance and travel — routing gap upheld, sharpened.** Not silent: B12c's IS-A-08 gate (p28:22, 25) will fail on the upkeep verbs on the critical path. This is the same pattern that failed B21b, where Jordan re-scoped declare/march/retain (requirements.yaml:697-699). Close it by re-scoping B12c's REQUIREMENT the same way, plus the v13 §3.2 line. `fabric_known` and `works_unmade` do not exist yet and are `world_q` readers, so any reuse must arrive as question referents (AX-2).
4. **K1 #3 (B37 gate) — upheld that it is not applied; softened.** The citation is wrong, and refill is observed (p32:34). A B44w edge is unjustified (that batch is travel, not refill). A B43 edge (one line) orders the `confer` refill but cannot save heir seats without gap 1. The plan's acceptance rests on Jordan's A-15.
5. **B98.07 has no collapse bound — upheld** (p44:315-319). The smallest value is the most damped, so "smallest that passes" leans toward the oblige flood. A CLOSE clause is fine, as an amendment to the item's V2 choice.
6. **R-06.a/R-08.a gate narrower than the claim — observability upheld; fix overturned.**
   - `tell` is uncelled by design (rosters.yaml:5513-5518; P12 at v13.md:110).
   - `argue` and `covenant` cells are "a judgment the build position does not own" (rosters.yaml:5446-5456).
   - G-1 leaves uncelled verbs out of the count on purpose (verbs.py:3030-3034).
   - Pursuit-scale cells cannot move tops won on stance 8.0.
   - Cheapest correct fix: CLOSE — state the instrument's scope at B99, and read the deciding term's share with `choose.deciding_term` (choose.py:981).
   - Minor: after B45.01, 17 verbs stay uncelled, not 16 (rosters.yaml:5432-5518).
7. **Teller weighting — premise upheld; details softened.** B38.22 is also new code (p40c:124), so B25.20 is not "the only new code". B25.20's cite says `options.py`, but the owner is person_q.py:3214. Holding B25.20 means holding B98.47 too.
8. **Levy → field 8 v 8 — upheld** (p33c:258; p39c:298 vs fixtures.py:2094). "Undeclared MOVER" softened: B31.13 is hash-equal while no field is fought, and becomes a mover after B22 starts producing fields.
9. **Grudge polarity — upheld; fix softened.** The loader already gives −1 to rows done against their subject (verb_table.yaml:52-53; verbs.py:1004-1006). Check each row's loaded sign before drafting cells. The values belong to the CHAR lane / Jordan (p40:291).
10. **Formation churn — overturned for `argue`, upheld for `oblige`.** `argue` is carried by B22.09 and B98.89 (see the S1a row). For `argue` the cheapest fix is data: flip `telling_hearers` on its own reading, separate from B98.89's two-hop condition (p44c2:307). A decline based on the true world state would break AX-2 and the belief rule in person_q.py:2748-2750. For `oblige`, a person-side decline on his own live `oblige` is conformant; there are 0 plan hits for `duty.already`.

**Runners-up**
- "Edit if B22.33(i) reads 0" — overturned (the Record path already scales).
- R-03.c collision — overturned (P15).
- Ob-shift, `settlement_layer`, H-263/H-350 — upheld.

## 5. Emergence grading and the two cull contradictions

**Emergence.** Roughly right that every lift waits on B43.04(d)/B44.05, consistent with v13:613. Two corrections:
- Under-claimed: the B38.08-.13 petition dynamics and their chain gate (p40:478-479), B98.06 gate 4, and B39.15's instrument for chains of depth ≥3 (p42:524).
- Possibly over-claimed: MO lit by mustering armies at build. B22.33's gate reads `army.*` event kinds (p33c:258); whether strife counts build-time musters as moves is unverified.

**Cull contradictions and the R-06.d mismatch.**
- Fieldwork indirection vs B35: confirmed. The seam gets a second tenant; `find.py` itself still has one caller.
- `conviction.py` vs B25: confirmed.
- R-06.d 0.506 vs 85%: confirmed and sharpened (section 3).

## 6. Observations outside my lane (not ruled on)
- B38.61's mandatory vacancy question reads a query that only covers appointers.
- B44.02 cannot make R-04.c7 hold on its own figures.
- B98.20 raises governance obstacles, the opposite direction to P1's failed writs.

## 7. Verdict
1. s6's citations are mostly accurate: I opened about 60 cited lines; two are misquoted (v13p4:268 is really :263, and the (d) phrase) and the rest say what s6 claims.
2. Overturned or largely rewritten: gap 10 (argue half), the gap 6 fix, the gap 1 fix (Layer 1), and two runners-up (R-03.c, casualties-at-0).
3. Sharpened: B98.50 contradicts its own source; the B12c IS-A-08 gate will fail; R-04.c2's `responded` link; R-04.c7 is not met by B44.02; R-09.b's control; how thin R-06.d is.
4. Its cheapest fixes need a check against Layer 1: AX-2 rules out every truth-based or `world_q`-reading form in `decision/`.
5. Its index omits about 40 carrier mappings and 3 premises (P2 legitimacy, `revoke`, G9 court). They change completeness more than verdicts.
6. "Nothing observes chain length or refill" is overstated: B37's census, B38.13, B98.06 and B98.77 all observe, conditionally.
