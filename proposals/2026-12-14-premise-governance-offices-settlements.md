# Premise check: governance, offices, settlements — findings and how to resolve them inside workplan v15
## Status: PROPOSED. Reference only (CLAUDE.md §0.05). HELD BACK FROM RATIFICATION IN FULL: merging this PR ratifies nothing in it (the exception ED-1094 requires to be loud). It schedules no work; workplans/valoria_workplan_v15.md remains the one active plan. The session that folds it into v15 deletes this file with a FORK: row.
## Lane: IN (cross-cutting; touches FA, SE, SC, MB, GO positions)
## Measured at: 81e3897; engine/ and modules/ byte-identical at 1aa0d8a

CLAUDE.md §0 says an adversarial pass is a stage, not a deliverable, and that a document which
creates work for a future session is dropped. Jordan asked, this session, for this plan to be
written out and carried to a session that harmonises it with other premise PRs and folds it into
v15. The request sets the scope (CLAUDE.md §0, "the request is the scope"); the placement keeps
the breach as small as it can be: **one document under `proposals/`** (two files, because of its length), no directory, no id
allocated, nothing scheduled, deleted with a `FORK:` row by the folding session.

## Ruling recorded after drafting: J1 is answered, option B (Jordan, 2026-12-15)

Jordan, relayed in the session that wrote this document: *"Set J1 to option B in the PR."* J1 is
`ED-SE-0065` call (2): how far up a town eats. **Option B: the larder walk stops at the nearest
seated rung above the town's home**, so stock above that rung is the holder's to send down by
`transfer` and a levy bites. The ruling is Jordan's own and stands whether or not this PR merges;
the rest of the document stays PROPOSED and held back. Where it changes the plan:
- J1 is no longer a question. §6 records it as RULED; the folding session has no Jordan item left
  from this document.
- **[CORRECTION: the plan called option B "one line, revert `larder_walk: through`".** That is
  wrong until the mode exists. `modules/settlements/larder.py::larder_draw` accepts only
  `"first"` and `"through"` and raises on any other value, so option B needs a third walk value
  and its host edit. §5 adds it as the waiting position *S-R04.c6.05*, and §8 adds WO-11.]
- Option B's own flip condition is kept as written: flip only after R04.c6 shows relief firing,
  or towns starve under lords who are never offered the act. `[ASSUMPTION: "set to option B" means
  option B as the plan stated it, condition included; Jordan to correct if the walk is to flip
  with no wait; the revert is to drop the condition from S-R04.c6.05.]`
- **Owed, not written here:** the ledger row that records this answer on `ED-SE-0065`. This PR
  allocates no id, and ids come from the host track's block (§7 (a)). The fold checklist (§7 (e)
  item 5) carries the duty so the ruling is not lost when these files are deleted.

This document is in two parts, in reading order. This part holds sections 1 to 4 (findings,
coverage, challenges, root causes). `2026-12-14-premise-governance-offices-settlements_part2.md`
holds sections 5 to 9 (resolution, rulings, folding notes, work orders, residual uncertainty).

## How to read this document

The sections below were drafted as "Parts" of one planner's file, and the body still says "Part
N" where it cross-refers. Map: Part 0 is section 3, Part 1 is section 2, Part 2 is section 4,
Part 3 is section 5, Part 4 is section 6, Part 5 is section 7, Part 6B is section 8.

**Headline.** Of 25 findings, v15 already owns 9 outright, owns 8 in part, and has already
overruled or settled 6 by ruling or by the ladder (so they must NOT be re-proposed). Two are
unowned and small. One (F-19, the seat does not move a town's fortunes) is real, is the report's
main finding, and reduces to a call that is ALREADY held for Jordan as `ED-SE-0065` call (2).
The plan therefore adds **no new mechanism**: it extends seven existing v15 positions by a
condition or a falsifier clause, adds five small new positions (provisional handles), routes
the WORD findings to the display-word position, amends ten register rows, and sends one
question to Jordan.

Tags: `[ASSUMPTION]`, `[GAP]`, `[UNOPENED]` (cited but not opened by me), `[CONFIDENCE: ..]`.
"v15:NNN" is a line of `workplans/valoria_workplan_v15.md`. "triage" is `gap_triage_N.md` in
the evidence directory; "D10" is `decisions.md` Decision 10 (lines 197-210).

---

## 1. Findings

Measured at 81e3897; `engine/` and `modules/` are byte-identical at main's tip (1aa0d8a, v15
adopted), so these stand. The premises, the oracle O, the notes account N and the probe scripts
(repro) are not in the tree. Bracketed script names below, such as `governance/diffw.py`, and
output files such as `governance/fires_realm_0.txt`, are probe scripts and their outputs: probe
script, not in the tree.

Provenance tag: [ME] I re-ran it myself; [AG] an agent's number I did not re-run. Depths:
EXECUTES (hand-built act) / FORMS (offered by the decision layer) / FIRES (seeded run, no
hand).

Fixtures: `governance_spine.build` (13 characterless generic seats, test fixture, not canon);
`harness/scarce.governed` (one hungry cohort, treasury-fed; pins `larder_walk`=`first`);
`populated.build_realm` (authored realm; ~5-7 min/seed so FIRES n is 1-3 seeds x 3-4 seasons: a
zero is NOT OBSERVED, not INERT).

Verdict types: FOLLOWS / DEPARTS / INVERTED / INERT / ASSERTED / UNREACHED / AMBIGUOUS; cause:
WORD / BEHAVIOUR / EDGE / COMPOSITION / STALE-PROSE / DELIBERATE.

### What HOLDS (do not break it while fixing the rest)

- H1 Standing/refusal (offices): 338 refused act-pairs on the spine (169 confer, 169 revoke):
  314 refusals carry a keyed `clause:*`; world hash unchanged on every refusal; non-holder,
  former holder (via vacated seat), other-branch duke, child acting upward, dead actor all
  refused. [AG; p24_standing.py]
