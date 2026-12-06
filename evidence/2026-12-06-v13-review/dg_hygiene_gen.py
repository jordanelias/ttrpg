import json
OUT = "/tmp/claude-0/s/820534643000/scratchpad/digest/HYGIENE.jsonl"
rows = []


def R(title, kind, sub, owner, ev, sources, verified, status, fix, notes, *, scale=("subsystem",), premise=(), ners=None,
      layer="2", carrier=(), deps=(), sal="n/a", nj=False, nv=None):
    grade, cites = ev[0], list(ev[1])
    seeds = ev[2] if len(ev) > 2 else None
    seasons = ev[3] if len(ev) > 3 else None
    control = ev[4] if len(ev) > 4 else False
    o = {
        "id": "HYGIENE-%03d" % (len(rows) + 1), "cat": "HYGIENE", "title": title[:120], "kind": kind, "subsystem": sub,
        "scale": list(scale), "premise": list(premise), "ners": list(ners) if ners else None,
        "evidence": {"grade": grade, "cites": cites, "seeds": seeds, "seasons": seasons, "control": control},
        "sources": list(sources), "verified_by": list(verified), "status": status, "owner": owner, "layer": layer,
        "fix": {"form": fix[0], "text": fix[1][:400], "est_lines": fix[2], "grounded": fix[3]},
        "carrier": list(carrier), "dependencies": list(deps), "saliency": sal, "needs_jordan": nj,
        "notes": notes[:300] if notes else None,
    }
    if grade in ("GREP", "CLAIM") or nv:
        o["needs_verification"] = True
    rows.append(o)
    return o["id"]


FILES = "engine/season/data/files.py"
MC = "references/module_contracts.yaml"
WQ = "engine/season/queries/world_q.py"
FX = "engine/season/data/fixtures.py"
HR = "engine/season/hole_register.yaml"
RQ = "engine/season/requirements.yaml"
A04 = "architecture/meta/04_CODE_ARCHITECTURE.md"
V13 = "workplans/valoria_master_workplan_v13"

# ---------------- dead constants / wrappers / functions ----------------
R("files.py holds five path constants with zero readers (DEGREE_SWEEP_DIR, DRIVER_PY, TEST_PY, HEADLESS_PY, BOOT_CHOOSER_PY)",
  "DEAD", "harness", FILES,
  ("FULL", ["engine/season/data/files.py:128,162,222,225,231 (reopened: each name has only its definition; DRIVER_PY also named in docstring prose :168-170)",
            "p2_C1.md:C1-02 (AST word-count scan; getattr(files,..)/vars(files) searched, 0 hits)",
            "p2_C2.md:C2-01 (AST refs over every .py; tools/export_season_registries.py:91 SOURCES names 9 YAML consts, none of these)"]),
  ["p2_C1.md:C1-02", "p2_C2.md:C2-01", "k2.md:NARROWED C1-02/C2-01"], ["K2:NARROWED (to ~10 lines of constants; ENDINGS_CLASSIFIED_YAML dropped from the list, see HYGIENE-002)"],
  "OPEN", ("CUT", "Delete the five assignments and the comment block at files.py:123-127 (DEGREE_SWEEP_DIR's own comment says 'nothing reads this path now'). Deleting DEGREE_SWEEP_DIR does not touch engine/reference/degree-sweep (HYGIENE-006). DRIVER_PY: keep or reword the :168-170 warning that cites it.", 10, True),
  "Port-neutral (pathlib constants). K2 narrowed the original ~35-line C1-02 cut to these five names.",
  premise=["K2-C1-02"], ners=["E"])

R("ENDINGS_CLASSIFIED.yaml and its constant: the cut is KILLED (named input of Layer-1 checks W18/A2)", "DEAD", "harness",
  "engine/season/ENDINGS_CLASSIFIED.yaml",
  ("FULL", ["engine/season/data/files.py:93 (reopened: ENDINGS_CLASSIFIED_YAML has zero importers)",
            "architecture/PLAN.md:1397,1804 (reopened: 'Reads ENDINGS_CLASSIFIED.yaml'; A2 'by the case's ENDINGS_CLASSIFIED label')",
            "p2_C1.md:C1-01", "p2_C2.md:C2-01 (yaml half)"]),
  ["p2_C1.md:C1-01", "p2_C2.md:C2-01", "k2.md:KILLED C1-01", "g8.md:194 (not re-raised)", "io_sites.md:K8y.29,K8p.6"], ["K2:KILLED"],
  "KILLED", ("NONE", "Do not cut the file or re-raise. The unread constant ENDINGS_CLASSIFIED_YAML was left out of K2's narrowed constants list (HYGIENE-001), so it stays.", 0, True),
  "Killed because the file is the named input of Layer-1 checks W18/A2 (architecture/PLAN.md:1397,1804), not because a code reader exists (none does). Hole rows H-1336/H-4031 cite it as prose only.",
  premise=["K2-C1-01"])

R("foreign_kinds (harness/corpus_run.py:821) has no caller, but open B36.17 wires it into aperture: cut KILLED", "DEAD", "harness",
  "engine/season/harness/corpus_run.py",
  ("FULL", ["engine/season/harness/corpus_run.py:821 (reopened: def only)", "workplans/valoria_master_workplan_v12_part39.md:81,426 (reopened: B36.17 'foreign_kinds is printed where unrowed_acts is', 'add foreign_kinds to the from .corpus_run import line')",
            "workplans/valoria_master_workplan_v12_part42.md:158 (B39.33 POINTER to B36)"]),
  ["p2_C2.md:C2-03", "p2_C1.md:C1-02", "k2.md:KILLED C2-03"], ["K2:KILLED"],
  "KILLED", ("NONE", "Leave it; B36.17 adds the import and a printed line. Not dead once B36.17 lands.", 0, True),
  "Evidence of death is real today (no caller); the cut dies on a carrier, not on a reader.", carrier=["workplans/valoria_master_workplan_v12_part39.md:B36.17"],
  premise=["K2-C2-03"])

R("engine/substrate/battle_orders.RETREAT_AT looks unread but is read by getattr in rosters.py: cut KILLED", "DEAD", "massbattle",
  "engine/substrate/battle_orders.py",
  ("FULL", ["engine/season/data/rosters.py:333 (reopened: getattr(_orders, str(r['from_battle_orders']).upper(), ()) resolves RETREAT_AT)",
            "engine/substrate/battle_orders.py:24", "p2_C2.md:C2-09 (AST census could not see the getattr)"]),
  ["p2_C2.md:C2-09", "k2.md:KILLED (most of C2-05... RETREAT_AT is LIVE via getattr in rosters.py:333; deleting it breaks import)", "o5.md", "p3a2.md:138"], ["K2:KILLED"],
  "KILLED", ("NONE", "Keep RETREAT_AT. Name-census 'dead' calls must exclude getattr(roster pointer).upper() readers.", 0, True),
  "A false-dead from a name census; the same blind spot (epistemic _ch_* via globals().get, decorator registries) is recorded in HYGIENE-061.",
  premise=["K2-C2-09"])

R("engine/substrate/descriptors.py holds six constants with no reader plus a test-only ATTRIBUTES_PENDING_TENTH", "DEAD", "characters",
  "engine/substrate/descriptors.py",
  ("FULL", ["engine/substrate/descriptors.py:38,39,45,161,163,166,204 (reopened: REGISTRY_VERSION, REGISTRY_RATIFIED, SETTLEMENT_STATS, TERRITORY_STATS, UNIMPLEMENTED, AXIS_SCALE each 1 reference repo-wide = the def; ATTRIBUTES_PENDING_TENTH read only by tests/valoria/test_descriptors_runtime.py:36)",
            "p2_C2.md:C2-09 (getattr(descriptors,..)/vars()/dir() searched: none)"]),
  ["p2_C2.md:C2-09", "k2.md:NARROWED C2-09"], ["K2:NARROWED (descriptor constants + ATTRIBUTES_PENDING_TENTH only; RETREAT_AT removed, HYGIENE-004)"],
  "NARROWED", ("CUT", "Delete the unread constants and their #: comment blocks; edit the one test line that asserts ATTRIBUTES_PENDING_TENTH is None (the roster is ruled at ten, descriptors.py:41-44).", 12, True),
  "Data stays reachable through descriptors.block(name).", premise=["K2-C2-09"], ners=["E"])

R("engine/reference/degree-sweep (~1305 lines) is NOT a clean cut: 8 proposals scripts path-seam into it", "DEAD", "harness",
  "engine/reference/degree-sweep/__init__.py",
  ("FULL", ["engine/reference/degree-sweep/__init__.py:1-7 (reopened: 'Frozen degree-sweep probes ... nothing executes them now'; ED-IN-0231 precedent: engine/reference holds frozen reference instruments)",
            "cmd: grep -rln 'sweep_core|arm9_forking|arm9_subj' (reopened: proposals/2026-09-04-degree-sweep/{arm0_census,wd_acceptance,arm6_imports}.py + engine/reference/degree-sweep itself and others)",
            "f3.md:K2-N2", "k3.md:K2-N2 KEPT"]),
  ["k2.md:KEPT #1 K2-N2 (no importer anywhere; ~1305 lines; risk2)", "f3.md:K2-N2 (FALSE 'no importer')", "k3.md:K2-N2 degree-sweep KEPT", "ledger_claims.md:K2-N2 (FULL, 8 scripts path-seam; none executed)", "p3a1.md:C3", "p3a2.md:138"],
  ["K2:KEPT as new cut", "F3:FALSE 'no importer'", "K3:UPHELD F3 (not a clean cut)"], "KILLED",
  ("NONE", "Keep engine/reference/degree-sweep (deliberate keep under the ED-IN-0231 precedent). Do not re-raise the ~1305-line cut.", 0, True),
  "Disagreement was K2 ('no importer anywhere') vs F3/K3 (8 proposals scripts import it at run time, though nothing executes them). K3's wording 'K2-N2 degree-sweep KEPT' reads as the keep; ledger_claims row says 'not a clean cut'.",
  premise=["K2-N2"])

