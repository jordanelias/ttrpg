import json
OUT="/tmp/claude-0/s/820534643000/scratchpad/digest/SEAMS.jsonl"
rows=[]
def R(title,kind,scale,premise,ners,grade,cites,sources,verified_by,status,owner,layer,fixform,fixtext,carrier,deps,notes,
      seeds=None,seasons=None,control=False,subsystem="seams",est=None,grounded=False,needs_jordan=False,saliency="n/a",conflicts=None,nv=None):
    i=len(rows)+1
    for nm,v,m in (("title",title,120),("notes",notes,300),("fix",fixtext,400)):
        if len(v)>m: print("TOO LONG",i,nm,len(v),m)
    o={"id":f"SEAMS-{i:03d}","cat":"SEAMS","title":title,"kind":kind,"subsystem":subsystem,"scale":scale,"premise":premise,"ners":ners,
       "evidence":{"grade":grade,"cites":cites,"seeds":seeds,"seasons":seasons,"control":control},
       "sources":sources,"verified_by":verified_by,"status":status,"owner":owner,"layer":layer,
       "fix":{"form":fixform,"text":fixtext,"est_lines":est,"grounded":grounded},
       "carrier":carrier,"dependencies":deps,"saliency":saliency,"needs_jordan":needs_jordan,"notes":notes}
    if conflicts is not None:
        o["conflicts"]=conflicts; o["adjudicated"]=None
    if nv is None: nv = grade in ("GREP","CLAIM")
    if nv: o["needs_verification"]=True
    rows.append(o)

WP="workplans/valoria_master_workplan_"
C_B4704=WP+"v13_part1.md:140 (B47.07, reading only)"
C_B4404=WP+"v13_part4.md:194 (B44.04, design-first)"
C_B4405=WP+"v13_part4.md:226 (B44.05, STOPS IF)"

# 001 scale ladder
R("The scale ladder is wired one way: 15 premise-required companion cells are unreached, missing or instrument-only",
  "GAP",["cross","engine"],["R-04","R-05","NERS:S","NERS:R","NERS:N"],["S","R","N"],"RAN",
  ["o8.md:129-142 (companion matrix: producer x consumer over GOV SC EPI FW PC MB SET CLK CHO GATE; 15 cells marked dagger)",
   "cmd: o8w/traffic.py and o8w/traffic2.py (realm seed 0, 1 season, every MODULE_ENTRIES fn and PROVIDERS callable wrapped; hash 07563b79 equal to unwrapped run R1 = control; 54 event kinds)",
   "x_aperture_4_0.txt (realm seed 0, 4 seasons: per-verb formed/offered/attempted)",
   "x_registers.md (R-04 partial 2/9; R-05 not_met 0/3, DOC-DERIVED)"],
  ["o8.md:TOP 1 (line 178)","o8.md:ENGINE-WIDE COMPANION MATRIX (lines 123-142)","o8.md:SUBSYSTEM I/O SUMMARY","x_registers.md:THE NINE"],
  ["V4:PARTIAL (O8's CENSUS, age/illness, fold_*, coherence cells CONFIRMED; the 52-proceeding count and every carrier cite not re-verified)"],
  "OPEN","engine/season/decision/choose.py","2; 04 §A.2 decision/ (the common upstream break) + per-cell owners","NONE",
  "No single fix: each dagger cell has its own row. Cells and rows: CHO->GOV CHOOSER-001; CHO->MB WAR-028, WAR-029; MB->SET WAR-016; MB->GOV WAR-066; SC->GOV SEAMS-006; CLK->GOV GOVERN-019; CLK->CHO CHOOSER-030; SET->CHO ECONOMY-032; GOV->CLK GOVERN-031; PC->MB HYGIENE-026; census GOVERN-010.",
  [C_B4704,C_B4404,C_B4405,WP+"v12_part33.md:676 (B22.23, army verbs and armies_at_build)",WP+"v12_part31_cont.md:158 (B27.28)",WP+"v12_part38_cont.md:586 (B33.51)"],
  ["CHOOSER-001"],
  "Persons and the information layer feed each other (CHO<->SC/FW/EPI live); no deed climbs to settlement, duchy or war and no realm condition descends to a person. O8 names CHOOSER-001's missing term the common upstream cause. Cells PC->GOV, SET->MB, SET->GOV have no row elsewhere.",
  seeds="0",seasons=4,control=True,saliency="IMPROVE")

# 002 roles verb-blocked
R("Eight composition roles are never entered in a realm season because the verb that reaches each is never chosen",
  "UNREACHED",["subsystem","cross"],["R-04.c","NERS:R"],["R","S"],"RAN",
  ["cmd: o8w/traffic2.py (R3: 0 calls for mass_battle.resolve_field, army_order, settlements.provision, fortification, exposure, fabric, social_contest.bench_read, proof_levels)",
   "x_aperture_4_0.txt (march formed 11 offered 11 attempted 0; move, migrate, work, restore, convene, open_case ex 1)",
   "references/module_contracts.yaml:100-165 (reopened: the role rows exist among 26 composition_roles)"],
  ["o8.md:C-03","o8.md:C-01 (R3 exercised 10 of 26 roles)"],[],"OPEN","references/module_contracts.yaml","2; holonic §43 (role attached by row)","NONE",
  "Role rows and adapters are right; the supplier is upstream (no score term values what the verb achieves). Nothing to edit at the role.",
  [C_B4704,C_B4404],["CHOOSER-001"],
  "Of 26 roles: 11 exercised (10 called in R3 plus duel_terms boot check), 4 dial-blocked (SEAMS-003), 8 verb-blocked, 2 harness-bound (WAR-030), 1 test-only (HYGIENE-026).",
  seeds="0",seasons=1,control=True)

# 003 roles dial-blocked
R("Four composition roles are never entered because a shipped-off dial gates them: p_carried, terrain_type_at, mark, army",
  "UNREACHED",["subsystem"],["R-04","NERS:R"],["R"],"RAN",
  ["cmd: o8w/traffic2.py (R3: social_contest.p_carried 0 calls with npc_decider_roles (), 74 reads; mass_battle.terrain_type_at 0 calls with route_pricing 'off', 387 reads; combat.resolve mark roll 0; mass_battle.army 0 under withheld_verbs)",
   "o8w/fx_reads.py (R1 fixture read census, seed 0, 1 season)",
   "engine/season/data/fixtures.py:1375 (reopened via o8: withheld_verbs strikes ARMY_VERBS, marshal, surrender)"],
  ["o8.md:C-02","o8.md:F-04","o8.md:F-05"],["V4:CONFIRMED (fixture census identical on re-run: 300 keys, 77 unread, 59 off)"],
  "OPEN","engine/season/data/fixtures.py","2","DATA",
  "Each flip is a data edit on a reading, not a code change: B98 rows 4, 33, 108 and B22.23 (armies_at_build, levy verbs off the withheld list). SWITCHES category owns the dials.",
  [WP+"v12_part2.md:209 (B98 row 4)",WP+"v12_part2.md:238 (B98 row 33)",WP+"v12_part2.md:313 (B98 row 108, BLOCKED)",WP+"v12_part33.md:676 (B22.23)"],
  [],"Cross-category: dials are SWITCHES-owned; npc_decider_roles is CHOOSER-026; army verbs are WAR-028/WAR-029.",
  seeds="0",seasons=1,control=True)