- H2 Single holder: two confers on one vacancy in one batch leave exactly 1 holder;
  death/release/revoke each close the hold with a citing `tenure.closed`; a two-seat holder's
  death closes both in one event. [AG]
- H3 Terms: 1/2/3 end on schedule with citing close; 0, -1, '2', True, 1.5 ->
  `confer.bad_term`, no crash. [ME; offices/p9_term.py]
- H4 requisition conserves (delta 0 in all 300 runs), 0/negative/fractional/over-stock refused,
  no negative stock. [AG; governance/requis*.py]
- H5 dispatch moves the addressee after comply, not after defy; refused outside purview. [AG]
- H6 writ lapses (comply given at ticks 0-3, `compliance.impossible` at 4 and 8); issuer holding
  the paper can destroy it. [AG]
- H7 Settlements: found is paid (-4 grain) and creates no people from nothing; migrate conserves
  persons; hunger body-loss non-decreasing in food in 440 same-seed adjacent pairs, both
  extremes; population 0 -> no crash, no NaN; seize conserves persons+stock. [AG;
  settlements/p1..p8]
- H8 Determinism: same-seed content_hash equal in every arm re-run. [AG, ME]

### DEFECTS (worst first). N = hole-register row if any.

- F-01 OBEYING OR DEFYING A DECREE CHANGES NOTHING. INERT, BEHAVIOUR. none/issue/comply/defy
  give 4 distinct hashes but the diff is only log events + remembered claims; tenures, records,
  stores identical (comply vs defy: only compliance.given vs compliance.withheld + a claim). [ME
  governance/diffw.py] N: H-260 (re-confirmed; ED-FA-0021 D6 says defiance should cost,
  conditioned on a suspicion carrier engine/season lacks).
- F-02 DECREE SUCCESS DOES NOT DEPEND ON THE ISSUER'S RANK. DEPARTS. Realm-seed draw n=100/rung,
  success (issued) vs ignored: realm 30/70, duchy 19/81, province 17/83, territory 23/77,
  settlement 25/75, community 21/79, hearth 24/76 (addressee = unseated resident of hearth_a).
  [ME governance/bands.py 100] Mirror n=200 (agent): Charisma2 vs Will2 -> 42; 6v6 -> 50; 2v6 ->
  13; 6v2 -> 97; 8v1 -> 125 [AG mirror.py]: identical sides ~21-25% not 50. Caveat: spine seats
  are characterless (identical stats), so rank-independence may be the fixture; whether rank
  should modify the roll is a design question. N: H-288 (identical parties not even; swapping
  sides doesn't flip), H-287 (standing/backing don't reach the roll).
- F-03 A FAILED ORDER IS STILL ANSWERABLE, AND THE SAME MAN CAN DEFY AND COMPLY WITH ONE WRIT.
  COMPOSITION. After `dispensation.ignored` the writ remains offered; spine `order` scenario 4/4
  seeds: the Duke defied then complied with the same writ in the same season
  (compliance.withheld then compliance.given). Only formation nets answered writs. [AG
  governance/fires_order.py 0 4 order --log] N: none.
- F-04 DEFIANCE IS INVISIBLE UNLESS THE ISSUER IS CO-LOCATED, AND THE RECALL IT OPENS OFFERS NO
  REVOKE. DEPARTS, E10. issue is public to all 13 spine seats; the defier's claim reaches only
  himself; co-located issuer: suspicion 1,2,3 and `recalls` names defier+seat at season 3, yet
  the Duke's opening set at that question has 0 `revoke` (19 other verbs). Cause untraced;
  hypothesis (unverified) `referent_named` clause options.py:429. [AG governance/b4b.py b4c.py]
  N: partly H-260's suspicion-carrier note.
- F-05 REVOKE IS FORMED AND THEN REFUSED, EVERY TIME. COMPOSITION. Realm seeds 0-2 x 4 seasons:
  revoke offered in 53-67 deliberations, folded 4/8/9, `revoke.unauthorized` 21/21. Offices
  agent: `revoke` formed for 12 persons on a VACANT seat (`revoke.no_holder`), none of whom can
  succeed. [AG] N: H-346 shape (acts offered, released, paid for that the fold refuses every
  time), H-163.
- F-06 REACH HAS TWO INCONSISTENT SHAPES. EDGE/AMBIGUOUS. 7x7 rung matrix x 2 branches (196
  cells x 2 seeds): SEATED addressee admitted only exactly one rung down (duke can order a
  count, not a lord; realm can order dukes only); UNSEATED resident admitted at issuer's own
  rung and every rung below (a duke can order a hearth peasant but not the lord between).
  Nothing upward/sideways/cross-chain except realm->other chain. Refusal `issue.refused`
  `command:<seat>=False`. Also: unseated resident of another faction admitted; seated reeve of
  another faction refused. [AG governance/matrix.py S] N: H-261 (reach by rung+territory not
  faction; two readings, code picks territory), H-615 touches seated side only.
- F-07 NO REVOKE FOR A DECREE; NO PRECEDENCE BETWEEN WRITS; A WRIT OUTLIVES ITS ISSUER IN THE
  HAND-BUILT PATH. ASSERTED (B6 revoke-as-opposite, B7 precedence). `revoke` on a writ id ->
  `revoke.no_office`; two conflicting writs both stay live and answerable; issuer unseated:
  decision layer offers no comply (writs_addressed ()), but a hand-built comply still emits
  compliance.given. Lower seat issuing/revoking upward refused 21/21 (reach FOLLOWS). [AG
  governance/lapse*.py revconf.py] N: H-259 (PARTLY STALE: a writ does lapse by tick 4 and the
  issuer holding the paper can destroy it).
- F-08 THE ISSUER ALONE HOLDS THE PAPER. WIRING. `give` of the writ to an addressee at another
  place refused; addressees answer from witnessed terms. [AG] N: H-203.