R("systems/overview ms_track.py cut (~110 lines) is KILLED: its SEASONS_PER_YEAR feeds the Godot constants export", "DEAD", "worldclock",
  "systems/overview/sim/ms_track.py",
  ("FULL", ["systems/overview/sim/ms_track.py:49 SEASONS_PER_YEAR -> sim_params.json overview.SEASONS_PER_YEAR -> tools/export_game_constants.py:77 MAPPING -> engine/engine_params/game_constants.json (k3.md; g8.md:38,106 re-ran `export_game_constants.py --check` OK)",
            "engine/season/loop/matter.py:229-231 (MS track ruled out in favour of the lattice coupling)", "references/module_contracts.yaml:548,585 (module row)"]),
  ["k2.md:KEPT #2 K2-N1", "k3.md:KILLED K2-N1", "k5.md:45", "g8.md:37,38,106,162,190 (g8 re-proposed: delete file + exporter SEASONS_PER_YEAR pair + FORK row + peninsular_strain row, keep systems/overview home per ED-IN-0284)", "f3.md:ranked change 8", "io_sites.md:K9s.45"],
  ["K2:KEPT (NEW)", "K3:KILLED", "F4:not adopted"], "KILLED",
  ("NONE", "No cut. If ever revisited, the exporter pair must move first (g8's variant); that variant was not judged by a critic and F4 did not adopt it.", 0, True),
  "ms_track.py has zero importers (io_sites K9s.45) yet is a live export source. Do not re-raise as a plain delete.",
  premise=["K2-N1"])

R("world_q.answers_first, cited_kinds and answered_over have no caller; hearing_terms is the live path", "DEAD", "social",
  WQ,
  ("FULL", ["engine/season/queries/world_q.py:411,423,445 (reopened: public wrappers; only docstring/comment mentions elsewhere)",
            "engine/season/queries/world_q.py:455-463 (reopened: hearing_terms calls _first_heard/_answer_over/_kinds_cited directly; seam/contest.py:271-272 calls it)",
            "p2_C2.md:C2-02 (answered_over reported read; reopened: only a docstring (inputs.py:577) and a test comment (test_sc_hearing_admission.py:265) name it)",
            "p3a1.md:B25.03 (no collision with the 3-tuple helper)"]),
  ["p2_C2.md:C2-02", "k2.md:KEPT #10", "p3a1.md:B25.03 K2-CONFLICT (none)", "p3a2.md:138", "io_sites.md:K5.233,K5.235"], ["K2:KEPT"],
  "OPEN", ("CUT", "Delete the three single-act wrappers (keep _first_heard/_answer_over/_kinds_cited and hearing_terms) and retarget the stale pointers to hearing_terms: seam/contest.py:194, seam/wrappers/sigma.py:1515, hole_register.yaml H-668 (:8829 names world_q.answers_first as READER).", 17, True),
  "B25.03's carried note says the readers 'run only on hand-built acts'; p3a1 found it does not collide with this cut. Public-wrapper docstring says each equals 'the single reader of its own name'.",
  premise=["K2-C2-02"], ners=["E"])

R("data/matrix.py assume_partition_row / PARTITION_ASSUMED / ASSUMPTIONS_USED have no caller; kept 'live' only to make a 0 non-vacuous", "DEAD", "harness",
  "engine/season/data/matrix.py",
  ("FULL", ["engine/season/data/matrix.py:218-237 (reopened: def at :222, docstring 'kept live so its emptiness means something')",
            "engine/season/harness/report.py:272-299 (reopened: prints that the dict is deliberately kept live)", "p2_C2.md:C2-15 (zero callers in any .py)"]),
  ["p2_C2.md:C2-15", "k2.md:KEPT #6 (~45 lines, risk1)", "p3a2.md:138"], ["K2:KEPT"],
  "OPEN", ("CUT", "Delete assume_partition_row + both dicts (matrix.py:217-237) and the report.py:272-299 block, or keep and say why. Defended by CLAUDE.md 0.1 pt 2 but the line reports the instrument's own schema, not game state (0.1 pt 5).", 45, True),
  "C2 graded INCONCLUSIVE; K2 kept it as a cut. write_matrix.yaml:6 header also names PARTITION_ASSUMED as replaced by the loader.",
  premise=["K2-C2-15"], ners=["E"])

R("Three imports are unused: random (loop/resolve.py:17), ne as _ne and NoProducer (state/world.py:34,43)", "DEAD", "harness",
  "engine/season/loop/resolve.py",
  ("FULL", ["engine/season/loop/resolve.py:17 (reopened: `import random` is the only mention of random in the file)",
            "engine/season/state/world.py:34,43 (reopened: _ne and NoProducer appear only on the import lines)", "p2_C1.md:C1-04 (AST unused-import scan: 47 candidates, re-exports with noqa/rebind rationale excluded)"]),
  ["p2_C1.md:C1-04", "k2.md:KEPT #10 (C1-04 3 unused imports)"], ["K2:KEPT"],
  "OPEN", ("CUT", "Delete the three import names (random in resolve.py; _ne and NoProducer in state/world.py). No linter runs here; do not add one.", 3, True),
  "Mechanical-by-tool per C1; nothing in the repo runs a linter. resolve.py's seam header cites the no-ambient-RNG convention (04 C.12 rej. 4).",
  premise=["K2-C1-04"], ners=["E"])

R("MISSILE_BANDS is spelled twice (volley.py:30 and troop_types/table.py:89)", "MISOWNED", "massbattle",
  "modules/mass_battle/core/volley.py",
  ("FULL", ["modules/mass_battle/core/volley.py:30 (reopened) and modules/mass_battle/troop_types/table.py:89 (reopened): identical tuple ('close','effective','long')", "p2_C2.md:C2-10 (volley.py:26 already imports four names from table.py)"]),
  ["p2_C2.md:C2-10", "k2.md:KEPT #10"], ["K2:KEPT"],
  "OPEN", ("REUSE", "Add MISSILE_BANDS to volley.py:26's existing import from table.py and delete the :30 assignment.", 1, True),
  "Port-neutral. One of only two identical module-scope constants in the censused trees (the other is REPO in harness/register.py+delta.py).",
  premise=["K2-C2-10"], ners=["E"])

R("Five functions have only test callers: run_shape, commitment_kept, skills_without_a_verb, room_as_held, witness_regard", "DEAD", "harness",
  "engine/season/harness/governance_spine.py",
  ("FULL", ["engine/season/harness/governance_spine.py:879 run_shape (reopened: test_sc_hearing_shapes.py only)",
            "engine/season/queries/world_q.py:3921 commitment_kept (reopened: test_wants_end.py only)",
            "engine/season/data/verbs.py:1656 skills_without_a_verb (reopened: test_cr20_attributes.py:193 only)",
            "engine/season/queries/person_q.py:946 room_as_held and engine/season/harness/chronicle.py:296 witness_regard (reopened: test_voices.py:181-188 only)",
            "p2_C2.md:C2-05 (AST name census; test callers do not count, EARN)"]),
  ["p2_C2.md:C2-05", "k2.md:KEPT #8 (residual ~48-92 lines; skills_without_a_verb has a tautological test; room_as_held/witness_regard design-owner call)"], ["K2:KEPT (residual after the killed members, HYGIENE-012)"],
  "OPEN", ("CUT", "Cut each with its test, or inline the loader self-report into the one test. room_as_held and witness_regard are a design-owner call (voices work, B10.55) rather than a plain cut.", 70, True),
  "K2 gave 48-92 lines. Sizes from C2: run_shape ~28 incl RUN_SHAPES, commitment_kept 15, skills_without_a_verb 5, room_as_held 34, witness_regard 10.",
  premise=["K2-C2-05"], ners=["E"])

R("C2-05's other test-only functions are NOT cuttable: explain, score_parts, read_arcs/ambition_thrusts/shuffled_causes, governed", "DEAD", "harness",
  "engine/season/queries/person_q.py",
  ("PARTIAL", ["engine/season/queries/person_q.py:3494 explain (04 C.11 names it)", "engine/season/decision/score_parts.py:83 (carried v13_part3.md:61,69)",
               "workplans/valoria_master_workplan_v12_part39.md:56,59 (B36.16 carries read_arcs etc)", "p2_C2.md:C2-05 (E3 plan check not done by C2)"]),
  ["p2_C2.md:C2-05", "k2.md:KILLED (most of C2-05)"], ["K2:KILLED (most of C2-05: explain 04 C.11; score_parts v13_part3; read_arcs etc B36.16; governed)"],
  "KILLED", ("NONE", "No cut. These carry plan positions or a Layer-1 row; C2 did not do the per-item E3 check.", 0, True),
  "Of ~350 claimed lines in C2-05 only the residual in HYGIENE-012 survived. removal_arm, matrix_rows_without_a_field, arrangements_without_a_disposal_opener are not named in K2's survivors.",
  carrier=["workplans/valoria_master_workplan_v12_part39.md:B36.16", "workplans/valoria_master_workplan_v13_part3.md:61,69"], premise=["K2-C2-05"])

R("harness/obligee_report.py (184 lines) has no importer and no test; it is a named G5 trigger instrument", "DEAD", "harness",
  "engine/season/harness/obligee_report.py",
  ("FULL", ["engine/season/harness/obligee_report.py:1-5 (reopened: states 'only assertions on it are on HAND-BUILT worlds'; no such test)",
            "engine/season/harness/obligee_report.py:48 USAGE", "workplans/valoria_master_workplan_v12_part44.md:389 (reopened: names obligee_report.py as a harness reader of degree, a ban carried)",
            "p2_C2.md:C2-06 (HANDOFF_IN.md:17 names it the G5 trigger instrument; IN-18 STOPPED, v13_part1.md:77)"]),
  ["p2_C2.md:C2-06", "k2.md:KEPT #5 (184 lines, risk3)"], ["K2:KEPT (loops.py half KILLED, HYGIENE-015)"],
  "OPEN", ("CUT", "Cut obligee_report.py and edit hole_register rows H-25/H-106 that name instruments, or keep it and add the test that executes it. K2 flagged risk3 (the G5 trigger instrument).", 184, True),
  "Plan v12_part44.md:389 mentions it only inside a degree-reader ban list, not as a position to build.",
  carrier=["workplans/valoria_master_workplan_v12_part44.md:389 (mention only)"], premise=["K2-C2-06"], ners=["E"])