# 004 instruments play world
R("Three game functions live only in instruments: NPC armies, NPC hearing deciders and the realm-mood reading",
  "MISOWNED",["subsystem","cross"],["R-04","R-08","NERS:R","NERS:S"],["R","S"],"FULL",
  ["engine/season/harness/army_presets.py:10-15 (reopened: 'SHIPPED OFF BY CONSTRUCTION. Nothing in the season loop, the harness run functions or the corpus calls this')",
   "engine/season/harness/governance_spine.py:780 (reopened: sweeps npc_decider_roles to (PROCEEDING_ROLE,) in an instrument arm)",
   "engine/season/harness/clocks.py:1-12 (reopened: the only true/believed realm-clock reader while the band switches are off)",
   "o8w/traffic2.py (R3: army 0 calls, p_carried 0 calls)"],
  ["o8.md:H-02","o8.md:C-04","o8.md:F-05","o8.md:F-02"],[],"OPEN","engine/season/boot/realm.py","2; 04 §A.2 boot/ row and PART D row 53 (the game imports no instrument, so the game's own function must live in game code)","REUSE",
  "Move the plan into game code: armies at build as the armies_at_build fixture in boot (B22.23 specifies off/empty/mustered arms); the NPC decider and the realm-clock reading are data flips on existing code (B98 row 108, B98.42), not new mechanism.",
  [WP+"v12_part33.md:676 (B22.23)",WP+"v12_part2.md:313 (B98 row 108)",WP+"v12_part44_cont.md:204 (B98.42, BLOCKED)"],[],
  "The instrument plays the part of the world; the game itself cannot. See WAR-030 (presets never move), CHOOSER-026, GOVERN-025 for the per-function rows.",
  seeds="0",seasons=1,est=30,grounded=False)

# 005 closure no-op
R("A closure-path write skips the no-op check that 04 §C.2 puts on every write",
  "DEFECT",["engine"],["04 §C.2","NERS:S"],["S"],"FULL",
  ["engine/season/state/world.py:1453-1460 (reopened: 'the closure path does not apply it ... a later MATTER writer that moves nothing would be fabricated again. MATTER has no refusal kind for a no-op to become')",
   "architecture/meta/04_CODE_ARCHITECTURE.md:623 (reopened: `before == after  or raise NoOpReceipt`)",
   "o8.md:G-02 (closure writers: matter.py:174,337,792,845,895,914,925,1003,1017,1059; calendar.py:60,69,100; witness.py:810,818)"],
  ["o8.md:G-02"],[],"OPEN","engine/season/state/world.py","2 vs 04 §C.2; CONVENTION today (H-135 closed one instance by caller discipline)","REUSE",
  "Route closure writes through the same before/after read the Change path already makes; MATTER has no refusal kind, so skip the emission instead of raising. One owner, no new rule.",
  [],[],
  "A named bound, not an oversight. Carrier none: workplans B41.03 (part29.md:113) touches the except NoOpReceipt sites on the fold only, not the closure judgement. Two calculations of 'a write happened'.",
  est=15,grounded=False)

# 006 verdict
R("A proceeding's verdict writes no standing, legitimacy, strife or regard: the 23 fold_* coefficients have no reader",
  "GAP",["subsystem","cross"],["R-04","NERS:S","NERS:R"],["S","R"],"RAN",
  ["engine/season/loop/resolve.py:610 (reopened: `_proceeding_ending` records the ending on the Event; o8 names it `_ending_record` :612-645)",
   "engine/season/data/fixtures.py:1843-1849 (reopened: fold_* rows 'nothing reads it'; the fold reads them from B24p.24, B27.28, B33.51)",
   "cmd: o8w/traffic.py (R1/R3: 52 proceedings in one season, seed 0; argument.won 16 / lost 25 / refused 131)",
   "v4.md:O8 (V4 scan of 1,283 .py files finds exact-name references for fold_rig_price only)"],
  ["o8.md:S-05","o8.md:TOP 3 (line 180)","v4.md:O8 verdict row"],
  ["V4:PARTIAL (the missing standing/legitimacy/strife write CONFIRMED; 'nothing' too strong: a sitting leaves an ending record, deposited claims and rattles that raise Present.strain the same season)"],
  "NARROWED","engine/season/loop/resolve.py","2; 04 §C.4 (the one fold)","NEW",
  "Land the fold's three write sites at the one fold (regard/pursuit writes B27.28; standing/legitimacy/strife B33.51); the coefficients already have one home in Fixtures. B33.51 step 2 marks 'which field standing_of reads' UNVERIFIED (see SEAMS-010).",
  [WP+"v12_part31_cont.md:158 (B27.28)",WP+"v12_part38_cont.md:586 (B33.51)"],[],
  "SC->GOV hand-off. Per-coefficient rows: HYGIENE-040, GOVERN-023. The 52 count is one season, not re-derived by V4.",
  seeds="0",seasons=1,control=True,saliency="IMPROVE")

# 007 SEASONS_PER_YEAR
R("The length of the year has two owners: the seasons_of_year roster (live) and the port's SEASONS_PER_YEAR via a dead module",
  "MISOWNED",["engine"],["CLAUDE.md §0.05 cl.3","NERS:S"],["S"],"RAN",
  ["engine/season/rosters.yaml:2418 (reopened: seasons_of_year; ED-IN-0332 the year is a roster)",
   "tools/export_game_constants.py:77 (reopened: 'SEASONS_PER_YEAR': 'overview.SEASONS_PER_YEAR')",
   "systems/overview/sim/ms_track.py:49 (reopened: SEASONS_PER_YEAR = 4) and engine/engine_params/game_constants.json:10",
   "g8.md:106 (ran `python3 tools/export_game_constants.py --check` -> OK 5 constants; the exporter cannot see seasons_of_year)"],
  ["g8.md:36-38,106,163,191,236 (NERS S finding, EDIT)"],[],"OPEN","tools/export_game_constants.py","2-data read by the Godot port gate (CLAUDE.md §6)","DATA",
  "Drop the SEASONS_PER_YEAR pair from the exporter MAPPING; the port reads seasons_of_year from season_registries.json. Only then is ms_track.py cullable (it feeds the export today).",
  [],["HYGIENE-007"],
  "Agree today (4 = 4); a fifth roster season would leave the port at 4 with --check green. HYGIENE-007/PLAN-133 are the KILLED plain delete of ms_track.py; this row is the exporter edit g8 proposed, not judged by a critic.",
  seeds=None,seasons=None,est=2,grounded=True)

# 008 gaps.py trace_log.py
R("gaps.py and trace_log.py sit at the package root and are named by no 04 §A.2 row",
  "MISOWNED",["engine"],["04 §A.2","layer-conformance B4"],["S"],"PARTIAL",
  ["engine/season/trace_log.py:3 (reopened: 'This module is the TRACING AGENT'S instrument'; every step imports it: driver.py:33, census.py:24)",
   "cmd: grep -n 'A\\.2' engine/season/gaps.py engine/season/trace_log.py -> 0 hits (reopened)",
   "engine/season/epistemic.py:32-35 (the third root module, which does name its §A.2 row)"],
  ["o8.md:L-01"],[],"OPEN","engine/season/trace_log.py","1 §A.2 (ten modules listed); CONVENTION per layer-conformance B4 disposition 3","CLOSE",
  "Name each at its site against the §A.2 row it serves (trace_log: state/log and §C.11; gaps: the data/ refusals). Two docstring lines; no Layer-1 edit.",
  [],[],
  "epistemic.py is already named at its site (C1 N-7, HYGIENE-056). trace_log is described as the tracing agent's instrument yet is imported by the game; it stores nothing the game reads (records only inside TRACE.recording()).",
  est=2,grounded=True)