- F-09 WORDS THAT MISLEAD. WORD. A decree is `dispensation` (Record kind, event
  dispensation.issued) = ordinarily an exemption (H-262). `oblige` obliges only the actor: `to`
  ignored, edge on the actor (duty.probation/duty.own_seat) (H-298). `elected` and `annex` seats
  are filled by a plain `confer` exactly like `appointed`: 8 of 34 realm-seed-0 seats say
  elected (H-292). [AG re-confirmed]
- F-10 REQUISITION FLAT IN RANK; THE DRAW HIDES IMPOSSIBLE REQUESTS. EDGE, E10. taken-any rate
  n=300: realm 98, territory 107, community 101 (no rank gradient). Amount 0/-5/2.5: the draw
  runs first, ~65% show `resisted`; keyed `requisition.refused` only on draw-success bands (7/20
  at amount 0). Sources of settlement rank and above -> `requisition.unlicensed` (consent roster
  rosters.yaml:3301). [AG] N: H-306 (negative reverses a move: NOT REPRODUCED).
- F-11 A REVOKED MAN'S RE-CONFER IS REFUSED WITH EMPTY `observed`; THE BAN DOES NOT REACH SEATS
  HE ALREADY HOLDS. DEPARTS E10 + RULING. revoke opens a ban (`ban lp_duchy_a at lo_realm`) but
  the former duke still confers from a remaining seat (tenure.opened fires, as in unbanned
  control); confer back onto him: `confer.refused observed=()`. [AG offices/p18
  governance/revconf.py] N: H-294.
- F-12 A VACANCY IS MOSTLY ABSORBED BY THE SUPERIOR TAKING THE SEAT HIMSELF. DEPARTS,
  COMPOSITION/EDGE. Spine, seat vacated by death then 8 seasons x 5 seeds: territory_a refilled
  4/5, province_a 3/5, duchy_a 1/5 (vacant again by season 2), realm 0/5. Of 17 executed confer
  openings in 15 runs, 15 were the actor conferring ON HIMSELF; result: two-seat holder and
  churn (confer self, release, confer, revoke own hold; seed 4 province_a). Spine persons are
  all already seated, so partly a fixture limit. [AG offices/p14_refill.py p16_self.py] N: none
  by this name.
- F-13 THE TOP SEAT CANNOT BE REFILLED UNPLANTED; HEIR SUCCESSION FIRES ONLY IN A PLANTED
  SCENARIO. WIRING. Spine realm seat has no basis or title -> nothing can fill it (0/5).
  `succession.claimed` was 1 in all 4 seeds of the `play` succession scenario (contested in
  seeds 1,2) but unplanted 8 seasons x seeds 0-4: 0 acts, 0 vacated, 0 refilled. Authored realm
  3 seeds x 4 seasons: 0 natural vacancies (holds closed 0,2,0 were displacements) -> NOT
  OBSERVED. [AG offices/p21_succ.py p11 p12] N: H-289 (partly re-confirmed: king/heir ranking on
  the authored realm not re-run), H-217, IN-61.
- F-14 AN UNOPPOSED FILL OF A VACANT SEAT FAILS 56-64% OF THE TIME. UNDIAGNOSED. Draw n=100
  worlds seeds 0-99: confer duchy_a>province_a HELD 22 won/78 `appointment.resisted`; VACANT
  44/56; realm>province_a vacant 36/64; revoke 22/100 (duchy>province), 17/100 (realm>duchy). M
  (mirror) control NOT run. [AG offices/p5_draw.py]
- F-15 THE ENGINE KEEPS FORMING REFUSALS EVERY SEASON. WIRING. Authored realm:
  `confer.bad_conferee` 5-6/run, `confer.across_chains` 7-8/run (3 seeds x 4 seasons). [AG
  offices/out_realm_*.txt] N: H-346 (same shape).
- F-16 APPOINTEE NEED NOT BELONG TO THE BODY. [GENRE] A confer onto a person already seated opens
  a second hold; no body-membership check on the appointee. [AG offices/p6_multi.py] N: H-353
  shape (seat's faction vs person's membership: two records).
- F-17 DEAD-ACTOR REFUSAL UNKEYED. WORD/EDGE, E10 minor. `act.ineligible` (dead actor) has no
  `observed` clause key; a confer ONTO the dead is keyed `confer.bad_conferee clause:conferee`.
  [AG offices/p7_dead.py]
- F-18 A SEAT-HOLDER WHO MIGRATES AWAY KEEPS THE SEAT. [INTENT UNDETERMINED] ruled-status
  'ruled' in register: duchy_a's holder migrated to lr_hearth_b and still conferred province_a.
  [AG offices/p17, settlements/p6] N: H-309 (row says design question, not a gate bug).
- F-19 SETTLEMENT FORTUNES DO NOT DEPEND ON WHO GOVERNS (C6). INERT at FIRES,
  COMPOSITION/BEHAVIOUR. scarce.governed, shipped x5, larder_walk=through, cohort weight 2, 10
  seasons, n=8 seeds: cohort death tick IDENTICAL in 3 arms (governed / seat held-but-passive /
  seat vacated, holder alive): 7,5,5,5,5,6,7,6 [ME settlements/c6_pair.py: `WALK=through COHW=2
  python c6_pair.py default unnamed 10 8`]. `no_governors` arm (treasury absent) dies tick 1-2 =
  missing treasury, not governance. Reeve acted in 3/8 seeds, one 1-grain `transfer.made`; ~15
  acts/10 seasons mostly information acts (survey, forge, reconstruct, utter). Realm seed 0, 3
  seasons, all 25 settlement+territory seats vacated, n=1/arm: cohort weight 82 and persons 86 in
  both arms; the one differing rung (terr_T1 grain 9 v 59) traces to a march eating grain
  (field.lost, H-241), a sink not a governance effect [AG realm_diff.py]. CONFOUND to discard:
  with larder_walk=first and the named shortfall question (H-54 hand), 3/5 seeds survive held vs
  0/5 vacated — caused by the named question making the cohort fetch grain, not the seat. N: NO
  ROW. `governance_play_redesign_v1.md` (PROPOSED, CURRENT.md Settlement row) is the likely owner
  of intent.