R("harness/loops.py (539 lines) looks unused but open plan positions extend it: that half of C2-06 is KILLED", "DEAD", "harness",
  "engine/season/harness/loops.py",
  ("PARTIAL", ["p2_C2.md:C2-06 (zero importers, zero test mentions; IN-24/H-106 in no v13 file)", "k2.md:KILLED (loops.py part of C2-06: open plan positions extend it)"]),
  ["p2_C2.md:C2-06", "k2.md:KILLED loops.py part"], ["K2:KILLED"],
  "KILLED", ("NONE", "Do not cut. Open plan positions extend it (K2); the specific position ids were not recorded in K2's line.", 0, False),
  "K2's reason is transcribed, not independently reopened by this digester (no position id named).", nv=True,
  premise=["K2-C2-06"])

R("weapon_physics.armour_defeat_mode and four ADEF_MODE_* labels are diagnostic-only; the only readers are a test and a pinned golden column", "DEAD", "combat",
  "modules/combat/weapon_physics.py",
  ("FULL", ["modules/combat/weapon_physics.py:22,470 (reopened: 'DIAGNOSTIC-ONLY (called by no resolution code)')", "modules/combat/vocabulary.py:77-85 (reopened: labels)",
            "tests/valoria/test_combat_units_refactor.py:71; tests/valoria/r3_identity_golden.json (armour_defeat_mode column, reopened)", "p2_C2.md:C2-04,C2-08"]),
  ["p2_C2.md:C2-04", "p2_C2.md:C2-08", "k2.md:KEPT #9 (~73 lines incl golden, risk2)", "p3a2.md:138"], ["K2:KEPT"],
  "OPEN", ("CUT", "Cut the function, the label block and the golden column together; edit the one test row in the same commit and say the golden column was cut (CLAUDE.md 7).", 73, True),
  "A pin edit rather than a re-record; the golden covers 229-line strides, one field per weapon.",
  premise=["K2-C2-04"], ners=["E"])

R("The Yield path in combat/wrapper.py is never supplied in play; superseded by the B15.10 yield roll", "UNREACHED", "combat",
  "modules/combat/wrapper.py",
  ("FULL", ["modules/combat/wrapper.py:560-578,757,767,770-775,789-797 (C2 sed-counted; yield_decl param)", "registers/editorial_ledger_pc_archive.jsonl:78 (ED-PC-0056 closing row: 'nothing in the season loop plants a Yield')",
            "systems/combat/combat_engine_v1/state_graph.py:281; workbench/fight_trace.py:26-34 (only other yield_decl users)"]),
  ["p2_C2.md:C2-07", "k2.md:KEPT #11 (~34 lines; route to ners; risk4)"], ["K2:KEPT (route to ners, a mechanic)"],
  "OPEN", ("CUT", "Hand to a ners pass (it changes what wrapper.fight can do). If cut, the same commit edits systems/combat/combat_engine_v1/state_graph.py:279-281.", 34, True),
  "Not a hygiene cut: a mechanic. ED-PC-0056 built it deliberately.", premise=["K2-C2-07"], ners=["N", "E"], nv=False)

R("test_check_requirements.py and test_register_reading.py (271 lines) are kept: load-bearing on the register's met rule (D-30)", "HOLDS", "plan",
  None,
  ("FULL", ["engine/season/tests/test_check_requirements.py, test_register_reading.py (reopened: both exist)", "engine/season/harness/register.py:790-798 _check_row (k5.md D-30 CONFIRMED)", "workplans B45.02 (WP13:598) exists because that rule blocks a row with an unread conjunct"]),
  ["p2_C1.md:C1-07", "k2.md:KEPT #3 (call left to Fable)", "f4.md:D-30", "k5.md:D-30 CONFIRMED"], ["K2:KEPT (candidate)", "F4:D-30 KEEP", "K5:D-30 CONFIRMED"],
  "KILLED", ("NONE", "Keep both files. Load-bearing on a Jordan decision (the register's met rule feeds m1_acceptance), so CLAUDE.md 0.1 pt 5's predicate is met.", 0, True),
  "Recorded so the 271-line cut is not re-raised.", premise=["K2-C1-07"])

# ---------------- module_contracts rows ----------------
R("module_contracts rows scene_slate, game_director, scene_timer, audit have no doc, no code and are mislabelled 'deferred'", "STALE", "seams", MC,
  ("FULL", ["references/module_contracts.yaml:409-494 (reopened: module rows scene_slate :409, game_director :432, scene_timer :453, audit :474)", "registers/mechanics_index.yaml:188 (reopened: scene_slate_service)",
            "g9.md:C1-C3 (find engine modules systems -iname '*slate*' -> none; roles taken by questions_for+attention_key, SeasonDriver, trace_log.TRACE)", "p2_C3.md:C3-13 (grep names in engine/ modules/ tools/ = 0 hits)"]),
  ["p2_C3.md:C3-13", "k2.md:KEPT #4 (~84 lines, risk1)", "g9.md:C1,C2,C3,SALIENCY row", "p3a2.md:138"], ["K2:KEPT", "G9:FALSE N-LINE (cut is free; no N lost)"],
  "OPEN", ("CUT", "Delete the four rows or set build: retired with a one-line pointer (questions_for / SeasonDriver / TRACE); delete scene_slate_service from registers/mechanics_index.yaml and regenerate via tools/mechanics_index_gen.py. scenario_authoring (:801) is a separate EDIT: point it at tensions.yaml + data/tensions.py or delete.", 84, True),
  "tools/mechanics_index_gen.py:234 names scenario_authoring, so read that reader before cutting it. Registry is read by tools, not game.",
  premise=["K2-C3-13"], ners=["E"])

R("module_contracts: peninsular_strain, faction_politics and clock_registry misuse the file's own wiring vocabulary", "STALE", "seams", MC,
  ("PARTIAL", ["references/module_contracts.yaml:545 peninsular_strain, :768 faction_politics, :822 clock_registry (reopened: faction_politics and faction_state now carry a 'RETIRED, NO CONTRACT: a faction is queries/faction_q.py's view' comment at :173,769)",
               "p2_C3.md:C3-13 (peninsular_strain deferred but is unwired; faction_politics unwired with sim none -> design; clock_registry design + python-oracle with sim none -> no-oracle; `export_composition --check` passes 'wiring valid for 23': validate_wiring checks membership, not pairing)"]),
  ["p2_C3.md:C3-13", "k2.md:KEPT #4 (peninsular_strain dead; faction_politics/clock_registry python-oracle with code deleted)"], ["K2:KEPT"],
  "OPEN", ("DATA", "Flip the seven mis-paired build/godot values to the vocabulary's own definitions (deferred/unwired/design); do not add a pairing guard.", 10, True),
  "Tree has moved since C3: the faction rows gained a comment; the wiring: values were not re-read by this digester.", premise=["K2-C3-13"], nv=True)

R("module_contracts.yaml carries a retired-substrate DISCIPLINE block, Key-era gap_notes, a Key-edged combat sub-list and stale metadata", "STALE", "seams", MC,
  ("FULL", ["references/module_contracts.yaml:1-17 (reopened: line 7 '# DISCIPLINE (normative, from the skill)')", "p2_C3.md:C3-03 (header: IN -> resolver -> OUT(+Keys); Key Type Registry; retired ED-IN-0232)",
            "p2_C3.md:C3-16 (combat modules: sub-list 11 entries, PENDING x8, Key types)", "p2_C3.md:C3-17 (generated 2026-06-10, status EXTRACTED_STAGE1, wiring_as_of: no reader found)"]),
  ["p2_C3.md:C3-03", "p2_C3.md:C3-16", "p2_C3.md:C3-17", "k2.md:KEPT #7 (~35 lines, risk1)"], ["K2:KEPT"],
  "OPEN", ("CUT", "Cut the DISCIPLINE block (lines ~6-17), Key-era gap_notes on npc_behavior/piety_track/territorial_piety/faction_state, the combat modules sub-list, and the three metadata keys; keep rows.", 35, True),
  "No code reads the discipline block or the three keys (export_composition reads composition_roles + modules wiring only). Key substrate retired by ED-IN-0232 (RULED).",
  premise=["K2-C3-03"], ners=["E"])

R("module_contracts foundation_gaps measures artifacts that no longer exist (echo_transport, systems/factions, 9-vs-10 attributes)", "STALE", "seams", MC,
  ("FULL", ["references/module_contracts.yaml:948 foundation_gaps (reopened)", "p2_C3.md:C3-04 (ls engine/cross_scale and systems/factions: absent; grep `def adjust`: 0; no code reader of foundation_gaps)",
            "p2_C3.md:C3-05 (descriptors.ATTRIBUTES is one 10-tuple, ED-IN-0328)"]),
  ["p2_C3.md:C3-04", "p2_C3.md:C3-05", "k2.md:KEPT #7 (foundation_gaps ~35)"], ["K2:KEPT"],
  "OPEN", ("CUT", "Cut the foundation_gaps block (save_replay_premise, character_layer); it is prose, unread (CLAUDE.md 0.05).", 35, True),
  "Cited falsifier tests were deleted per its own text.", premise=["K2-C3-04"], ners=["E"])

# conflict on settlement_layer
o = R("module_contracts settlement_layer row: K2 says it correctly reads design/zero code, K1 and O8 say it is stale against live modules/settlements", "CONFLICT", "seams", MC,
      ("FULL", ["references/module_contracts.yaml:598 (reopened: row exists, sim_module: none)", "modules/settlements/ (9 .py files, 9 composition rows settlements.*, p2_C3.md:C3-12)", "o8.md:C-05"]),
      ["p2_C3.md:C3-12", "k1.md:KEPT small", "k2.md:NARROWED C3-12", "o8.md:C-05", "k5.md:61", "s6.md:183", "ks_c.md:144"],
      ["K1:KEPT small (stale)", "K2:NARROWED (row correctly says design/zero code; no fix)", "KS-C:upheld (stale)"], "OPEN",
      ("DATA", "Either leave the row (K2: it names the design object, whose code was deleted) or re-point sim_module to modules/settlements/ with build live and godot python-oracle (C3-12/O8). Not adjudicated here.", 6, False),
      "Unlisted in any workplan (grep 'settlement_layer' workplans: 0). Row is the port planning map (B41 reads it).", premise=["K2-C3-12"])