# 009 ConveningCondition
R("04 §A.2 names ConveningCondition as calendar state; the code has no such carrier and the write_matrix row names a key nothing uses",
  "DEAD",["subsystem"],["04 §A.2","04 §C.1"],["S"],"FULL",
  ["architecture/meta/04_CODE_ARCHITECTURE.md:173 (reopened: loop/calendar owns `Date.fired`, `DocketItem`, `ConveningCondition`; emits date.fired, docket.formed)",
   "engine/season/write_matrix.yaml:101 (reopened: row ConveningCondition.attached, emits condition.attached)",
   "engine/season/loop/effects_governance.py:531 (reopened: the one write is `date[\"convening_attached\"] = True`, a Date key; no reader)",
   "cmd: PYTHONPATH=. python -c matrix_rows_without_a_field() (ran; lists ConveningCondition.attached among 'unmodelled')",
   "trace/summary.md:2.4 (edge A0163 ONE-WAY: field runtime readers 0)"],
  ["trace/summary.md:2.4,2.3","trace/verification.md:row 17","trace_audit.md:row 12","o8.md:G-07 (ConveningCondition.attached writer is convene, never chosen)"],
  ["TRACE-AUDIT:CONFIRMED (hygiene: matrix row names a key no code uses)"],
  "OPEN","architecture/meta/04_CODE_ARCHITECTURE.md","1-amend (04 §A.2 row names a type the code does not model); CONVENTION","NONE",
  "Either the row and the §A.2 name are dropped/reworded to `Date.convening_attached`, or a reader of the key is built. Layer 1 is Jordan's to ratify; a binding spec is not edited to match code (CLAUDE.md §0.05).",
  [],["GOVERN-031"],
  "convene is never chosen (GOVERN-031, att 0), so the writer never fires either; condition.attached is a roster-only kind (HYGIENE-059). Same family as HYGIENE-046/047 (Layer-1 flags).",
  needs_jordan=True,est=1,grounded=False)

# 010 FINDING A
R("standing_of has no production input: every person's standing gap is the maximum, so standing.band_crossed can never fire",
  "DEFECT",["subsystem","cross"],["R-04","NERS:R","NERS:S"],["R","S"],"RAN",
  ["cmd: PYTHONHASHSEED=0 PYTHONPATH=. python o8w/seams_standing.py 0 2 (this digest, realm seed 0, 2 seasons): 86 of 86 persons standing_of == condition_scale; ledger claims with a PERSON_PREDICATES predicate 0; standing.band_crossed events 0; person.individuated 0; scar.taken 484",
   "engine/season/decision/options.py:1847-1866 (reopened: scale if paired == 0 else (dis*scale)//paired)",
   "engine/season/queries/person_q.py:2830 (reopened: agreement pairs on PERSON_PREDICATES) and engine/season/rosters.yaml:792 (heritage, grade, church_standing, office, residence)",
   "cmd: grep for \"church_standing\"/\"heritage\"/\"residence\" deposits in engine/season non-test: none; only harness/probes.py builds a `grade` claim (reopened)",
   "engine/season/loop/matter.py:380-400 (reopened: _standing_crossings consumes standing_of; its one call matter.py:591 discards the list)",
   "trace/run_probe.json (seeds 0-1 x 2 seasons: 0 claims with any of the five predicates)",
   "trace_audit.md:row 31 (auditor probe, seed 0, 1 season: standing_of == condition_scale for 86/86 persons; PERSON_PREDICATES claims 0 at boot and after)"],
  ["trace/verification.md:FINDING A","trace/summary.md:§0","trace_audit.md:row 1,20,23,31,Axis 4"],
  ["TRACE-AUDIT:CONFIRMED by execution (row 31; edges E0051/E0052 are DEAD-BY-INPUT, not LIVE)"],
  "OPEN","engine/season/loop/witness.py","2; 04 §A.2 loop/witness (claim deposits); no Layer-1 amendment unless §18.2's reading of standing changes","NONE",
  "Pick ONE owner before B33.51 builds: either witness deposits a PERSON_PREDICATES claim (vocabulary rosters.yaml person_predicates) or standing comes from the proceeding fold; else retire standing_of, _standing_crossings and the Sensation channel (CHOOSER-028).",
  [WP+"v12_part38_cont.md:586 (B33.51 step 2, marks which field standing_of reads UNVERIFIED)"],["CHOOSER-028"],
  "Two independent runs (digest seed 0 x2 seasons; auditor seed 0 x1) agree: 86/86. No control arm (a planted claim moving standing_of was not run). Latent two homes: B33.51 schedules standing from the fold while standing_of reads ledger pairs. Consumers: SEAMS-011.",
  seeds="0",seasons=2,control=False,needs_jordan=False,saliency="n/a")

# 011 CONFLICT standing_of consumers
R("How many runtime callers has standing_of: the trace audit says one (MATTER), O2 and the code show two (MATTER and deliberate.sense)",
  "CONFLICT",["subsystem"],["04 §B.10","04 §A.2 decision/"],None,"FULL",
  ["engine/season/loop/deliberate.py:416 (reopened: `return Sensation(standing_of(p, w.fixtures, w.tick))`)",
   "engine/season/loop/matter.py:386-387 (reopened: standing_of before/after in _standing_crossings)",
   "cmd: grep -rn standing_of engine/season non-test (reopened): matter.py, deliberate.py, harness/probes.py only; decision/choose.py:464 says 'never standing_of'"],
  ["trace_audit.md:row 1 addendum and row 23","o2.md:O2-A5 (line 66-69)","trace/verification.md:FINDING A"],
  [],"OPEN","engine/season/loop/deliberate.py","2; Layer-1 Sensation type 04:455, decision row 04:171","NONE",
  "Two readings of one fact; the digest reopened both call sites and finds both exist. Fable adjudicates; consequence is whether a retirement of standing_of must also retire Sensation (a Layer-1 type).",
  [],["SEAMS-010"],
  "Audit row 23 files agreement->standing_of as MATTER-only; deliberate.py:416 calls it for Sensation every deliberation (CHOOSER-028/HYGIENE-048 own the dead channel). Not adjudicated.",
  conflicts=[{"source":"trace_audit.md:row 1 and row 23","claim":"standing_of's ONLY runtime caller is loop/matter.py::_standing_crossings; the dead input kills exactly one consumer chain","evidence":"audit's callers grep; matter.py:384-385"},
             {"source":"o2.md:O2-A5; engine/season/loop/deliberate.py:416","claim":"standing_of is also called by loop/deliberate.py::sense to build Sensation(standing), which no term reads","evidence":"deliberate.py:414-416 (reopened by the digest)"}])

# 012 conviction silent write
R("The shipped crisis arm writes Person.conviction and emits nothing, though its matrix row declares conviction.moved",
  "DEFECT",["subsystem"],["NERS:S","NERS:R"],["S","R"],"FULL",
  ["engine/season/loop/resolve.py:1176-1182 and :1200-1207 (reopened: shipped arm `rule` = 'NOTHING EMITTED'; the write has no emits=)",
   "engine/season/write_matrix.yaml:273-278 (reopened: Person.conviction row declares `emits: conviction.moved`)",
   "engine/season/state/world.py:1617-1628 (reopened: the gate enforces declared emission at MATTER only, so an ACTS write may omit it)"],
  ["trace/verification.md:FINDING B","trace/summary.md:§0 (silent writes)","trace_audit.md:row 3"],
  ["TRACE-AUDIT:CONFIRMED (status) / WRONG (framing as scariest asymmetry): kept as a real but documented asymmetry; owner resolve.py plus the matrix row; a ruling only if the rule arm should tell"],
  "NARROWED","engine/season/loop/resolve.py","2; 04 §C.4 and §C.2","NONE",
  "Decide whether the `rule` arm tells: if yes emit conviction.moved like the `drawn` arm (resolve.py:1297); if no, correct the matrix row's emits cell. The docstring records the no-emission as a precedent from the scar.",
  [],[],
  "Consequence: a witness can never hold a claim that someone's conviction moved by the undrawn crisis arm. Drawn arm (B98 flip) emits one conviction.moved per person in crisis.",
  seeds="0-1",seasons=2)