- F-20 HUNGER COSTS BODY AND LIFE ONLY: NO FLIGHT, NO UNREST. UNREACHED/ASSERTED. No migrate or
  unrest event follows a shortfall in any run; shipped `migrate` formed 1-3 times in realm 3
  seasons, executed 0 (refused every time). Weight-1 person never eats (cliff, deliberate).
  Hunger loss scales with headcount: same half ration, n=20: weight 2 -> mean body 869, 10 ->
  519, 20 -> 388, 100 -> 300; deaths 0,7,7,14 of 20. [AG settlements/p3b_sweep.py] N: H-234 (no
  unrest sign has a settlement for subject; NOT RUN), H-168, H-305, H-304 (starving cohort
  `tend`s itself whole: NOT RUN).
- F-21 RAZE ENDS A TOWN AND NOTHING AROUND IT, AND NEVER EXECUTES IN COMPUTED PLAY. EDGE. After
  hand-built occupation then raze: cohort (weight 2) homeless, body 1000 across 4 seasons
  (immortal); town's 64 stock units vanish (4815->4751) with no `stores.changed` receipt; sites
  persist and wear (1000->990, no yield); the 3 child rungs (q_s_016_market_quarter,
  q_s_016_backstreets, cohort_set_s_016) stay in w.rungs with `parent_of` None [NEW: child-rung
  orphaning is not in H-228]; acts against a razed rung refused (raze.refused, travel.blocked,
  transfer.refused, restore.refused, work.unavailable). Realm: 5 raze acts resolved, 0 executed.
  [AG settlements/p4_raze.py] N: H-228, H-231 (not run), H-232.
- F-22 HOUSING CAPACITY IGNORES DWELLING CONDITION; OVER-CAPACITY HAS NO CONSEQUENCE.
  ABSENT_RULE. 3 dwellings at condition 0 and at 1000 both give capacity 3; population 53 vs
  capacity 3 raised no eviction; build of a dwelling consumed 10 timber and raised capacity
  1->1 (floor). [AG settlements/p6_holder.py p7_notes.py] N: H-307.
- F-23 FOUNDING IS LEGIBLE ONLY IN THE TRACE. WORD/E10. `found` refusal reason (no price)
  appears only in TRACE not in the Event; plans `settlement` and `community` refused; founder
  gets a `hold` not an Office seat; Real draw n=60: 47 found.failed, 13 rung.founded (cost -4
  grain every outcome, Partial -7). In the shipped realm (seed 0, 3 seasons) found and build did
  not appear. [AG settlements/p1_found.py p1b_found_real.py] N: H-166 limit 3 not re-run.
- F-24 MIGRATE EDGES. EDGE/WORD. migrate to the realm rung is admitted (residence set at a
  realm); migrate to a nonexistent rung emits `travel.blocked` not `migrate.refused`; 2nd
  migrant into a capacity-1 hearth refused (good). [AG settlements/p2_migrate.py] N: H-168.
- F-25 STARVATION-PLUS-LARDER FIXTURE CONFOUND. scarce.governed pins larder_walk=`first`, under
  which H-303 (a little grain feeds worse than none; home grain 1 -> mean body 815 vs 1000
  n=20) reproduces; under the shipped `through` walk body is 1000 for every home grain 0..20 ->
  H-303 NOT REPRODUCED at the shipped arm. Every pair run on scarce.governed inherits H-303
  unless the arm is re-set. [AG settlements/p3c_h303.py]

### Register rows whose text now disagrees with the code

STALE-PROSE: N lags C; rows to amend, not code to change.

- H-290 crash half (malformed term): `confer.bad_term` clause refuses it since 52f923a
  (2026-11-25), predicates.py ~L157 [ME]; "no computed act declares a term" partly stale (a
  Partial-band computed confer writes a provisional term, spine seed 0 [AG]).
- H-133 (confer precondition vs effect on holder count -> crash): NOT REPRODUCED; 3 planted live
  holders all closed; two holders not refused at plant time but no act produced two [AG].
- H-306 (negative amount reverses a move): NOT REPRODUCED for requisition and transfer
  (`exchange` not run) [AG, both].
- H-100 (what a revocation costs): partly stale — revoking an appointed seat opens a ban;
  elected/annex/inheritance open none (gate.py REVOCATION_DISPOSAL ~:695) [AG].
- H-259 (decree never lapses, can't be withdrawn): partly stale (lapse by tick 4; issuer may
  destroy the paper he holds) [AG].
- H-615 part (2) (comply/defy attempted 0 times): NOT REPRODUCED at HEAD — 4-5 of each per seed,
  `responded` still 0 in all 3 seeds so the loop does not close [AG].
- H-303: qualified by F-25.
- H-134, H-144: closed per their rows; read not executed [AG].
- Not run at all (leads, not findings): H-203/206/207/217/291/302 (realm/cases), H-231, H-234,
  H-165, H-241, H-304, H-293/295/111/353 (arrest succeeded 0/60 on realm->duchy so
  arrested-then-issue was unreachable), `exchange` negative amount, far-reeve control for H-160,
  M mirror on the seat draw.

### Instrument limits the plan must respect

- governance_spine unplanted: 0 deliberations in 4 seeds x 4 seasons (nobody is offered
  anything); the `order` opening offers neither issue nor revoke (only its opening act). The
  spine proves EXECUTES, not FORMS/FIRES.
- scarce.governed pins larder_walk=first and a named shortfall question confounds governance
  (F-19, F-25).
- Realm FIRES cost ~5-7 min/seed; every FIRES zero here is n<=3 seeds x <=4 seasons.
- A deepcopy of a World breaks the log's act-store closure: rebuild the fixture per cell.