rows[-1]["conflicts"] = [
    {"source": "k2.md:NARROWED C3-12", "claim": "settlement_layer row correctly says design/zero code; no fix", "evidence": "K2's one-line transcription; the row names the design object, not modules/settlements"},
    {"source": "p2_C3.md:C3-12 / k1.md:KEPT small / o8.md:C-05 / ks_c.md:144", "claim": "row is FALSE/stale: a live tested module (modules/settlements, 9 composition rows) has no modules: row", "evidence": "p2_C3.md:C3-12 (importlib+registrar require_entries; 5 test files); k1.md:12; ks_c.md:144 'upheld'"}]
rows[-1]["adjudicated"] = None

R("Five more modules: rows (faction_state, npc_behavior, npc_memory, ci_political, victory) say design/zero code for subsystems the engine implements", "STALE", "seams", MC,
  ("PARTIAL", ["o8.md:C-05 (each row build: design, godot: no-oracle, sim_module: none; implementations named: queries/faction_q.py, decision/, state/ledgers.py + epistemic.py + loop/witness.py, rosters.yaml clocks + person_q.believed_clock, world_q.endings_reached driver.py:401)",
               "references/module_contracts.yaml:172,184,230,672,697 (reopened: all five rows have sim_module: none; faction_state carries a 'RETIRED, NO CONTRACT' comment at :173)"]),
  ["o8.md:C-05", "k5.md:61 (settlement_layer)"], [], "OPEN",
  ("DATA", "Re-point each row's sim_module to its engine/season owner and set build live / godot python-oracle, or cut rows wholly absorbed; port planning reads this file, so the 0.1 pt 5 predicate is met.", 30, False),
  "O8 postdates K2 and was not critiqued. faction_state/faction_politics rows now carry a RETIRED comment (tree moved), so part may be done. Unlisted in workplans (grep: 0).", nv=False,
  premise=["O8-C-05"])

R("module_contracts doc: comments say the census reads `doc:`, but tools/build_identifier_census.py does not", "STALE", "seams", MC,
  ("FULL", ["references/module_contracts.yaml:547 (reopened: 'doc: is read by CODE (workbench node-state, the census)')", "p2_C3.md:C3-14 (grep 'doc' in tools/build_identifier_census.py = 0; skills/valoria-vector-audit scripts do read it)"]),
  ["p2_C3.md:C3-14"], [], "OPEN", ("CUT", "Drop 'the census' from the ~10 comments; leave the doc: pointers (Jordan-ruled ED-IN-0231 exception).", 10, True),
  "K2 did not list C3-14; single-source row.", premise=["C3-14"])

R("composition role combat.round has no production caller (test-only) but its row is held by B30.02/B19a: cut KILLED", "UNREACHED", "combat",
  MC,
  ("FULL", ["references/module_contracts.yaml:91 (reopened: role combat.round)", "p2_C3.md:C3-15 (grep composition.require('combat.round') outside tests = 0; held by test_combat_module.py:801,827)", "io_sites.md:K1.9"]),
  ["p2_C3.md:C3-15", "k2.md:KILLED C3-15 (B30.02 reads combat.round row)", "io_sites.md:K1.9"], ["K2:KILLED"],
  "KILLED", ("NONE", "Keep the row; B30.02 reads it.", 0, True),
  "Role is test-only today; needed_by names B19a instrument and B30 nested_entry.", carrier=["workplans/valoria_master_workplan_v12_part37_cont.md:35 (B30.02 re-cites H-87)"], premise=["K2-C3-15"])

# ---------------- requirements.yaml ----------------
R("requirements.yaml header claims 'THIS FILE IS MECHANISM' though check_requirements executes nothing", "STALE", "plan", RQ,
  ("FULL", ["engine/season/requirements.yaml:5-8 (reopened: 'THIS FILE IS MECHANISM, NOT REFERENCE ... a row here may not be closed by writing a document')", "engine/season/harness/register.py:808-820 (check_requirements docstring: 'It executes nothing')", "p2_C3.md:C3-08", "o8.md:H-03"]),
  ["p2_C3.md:C3-08", "o8.md:H-03", "k2.md:KEPT C3-08 (header overstates; cosmetic)"], ["K2:KEPT (cosmetic)"], "OPEN",
  ("CLOSE", "Reword header lines 5-7 to what check_requirements does (shape check only); the honest sentence already exists at register.py:808.", 3, True),
  "Layer 0 process surface (CLAUDE.md 0.05 cl.4).", layer="0", premise=["K2-C3-08"])

R("requirements.yaml R-03.c reads 'holds: yes' but its pin test is red at HEAD (test_scene_sequence.py)", "STALE", "plan", RQ,
  ("RAN", ["cmd: pytest engine/season/tests/test_scene_sequence.py at HEAD f22bdda1f -> 1 failed/6 passed, test_one_interaction_per_scene_hash_equals_today (pin 899e49cc vs 005e10b3); same test passes at its pin commit 1e8df3e0a (p2_C3.md:C3-06)",
           "engine/season/requirements.yaml R-03 (reading tree 000d1779)"], "1", 1, True),
  ["p2_C3.md:C3-06", "k2.md:KEPT C3-06 (unverified; re-pin per CLAUDE.md 7 or drop arms)", "p3a3.md:F7", "s6.md:122", "ks_c.md:98", "k5.md:75"],
  ["K2:KEPT (unverified)", "KS-C:OVERTURNED s6's claim that this collides with B28's gate (shipped_pin deselected until B99, conftest.py:64-72,133-137; v13.md:112,114)"], "OPEN",
  ("DATA", "Re-pin per CLAUDE.md 7 only after showing the code it covers moved (git diff since 1e8df3e0a), or drop the arm; B99/.99 re-pin rule carries it.", 2, True),
  "Not re-run by this digester; tree HEAD ae5c1815a vs C3's f22bdda1f (design-only commits since).", carrier=["workplans/valoria_master_workplan_v12_part44_cont3.md:107 (B99 re-reads R-03.c, R-09.a)", "workplans/valoria_master_workplan_v13.md:268", "workplans/valoria_master_workplan_v12_part30_cont.md:466 (B25.99 re-pin rule)"],
  premise=["R-03.c"])

R("requirements.yaml R-09.a reads 'holds: yes' but test_task_draw's arm-off pin is red at HEAD", "STALE", "plan", RQ,
  ("RAN", ["cmd: pytest test_task_draw.py + test_realm_requirements.py at HEAD (10m12s) -> 24 passed, 1 failed: test_task_draw_arm_off_reproduces_the_pinned_hash (test_task_draw.py:97) (p2_C3.md:C3-07)"], "1", 1, True),
  ["p2_C3.md:C3-07", "k2.md:KEPT C3-07", "p3a3.md:F7", "s6.md:123", "ks_c.md:99", "k5.md:75"], ["K2:KEPT (unverified)", "KS-C:agree (read at B99)"], "OPEN",
  ("DATA", "Same action as HYGIENE-028: re-pin ARM_OFF_PINS at the first .99 re-pin that moves it (B26.99 names test_task_draw ARM_OFF_PINS) or cut the arm.", 2, True),
  "EXPECTED RED named in B25/B26 heads (s6.md:123).", carrier=["workplans/valoria_master_workplan_v12_part44_cont3.md:107", "workplans/valoria_master_workplan_v12_part33_cont.md:854 (B26.99 names ARM_OFF_PINS)"],
  premise=["R-09.a"])

R("requirements.yaml reading trees on other 'yes' conjuncts predate HEAD: no edit proposed (a freshness guard is forbidden)", "STALE", "plan", RQ,
  ("FULL", ["p2_C3.md:C3-09 (R-04.b/c3, R-06.d, R-08.b, R-09.c/e cite trees e075e511b, 59af76a7, 399e10f1, 38494b4fb dated 2026-11-18..21; HEAD f22bdda1f 2026-12-05)"]),
  ["p2_C3.md:C3-09"], [], "OPEN", ("NONE", "No edit: CLAUDE.md 0.0/0.1 pt 5 forbid a freshness guard; B99 re-reads every conjunct.", 0, True),
  "Recorded so a tree-freshness guard is not proposed.", carrier=["workplans/valoria_master_workplan_v12_part44_cont3.md:120 (B99.01)"], premise=["C3-09"])

# ---------------- docstrings ----------------
R("data/__init__.py and state/__init__.py docstrings claim seven modules import `files` for paths only; six of the seven do not fit", "STALE", "harness",
  "engine/season/data/__init__.py",
  ("FULL", ["engine/season/data/__init__.py:10 (reopened: 'Seven modules import `files` for PATHS ONLY')", "engine/season/state/__init__.py:8 (reopened: copy of the sentence)",
            "cmd: grep imports (reopened): harness/corpus_run.py and seam/wrappers/combat.py import no `files`; register.py:80, exercises.py:61, report.py:28, run_cases.py:26 import it alongside other data modules; delta.py:38 imports only files"]),
  ["p2_C3.md:C3-10", "p2_C3.md:C3-11", "k2.md:KEPT (stale docstrings per scope list)"], [], "OPEN",
  ("CLOSE", "data/__init__ -> state the rule without the roster ('importers that need paths only must not parse registries'); state/__init__ -> pointer to data/__init__, delete its copy; also correct the module list (3 of 9 state modules named, import sentence incomplete, C3-11).", 8, True),
  "K2's transcribed verdicts do not name C3-10/C3-11; the scope list marks them KEPT.", premise=["C3-10"], ners=["E"])

R("decision/__init__.py member list omits decider.py and score_parts.py", "STALE", "harness", "engine/season/decision/__init__.py",
  ("PARTIAL", ["p2_C3.md:C3-19 (ls decision = questions, options, choose, budget, sheet + decider.py, score_parts.py; the __init__ names five; 'NO World in scope' claim TRUE, grep import World = 0)"]),
  ["p2_C3.md:C3-19"], [], "OPEN", ("CLOSE", "Add the two modules to the docstring's member list.", 2, False),
  "Single source, not reopened.", nv=True, premise=["C3-19"])