# 013 matrix row hygiene
R("A gated scar write rides under the Person.conviction row and the Site.condition accumulator write emits no kind of its own",
  "MISOWNED",["subsystem"],["NERS:S"],["S"],"FULL",
  ["engine/season/loop/resolve.py:1286-1293 (reopened per verification.md: record_kind Person, fieldname conviction, fields=(conviction, scar) at the non-shipped `drawn` arm)",
   "engine/season/write_matrix.yaml:296 (reopened: a Person.scar row exists)",
   "engine/season/loop/resolve.py:1842-1844 (per trace_audit row 27: Site.condition accumulator write, no emits=; contributing acts' Events carry success kinds)"],
  ["trace/summary.md:2.3,2.5","trace/verification.md:rows 12-13,FINDING B","trace_audit.md:rows 4,16,26,27"],
  ["TRACE-AUDIT:CONFIRMED (rows 4, 27: hygiene); World.docket under DocketItem.matter and _apply_write 'emits no kind' WRONG (false positives, dropped)"],
  "OPEN","engine/season/loop/resolve.py","2; 04 §C.2 (a write is typed by its row)","CLOSE",
  "Hygiene: write the scar half under its own Person.scar row at the drawn arm, and let the accumulator write name an emitted kind or say it has none at the site.",
  [],[],
  "Only the non-shipped `drawn` arm writes scar under the conviction row. The two trace 'false positives' (docket under DocketItem.matter; _apply_write returns StateChanges that _act_events carries) are KILLED by the audit.",
  est=6)

# 014 scars never witnessed KILLED
R("scar.taken and scar.healed are log-only and unread, so the moral layer is never witnessed (framed as a scariest asymmetry)",
  "DEFECT",["subsystem"],["NERS:S"],["S"],"RAN",
  ["trace/kinds.tsv scar.taken (run 992 emitted, 0 witnessed, seeds 0-1 x 2 seasons)",
   "engine/season/loop/resolve.py:1139-1156 (reopened: 'appended to the LOG HERE and is NOT in the list resolve returns, so WITNESS fans it to nobody')",
   "engine/season/tests/test_g4_no_op_receipt.py:289 (reopened: test_scar_taken_event_deposits_no_claim pins it)",
   "cmd: o8w/seams_standing.py 0 2 (this digest): scar.taken 484 in the log at seed 0 over 2 seasons"],
  ["trace/summary.md:§0","trace/verification.md:row 1","trace_audit.md:row 2"],
  ["TRACE-AUDIT:WRONG-framing (INTENDED-AND-TESTED: moral layer kept out of WITNESS, B09.11, #353 §9.3)"],
  "KILLED","engine/season/loop/resolve.py","2","NONE",
  "No change. Status holds (log-only, 0 deposits); the design is deliberate and test-pinned. Not a work item unless Jordan reverses the design.",
  [],[],
  "Killed as a defect by the trace audit (row 2), reason: stated design pinned by a test. Counts differ by run (992 over 2 seeds x 2 seasons; 484 at seed 0 x 2 seasons). Scar uniformity is COMBAT-062.",
  seeds="0-1",seasons=2,control=False)

# 015 individuated
R("person.individuated is logged at CENSUS after the last WITNESS and read by nothing: an individuated person is witnessed by no one",
  "DEFECT",["subsystem"],["NERS:R","NERS:S"],["R","S"],"FULL",
  ["engine/season/loop/census.py:89-92 (reopened: w.write(... emits='person.individuated') at CENSUS)",
   "engine/season/loop/driver.py:400 (reopened: self.census(mint_token(w, WriteClass.MATTER)) after the last WITNESS lap)",
   "engine/season/state/world.py:1779-1780 (per verification.md: WITNESS buffering only for step MATTER, so CENSUS Events are not fanned)",
   "cmd: o8w/seams_standing.py 0 2 (this digest): person.individuated 0 in the log"],
  ["trace/summary.md:2.1","trace/verification.md:row 3","trace_audit.md:row 7"],
  ["TRACE-AUDIT:CONFIRMED (real asymmetry; owner census.py / driver step order; Layer-1 §A.2 step order if moved)"],
  "OPEN","engine/season/loop/census.py","2; 04 §A.2 loop/census; moving CENSUS before WITNESS edits ratified §C.1 (Jordan); buffering its emission into next season's MATTER fan (world.py:1779) is Layer-2 only","NONE",
  "Name where the individuation is told (witness it next lap, or state that a new person becomes known by presence only). Not urgent: census never fires today (GOVERN-010).",
  [],["GOVERN-010"],
  "Run=0 events because CENSUS's only input is dispatch, never chosen (GOVERN-010, V4:CONFIRMED). hole_register.yaml:4570 says it 'reaches no ledger' (per verification.md).",
  seeds="0",seasons=2)

# 016 bond.formed
R("bond.formed is emitted only by the verb `tie / knot`, which is outside resolvable_verbs(): its whole chain is dead",
  "DEAD",["subsystem"],["B35.28","NERS:S"],["S"],"FULL",
  ["engine/season/verb_table.yaml:2477 (reopened: verb 'tie / knot')",
   "trace/rosters.json (resolvable 69 of 70 verbs; missing exactly `tie / knot`)",
   "trace/edges.tsv A0647-A0649, A0651-A0652 (DEAD: opening_set computes from VERB_TABLE; _apply_write -> Tenure.since; kind bond.formed fold_sites=0)"],
  ["trace/summary.md:2.1,2.4","trace/verification.md:row 6","trace_audit.md:rows 9,28"],
  ["TRACE-AUDIT:CONFIRMED (the DEAD is about this verb's chain, not the Tenure.since field)"],
  "OPEN","engine/season/verb_table.yaml","2","NONE",
  "Held on B35: B35.28 builds the knot effect and the tie/knot split (A-28). Until then the row is declared and unreachable; nothing to edit at this row.",
  [WP+"v12_part36_cont.md:135 (B35 batch; knot effect B35.28 held on B35.30)"],[],
  "COMBAT-058 records the same verb (86 formed, 0 offered). Tenure.since has 20 verb writers, so the field is live; only this chain is dead.",
  seeds="0-1",seasons=2)

# 017 finding.none
R("finding.none is in PAIRED_KINDS yet never deposited as a claim: a derived-roster membership, not a starved reader",
  "DEFECT",["subsystem"],["NERS:E"],["E"],"FULL",
  ["engine/season/data/rosters.py:923 (per verification.md: UNDEPOSITED_KINDS)",
   "engine/season/queries/person_q.py:444 (PAIRED_KINDS = DEED_KINDS - KIND_VERB) and :373 (membership test)",
   "trace/kinds.tsv finding.none (run=74 Events; field_read_never_written)"],
  ["trace/summary.md:2.1,§5 row 4","trace/verification.md:row 5","trace_audit.md:row 8"],
  ["TRACE-AUDIT:CONFIRMED but DOWNGRADED (hygiene: a set test over a derived roster; no consumer starved)"],
  "NARROWED","engine/season/queries/person_q.py","2","NONE",
  "No change needed; recorded so the trace's field_read_never_written flag is not read as a starved consumer.",
  [],[],
  "Audit row 8: downgrade to hygiene. The only entry in the kind-level field_read_never_written list.",
  seeds="0-1",seasons=2)