### Premise-to-premise comparison (the report's finding)

Offices -> governance holds (standing gates every act with a visible keyed reason). Governance
-> settlements breaks (the only decree acts that touch a settlement's stock — requisition,
transfer, dispatch — conserve but feed nothing back into its fortunes; the larder walk feeds the
cohort whoever holds the seat). Settlements -> offices partly tested only (seize moves the seat
holder; migrating holder keeps the seat; whether starvation/raze changes who holds a seat was
not examined).

Question that survives the needs_jordan ladder only if no document answers it: should a
settlement's fortunes depend on who governs it and how well?

---

## 2. Coverage against workplan v15

Status words: ADDRESSED · PARTLY · UNADDRESSED · CUT-OR-DEFERRED (v15 §6) · HELD-FOR-JORDAN
(v15 §7) · OVERTAKEN · SUPERSEDED-BY-CODE · DELIBERATE (a ruling or a taken decision already
answers it; listed so nobody re-proposes it). "Observes?" asks whether the owning falsifier
would SEE this finding, not merely name its topic.

| id | status | v15 owner (line) | its falsifier, quoted | observes? | what is left |
|---|---|---|---|---|---|
| F-01 obey/defy writes nothing | ADDRESSED in text | `B28.03`, track R04.c2 (v15:402); what a writ ORDERS is `B32.05`, R04.c3 (v15:414) | v14 text (`v12_part35.md:171-213`): GATE "`aperture 2 0` → `compliance.given` and `compliance.withheld` emitted (each above 0)". v15's c2 line (v15:381) does not name it | **No.** Both kinds already fire today (4 and 5 at realm seed 0, `governance/fires_realm_0.txt`). Counting them cannot see that the two answers leave the same world | extend B28.03 by a state-difference clause (Part 3, A1) |
| F-02 rank does not move the roll; equal sides not even | DELIBERATE (equal sides) + PARTLY (rank) | equal sides: H-288 is Jordan's 2026-08-14 rule, closed by ladder step 4 (D10:207; triage_2:156). Rank: `rank_step` ships 0.25 since B49.07 (`data/fixtures.py:1444-1448`); `B32.07`/`B98.60` standing down the seat (v15:401); `B28.34` persuasion terms, home of H-287 (v15:410; triage_2:155) | c2: none on the roll | No | one reading (Part 3, G1); no build |
| F-03a one man defies and complies | ADDRESSED | `B43.11`, S-R08 (v15:520) | "8 spine worlds × 2 seasons, no man gives both answers (control: the reverted row, 8 of 8)" (v15:509) | **Yes**, exactly | nothing |
| F-03b a failed order is still answerable | DELIBERATE + WORD | the writ is minted at every band with `force` (`loop/effects_information.py:294-312`, B21.56, A-81); `B28.03` reads `force` in the obstacle | — | — | display word only (Part 3, W1) |
| F-04a defiance unseen by a distant issuer | ADDRESSED in text | `B28.03` step 5: WITNESS deposits `compliance.withheld` "to its issuer and those present" | none | No | clause in A1 |
| F-04b the recall offers no `revoke` | ADDRESSED | `S-R04.c2.02` with D-38's `recall → revoke` row (v15:400, :182, :232) | "`governance_spine play 0 8 --world realm` closed at seeds 0 to 2" (v15:381); `closed` needs `responded` above 0 (`harness/governance_spine.py:563-578`) | **Yes** (`responded` is 0 today) | nothing new; note for its reading (B1) |
| F-05 `revoke` formed then refused | ADDRESSED | `S-R04.c2.02` (v15:400) | "`revoke` executed via a seat (control: parent sha, 0 … refused 4 of 4)" (v15:381) | Yes for `revoke.unauthorized`; **no** for `revoke` formed on a VACANT seat | one condition (B1) |
| F-06 reach has two shapes | DELIBERATE; HELD-FOR-JORDAN | ruled A-22: `queries/world_q.py:3986-4011` states the three classes; H-261 held as L1-R10 (v15:618; D10:210) | — | — | nothing; do not re-propose |
| F-07a no withdrawal of a decree | SUPERSEDED-BY-CODE | H6 (lapse; the issuer destroys the paper); `destroy_record` released by B26.10, R04.c7 (v15:208) | c7: "`destroy_record` executed above 0" (v15:386) | Yes | amend H-259 |
| F-07b no precedence between writs | HELD-FOR-JORDAN | v15 §7 item 8 (v15:626); `B51.52` design first (v15:315) | — | — | nothing |
| F-07c a writ outlives its issuer (hand-built only) | UNADDRESSED, unreachable | the decision layer offers no answer (`writs_addressed` `()`) | — | — | drop (Part 0) |
| F-08 the issuer alone holds the paper | DELIBERATE | a decree is proclaimed, not carried (`premise_governance.md` row 4, "ruled structural, A-22"); served documents are `B28.02` (v15:410) | — | — | nothing |
| F-09 `dispensation` | DELIBERATE | H-262 closed by ladder step 4, "kept as term of art" (D10:207; triage_2:130) | — | — | display word (W1) |
| F-09 `oblige` binds the actor | UNADDRESSED | H-298 "by design; rename or doc" (triage_3:22); homed to FA with no position (D10:208) | — | — | display word (W1) |
| F-09 `elected` filled like `appointed` | CUT-OR-DEFERRED | H-292 homed to `B32.19`, deferred (v15:586) | — | — | Part 4 Q4; one waiting position (E1) |
| F-10a requisition flat in rank | PARTLY | as F-02 rank | — | No | reading G1 |
| F-10b the draw hides an impossible amount | UNADDRESSED, unreachable in computed play | H-306: "not reachable from a computed act" | — | — | one cheap edit or drop (D2) |
| F-11a re-confer of a banned man refused with empty `observed` | UNADDRESSED | "keyed refusal rows" is a carried rule (v15:176) with no position here | — | — | D1 |
| F-11b the ban does not reach seats already held | UNADDRESSED (homed, no position) | H-294 homed to FA "content, drafted" (D10:208) | — | — | answered in Part 4 Q5; amend the row |
| F-12 a vacancy is absorbed by the superior | PARTLY | self-conferral inside one chain is admitted on purpose (`verb_table.yaml:314`, IN-53 D2 `[ASSUMPTION; Jordan to correct]`; `loop/predicates.py:181-186`, A-105); fills: `B38.61`, `B98.77` (v15:319-320) | c2: `… play 0 8 --world realm` closed | Sees a fill, not WHO fills | one number added to a reading (B2) |
| F-13 the top seat is not refilled unplanted | ADDRESSED | R04.c2d deaths + R04.c2 (v15:381, :404); `B38.61`, `B98.77` | "`succession.claimed` above 0 after a holder's death (control: the same arm, 0 claims)" | **Yes** | nothing |
| F-14 an unopposed fill fails over half the time | UNADDRESSED (a reading) | the mechanism is deliberate: "an appointment can be resisted" by the seat's body (`verb_table.yaml:320`, B21.14) | — | — | reading G1 |
| F-15 refusals formed every season on `confer` | DELIBERATE as a shape; PARTLY | H-346 closed by ladder step 4 (D10:207); the slate is S-R08's | R-04.a: `confer` executed via a seat (v15:360) | Sees execution (5 of 27 today), not the refused share | nothing new |
| F-16 appointee need not belong to the body | DELIBERATE | H-353 settled by ladder step 3 (triage_3:80) | — | — | nothing |
| F-17 dead-actor refusal unkeyed | not a defect | `act.ineligible` has one cause, which its kind names (`loop/resolve.py:267-296`) | — | — | drop |
| F-18 a migrating holder keeps the seat | DELIBERATE | H-309 settled by ladder step 4 (triage_3:33) | — | — | nothing |
| **F-19 the seat does not move a town's fortunes** | **PARTLY; root RULED (option B)** | relief chain `B11F1.08-.11` (v15:430); levy `B51.17`, `.18` (v15:519, :398); `B21s.03` (v15:321); `B51.15` (v15:316); seat-impact reading `S-R04.c1.01` (v15:392). Root: `ED-SE-0065` call (2), ruled option B 2026-12-15 (see the ruling note above) | c6: "`transfer.made` above 0 (control: parent, refused `clause:stores`)" (v15:385) | **No.** It counts the act, not what the act did to the town | C1 (falsifier clause), C2 (fixture), J1 RULED option B: *S-R04.c6.05* (waiting) |
| F-20a hunger: no flight, no unrest | ADDRESSED | S-R01 falsifier (2) (v15:299); `S-R04.c6.01` (v15:431); `B38.84` riot (v15:318); `B21s.03` | "one chain where a hunger season precedes a gathering (control: the `dearth` row off)"; c6 "hunger deaths above 0 with `famine_loss` on" | **Yes** | nothing |
| F-20b loss scales with headcount (H-305) | PARTLY | `B98.31` (v15:435); triage_3:29 "flip BLOCKED no target reading" | none | No | one line in c6's close reading (C3) |
| F-20c a starving cohort tends itself whole (H-304) | ADDRESSED | `B37p.04`, R04.c5 (v15:426) | c5: "wounded persons fewer at season 2 … with `body_mend` on" | Not this case | condition on B37p.04 (C3) |
| F-21 raze strands what stood there | PARTLY | `B22.30`, `.31`, R04.c4 (v15:417; ledger v15:226); H-228 home B22.31 (triage_2:93) | none on the aftermath | No | F1 |
| F-22 capacity ignores condition | DELIBERATE formula; residue UNADDRESSED | `capacity = max(floor, dwelling Sites)` is RULED (`ED-SE-0051`, `queries/world_q.py:2678-2690`); H-307 homed, no position (D10:208) | — | — | cut; amend H-307 |
| F-23 founding legible only in the trace | PARTLY | `S-R04.c6.02` (v15:432) | "`found`, `build`, `work` executed above 0 in 2 of 3" | Not the refusal's reason | D1 |
| F-24 migrate edges | PARTLY | `S-R04.c6.01` (v15:431); `B22.06` (v15:433) | "`move` executed share above the parent's" | No | D1 |
| F-25 `scarce.governed` pins the control walk | UNADDRESSED (instrument) | `harness/scarce.py:151` | — | — | C2 |