R("sigma.py PROCEEDING_SETTINGS docstring counts are stale and the 60 setting names are spelled in three places", "STALE", "social",
  "engine/season/seam/wrappers/sigma.py",
  ("FULL", ["engine/season/seam/wrappers/sigma.py:1651,1655,1659,1662 (reopened: docstring 'fifty-four ... sixty-one names in all'; HEARING_SETTINGS has 6 names -> 60)", "p2_C1.md:C1-06 (54 + 6 names; also Fixtures values in data/fixtures.py:1668ff and read by name in modules/social_contest/proceeding.py)"]),
  ["p2_C1.md:C1-06", "o8.md:S-09", "k2.md:NARROWED C1-06 (fix docstring counts only)"], ["K2:NARROWED (docstring counts only; deriving the tuple from Fixtures dropped)"], "NARROWED",
  ("CLOSE", "Fix the docstring counts only. The derive-the-tuple-from-Fixtures edit (C1-06/O8 S-09, ~25 lines) was not adopted by K2; do not add a guard.", 2, True),
  "04 PART D row 27 (roster literal in a body) is CONVENTION in fact: no scan exists (rg 'D-27' tests: one comment hit).", premise=["K2-C1-06"])

R("seam/wrappers/mass_battle.py _fed docstring says field_provisioning is off (shipped); REALM_FIXTURES ships it on", "STALE", "massbattle",
  "engine/season/seam/wrappers/mass_battle.py",
  ("FULL", ["engine/season/seam/wrappers/mass_battle.py:396-397 (reopened: 'With field_provisioning off (shipped)')", "engine/season/data/fixtures.py:2090-2095 (REALM_FIXTURES overrides field_provisioning True; p3a2.md:X8)", "workplans/valoria_master_workplan_v13.md:565 (carried: '_fed docstring line inside B22.03')"]),
  ["k1.md:KEPT small", "p3a2.md:X8", "ks_c.md:MB-1 (B31.13's premise stale, p39c:298)"], ["K1:KEPT small", "KS-C:confirmed premise stale"], "OPEN",
  ("CLOSE", "Edit the _fed docstring in B22.03's commit.", 2, True), "KS-C also found B31.13's premise (p39c:298) says provisioning ships off; same fact.",
  carrier=["workplans/valoria_master_workplan_v13.md:565 (B22 .03)", "workplans/valoria_master_workplan_v12_part33.md:165 (B22.03)"], premise=["K1-KEPT-small"])

# ---------------- stale calibration / golden / rows ----------------
R("tools/export_mb_contact.py --check is REFUSED: the contact table's calibration fingerprint is stale against the duel engine", "STALE", "massbattle",
  "tools/export_mb_contact.py",
  ("RAN", ["cmd: python tools/export_mb_contact.py --check -> 'REFUSED -- STALE CALIBRATION: the duel engine's fingerprint 675c61858ef0 is not the table's e3394cacb70c' (reopened this session)",
           "references/ci_checks_registry.yaml:348-350 (no CI step runs it; o6.md:X1)", "tools/calibrate_mb_contact.py:95-110 engine_fingerprint (combat_engine_v1.json + modules/combat/*.py + engine/dice_engine/*.py)"], "0", None, True),
  ["p3a1.md:B19.71", "p3a2.md:X4", "o6.md:O6-30,X1", "s1.md:B19.71", "pr_comment.md", "f4.md:D-4", "v1.md:D-4"], ["V1:PARTIAL (D-4 launch-order claim; the refusal itself confirmed)", "F4:D-4 (launch B19.71 after B42)"], "OPEN",
  ("DATA", "Re-run the calibration (B19.71 as amended by D-4: launch after B42 merges); then the exporter and export_sim_params --build. Zero code.", 0, True),
  "The Python contact table (mass_battle/core/contact_table_data.py) is generated from stale grid; fights fire on felling chances of the pre-B18 duel engine (o6 S).",
  carrier=["workplans/valoria_master_workplan_v12_part27_cont.md:9 (B19.71)", "workplans/valoria_master_workplan_v13_part2.md (B42; edge B42->B31)"], premise=["B19.71"], ners=["S"])

R("tools/ci_golden_modes_check.py fails at HEAD~1 and so is red at HEAD: unit_field_mor0, cell_field_mor0, cell_legacy_mor1", "STALE", "massbattle",
  "tools/ci_golden_modes_check.py",
  ("RAN", ["pr_comment.md (prior session: `python3 tools/ci_golden_modes_check.py` fails identically on parent HEAD~1; same three modes, same hashes)",
           "cmd: python3 tools/ci_golden_modes_check.py (this session, started at HEAD ae5c1815a; did not finish inside its 300 s timeout, so NOT reopened)"], "0", None, True),
  ["pr_comment.md", "p3a1.md:B19.68/B19.73 (names ci_golden_modes_check)", "t1.md:B19.99"], [], "OPEN",
  ("DATA", "Re-pin at B19.99 (the plan names it); CLAUDE.md 7: show the covered code moved since the pin's commit, say plainly when re-recording.", 3, True),
  "Evidence is the prior session's run, not mine. B19.67's calibration (HYGIENE-035) moves the same table, so re-pin once, after it.", carrier=["workplans/valoria_master_workplan_v12_part27_cont.md:56,153 (B19.99 re-pin)"], nv=True)

for hid, txt, k1cite, extra in [
    ("H-263", "hole row H-263 says a beaten fighter has no exit but death (200/200 lethal); at HEAD the yield exit exists (fight 23/40 yield, 4/40 death at equal stats)", "p1_A3.md:46,54 (PC-2 RAN: lethal 4/40 = 10%)", "ks_c.md:41 (PC-2 H-263 text stale: Confirmed)"),
    ("H-350", "hole row H-350 says every person fights with the same weapon and armour; the realm now seeds kits (spear/light 42, dagger/light 39, arming+dagger/medium 4, arming+spear/medium 1)", "p1_A3.md:46 (build_realm(0) world_q.kit_of, 86 of 86 distinct attributes)", "")]:
    R(txt[:119], "STALE", "combat", HR,
      ("RAN", [k1cite, "engine/season/hole_register.yaml (row text; p3a2.md:X8 quotes it)", "grep H-263|H-350 workplans/ -> 0 hits at HEAD (reopened)"], "0", None, True),
      ["k1.md:KEPT small", "p3a2.md:X8", "p3a3.md:F12", "k5.md:61", "s5.md:290", "s6.md:65,183"] + ([extra] if extra else []),
      ["K1:KEPT small", "KS-C:CONFIRMED" if hid == "H-263" else "KS-C:upheld", "F4:O-4 (apply only if the author's read of the row confirms K1; not opened by F4)"], "OPEN",
      ("CLOSE", "Rewrite the row text; add %s to B47.01's list (eight rows, v13_part1.md:42-51)." % hid, 2, True),
      "B47.01 does not list it (reopened: 0 workplan hits). Process text, no code; B47.01's own rule is 'a register must not report closed work as open'.",
      layer="0", carrier=[], premise=["K1-KEPT-small"])

R("strife_moves.yaml's SH (natural shock) row carries gap text that A5 X3 says is stale", "STALE", "harness",
  "engine/season/harness/strife_moves.yaml",
  ("CLAIM", ["engine/season/harness/strife_moves.yaml:69 (reopened: SH row has gap: 'season_factor_draw ships () and calamity bands a...')", "k1.md:12 (K1 KEPT small: 'strife_moves.yaml:69 SH text stale')", "s6.md:152 (A5 X3, no carrier)"]),
  ["k1.md:KEPT small", "s6.md:152", "g1.md:62 (strife_moves rows are instrument, not game)"], ["K1:KEPT small"], "OPEN",
  ("CLOSE", "Correct the SH gap text against current fixtures (season_spell_draw, famine_loss).", 1, False),
  "Not reopened beyond the line existing; instrument data, not game mechanism.", nv=True, premise=["K1-KEPT-small"])

# ---------------- dead fixtures / rosters / matrix rows ----------------
R("23 fold_* Fixtures coefficients are registered with no reader (H-915 is shorthand for the family); only fold_rig_price is read", "DEAD", "social", FX,
  ("RAN", ["engine/season/data/fixtures.py:1846-1917 (reopened: fold_carried .. fold_fade; each row's comment 'nothing reads it')", "cmd: o8w/fx_reads.py (R1: read 0 times in 1 season, hash-seed 0) and V4 scan of 1,283 .py files: exact-name refs for fold_rig_price only (options.py:661, one test), none for the other 23",
           "engine/season/hole_register.yaml:8092-8097 H-915 (READERS: none yet -- the fold B24p.24, B27.28, B33.51)"], "0", 1, True),
  ["o8.md:S-05,F-08", "io_sites.md:K8f.243-266", "v4.md:O8 fold_* row", "o2.md:E5"], ["V4:CONFIRMED (24 fold_* in fixtures; H-915 names only fold_carried; each coefficient has its own H-9xx row)", "O8:S-05 DEFICIENT"], "OPEN",
  ("NONE", "No cut and no guard: the readers land in B27.28 (regard/pursuit) and B33.51 (standing/legitimacy/strife). The real defect, no verdict-graded world write, is owned by the social/governance digests.", 0, True),
  "V4 correction: 'verdict changes nothing' is too strong: the ending record, sitting claims and next-sitting strain (rattled_since) exist; what is missing is the standing/legitimacy/strife/regard write.",
  carrier=["workplans/valoria_master_workplan_v12_part31_cont.md:158 (B27.28)", "workplans/valoria_master_workplan_v12_part38_cont.md:586 (B33.51)"], premise=["O8-S-05"], ners=["R", "S"])

R("speech_kind_terminal_fault, denial_detail_outperforms, displayed_anger_extracts_concessions are registered and read by nothing; B27.25 deletes them", "DEAD", "social", FX,
  ("FULL", ["engine/season/data/fixtures.py:1033,1039,1044 (reopened: shipped 'removal' / 'equal' / False)", "cmd: grep outside fixtures.py over engine/ modules/ (reopened): 0 hits each", "workplans/valoria_master_workplan_v12_part31_cont.md:126 (reopened: B27.25 'three fixtures nothing reads are deleted', H-153 with H-154)"]),
  ["o8.md:F-08", "io_sites.md:K8f.104-106"], [], "OPEN",
  ("CUT", "Carried: B27.25 deletes the three fixtures. O8's carrier column named B27.28/B33.51 (for the fold_* family); B27.25 is the carrier of these three.", 6, True),
  "O8 F-08 said 'none (land the readers)' for these three; the plan already deletes them. Part B also flags attribute_level (HYGIENE-042).",
  carrier=["workplans/valoria_master_workplan_v12_part31_cont.md:126 (B27.25)"], premise=["O8-F-08"])