# 018 written never read fields
R("Six carrier fields are written and read only by harness or chronicle: Rung.yield, Date.fired, Date.convening_attached and three more",
  "DEAD",["subsystem","engine"],["04 §B.2 invariant"],["E"],"FULL",
  ["trace/fields.tsv (written_never_read: Rung.yield, Date.fired, Date.convening_attached, Proposition.support, Scene.decided, StateChange.spec; Y? PersonInterior.manner_offset/weight/tick, Said.confidence, Date.id)",
   "engine/season/loop/matter.py:914-916 (per verification.md: Rung.yield written by object.__setattr__ inside the gate lambda; comment :921-922 'no reader in the loop branches on it')",
   "engine/season/loop/calendar.py:60 (per verification.md: d.__setitem__('fired', True); selection is on due_at)"],
  ["trace/summary.md:2.3,§0","trace/verification.md:rows 8,10,17","trace_audit.md:rows 10,11,12,35,40,41,53"],
  ["TRACE-AUDIT:CONFIRMED for these six (hygiene; Rung.yield set on 37 rungs and an intended chronicle record; Scene.decided/StateChange.spec/Proposition.support read only in harness chronicle.py:232, scenarios.py:612); PersonInterior.manner_offset and Said.confidence WRONG (SEAMS-020)"],
  "OPEN","engine/season/state/carriers.py","2; 04 §B.2 'a field nothing reads is not a field'","CUT",
  "Per field: name a reader or cut it. Rung.yield is a stated chronicle record (keep or say so); Date.fired and Date.convening_attached have no reader; the other three feed only the chronicle. PersonInterior.weight/.tick (Y?) are weakly confirmed.",
  [],[],
  "Candidate list only: 2 of 11 trace rows are false (SEAMS-020); every Y? row needs a hand check. content_hash/encode read every field by reflection. HYGIENE-064 covers the same flags from io_sites.",
  seeds="0-1",seasons=2)

# 019 Office.upkeep/binds
R("Office.upkeep and Office.binds are read but never authored: all 34 seats hold the default, so the non-default branches cannot fire",
  "DEAD",["subsystem"],["R-04.a","NERS:R"],["R"],"RAN",
  ["trace_audit.md:row 34 (auditor probe, seed 0, 1 season: 34 offices, upkeep None 34/34; binds 'members_by_admission' (dataclass default, carriers.py:1212) 34/34)",
   "engine/season/queries/world_q.py:3740 (per verification.md: `if off.upkeep is not None`); boot/realm.py:2077-2085, :2135-2138 (the only game Office constructions pass no upkeep)",
   "trace/fields.tsv Office.binds readers 4 (effects_governance.py:606, predicates.py:607, carriers.py:1292-1293), Office.upkeep readers 7; n_writers 0, n_init 0"],
  ["trace/summary.md:2.3,§5 row 10","trace/verification.md:row 9","trace_audit.md:rows 13,34,Axis 4"],
  ["TRACE-AUDIT:CONFIRMED (row 13 real: a reader branch that can never take its non-default arm; row 34 by execution)"],
  "OPEN","engine/season/boot/realm.py","2; deleting either field edits ratified 04 §B.7 `Seat := (..., remit(acts[], binds), ..., upkeep, ...)` (Jordan); authoring values does not","DATA",
  "Author upkeep/binds values in the cast (boot/realm.py) and in _eff_establish for new seats so the branches can fire; deleting the fields is the Layer-1 route and Jordan's.",
  [],[],
  "HYGIENE-064 raises the same names from io_sites (zero-writer upper bound). Weak narrative weight (audit rank 10, 16). One reader of the default: upkeep_of plus fixture default_upkeep.",
  seeds="0",seasons=1)

# 019b Act fields
R("Act.stratum, Act.contests, Act.changes and Act.reads are read but never set by any game construction: dead branches",
  "DEAD",["subsystem"],["04 §B.9","NERS:E"],["E"],"RAN",
  ["trace_audit.md:row 33 (auditor probe, seed 0, 1 season: 457 resolved acts, 0 stratum != 4, 0 non-empty contests, 0 non-empty changes)",
   "engine/season/state/carriers.py:744-757 (per trace_audit row 14: the sole explicit stratum caller is harness/probes.py); loop/resolve.py:1957 sentinel test",
   "trace/fields.tsv Act.stratum readers 13, Act.contests 10, Act.changes 2 (n_init 0)"],
  ["trace/summary.md:2.3","trace_audit.md:rows 14,33,Axis 4"],
  ["TRACE-AUDIT:CONFIRMED (hygiene; Act.stratum sentinel is a self-documented CONVENTION defect)"],
  "OPEN","engine/season/state/carriers.py","2; no Layer-1 amendment: 04 §B.9's Act tuple has none of the four, so deleting moves code toward Layer 1","CUT",
  "Delete the four Act fields and their dead branches (stratum comes from the verb table, resolve.py:1675; changes from the fold's own returned StateChanges).",
  [],[],
  "Two homes today: Act.stratum vs VerbRow.stratum; Act.changes vs the fold's changes. HYGIENE-064 notes Act.changes/contests carry default_factory defaults.",
  seeds="0",seasons=1)

# 020 matrix drift
R("Write-matrix drift: row Person.claim_ledger names no field (the field is Person.ledger), and Proposition.* and Act[].returned are rows without a carrier field",
  "MISOWNED",["engine"],["04 §C.2","NERS:S"],["S"],"RAN",
  ["cmd: PYTHONPATH=. python -c 'from engine.season.state.carriers import matrix_rows_without_a_field as m; print(m())' (ran): absent [(Person, claim_ledger), (Person, coherence), (Proposition, *)]; unmodelled [(Act[], returned), (ConveningCondition, attached), Date.*, DocketItem.*]",
   "engine/season/write_matrix.yaml:210 (reopened: field 'claim_ledger')",
   "trace/fields.tsv Person.ledger (writer_without_row: 7 boot writers + the gated witness.py:818 write under row Person.claim_ledger)"],
  ["trace/summary.md:2.3","trace/verification.md:row 7","trace_audit.md:row 15"],
  ["TRACE-AUDIT:CONFIRMED (row 15, ran the instrument)"],
  "OPEN","engine/season/write_matrix.yaml","2; 04 PART D (the matrix is the spec)","CLOSE",
  "Rename the row to the field (or the field to the row) so the gate row and the carrier agree; the other absent rows are documentary (Act[].returned types the DEL step, O8 G-09) or carried (Person.coherence HYGIENE-045).",
  [],[],
  "Person.coherence and Rung.dates are HYGIENE-045/046 (rows nobody writes). The instrument already reports this list; nothing enforces it (CLAUDE.md §0.1 pt 5: no guard).",
  est=3,grounded=True)

# 021 126 kinds
R("About 123 of 241 event kinds are deposited into ledgers but named by no runtime reader (126 by the trace, 3 corrected)",
  "DEAD",["engine"],["04 §B.2","NERS:E"],["E"],"FULL",
  ["trace/kinds.tsv (field_written_never_read: 126: governance 56, social contest 6, epistemics 13, fieldwork 7, personal combat 10, mass battle 11, settlements 23)",
   "trace/summary.md:2.1 (never_in_run 168; test_only_reader 98; the 168 are by sampling, not unreachability)",
   "trace_audit.md:rows 29,45,48 (LIVE for Family A means 'reaches a ledger', not 'something branches on it'; 'must not read A-LIVE as a consumer')"],
  ["trace/summary.md:§0,2.1","trace_audit.md:row 29"],
  ["TRACE-AUDIT:CONFIRMED (definition; weak: generic readers questions_for/LedgerReader take every claim); row 45 MISSING reader: yaml clock feeders make arrest.resisted, commitment.made, convene.refused real readers (behind switches that ship off)"],
  "OPEN","engine/season/data/verbs.py","2","NONE",
  "No cut proposed: most are refusal/failure kinds deposited by the generic WITNESS fold; a generic reader can still observe them. A reader is needed only where a premise names the outcome (confession.*, accept.declared, stance.moved).",
  [],[],
  "Companion count: HYGIENE-059 (35 table-emitted kinds no code or yaml names). Probe run: 2 seeds x 2 seasons; 'never in run' is not 'unreachable'.",
  seeds="0-1",seasons=2)