[WRITER'S NOTE: in the F-06 row, v15:618 names L1-R10 but not H-261; the H-261 to L1-R10 pairing
is at D10:210 (`decisions.md`). `verb_table.yaml` is `engine/season/verb_table.yaml`.]

**Stale register rows.**

| row | status | owner | what to do |
|---|---|---|---|
| H-303, H-306 | SUPERSEDED-BY-CODE; ADDRESSED | `T0.03` deletes STALE-ROW rows (v15:268; triage_3:27, :30) | nothing new; confirm they are on T0.03's list. `exchange` with a negative amount was NOT re-run: say so in the deleting commit |
| H-133, H-134, H-144, H-100 | SETTLED; ADDRESSED | `T0.03` deletes uncited SETTLED rows (triage_1:131, :132, :142, :145) | nothing new |
| H-290 | closed by ladder step 2 (D10:207) | `T0.03` | crash half is closed in code since `52f923a` (`loop/predicates.py:156-160`) |
| H-259 | half stale | homed to FA (D10:208); no position | the R04.c2 closer amends: lapse and withdrawal exist; the residue is F-07c only |
| H-615 part (2) | stale reading | `B43.04` (v15:398) | B43.04's after-reading replaces the text: answers are attempted; `responded` is still 0 |
| H-294, H-309, H-353, H-262, H-288 | answered (Part 4) | the R04.c2 closer, or T0.03 if it has not merged | close each with its reasoning in `cite:`; delete if nothing cites it |
| H-228 | open; one new limit | `B22.31` | add the child-rung and vanished-stock limits to the row, or close them with F1 |
| H-307 | open | none | amend: the formula is ruled; what is open is only a consequence for over-capacity |