R("Fixtures.attribute_level is flagged zero-reader by io_sites but no one characterised it", "DEAD", "characters", FX,
  ("GREP", ["engine/season/data/fixtures.py:1412 (io_sites K8f.149: R get[0] str[0] yaml[0]; shipped 'minor')", "cmd: grep attribute_level engine modules --include=*.py (reopened): fixtures.py plus test_obstacle_form.py:70 CONTROL_ARM kwarg and a comment in test_u1_two_inputs.py:225 only"]),
  ["io_sites.md:K8f.149"], [], "OPEN", ("NONE", "Read the dial's reader (dynamic fx.get(row.gain)?) before any cut; not in O8's F-08 list of 26.", 0, False),
  "O8 counted 26 zero-reader fixtures (23 fold_* + 3); io_sites Part B lists 27 (this is the extra). Not carried (grep workplans: 0).", nv=True, premise=["IO-PartB"])

R("rosters.yaml witness_channel_predicates has no reader: prose definitions of channels whose mechanism is epistemic._ch_*", "MISOWNED", "epistemics",
  "engine/season/rosters.yaml",
  ("FULL", ["engine/season/rosters.yaml:1329 (io_sites K8r.56: accessor-literals core/harn/tools 0/0/0)", "engine/season/epistemic.py:680-686 (channels built from roster witness_channels; _ch_* are the mechanism)", "o8.md:F-09 (211 of 213 rosters/tables have a quoted-literal code reference; this is one of the two that do not)"]),
  ["o8.md:F-09", "io_sites.md:K8r.56"], ["O8:DEAD (not critiqued; V4 did not cover it)"], "OPEN",
  ("CUT", "Cut witness_channel_predicates (about 25 yaml lines); its prose belongs in the _ch_* docstrings.", 25, True),
  "CLAUDE.md 0.05 cl.1/3: a prose second copy of a code definition inside a runtime registry. Not carried (grep workplans: 0). B26.15's sixth channel is a Layer-1 row (f4.md O-1) and would rewrite the same roster.", premise=["O8-F-09"], ners=["E"])

R("rosters.yaml knowledge_kinds has no reader (open: true); B35's W3 reader lands it", "DEAD", "epistemics",
  "engine/season/rosters.yaml",
  ("FULL", ["engine/season/rosters.yaml:2105 (io_sites K8r.86: 0 accessor literals)", "workplans/valoria_master_workplan_v12_part36.md:274-285 (reopened: 'W3 -- knowledge_kinds gets its reader at the one place knowledge changes hands'; KNOWLEDGE_KIND_OF loader)", "o8.md:F-09 (H-85 'no code reads')"]),
  ["o8.md:F-09", "io_sites.md:K8r.86"], [], "OPEN",
  ("NONE", "Leave for the W3 reader (B35.07 successor). O8 offered 'leave for H-85's gate or cut'; the plan carries a reader, so leave.", 0, True),
  "Do not cut: carried.", carrier=["workplans/valoria_master_workplan_v12_part36.md:274 (W3 reader)"], premise=["O8-F-09"])

R("Person.coherence write-matrix row and gate clause own a field no carrier has (Thread coherence cost has no producer)", "DEAD", "characters",
  "engine/season/write_matrix.yaml",
  ("FULL", ["engine/season/write_matrix.yaml:216-222 (reopened: Person.coherence 'unproduced: H-47')", "engine/season/state/world.py:1587-1590 (gate clause)", "cmd: grep coherence state/carriers.py = 0; .coherence readers in engine/modules = 0 (v4.md O8 row CONFIRMED)"]),
  ["o8.md:G-03", "v4.md:O8 '(Person, coherence) has a matrix row and no carrier'", "io_sites.md:K3.16"], ["V4:CONFIRMED"], "OPEN",
  ("NONE", "Do not cut: B35 lands the producer and the carrier (04 B.2 spells coherence? optional).", 0, True),
  "A canon pillar (practitioner drift, canon/00_philosophical_foundations.md:66) with a typed slot and no mechanism; threadwork unwired.",
  carrier=["workplans/valoria_master_workplan_v13_part3.md:33 (B35.16 coherence_band_floors)", "workplans/valoria_master_workplan_v12_part36.md (B35-wr-thread)"], premise=["O8-G-03"], ners=["R"])

R("Rung.dates, Rung.sites and Rung.records have no readers or writers; 04 B.3 still declares them", "DEAD", "governance",
  A04,
  ("FULL", ["engine/season/state/carriers.py:1340-1348 (reopened: comment 'sites, records AND dates STAY ... 04 B.3 RATIFIED Rung := (id, kind, matter(stores, sites[], records[]), dates[], exists) ... Zero readers each')",
            "engine/season/write_matrix.yaml (Rung.dates row 'unproduced: no hole row -- orphan since 2026-09-03')", "o8.md:G-04 (World.dates is the live home: world.py:699; carriers.py:1217-1219 says the same of Seat.dates)"]),
  ["o8.md:G-04,L-03", "p2_C1.md:N-9 (not raised)", "io_sites.md:K3.34"], ["O8:DEAD + MISOWNED", "C1:NOT RAISED (04 B.3 names it; amendments are Jordan's)"], "OPEN",
  ("CUT", "Jordan ratifies a 04 B.3 amendment dropping Rung.dates[] (and sites[]/records[] by the same precedent as Office.upkeep and RR-B's Seat.dates[]); then cut the field and the write_matrix row (about -6 lines).", 6, True),
  "Layer-1 amendment is Jordan's (CLAUDE.md 0.05: a spec is not edited to match code). Two homes for 'dates at a place' is an S defect.", layer="1-amend", nj=True, premise=["O8-L-03"], ners=["S"])

R("04 B.2 still spells Person.axis_count[axis], which write_matrix retired (IN-08 H3) with no carrier, producer or reader", "MISOWNED", "characters",
  A04,
  ("FULL", ["architecture/meta/04_CODE_ARCHITECTURE.md:235 (reopened: '... scar[axis], axis_count[axis], coherence?, ...'), :1180", "engine/season/write_matrix.yaml retired block (Person.axis_count: 'never had a carrier field, producer or reader'; header :24 still names it)", "o8.md:L-02"]),
  ["o8.md:L-02", "io_sites.md (axis_count in trace/rosters.json)"], ["O8:MISOWNED (not critiqued)"], "OPEN",
  ("CLOSE", "Jordan ratifies a 04 B.2 amendment dropping axis_count[axis] (the marks[] precedent at 04:234).", 1, True),
  "Layer-1 amendment is Jordan's; the code retired the field by ruled plan position (IN-08 H3).", layer="1-amend", nj=True, premise=["O8-L-02"])

R("The Sensation channel (loop/deliberate.sense -> Sensation(standing)) is computed every deliberation and read by no choose term", "DEAD", "chooser",
  A04,
  ("FULL", ["engine/season/decision/choose.py:1056 (reopened: 'the Sensation, which no term reads since REM-44')", "engine/season/loop/deliberate.py:416 sense(); architecture/meta/04_CODE_ARCHITECTURE.md:171,455 (Sensation := (standing) in 04 A.2 and B.10)",
            "o2.md:O2-A5 (grep of decision/*.py for .standing/sensation.: 0 readers); same scalar is live at loop/matter.py:386-387 as the standing_crossed question"]),
  ["o2.md:O2-A5,LAYER FLAGS", "o2.md:DEAD table"], ["O2:DEAD (not independently verified; V4 did not cover O2-A5)"], "OPEN",
  ("CUT", "Retiring the channel is a Layer-1 amendment (04 B.10/A.2); Jordan ratifies. Cheapest alternative: the achievement term (K1 #1) may read it.", 15, False),
  "Python 1-field value is CONVENTION (04:455). Recorded here as ownership debris; the choice of retire-versus-use belongs with the chooser digest.", layer="1-amend", nj=True, premise=["O2-A5"])

R("conviction.py cull is NARROWED, not free: knots.py's try/except import makes it silently load-bearing; G6 re-aims B25.01", "DEAD", "characters",
  "systems/characters/sim/conviction.py",
  ("RAN", ["systems/fieldwork/sim/knots.py:351-369,377-382 (reopened by G6: late import of apply_conviction_scar inside try/except (ImportError, AttributeError): pass)", "g6.md:CV-K (R4 proxy cut: break still returns conviction_scar = 1, no scar lands, nothing raised; un-cut path writes a private module store nothing in the season reads)",
           "cmd: sys.modules after a season holds no systems.* (g6 R3)"], "0", 1, True),
  ["p1_A3.md:CH-1", "p1_A5.md", "o5.md:CH-01", "k1.md:NARROWED conviction.py cull FALSE", "g6.md:CV-K,S8", "g8.md:33,131,159", "s2.md:B25.01", "s6.md:79,163", "t2.md:B25.01", "ks_c.md:CH-1 CONFIRMED", "p3a1.md:B25.01"],
  ["K1:NARROWED (cull FALSE as filed)", "G6:NARROWED (free for the game, not for knots.py; re-aim: delete knots' two lateral writes first, then cut)", "KS-C:CONFIRMED collision with B25"], "NARROWED",
  ("CUT", "G6's re-aim: B25.01 step 1 deletes knots.py's two try/except pairs (making the import load-bearing); instead delete the two lateral writes, then cut conviction.py (256 lines) and its scan test identity assert. Plan B25.01 as written contradicts the cull (s6.md:79).", 256, True),
  "Live scar owner is loop/resolve.py _scar_witnesses; person_q.conviction_after_crisis writes p.conviction silently at crisis_arm rule (V4). piety_track's module_contracts row points the port at this unreached duplicate (g8:131).",
  carrier=["workplans/valoria_master_workplan_v12_part30_cont.md:88 (B25.01)", "workplans/valoria_master_workplan_v12_part36.md:217 (B35.05 module rule: no module store)"], premise=["CH-1"], ners=["E", "S"])