# 022 claim predicates
R("20 claim predicates are deposited by production code and named by no runtime reader: sitting:* (8 of them), field:*, blows_landed, fight_rounds",
  "DEAD",["subsystem"],["R-04","NERS:E"],["E","R"],"PARTIAL",
  ["trace/summary.md:2.2 (field_written_never_read: blows_landed 4, fight_rounds 2, sitting:shown 103, sitting:hypocrite 8, sitting:conceded 6, sitting:rattled 2 and 14 more at 0 claims in the run)",
   "trace/claim_sites.tsv (69 Claim/Observation construction sites; 5 DYNAMIC predicate expressions unresolved)"],
  ["trace/summary.md:2.2","trace_audit.md:row 57,Axis 5 rank 1"],["TRACE-AUDIT:RECAST (row 57: with the 23 unread fold_* fixtures these are ONE missing consumer, the planned fold of B27.28 and B33.51, not 43 asymmetries)"],
  "OPEN","engine/season/seam/wrappers/sigma.py","2; 04 §C.4 (the one fold)","NONE",
  "Do not chase per predicate: sitting:* and field:* are the unbuilt fold's inputs (rosters.yaml:1013-1023 'regard, pursuits, standing and legitimacy are the fold's'); build the fold (SEAMS-006) and the readers follow. blows_landed, fight_rounds are combat records.",
  [WP+"v12_part31_cont.md:158 (B27.28)",WP+"v12_part38_cont.md:586 (B33.51)"],["SEAMS-006"],
  "The list itself was not hand-audited, only its recast (audit row 57). harness_only: complied, grade, is_loyal, is_traitor, original_terms. 5 DYNAMIC predicate sites unresolved (see SEAMS-021).",
  seeds="0-1",seasons=2,nv=True)

# 023 trace instrument corrections
R("The trace's edge tables rate 17 edges LIVE that are not live, and its 'scariest' list ranks stated designs as defects",
  "STALE",["engine"],["CLAUDE.md §0.1 pt 3"],None,"FULL",
  ["trace_audit.md:rows 17-23,26,30,47,52 (E0051/E0052 DEAD-BY-INPUT; C0063-66 feed decision/score_parts.py, importers only tests; C0067-75 feed decision/sheet.py, importers only harness; C0061 refile to MATTER; E0041 `mustered` is a homonym; D0001 DATA-ROLE; `run` on A 'writes' edges is the FIELD's total writes)",
   "trace/build_edges.py:388-397 (per trace_audit row 17: token hops are substring tests; 6 chains hand-chosen at :250-325, so family E is a sample)",
   "trace_audit.md:rows 2,3,5,6 and Axis 6 (scar.taken unwitnessed pinned by test_g4_no_op_receipt.py:289; standing.band_crossed log-only intended; conviction rule-arm silence documented)"],
  ["trace_audit.md:rows 2,3,5,17-23,26,47,52,Verdict","trace_audit.md:Axis 6"],
  ["TRACE-AUDIT:WRONG (14 of 57 rows wrong; 17 LIVE edges shown wrong; 6 missing items; 1 unverified)"],
  "OPEN","/tmp/claude-0/s/820534643000/scratchpad/trace/build_edges.py","n/a (instrument, not repo)","NONE",
  "Read edges.tsv with the corrections: token-only hops LINK-BY-NAME; E0051/E0052 DEAD-BY-INPUT; C0063-66 TEST-ONLY; C0067-75 HOST/HARNESS-ONLY; A-edge LIVE = reaches a ledger. Summary must state ORPHAN-INPUT=0 covers fields/kinds only (Fixtures out of scope).",
  [],[],
  "The audit asks four edits before Fable uses the trace as a verdict list (edge statuses, spot check 9, written_never_read candidates, re-ranked scariest list). Tables were not rebuilt after the audit; the rows here carry the corrected statuses.")

# 023a false field flags
R("PersonInterior.manner_offset and Said.confidence were flagged written-never-read; both are read at runtime",
  "DEFECT",["subsystem"],["NERS:E"],None,"FULL",
  ["engine/season/queries/person_q.py:1619 (reopened: `for axis, offset in p.manner_offset.items()` in projected_axes, reached from decision/options.py:873 project)",
   "engine/season/queries/person_q.py:3429-3432 (reopened: `said.confidence` read in believes, called from seam/wrappers/sigma.py:1890)",
   "trace_audit.md:rows 38,39,53,54 (receiver typer credits decision/ only; queries/person_q annotates Person but receives PersonInterior; 1,221 ambiguous sites hide readers)"],
  ["trace/summary.md:2.3","trace_audit.md:rows 38,39,53,54"],
  ["TRACE-AUDIT:WRONG (both LIVE); K-style: every Y? row must be hand-checked"],
  "KILLED","/tmp/claude-0/s/820534643000/scratchpad/trace/lib.py","n/a (instrument)","NONE",
  "No game change. Killed by the audit with evidence (reader lines above); crediting rule should extend from decision/ to queries/person_q.",
  [],[],
  "Two of the trace's 11 written_never_read rows. PersonInterior.weight/.tick (Y?) are only weakly confirmed (audit row 40).")

# 023b dynamic families
R("Five run-observed claim families (hold, present_at, purview, room, contain.path) have no static verdict; `hold` is written and never read",
  "GAP",["engine"],["R-02.a","NERS:R"],["R"],"PARTIAL",
  ["engine/season/state/gate.py:2026-2028 (reopened: 'no claim reader is keyed on a `hold` predicate (the grep: person_q.py and decision/ compare Tenure kinds only)')",
   "trace_audit.md:row 55 (run_probe.json predicates with no static family; they arrive through gate.py:2030 t.kind and the told/observation pass-throughs; 5 DYNAMIC sites)"],
  ["trace_audit.md:row 55,Axis 5 rank 11"],["TRACE-AUDIT:MISSING (the trace has no verdict for these families)"],
  "OPEN","engine/season/state/gate.py","2","NONE",
  "Add the run-observed predicate stems as families and read each one's reader; `hold` joins the written-never-read list by the code's own docstring. Relevance to R-02.a (observation changes acts) unknown.",
  [],[],
  "Audit rank 11: 'H->N unknown'. Not read further by the digest beyond the gate.py docstring.",
  seeds="0-1",seasons=2)

# 023c declared never emitted
R("Four kinds are declared only in the write matrix and have no emitter and no reader: record.staged, tenure.graded, coherence.changed, condition.attached",
  "DEAD",["subsystem"],["04 §A.2 state/gate","NERS:S"],["S"],"FULL",
  ["trace_audit.md:row 44 (kinds.tsv n_emitters=0, n_readers=0; source is a write_matrix.yaml `emits:` cell at :393, :459, :222, :107; the gate emits only when emits= is passed, world.py:1720-1756)",
   "engine/season/write_matrix.yaml:107,:222 (reopened: condition.attached on ConveningCondition.attached; coherence.changed on Person.coherence)"],
  ["trace_audit.md:row 44,Axis 4 (data/, no Layer-1 amendment; layer-conformance Lens B candidate)"],["TRACE-AUDIT:MISSING (trace set no flag; add declared_never_emitted)"],
  "OPEN","engine/season/write_matrix.yaml","2; 04 §A.2 state/gate row: the gate 'emits the row's emits kinds'","NONE",
  "These are the kind side of the matrix drift rows (Person.coherence HYGIENE-045, Rung.dates HYGIENE-046, ConveningCondition SEAMS-009). Tenure.degree has no reader and tenure.graded is never emitted (hole_register.yaml:3754).",
  [],[],
  "HYGIENE-059 lists the same four among 7 roster-only kinds from io_sites. Audit rank 7: a disposal's degree changes nothing (petitions 142/146, concluded 0/3).",
  seeds="0-1",seasons=2)