---

## 3. Challenges to the findings

Findings I challenge, and what would settle each.

- **F-06 is not a defect.** The "two shapes" are the three classes A-22 rules, written out at
  `queries/world_q.py:3986-4011`: the sworn; the holder of a seat this seat may dismiss; an
  unseated person in the seat's land. "A seated resident who is none of the three is NOT
  commanded by living in the seat's land." A duke orders his count and a peasant in his land,
  not his count's lord-vassal: a familiar feudal rule, and each refusal is keyed. Nothing to
  settle. H-261 stays where v15 holds it.
- **F-03b and F-08 are deliberate.** A writ is minted at every band and carries its band as
  `force` (B21.56); a decree is proclaimed, not handed over. The misleading part is the event
  word `dispensation.ignored` for a paper that exists; `rosters.yaml:5192` counts that kind as
  a rule failure, so the kind stays and the display word changes (W1).
- **F-02's rank reading may be the fixture and the sample.** `rank_step` ships at 0.25 and
  `rank_gap` is an obstacle term on `confer` (`verb_table.yaml:320`). Whether `issue` and
  `requisition` compose it, and in which direction, I did not open `[UNOPENED]`. The seven
  rates (17 to 30 of 100) are inside sampling noise of one another. Narrowest instrument: print
  the composed obstacle record (`seam/wrappers/sigma.py::contest_input`) for one `issue` per
  rung on the spine and read the `rank_gap` operand; no seasons, no draws. That is G1.
- **F-12 is mostly the fixture.** Self-conferral inside one chain is admitted on purpose
  (`verb_table.yaml:314`, with a named revert). Every spine person is already seated and knows
  few others, so "himself" dominates the conferee bag. Settled by one count on the realm once
  deaths fire: of filled vacancies, how many were self-conferred (B2).
- **F-14 is a tuned value read on characterless seats.** The seat's body may resist an
  appointment even with no rival; a Partial still seats the man. What is unknown is the Failure
  share for the realm's authored conferrers. Same instrument as G1.
- **F-19 holds, and the tree already says why.** `harness/scarce.py:149-151` records that
  under the shipped walk "the cohort drains its own larder AND the treasury in the first
  season, so `set_hungry` is no longer short and the IN-22 chain has no shortfall to carry".
  The town eats from every rung above it (`modules/settlements/larder.py:25-33`), and a levy
  moves grain up that same ladder (`loop/effects_governance.py:636-640`), so inside one chain
  the seat's material acts cannot change who eats. `[ASSUMPTION: I did not run a levy arm; the
  two docstrings and F-19's three identical arms are the basis.]` F-19's fixture has one chain,
  so it could not show the case where governance can matter today: relief ACROSS ladders
  (B11F1.09, .10). The narrowest instrument is a two-town world, in C1.
- **F-17, F-07c, F-10b are too small or unreachable to carry.** `act.ineligible` has one cause.
  A hand-built `comply` after the issuer leaves is offered to nobody. A zero or negative levy
  cannot be formed by a computed act. Fix F-10b only if it is one line at the owner (D2);
  drop the other two.
- **F-22's "build raised capacity 1 to 1" is the ruled formula**, `max(floor, dwellings)`
  (`ED-SE-0051`), read below the floor. Not a defect. The open part of H-307 is that
  over-capacity has no consequence; nothing in v15 needs it and I propose nothing.

**Findings that hold as stated:** F-01, F-03a, F-04, F-05, F-11a, F-13, F-15 (as a count),
F-19, F-20, F-21, F-23, F-24, F-25, and the stale-row list.

---

## 4. Root causes and design integrity

Seven clusters. For each: what governs, what a fix must not do, and the cut test (CLAUDE.md
§0.06; E scored last, as what the remedy costs against what N and R found).

[WRITER'S NOTE: the source says "seven clusters" but heads eight, A to H; H is the instruments
cluster.]

### A. An order carries nothing to obey, so its answer changes nothing (F-01, F-03b, F-04a, F-07, F-09 words)

**Cause.** `issue` mints a paper whose `terms` is a Proposition with no verb; `comply` on it
"writes nothing, and that is lawful" (`loop/effects_migration.py:89`). Only `dispatch`, an
order with a destination, does something when obeyed (H5).
**Governs.** `ED-FA-0021` D6 (defiance should cost); A-24, A-47 (suspicion opens the recall and
decides nothing); A-81 (a writ exists at every band); the redesign's §1.4 as intent (comply
strains the town, defy protects it and raises suspicion). **Must not:** invent order content
here (`B32.05` is its one owner); make defiance a fixed penalty (the recall is `revoke`'s
resistible draw); bring back the twin answer B43.11 removes; rename `dispensation` (D10).
**Cut test.** Cut `comply` and `evade / defy` as verbs: the suspicion count, the recall, the
`defiance` occasion (B51.15) and `dispatch`'s going all die, so the N-line holds from four
directions. Do nothing: H-260 stays, and R-04.c2's loop cannot close. Build a "defiance
penalty": a false N-line, because suspicion (`queries/person_q.py:2545`) and the recall
(`queries/world_q.py:5023`) already carry the cost. **Remedy:** B28.03 as v15 already places
it, with the one thing it lacks: a falsifier that looks at the world after each answer. E: no
new code beyond B28.03's own; one test and one count.

### B. The removal and refill loop forms acts the fold refuses (F-04b, F-05, F-12, F-13, F-15)