R("The five Ob-shift display functions (eff_ob, effective_ob, sigma_space_ob_shift, eff_sigma, p_success) have no game caller", "DEAD", "combat",
  "engine/dice_engine/sigma_leverage.py",
  ("FULL", ["engine/dice_engine/sigma_leverage.py (o5.md:DICE-02: rg -w over engine/season, modules, substrate non-test: only a docstring modules/combat/core.py:110-111)", "engine/tests/test_sigma_leverage_parity.py:184-228 (2 CI tests) + tools/gen_sigma_parity_goldens.py (parity goldens pin them)", "g6.md:S13 (callers re-confirmed)"]),
  ["p1_A3.md:SG-1", "p1_A5.md:196", "k1.md:NARROWED Ob-shift fn cull", "g6.md:S13", "o5.md:DICE-02", "s6.md:69,162", "ks_c.md:SG-1 Confirmed uncarried"], ["K1:NARROWED (~40 lines + 2 CI tests + golden rows; no game value)", "KS-C:Confirmed uncarried"], "OPEN",
  ("CUT", "Cut the five functions with their parity-golden rows and the two CI tests in one commit; the golden re-pin is then intended (CLAUDE.md 7). band_odds/net_boost/record_odds already give the odds.", 40, True),
  "A retracted Ob-shift form kept 'display only' beside the live mu-shift; a reader can still pick it (resolution-diagnostic: advantage is a mu-shift). Not carried (grep workplans Ob-shift/eff_ob: unrelated hits only).",
  premise=["SG-1"], ners=["E", "S"])

# ---------------- K2-dropped / killed relocations ----------------
R("seam/wrappers/pool.py and loop/sides.py live where 04 does not place them (up-imports hidden by lazy imports): relocation dropped as churn", "MISOWNED", "seams",
  "engine/season/seam/wrappers/pool.py",
  ("FULL", ["engine/season/queries/cache.py:164,179 and engine/season/epistemic.py:871 (C1-03: in-function imports into seam/wrappers/pool.py to dodge a cycle)", "engine/season/seam/wrappers/sigma.py:92; seam/wrappers/mass_battle.py:81,559 (C1-05: seam imports loop.sides; 04 C.5.1 puts sides at faction_q)", "o8.md:S-07,S-08"]),
  ["p2_C1.md:C1-03,C1-05", "k2.md:NARROWED C1-03, C1-05 (relocation/churn, 0 lines - drop)", "o8.md:S-07,S-08"], ["K2:NARROWED to 0 lines (drop)"], "KILLED",
  ("NONE", "Dropped by K2 as relocation, not reduction. O8 restated both as MISOWNED/CONVENTION 'move'; unadjudicated since. If kept, name the departure at the site (B4 disposition 3) rather than moving files.", 0, True),
  "Grade CONVENTION (04 A.2 adapter row / C.5.1); no scan sees an in-function import.", premise=["K2-C1-03", "K2-C1-05"])

R("modules/mass_battle/config.rebind() rewrites module constants for a sim-only caller: KILLED (departure already named)", "MISOWNED", "massbattle",
  "modules/mass_battle/config.py",
  ("FULL", ["modules/mass_battle/config.py:103-110 (docstring: 'Only systems/mass_battle/sim/variant.py calls it ... not a way to change a running engine')", "p2_C1.md:C1-08 (no engine/season caller)"]),
  ["p2_C1.md:C1-08", "k2.md:KILLED C1-08"], ["K2:KILLED (departure already named at the site)"], "KILLED", ("NONE", "No edit.", 0, True), None, premise=["K2-C1-08"])

R("One-hit names CAPABILITY_ROLES, DAMAGE_TYPES, WEIGHT_CLASSES (C1-02) were dropped from K2's surviving constants list", "DEAD", "harness",
  "engine/season/data/rosters.py",
  ("PARTIAL", ["engine/season/data/rosters.py:2538 CAPABILITY_ROLES (roster read by name at :2433/:2362, alias unused)", "modules/mass_battle/equipment/weapons.py:24-25 (comment: 'provisional tags -- no cross-engine binding yet')", "p2_C1.md:C1-02"]),
  ["p2_C1.md:C1-02", "k2.md:NARROWED C1-02/C2-01 (list of 5)"], ["K2:NARROWED (not in the surviving list)"], "NARROWED",
  ("NONE", "Not in K2's kept ~10 lines; do not re-raise without a new reader hunt.", 0, False), "K2's text lists only five names; these three are omitted, not explicitly killed.", nv=True, premise=["K2-C1-02"])

R("test_season_shape.py WALK_EXCLUDES literal roster (C2-11) and the 7083-line contact_table_data.py literal (C2-12): both cuts KILLED", "DEAD", "harness",
  "engine/season/tests/test_season_shape.py",
  ("FULL", ["engine/season/tests/test_season_shape.py:7171 (C2-11: deriving from `eligibility` yields 22 verbs, wider than the literal; inconclusive)", "modules/mass_battle/core/contact_table_data.py (C2-12: generated by tools/export_mb_contact.py, pinned by --check; 'a registered module opens no file (A-25)')"]),
  ["p2_C2.md:C2-11,C2-12", "k2.md:KILLED C2-11, C2-12 (A-25 ruled: modules read no registry; 7083-line literal stays)"], ["K2:KILLED"], "KILLED",
  ("NONE", "No edit. The 7083-line literal stays by A-25; it is regenerated, not cut (see HYGIENE-035 for its stale calibration).", 0, True),
  "C2 called C2-12 the largest line-count lever with zero behaviour effect, but a design-owner call; K2 killed it by the ruled A-25 shape.", premise=["K2-C2-11", "K2-C2-12"])

# ---------------- HOLDS ----------------
R("C2 null scans: no exact-duplicate bodies worth an edit, no test clones, no scripting drift in verb branching, no stray game numbers, no vertical import breach", "HOLDS", "harness", None,
  ("FULL", ["p2_C2.md:NULL/HELD (4,749 top-level names censused; 2 exact-body clusters, 11 lines; 3 test-clone clusters, 6 tests; 25 a.verb sites all key on rosters; 33 numeric constants all tagged and single-owner; `rg (from|import) (modules|systems) engine` non-test = 0)",
            "engine/substrate/stubwire.py HOLDS (m1_acceptance row 1 reads its counter)", "modules/fieldwork/find.py HOLDS (registered composition row; thin by design)"]),
  ["p2_C2.md:NULL/HELD", "k2.md:(no finding)"], [], "OPEN", ("NONE", "Nothing to do. C2-13 (prose share), C2-14 (877-line build_realm etc: relocation only) and C2-16 (mass_battle reach: 20 of 479 functions called in a 3-season run, instrument is weak) are observations, not cuts.", 0, True),
  "Status OPEN is the schema default for a HOLDS row. Includes the reach census: seam/wrappers/mass_battle.py 0 of 21 functions called in the one run.", scale=["engine"], layer="2")
rows[-1]["status"] = "OPEN"

R("C1 Layer conformance held for decision/, boot/, driver tokens, module boundaries and the two typed-record departures (all named at their sites)", "HOLDS", "seams", None,
  ("FULL", ["p2_C1.md:N-1..N-10 (decision/ imports only state.carriers/ledgers, queries.person_q, data.*, trace_log, gaps: test_season_shape.py:2053 scan; mint_token used by instruments is the row-53 direction; boot/ imports no harness; seam adapters hand the live World: named sigma.py:48-52, combat.py:565-568)",
            "o8.md:H-01,D-01..D-06,S-00..S-10,G-01,G-05..G-09 WORKS rows"]),
  ["p2_C1.md:N-1..N-10", "o8.md:H-01,H-04,L-04,L-05,G-01,D-01..D-03"], ["K2:(Part 2 verdict: codebase conforms; no STRUCTURAL findings)"], "OPEN",
  ("NONE", "Nothing to do; named departures stand (04 B4 disposition 3).", 0, True), "modules/mass_battle star imports (N-10) and fieldwork.find (N-8) were considered and not raised.", scale=["engine"], layer="1")
rows[-1]["status"] = "OPEN"

R("C3 claims held: all 26 composition role targets resolve, every needed_by path exists, QUERY_ENTRIES/STEP_CALLS match, 427 of 429 backticked refs resolve", "HOLDS", "seams", None,
  ("RAN", ["p2_C3.md:C3-01,C3-02,C3-18,C3-20,C3-21,C3-22 (importlib+hasattr 26/26; `python tools/export_composition.py --check` -> OK 26 roles, wiring valid for 23 modules; tests/valoria/test_engine_does_not_import_systems.py 18 passed; loop/__init__ `queries/readers.py` the 2 misses)"], "0", None, True),
  ["p2_C3.md:C3-01,C3-02,C3-18,C3-20,C3-21,C3-22"], [], "OPEN", ("NONE", "Nothing to do.", 0, True), "fieldwork.find is held by registry.py:check_inquiry_modules rather than require_entries (C3-21).", scale=["engine"])
rows[-1]["status"] = "OPEN"

# ---------------- io_sites Part B flag decomposition ----------------
R("Part B flags: the 130 zero-reader sites are mostly name-census artefacts or carried, not 130 defects; their O8/V4 characterisation is incomplete", "HOLDS", "harness", None,
  ("FULL", ["io_sites.md:Part B zero-reader (130) by kind: K2e 35, K9s 34, K8f 27, K2x 7, K9f 4, K7 3, K9m 3, K4 3, K8j 3, K4d 2, K5 2, K8r 2, K1 1, K2p 1, K4c 1, K8y 1, K8p 1 (counted by script this session)", "io_sites.md:Part A3 (name-token census: a ZERO is a reliable lower bound for 'no reference by that name'; dynamic access, decorators and getattr are not resolved)"]),
  ["io_sites.md:PART B", "o8.md:F-08,F-09,G-03,G-04,F-10,C-05", "v4.md:O8 fold_* row", "p2_C1.md:C1-02"], ["O8:characterised K8f 26/27, K8r 2, K3 rows, K9s 1 (knots)", "V4:CONFIRMED fold_* 23 with no reader"], "OPEN",
  ("NONE", "Use rows HYGIENE-040..046 and 059..066 for the characterised groups; do not treat the 130 as a work list.", 0, True),
  "130 is a flag count (rows carrying the flag), not distinct defects; K2e/K2x/K9s/K4c are not characterised by O8 or V4.", scale=["engine"])
rows[-1]["status"] = "OPEN"