# 023d scarcity chain
R("The scarcity -> shortfall claim -> decision chain (E0013-E0018) is live by code and exercised by no realm run in the trace or the audit",
  "UNREACHED",["cross"],["R-04.c6","NERS:R"],["R"],"RAN",
  ["trace_audit.md:row 37 (auditor probe seed 0, 1 season: World._subsistence_shortfall empty; 0 shortfall:* claims; run_probe.json 2 seeds x 2 seasons: no shortfall stem)",
   "trace/edges.tsv E0013-E0018 (rated LIVE by code)"],
  ["trace_audit.md:row 37,Axis 5 rank 3"],["TRACE-AUDIT:UNVERIFIED (needs a scarce-world probe)"],
  "OPEN","engine/season/loop/matter.py","2","NONE",
  "Run a scarce-world probe (harness/scarce.py exists) before relying on the chain. ECONOMY rows hold it at micro scale (ECONOMY-059, ECONOMY-062); the default realm shows 0 short in 3 seasons.",
  [],[],
  "Not a contradiction with ECONOMY-059/062: those exercise it with hand-built scarcity. The claim here is the default realm's one-season and two-season probes.",
  seeds="0-1",seasons=2)

# 023e field size two ways
R("Battle losses shrink the next field for a side with an army Record (body) but never for a headcount side (weight): trace spot check 9 was wrong",
  "MISOWNED",["subsystem","cross"],["K1 #4","R-04.c4","NERS:S"],["S"],"FULL",
  ["engine/season/seam/wrappers/mass_battle.py:244-249 (reopened: army-Record order of battle scaled by fit = p.body/full per cohort; docstring: a lost field makes 'the next field this army fights ... that much smaller')",
   "engine/season/seam/wrappers/mass_battle.py:310-312 (reopened: headcount weights() = Person.weight)",
   "trace_audit.md:row 19,Axis 5 rank 4 (also modules/mass_battle armyrecord.py:470-472 per coordinator)"],
  ["trace/summary.md:§5 row 9","trace_audit.md:row 19,Axis 4"],["TRACE-AUDIT:WRONG (spot check 9 chain conclusion); K1-4/o8 S-03 'casualties do not reach the field' hold only for headcount sides"],
  "NARROWED","engine/season/seam/wrappers/mass_battle.py","2; 04 §A.2 adapter row","REUSE",
  "Field size is read two ways (Person.weight for headcount, cohort body fraction for army sides): one ladder for one quantity. Edit the existing headcount reader to scale weight by body (K1 #4); Jordan's 'casualties only' docstring ruling is the open question.",
  [],["WAR-016"],
  "WAR-016 states the headcount case and V2 shows every shipped-realm side is headcount (no army Record, WAR-028). So in default play the loss never reaches the levy; the army-Record path is closed but unused.",
  seeds=None,seasons=None,est=10)

# 024 endings
R("endings_near and endings_reached are read only by the season report and instruments: no NPC decision reacts to a realm near an ending",
  "GAP",["cross"],["R-09","NERS:R"],["R","N"],"FULL",
  ["engine/season/loop/driver.py:401-405 (reopened: 'THE ENDING STEP IS A READ THE SEASON REPORTS -- never an actor')",
   "cmd: grep -rn 'endings_near\\|endings_reached' engine/season non-test (reopened): harness/scenarios.py, governance_spine.py, play_surface.py and the driver only",
   "cmd: o8w/traffic.py (R2: endings [], near [] in one season, seed 0)"],
  ["o8.md:D-05","o8.md:DECISIONS THAT OPERATE ARBITRARILY (endings row)"],[],
  "OPEN","engine/season/queries/world_q.py","2; 04 §C.11 (an explanation, conformant)","NEW",
  "Only if Jordan wants endings to steer NPCs: a question input `endings_near` into a goal row for the holders it names (~20 lines). Otherwise the read stays a report (IN-27 ruling: a read, never an actor).",
  [],[],
  "Design choice, not a defect. GOVERN-059 owns the theocracy ending's inert path; this row is the generic seam (victory never feeds back).",
  seeds="0",seasons=1,needs_jordan=True,est=20)

# HOLDS
R("HOLDS: the write gate is the one path, the driver mints the tokens in the order 04 §C.1 gives, and the matrix has no read/write asymmetry",
  "HOLDS",["engine"],["04 §C.1","04 §C.2","CLAUDE.md §0.1 pt 1"],["S","N"],"RAN",
  ["engine/season/state/world.py:1429-1720 and state/gate.py (reopened by O8: token, tick, class, matrix row, F3 basis)",
   "cmd: o8w/fx_reads.py (R1: one realm season, seed 0, 11,388 log entries, every write through World.write; hash 07563b79)",
   "engine/season/loop/driver.py:333-406 (7 mint_token calls match 04 §C.1 line for line; rounds 5 = scene_budget; w.tick += 1 once at :406)",
   "o8.md:G-01,G-05,G-06,G-08,G-09,D-01..D-03,D-06 (kinds in play: scar.taken 252, duty.taken 164, stores.changed 67, condition.worn 43, yield.taken 37, record.created 29, pursuit.moved 11)",
   "o8.md:76-77 (read/write asymmetry sweep over 44 rows: none; checked regard, Claim.confidence, Rung.envelope)"],
  ["o8.md:FAMILY G, FAMILY D","p2_C1.md:N-3 (tokens)","p2_C3.md:C3-18"],
  ["V4:CONFIRMED (fixture census and run hash reproduced)"],"OPEN",None,"2; 04 §A.2 state/gate, loop/driver, §C.1, §C.2","NONE",
  "Nothing to do. Gate rows reached in play, build-seated static rows (traits, manner_offset, Office.modifier, Claim.confidence) and the lap bookkeeping hold. Known exceptions are SEAMS-005 (closure no-op) and the unwritten rows HYGIENE-045/046.",
  [],[],
  "Supplements HYGIENE-056 (Layer-1 conformance held) with run traffic. QUIET rows (writer present, nothing crossed in one season): Person.conviction, Person.weight, Record.matured, DocketItem.matter, Date.fired.",
  seeds="0",seasons=1,control=True)

R("HOLDS: the four seam providers write only through the gate and 10 of 26 composition roles run in one realm season",
  "HOLDS",["subsystem","engine"],["04 §A.2 adapter row","holonic §43"],["S"],"RAN",
  ["cmd: o8w/traffic.py and traffic2.py (seed 0, 1 season; control hash equal): subsist 1, produce 1, social_contest.roll 91, proceeding 52, obstacle 6873, fieldwork.find 16, combat.fight 721 (12 believed estimates x 60 samples + 1 real), housing 40, larder_draw 18, drawn_under 36",
   "o8.md:S-00 (grep of every assignment, .write( and setdefault on w. in seam/: only local lists; _estimate.py uses a private RNG, never w.new_draw())",
   "cmd: python tools/export_composition.py --check -> OK 26 roles, wiring valid for 23 modules (p2_C3.md:C3-22)"],
  ["o8.md:S-00..S-04,S-06,S-10,C-01","p2_C3.md:C3-01,C3-02,C3-21,C3-22"],
  ["V4:CONFIRMED (census/run reproduced)"],"OPEN",None,"2; 04 §A.2 adapter row; holonic §43 attached by row","NONE",
  "Nothing to do. The combat believed-estimate overhead (720 engine runs a season for fights then never attempted) is cost, not a defect (E).",
  [],[],
  "Supplements HYGIENE-056/057. Unreached halves of these providers are SEAMS-002/003 and WAR-034. The mass-battle adapter is UNREACHED and DEFICIENT (WAR-016).",
  seeds="0",seasons=1,control=True)