**Cause.** `revoke` forms on seats the actor may not strip and on vacant seats; the recall
names the man and the Duke is offered nothing; an heir's claim ranks far below everything
else (H-289). **Governs.** `ED-IN-0256` (3) "rung above of same faction"; IN-61 (the heir
claims); D-38's row; AX-2 (a person forms from what he knows, so some refusals are lawful:
H-346 closed by the ladder). **Must not:** let formation read the World to pre-clear an act
(AX-2); special-case the throne; forbid self-conferral (admitted, with a revert, at
`verb_table.yaml:314`). **Cut test.** Cut `revoke` from the offered set until the recall
names a seat: what dies is 53 to 67 refused offers a season and nothing a player would miss.
That is `narrows:` on an occasion row, the B49.02 precedent, and S-R04.c2.02 already owns
the reading that decides it. **Remedy:** extend S-R04.c2.02 by one condition; add one count to
a reading that already exists. Nothing built.

### C. A town eats from every rung above it, so the seat's stores cannot matter (F-19, F-25, F-20b)

**Cause.** Stated in Part 0. The larder ladder is "the eater's own ancestry"; `through`
ships as `[ASSUMPTION; Jordan to correct]` (`data/fixtures.py:817-825`); a levy and a relief
payment both move grain along that ladder. The tree's own relief test pins the old walk
because the shipped one removes the shortfall it carries (`harness/scarce.py:149-151`).
**Governs.** `ED-IN-0246` 3a and `ED-IN-0255` (only a cohort eats; the walk); `ED-SE-0053`
(matter moves only by `transfer`; the walk's ancestry is its stated bound); `ED-SE-0065` call
(2), `needs_jordan` (the granary seed sizes a stock by the NEAREST seated rung, the walk
reaches every seated rung above); v14 D-8 (what people make of their governor is regard's);
the redesign's pillar P1, as intent: "No free stat-pumps". **Must not:** give a seat-holder a
modifier on his town's yield, hunger or body (a stat-pump, and scripting drift); add a
delivery that crosses a `contain` edge without a `transfer` (HANDOFF_SE standing order);
choose the walk's reach for Jordan; touch H4 (a levy conserves) or H7 (hunger loss
non-decreasing in food).
**Cut test, three remedies.**
1. *Do nothing.* Then B11F1.08 (need occasions relief), B51.17 (the levy on a known larder)
   and B51.15's concession by `transfer` all execute and none changes who eats inside one
   chain. Three v15 positions would pass their realm lines and be inert in effect.
2. *Build a governance effect on fortunes.* Fails N: the acts exist; what is missing is that
   they can matter. Fails E (overhead with no choice behind it) and the redesign's P1.
3. *Let the walk's reach be the one fact that decides it, and let Jordan decide it* (J1: ruled,
   option B), and make v15's falsifier able to see the consequence across ladders, where relief
   already can matter. N: holds top-down (a lord's relief or levy changes a town), bottom-up
   (a short cohort's fate turns on someone's act), lateral (sibling towns), and with no player
   (a negligent seat produces a famine). S: one rule for whose granary a stock is. E: one
   falsifier clause now, and one new walk value, waiting on its trigger (*S-R04.c6.05*). **Chosen.**

### D. Some refusals are legible only off the Event (F-10b, F-11a, F-23, F-24)

**Cause.** A check sits in the effect, after the draw, or in the trace, or returns an empty
`observed`. **Governs.** v15's carried rule "keyed refusal rows" (v15:176); `_req_confer`'s
own stated practice of asking the gate's predicates early so a refusal emits by clause
(`loop/predicates.py:129-134`). **Must not:** add a guard or a sweep over refusals (CLAUDE.md
§0.1 pt 5); change who is refused. **Cut test.** Each is an edit at the owner, moving or
keying an existing check. F-17 and F-07c cut entirely. E: four edits of a few lines; no new
kinds except where a wrong kind is emitted today (`travel.blocked` for a migrate to nowhere).

### E. The ways a seat is filled are not told apart in play (F-09 `elected`, F-11b, F-16, F-18)

**Governs.** `ED-IN-0256` (2) "appointed, elected, annex" as HOW A SEAT IS FILLED, and the
header's own mapping, `confer` → `appointed`, `determine` → `elected` (`offices.yaml:35-42`);
IN-61 (`inheritance`); the precedent that a `nominated` seat refuses a `confer` without a
confirming resolution (`loop/predicates.py:176-180`) and that the throne refuses every
`confer` (H-289). **Must not:** build an election (it exists: `determine` under an election
arrangement, `state/gate.py::may_elect`, tests cr35 and cr36); leave eight realm seats with no
way to be filled. **Cut test.** Cut the `elected` basis: the Church and council seats lose
the one thing that separates them from a lord's appointees, and R (variety of approach) loses
with it. Keep it nominal: a false N-line, the word buys nothing. **Remedy:** a `confer` on an
`elected` seat is refused by clause once an election fires in the realm; a waiting item, not a
build. F-11b, F-16, F-18: answered in Part 4, no change.

### F. An ended town leaves things nowhere (F-21; F-22 cut)

**Governs.** `04` §B.8 (destroy closes Tenures "and nothing else"); H-228's default, which
names its own revert: "re-home every `contain` that ended at the razed place into its parent,
and end its Sites, in the same write". **Must not:** edit Layer 1 to fit; make a cohort die by
fiat. **Cut test.** Do nothing: a homeless cohort that cannot eat and cannot die, stock that
leaves the world with no receipt, three child rungs with no parent. R fails ("fully formed,
error-free"). **Remedy:** the revert H-228 names, at `_eff_raze`, tried once; stop and report
if it needs a Layer-1 change.

### G. Draw rates read on seats with no characters (F-02, F-10a, F-14)

**Governs.** H-288 (Jordan's rule: equal sides are not even); tuned values are Jordan's;
`rank_step` shipped. **Must not:** change a number. **Remedy:** one reading on authored
persons, reported for his correction.

### H. Instruments and notes that lag (F-25, the stale rows)

The spine cannot FORM (nobody is offered anything unplanted): it is an EXECUTES fixture and is
labelled a test fixture; no change. Stale rows: T0.03 and the closers, per D10's rule.