R("35 table-emitted event kinds (K2e, mostly refusal/failure outcomes) and 7 roster-only kinds (K2x) have no code or yaml reader", "DEAD", "governance",
  "engine/season/rosters.yaml",
  ("GREP", ["io_sites.md:Part B zero-reader K2e.* (found.failed, raze.failed, requisition.failed, revoke.bad_keeps, surrender.refused, carry.failed, challenge.refused, confer.no_basis, duty.already, duty.bad_binds, establish.no_rung, forge.failed, confession.partial, destroy.refused, survey.failed, thread_read.failed, ...)",
            "io_sites.md:Part B K2x.1,.2,.4,.5,.13,.17,.19 (act.ineligible, act.refused, coherence.changed, condition.attached, record.staged, standing.band_crossed, tenure.graded): roster-only, zero writer; 5 of 7 have no test reference either",
            "io_sites.md:Part A reading note (K2e zero-reader = no code/yaml names the kind; verb rows emit by table)"]),
  ["io_sites.md:PART B K2e/K2x"], [], "OPEN",
  ("NONE", "Needs a reader check before any cut: verb rows emit by table (so no code literal is expected), and generic WITNESS deposit reads every kind as a claim predicate. The 7 K2x kinds sit in fold_kinds/logged_kinds rosters with no emitter.", 0, False),
  "Uncharacterised by O8/V4. duty.already is the 101-times 'oblige formed while in force' item (k5.md:61) owned elsewhere.", nv=True, premise=["IO-PartB"])

R("34 oracle files under systems/ are flagged zero-reader (combat workbench 17, mass_battle sim 12, threadwork 3, knots, ms_track)", "HOLDS", "harness", None,
  ("GREP", ["io_sites.md:Part B K9s.* (core importers outside subsystem: [], harness: [], tools: [])", "CLAUDE.md 7 (the Python oracle is what the port validates against) and 3 (systems/<sub>/sim are oracle scripts)",
            "io_sites.md:K9s.26 knots.py (unplugged, HYGIENE-049), K9s.45 ms_track.py (HYGIENE-007), K9s.51/.53/.55 threadwork (B35 gives them readers; rendering.py is deleted by B35.05)"]),
  ["io_sites.md:K9s.*", "g6.md (rendering.py), g8.md:162"], [], "OPEN",
  ("NONE", "Not a work list: oracle/instrument files are reference by CLAUDE.md 7. Individual cuts need their own control (e.g. ms_track.py feeds an export).", 0, True),
  "Uncharacterised in bulk by O8/V4; the three characterised ones are cross-referenced.", nv=True, scale=["engine"])
rows[-1]["status"] = "OPEN"

R("Decorator- and getattr-registered functions show as zero-reader in name census (K7.24/.25/.53 providers, K4.74-76 contexts): not dead", "HOLDS", "seams", None,
  ("RAN", ["io_sites.md:K7.24,.25,.53 (decorator-registered provider-registered) and K4.74-76 (_crime_context, _duel_context, _defence_context: @_context registered)", "o8.md:R2 (provider calls ran: believed_estimate:personal_combat 12, contest:personal_combat 1; contest:mass_battle 0)",
           "p2_C1.md:C1-02 (the first scan wrongly listed the same names; excluded after opening them)", "p2_C2.md:C2-16, NULL probes.py (118 @probe ids)"], "0", 1, True),
  ["io_sites.md:Part B K7,K4", "p2_C1.md:C1-02", "p2_C2.md:NULL probes.py", "o8.md:R2"], [], "OPEN",
  ("NONE", "None. Name-census 'zero-reader' must exclude @effect_for/@provider/@_context/@probe registries and globals().get readers (epistemic _ch_*/_term_*).", 0, True),
  "Same blind spot as HYGIENE-004 (RETREAT_AT).", scale=["engine"])
rows[-1]["status"] = "OPEN"

R("Engine-params exports flagged zero-reader (sim_params.json, game_constants.json, season_registries.json) are tools-only or port-facing by design", "HOLDS", "seams", None,
  ("FULL", ["io_sites.md:K8j.5,.9,.10 (core+harness python refs 0; tools 1-5)", "o8.md:F-10 (10 of 12 exports have runtime readers; game_constants.json tools-only by design; season_registries.json port-facing GO-09; threadwork_params.json has no reader outside its exporter, B35 gives it one)"]),
  ["o8.md:F-10", "io_sites.md:K8j"], ["O8:WORKS"], "OPEN", ("NONE", "None; threadwork_params.json is carried by B35.", 0, True), "CLAUDE.md 5: exports sit behind exporters with a blocking --check.",
  carrier=["workplans/valoria_master_workplan_v13_part3.md (B35)"], scale=["engine"])
rows[-1]["status"] = "OPEN"

R("K9f/K9m: atom_max_width, body_overlap, units.standoff and orderofbattle.subformations are zero-reader mass-battle functions", "DEAD", "massbattle",
  "modules/mass_battle/geometry.py",
  ("GREP", ["io_sites.md:K9f.10-.14, K9m.38,.40,.43 (modules/mass_battle/geometry.py:219,339; hierarchy/units.py:120; orderofbattle.py:339)", "workplans/valoria_master_workplan_v12_part27_cont.md:37-48 (B19.73 cuts atom_max_width with COL_WIDTH, role_at_contact, CONTACT_REACH; p3a1 B19.73 HOLDS 'already a cut', about -20 lines)", "workplans: body_overlap and standoff 0 hits; subformations in v12_part33/part30/v13 (usage not opened)"]),
  ["io_sites.md:K9f"], [], "OPEN",
  ("CUT", "atom_max_width is carried by B19.73. body_overlap, units.standoff and subformations have no carrier and no reader; read them before cutting (modules/mass_battle is only 20 of 479 functions reached in one run, C2-16).", 20, False),
  "Uncharacterised by O8/V4 apart from the B19.73 overlap.", carrier=["workplans/valoria_master_workplan_v12_part27_cont.md:37 (B19.73 atom_max_width)"], nv=True)

R("Carrier-field and operand zero-reader/zero-writer flags (StateChange.spec/.field/.delta, Office.binds/.upkeep, operands actor/floor, prize 'a holding') are uncharacterised", "DEAD", "governance",
  "engine/season/state/carriers.py",
  ("GREP", ["io_sites.md:Part B K4c.17 (StateChange.spec zero reader, zero writer), K4c.15,.16,.133,.136, K4d.1,.8 (actor, floor), K2p.7 ('a holding' prize)", "engine/season/state/carriers.py:1229 Office.upkeep and :1212 Office.binds have 7 and 4 core reads and 0 writers (positional-ctor counting; base-class order not resolved, io_sites Part A3 Kind 4)",
           "engine/season/state/carriers.py:735-742 (reopened: Act.changes/.contests have default_factory defaults, so the 'zero writer' flag on K4c.64/.66/.68 is the dataclass default, not a missing writer)"]),
  ["io_sites.md:PART B zero-writer K4c; zero-reader K4c,K4d,K2p"], [], "OPEN",
  ("NONE", "Read each before any cut. Office.upkeep was kept by ruling ('Layer 1 has the field', carriers.py:1344-1346 precedent).", 0, False),
  "Part A3 admits positional-ctor counting does not resolve base-class order, so K4c zero-writer rows are upper-bound unreliable. No O8/V4 verdict.", nv=True, premise=["IO-PartB"])

R("Of 23 zero-writer sites, 8 write_matrix rows are mostly build-seated and WORK (O8 G-05/G-09); only Person.coherence and Rung.dates are defects", "HOLDS", "seams", None,
  ("FULL", ["io_sites.md:Part B zero-writer K3 (Act[].returned, Office.modifier, Person.coherence, Person.traits, Claim.confidence, Person.manner_offset, Proposition.*, Rung.dates)", "o8.md:G-05 (traits sigma.py:531/realm.py:1754; modifier sigma.py:348; manner_offset person_q; confidence computed at read sigma.py:1846; writers boot only realm.py:2084,2138), G-09 (Act[].returned documentary DEL row, driver.py:351-353), G-03, G-04", "o8.md:§0.1 pt 1 asymmetry sweep over 44 rows: no row with readers moved and writers not"]),
  ["io_sites.md:PART B zero-writer K3", "o8.md:G-03,G-04,G-05,G-09"], ["O8:WORKS (6 rows); DEAD G-03, G-04"], "OPEN",
  ("NONE", "None for the six WORKS rows; G-03 -> HYGIENE-045, G-04 -> HYGIENE-046.", 0, True), "The other 15 zero-writer sites are K2x (7, HYGIENE-059) and K4c (8, HYGIENE-064).", scale=["engine"])
rows[-1]["status"] = "OPEN"

R("The 59 ships-0/off flags are all Fixtures rows; O8 groups 45 into F-01..F-07 (SWITCHES owns them); V4 corrects the 'multiplied by 0' mechanism", "HOLDS", "chooser", FX,
  ("RAN", ["io_sites.md:Part B ships-0/off (59 K8f)", "o8.md:R1 + F-01..F-07 (45 of 59: 20 ARBITRARY decision dials, 7 one-way realm switches, 11 occasion dials, 1 verb-withholding list, 1 NPC-decider list, 1 draw-tie, 5 travel/notice)", "o8w/fx_reads.py (300 fixtures, 77 read 0 times in one season, 59 ship 0/False/None/off/()), v4w re-run identical lists (hash-seed 0)"], "0", 1, True),
  ["io_sites.md:PART B ships-0/off", "o8.md:R1,F-01..F-07", "v4.md:O8 first row,age/illness row"],
  ["V4:PARTIAL (counts CONFIRMED, mechanism WRONG for the heaviest three: fit_term, aim_term/goal_lean, risk_term return 0.0 before computing; stance_clamp is a boolean arm; nerve_gain read 0 times; 82,904 is candidate scorings)", "V4:CONFIRMED age_step/illness_rate/regrow_seasons ship 0"], "OPEN",
  ("NONE", "Findings belong to the SWITCHES digest; apply V4's wording: dials are read every candidate and contribute exactly nothing (early return at weight 0), not 'computed and multiplied by zero'. 14 of the 59 are in no O8 group (not characterised).", 0, True),
  "Recorded here as the flag-count reconciliation only.", nv=False, premise=["O8-F-01"])
rows[-1]["status"] = "OPEN"

with open(OUT, "w") as f:
    for r in rows:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")
print(len(rows))