R("HOLDS: log-only kinds are by design (claim.deposited, scar.taken/healed, standing.band_crossed) and the 37 'ungated' writes are control state and scratch",
  "HOLDS",["engine"],["04 §C.2"],["S"],"FULL",
  ["engine/season/loop/matter.py:396 (per verification.md: last_emission_of('claim.deposited') reads it from the log; matter.py:1081-1085 'deliberately not fanned')",
   "engine/season/loop/matter.py:590 (reopened comment: 'Logged and kept out of `emitted` (nobody witnesses another's standing)')",
   "engine/season/loop/deliberate.py:356,399,262,360,405; driver.py:324-328,342,350,391,406; matter.py:153,399,429,455,747,996,1087-1089; resolve.py:680,1668-1669,1706 (reopened: lap-local Act/Scene objects, per-tick scratch, step/frozen/tick control state, log and acts appends)"],
  ["trace/summary.md:2.1,2.3 (UNGATED runtime writes: 37 sites)","trace/verification.md:rows 2,4","trace_audit.md:rows 5,6,16"],
  ["TRACE-AUDIT:CONFIRMED (rows 5, 6: log-only is stated design; reader world_q.occasioned_by reads standing.band_crossed from the log)"],
  "OPEN",None,"2; 04 §C.2, §C.11","NONE",
  "Nothing to do. The only open item on these kinds is upstream: standing.band_crossed cannot fire (SEAMS-010).",
  [],[],
  "I opened the listed sites, not each of the 37 individually (trace lists them by def). A write on World.log or World.acts is the record itself, not carrier state.",
  seeds="0-1",seasons=2)

R("HOLDS: the fold-and-edge trace rebuilds identically, 19 hand-checked rows agree with source, and the re-run changed nothing",
  "HOLDS",["engine"],["CLAUDE.md §0.1 pt 3"],None,"RAN",
  ["trace/verification.md (19 rows re-derived by hand; 5 script defects found and fixed before the final build)",
   "trace_audit.md:Axis 3 (bash trace/run_all.sh at HEAD d639f6682: 17 of 17 outputs byte-identical to the snapshot; traced trees engine/season 88c44522, modules 005eba24, module_contracts a6ddd64f)",
   "trace/run_all_twice.log (15 of 16 outputs identical; the one difference was summary.md's HEAD line, fixed)"],
  ["trace/verification.md:Determinism","trace_audit.md:Axis 3"],
  ["TRACE-AUDIT:CONFIRMED (completeness: rebuild reproduces)"],"OPEN",None,"n/a (instrument)","NONE",
  "Nothing to do. Limits: modules/ internals, engine/ outside engine/season and .designs/ not traced; run_probe.json is one run (seeds 0-1 x 2 seasons) not re-run twice; same-step interference (35 of 71 folds) is an over-approximation nobody audited.",
  [],[],
  "Use with SEAMS-023: tables are sound as enumeration, but edge status words need the audit's corrections.",
  seeds="0-1",seasons=2,control=True)

R("HOLDS: 211 of 213 rosters have a code reference, 11 of 12 engine_params exports have runtime readers, and the unread Fixtures are branch-gated",
  "HOLDS",["engine"],["CLAUDE.md §5","CLAUDE.md §0.05"],["S"],"RAN",
  ["cmd: o8w/fx_reads.py (R1: 300 fixtures, 77 read 0 times in one season, 59 ship 0/False/None/off/(); REALM_FIXTURES differs from DEFAULT only in field_provisioning)",
   "o8.md:F-09,F-10 (script: quoted-literal scan of engine/ and modules/: 2 rosters with zero references; threadwork_params.json has no reader outside its exporter)",
   "v4.md:O8 (census re-run identical)"],
  ["o8.md:FAMILY F, TALLY","v4.md:O8 first row"],
  ["V4:CONFIRMED (counts identical; mechanism of the 20 dials PARTIAL: fit_term, aim_term, risk_term return 0.0 early)"],
  "OPEN",None,"2","NONE",
  "Nothing to do for the census itself. The two dead rosters are HYGIENE-043/044; the dark dials are SWITCHES/CHOOSER; the orphan threadwork_params.json is carried by B35.",
  [],[],
  "Reads are season reads (build excluded). 77 unread are mostly gated by the 59 off values. The 'multiplied by zero' wording is V4:WRONG for the three heaviest dials (early return); the count holds.",
  seeds="0",seasons=1,control=True)


T={7:"The year's length has two owners: the seasons_of_year roster (live) and the port's SEASONS_PER_YEAR via a dead module",
9:"04 §A.2 names ConveningCondition as calendar state; the code has no such carrier and the matrix row names an unused key",
11:"Callers of standing_of: trace audit says one (MATTER); O2 and the code show two (MATTER and deliberate.sense)",
13:"A gated scar write rides under the Person.conviction row and the Site.condition accumulator write emits no kind",
14:"scar.taken/healed are log-only and unread, so the moral layer is never witnessed (framed as a scariest asymmetry)",
15:"person.individuated is logged at CENSUS after the last WITNESS and read by nothing: nobody witnesses an individuation",
18:"Six carrier fields are written and read only by harness or chronicle: Rung.yield, Date.fired and four more",
19:"Office.upkeep and Office.binds are read but never authored: all 34 seats hold the default, so other branches cannot fire",
21:"Write-matrix drift: row Person.claim_ledger names no field (it is Person.ledger); Proposition.* has no carrier field",
23:"20 claim predicates are deposited and named by no runtime reader: sitting:*, field:*, blows_landed, fight_rounds",
26:"Five run-observed claim families (hold, present_at, purview, room, contain.path) have no verdict; hold is never read",
27:"Four kinds are declared only in the write matrix, with no emitter or reader: record.staged, tenure.graded and two more",
28:"The scarcity -> shortfall claim -> decision chain (E0013-E0018) is live by code; no realm run in the trace exercises it",
29:"Battle losses shrink the next field for army-Record sides (body), not headcount sides; spot check 9 was wrong",
30:"endings_near and endings_reached are read only by the season report and instruments: no NPC reacts to a near ending",
31:"HOLDS: the write gate is the one path, the driver mints tokens in 04 §C.1 order, the matrix has no read/write asymmetry",
33:"HOLDS: log-only kinds are by design (claim.deposited, scar.*, standing.band_crossed); the 37 ungated writes are scratch",
34:"HOLDS: the fold-and-edge trace rebuilds identically, 19 hand-checked rows agree with source, the re-run changed nothing",
35:"HOLDS: 211 of 213 rosters have a code reference, 11 of 12 exports have runtime readers; unread Fixtures are branch-gated"}
for i,t in T.items():
    print("LONG",i,len(t)) if len(t)>120 else None; rows[i-1]["title"]=t
def sub(i,a,b):
    o=rows[i-1]; j=json.dumps(o,ensure_ascii=False); assert a in j,(i,a); rows[i-1]=json.loads(j.replace(a,b))
sub(18,"SEAMS-020","SEAMS-025"); sub(23,"SEAMS-021","SEAMS-026"); sub(34,"SEAMS-023","SEAMS-024")

with open(OUT,"w",encoding="utf-8") as f:
    for o in rows: f.write(json.dumps(o,ensure_ascii=False)+"\n")
print(len(rows))
