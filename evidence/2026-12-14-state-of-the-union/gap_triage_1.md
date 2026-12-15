# Gaps slice S1 (gaps_prepass.tsv lines 2..144, 143 rows H-01..H-154)

Method: every row read in the yaml (hole/default/site/cite); plan text opened for each named batch item; code claims checked by grep/open at the file:line given. Cite-only (not re-opened in the tree): H-59 H-61 H-91 H-110 H-114 H-116 H-117 H-118. `register --check` was run once (read-only) and its R2/CITATIONS/ARTIFACT 0 output is used where named. Plan hits for H-01/02/03/21 in v12_part32 are audit-local ids of `audits/22_HAPPENINGS.md`, not register rows (collision).

## 1. Counts: verdict x grade

| verdict | absent | assumption | measured | ruled | total |
|---|---|---|---|---|---|
| SETTLED | 0 | 12 | 32 | 35 | 79 |
| STALE-ROW | 0 | 5 | 6 | 1 | 12 |
| HOME | 6 | 5 | 4 | 1 | 16 |
| SUPERSEDED | 0 | 1 | 0 | 0 | 1 |
| IRRELEVANT | 0 | 1 | 0 | 1 | 2 |
| DIAL | 0 | 27 | 1 | 1 | 29 |
| ORPHAN | 2 | 0 | 2 | 0 | 4 |
| **total** | 8 | 51 | 45 | 39 | 143 |

## 2. Verdicts (id, verdict, reason, pointer)

```
id	verdict	reason	pointer
H-01	SETTLED	write_matrix.yaml carries social: on every row (44 rows now; cite says 40)	engine/season/write_matrix.yaml (grep: 44 social:)
H-02	SETTLED	closed by W3; verb_table has 72 verb rows, cite's 56 is stale	engine/season/verb_table.yaml; len(VERB_TABLE)=72
H-03	SETTLED	discharged by W5; make_chooser built	engine/season/decision/choose.py:1163
H-04	SETTLED	question sources folded to two; questions_for built	queries/world_q.py:6978; rosters.yaml:607
H-05	STALE-ROW	closed in code, but register --check R2 flags it (no site, 0 sweep pts); build_realm moved, 86 persons not 83	engine/season/boot/realm.py:1427; register --check R2
H-06	DIAL	condition_scale fixture, assumption, ships default; no B98 position	engine/season/data/fixtures.py:295
H-07	DIAL	wear table ships; B98.21/.23 read it, none re-sets it	workplans v12_part44.md:477; rosters.yaml wear_per_season
H-08	DIAL	band_floors table invented, ships default; no batch tunes it	rosters.yaml tables.band_floors; no plan hit
H-09	DIAL	ledger_cap 3200, view_k 12, confidence 100 ship as defaults	data/fixtures.py:314,317,328
H-10	DIAL	ceiling clause closed by B43.01; the 2/5/9 sweep half stays as filed	v13_part3.md:85; data/fixtures.py:303
H-11	DIAL	subsistence weights (grain 10, salt 5) ship; no B98 position names them	rosters.yaml subsistence_weight; no plan hit
H-12	SETTLED	World.write refuses an undeclared emission kind (D22)	state/world.py:1413,1630
H-20	SUPERSEDED:ED-IN-0261	13-axis roster replaced by 15 pursuits x 7 axes; its cited keys.py is retired	registers/editorial_ledger_in.jsonl:28; engine/substrate/keys.py absent
H-21	SETTLED	ruled: no pooled social quantity; treasury is matter at the rung/office	decision/options.py:1192 (treasury_of); H-95 default cites it
H-22	STALE-ROW	row lists Record.ttl, deleted at B11.17; stages/matured/forgery_quality exist	state/carriers.py:1096-1109; no ttl field
H-23	SETTLED	ruled: budget consumption is the whole pricing; nothing to build	decision/budget.py:18 (no other cost term)
H-24	SETTLED	both writers of (Person, exists) exist	loop/census.py:91; loop/matter.py:445
H-25	HOME:B11F2.05	termination bound declared as LOOP-row bounds, merged with H-106	v12_part32_cont.md:121-135
H-26	HOME:B36.01	draw is live; story-bar weather forcing arm still ARMS=("off",), B36.01 builds it	harness/storybar.py:105; v12_part39.md:94-97
H-27	STALE-ROW	site person.travel_legs absent; the field is Person.travel_leg	state/carriers.py:976
H-28	SETTLED	ruled by type: budget is a person-side query, no World	decision/budget.py:18
H-29	SETTLED	discharged by W5; standing_of built	decision/options.py:2007
H-30	HOME:B47.04	rival_precedence ships "draw"; B47.04 flips it to "hash"	data/fixtures.py:611; v13_part1.md:107-115
H-31	SETTLED	ruled; degree_from_net is the single ladder owner	engine/dice_engine/dice_engine.py:229
H-32	SETTLED	judging_set/sits_over built; corpus-seat scope_rung difference documented at the site	queries/world_q.py:1246; state/gate.py:1008-1020
H-33	SETTLED	five predicates by ruling; roster read at WITNESS	rosters.yaml:1455
H-34	SETTLED	closed as moot: Office.establishment deleted, establishment_of is a Query	queries/world_q.py:3958; state/carriers.py:1258
H-35	SETTLED	ruled: scene is the unit, budget 5	data/fixtures.py:303
H-36	SETTLED	closed B25.16; construe is receiver-side	loop/effects_information.py:1659
H-37	IRRELEVANT:declared out of scope	twelve named argument faults deferred to SC by #353:1941; no batch, nothing injected	grep workplans: no plan hit
H-38	DIAL	body banded on band_floors as budget penalty only; verb-gate arm unbuilt, unowned	decision/budget.py:65
H-39	IRRELEVANT:never built, no consumer	no construal_spread symbol; plan table says none until a consumer exists	workplans v12_part2_cont2.md:370; grep tree: none
H-40	SETTLED	decay clock retired at B09.01; read-time fade, rate 5	state/ledgers.py:16; data/fixtures.py:374
H-41	SETTLED	found, build, establish are verb rows	verb_table.yaml (verb rows found/build/establish)
H-42	SETTLED	utter row and effect exist	loop/effects_information.py:1586
H-43	SETTLED	one _mint_document for petition and dispensation	loop/effects_information.py:238
H-44	ORPHAN	nine dispensation term types enumerated nowhere; no batch; ladder step 5 (comply is emission-only)	verb_table.yaml:623,642-647; grep workplans: no hit
H-45	SETTLED	six investigation acts are verb rows	verb_table.yaml (examine..reconstruct)
H-46	SETTLED	closed by ED-IN-0261's frame, graded ruled	registers/editorial_ledger_in.jsonl:28
H-47	HOME:B35.10	Person.coherence writer not built; B35.10 adds seam/wrappers/threadwork.py	v12_part36_cont.md:5-30; seam/wrappers has no threadwork.py
H-48	SETTLED	never built; no disclosure column anywhere	grep write_matrix.yaml, verb_table.yaml: none; register --check no longer flags it
H-49	DIAL	hunger_loss/famine_loss ship at control; B98.31 flips them	v12_part44_cont.md:93-99; data/fixtures.py:734,741
H-50	SETTLED	Tenure.payload written by _grant_remit	state/world.py:1151
H-51	SETTLED	demanded_person is the producer	queries/world_q.py:1643
H-52	DIAL	remit:determine shipped; the 3-arm sweep sits in a _note nothing executes	verb_table.yaml:1662
H-53	DIAL	view_builder rule 'recent' ships as incumbent; no batch	rosters.yaml:906
H-54	DIAL	question_aggregation_rule 'first'; B43.04 only reads it	data/fixtures.py:597; v13_part3.md:55
H-55	SETTLED	measured and closed W6; fan_out_mode arm selectable	data/fixtures.py:425; epistemic.py:735
H-56	STALE-ROW	says "re-opens at B30"; no batch carries it; B47.01 corrects the text	v13_part1.md:53
H-57	SETTLED	_eff_forgive built; but the cited falsifier test_in12_forgive.py was deleted by #643	loop/effects_combat.py:1174; git log --diff-filter=D 70b3b617b
H-58	DIAL	default_return_kind salt ships; no batch	data/fixtures.py:677
H-59	SETTLED	superseded by H-57	cite: closed at B03.51
H-60	SETTLED	player space calls ask_budget exactly as the chooser does	decision/sheet.py:175-193
H-61	SETTLED	closed by ruling A-25 (module contract), graded ruled	cite: ED-IN-0284/0285
H-62	HOME:B35.10	same writer closes it; register ARTIFACT 0 unmet on H-62 today	v12_part36_cont.md:29; register --check
H-63	SETTLED	one effect per verb in EFFECTS, owned by the resolver	loop/effects_shared.py:40
H-64	SETTLED	fight is a verb row	verb_table.yaml (verb fight)
H-65	STALE-ROW	remainder names construe/evade/defy; tree: those typed, untyped are confer/dispatch/establish/forgive/revoke	verb_table.yaml:623-647; loop/predicates.py:119,361,658,730
H-66	DIAL	alignment cells invented; B45.01 owns the drafted cells	v13_part5.md:23; v14.md V13 §3.1 table
H-70	DIAL	budget_leg_penalty 1 ships; office bonus already deleted by B43.01	data/fixtures.py:646; decision/budget.py:18
H-71	SETTLED	arm 2 taken: the grant rides the Tenure	state/world.py:1151
H-72	SETTLED	requires_typed evaluate over LedgerReader	data/requires.py:700; queries/person_q.py:1878
H-73	SETTLED	urgency/benefits_me deleted at REM-44	grep decision/: none
H-74	SETTLED	barrier-closed minter built; site shape.View is now state/carriers.py:471	decision/choose.py:1163
H-75	HOME:B26.10	destroy_record eligibility becomes own + Damning class, mooting the hold placeholders	v12_part33_cont.md:641-650
H-76	DIAL	interactions_per_scene 3, swept, ships default	data/fixtures.py:604
H-77	DIAL	extended_scene_cost 2, swept, ships default	data/fixtures.py:612
H-78	DIAL	scene_packing_rule greedy ships as incumbent	data/fixtures.py:613
H-124	DIAL	scenes_per_lap 1 ships; B47.01 fixes the stale scenes_per_round recipe	data/fixtures.py:631; v13_part1.md:51
H-125	DIAL	body_step 10 shipped as delegated pick (REM-52)	data/fixtures.py:720
H-126	DIAL	pool_default 2 ships	data/fixtures.py:451
H-128	DIAL	scar_excludes_actor False ships; swept 2 points (R2 flags)	data/fixtures.py:994; register --check R2
H-146	DIAL	refusal_axis None ships; B98.88 flips it	v12_part44_cont2.md:287-292; data/fixtures.py:1034
H-79	DIAL	claim_subject_rule 'both' ships, swept	data/fixtures.py:632
H-80	HOME:B28.33	B28.33 records the CR-61 closure against H-80; stages default 3 stays a dial	v12_part35_cont.md:310; data/fixtures.py:644
H-81	SETTLED	ruled number 2, located	data/fixtures.py:455
H-82	SETTLED	append enforces causes integrity; probe A28	harness/probes.py:2393
H-83	SETTLED	stratum_of reads the verb row	loop/resolve.py:1992
H-84	SETTLED	give row and effect exist	loop/effects_information.py:1246
H-85	HOME:B35.08	B35.08 builds the knowledge-kind reader and narrows this row	v12_part36.md:276-301
H-86	SETTLED	ttl field and exemption deleted B11.17; D22 applies to every MATTER row	state/world.py:1413; no ttl in carriers.py
H-87	HOME:B30.02	one depth cap; B30.02 nests under it and the sweep returns with it; R2 flags 0 sweep pts	v12_part37_cont.md:87-96; data/fixtures.py:430
H-88	SETTLED	seam dispatches by manifest row	seam/contest.py:65,258
H-89	SETTLED	scale: column cut at B21.84; loader rejects the key	verb_table.yaml:46-49
H-90	HOME:B47.02	CR-38 Parliament build STOPPED (held row 79); build unowned, Jordan-held	v13_part1.md:76; proposals/v12_B21c_court_parliament_bench.md
H-91	SETTLED	purview asked of the exercised seat (ED-IN-0256 (4))	cite: U5d_FA §7; loop/predicates.py (not re-opened)
H-92	ORPHAN	landholder-as-witness half; no open batch; ladder step 5 (restrict _ch_document_key)	epistemic.py:435; v13_part3.md:84
H-93	DIAL	site_yield table invented; B98.22 BLOCKED on a carrier	rosters.yaml:5291; v12_part44.md B98.22
H-94	SETTLED	operands derived person-side; closed W-C	decision/options.py:1521-1700
H-95	SETTLED	faction refused by ruling; corpus overlays RESCALES built	harness/corpus_run.py:68
H-96	HOME:B99	RANKING DISCRIMINATION line is read at B99 R-06.a	v12_part44_cont3.md:113
H-97	DIAL	party_end `end` field is an assumption; carried_wound_model switch exists	seam/wrappers/combat.py:155; data/fixtures.py (carried_wound_model)
H-98	SETTLED	combat bands are data; combat_degree built	seam/ladder.py:144; rosters.yaml:1014
H-123	SETTLED	harm read from the engine's result per Jordan 2026-09-04	data/fixtures.py:873
H-102	HOME:B11F2.05	C-98 declares the loop rows, corrects H-102's default	v12_part32_cont.md:119-135
H-103	HOME:B11F2.05	retired row; B11F2.05 maps DECLARED_CYCLES against it	v12_part32_cont.md:133; state/ledgers.py:16
H-104	SETTLED	eviction is a while-loop at the cap	loop/witness.py:820-823
H-105	HOME:B12c	work's labour arm stages nothing; B12c gate requires work BUILT OUT; register ARTIFACT 0 unmet	v12_part28.md:22-25
H-106	HOME:B11F2.05	merged with H-25 at B11F2.05	v12_part32_cont.md:60,121
H-107	STALE-ROW	says Event.subject exists; Event has no subject field	state/carriers.py:258-259
H-108	SETTLED	regency/governors closed B21b.25; puppet-duke test exists	tests/test_in48_delegation.py:242
H-109	STALE-ROW	is_title branch removed at 13d-i	loop/predicates.py:667
H-110	SETTLED	dissolved by ruling: the band_crossed question is gone	cite: IN-43
H-111	DIAL	finding_none_deposit 'actor' ships (B11.12); B98.05 is a pointer; R2 flags 2 pts	data/fixtures.py:1561; v12_part44.md:288
H-112	SETTLED	buffer filled at MATTER only, so claim.deposited never re-fans	state/world.py:1780,1795
H-129	SETTLED	both halves fixed (written=True, REM-52)	state/world.py:1819
H-130	SETTLED	ACCEPTED NOT BUILT, the V13-4 model row	v14.md:557
H-131	SETTLED	window closes in a finally (cite line drifted :1531 to :1807)	state/world.py:1807
H-132	STALE-ROW	reduction is refused as revocation; B47.01 appends CLOSED	loop/predicates.py:252,472 (plan's 496-506 drifted); v13_part1.md:47
H-133	SETTLED	test pins the same-holders read	tests/test_g3_not_yours.py:304
H-134	SETTLED	landed H-207c3; VIA operand per seat	decision/options.py:657-661
H-135	SETTLED	live instance closed B09.21; remaining bound is stated in World.write's docstring	state/world.py:1458
H-136	ORPHAN	`to` still defaults to the giver's own hearth; refused cleanly; no carrier; ladder step 5	decision/options.py:1674; register --check flags a quote FABRICATED
H-137	SETTLED	test pins the refusal	tests/test_gate_observation.py:35
H-138	SETTLED	self-transfer/no-op declined at the effect	loop/effects_economy.py:279-306
H-139	SETTLED	ACCEPTED NOT BUILT, V13-4 model row	v14.md:557
H-140	STALE-ROW	move to own location returns NO_CHANGE; B47.01 appends CLOSED	loop/effects_migration.py:64-71; v13_part1.md:48
H-141	SETTLED	mixed earns Change refused in Change.__post_init__	state/gate.py:2141-2147
H-142	SETTLED	closed B21b.22 by ladder step 4	state/gate.py:419-422,456
H-143	SETTLED	NotYours caught in _fold; test	loop/resolve.py:865; tests/test_fold_gate_refusal.py:44
H-144	SETTLED	closed U5d_FA §7 (CR-25 b)	loop/predicates.py:405-408
H-145	SETTLED	EventLog.append refuses a bare StateChange	state/log.py:71,77
H-99	SETTLED	Office carries body and faction	state/carriers.py:1278,1311
H-100	SETTLED	revocation disposal table built (IN-31)	state/gate.py:695
H-101	ORPHAN	oblige reading built (B43.05); Grand Master/Cardinal canon placement is Jordan's content; survives ladder	cite tail; offices.yaml
H-116	SETTLED	measured, closed by W-A/W-B at B11.07	cite
H-113	SETTLED	_fold reads emits_at(degree)	loop/resolve.py:897
H-114	SETTLED	_eff_kill reads harm off the scene	cite: W-E (not re-opened)
H-115	SETTLED	test pins Unspecified over SystemExit	tests/test_season_shape.py:487
H-117	SETTLED	measurement record; nothing owed	cite
H-118	SETTLED	content_hash closed by W-0	cite (not re-opened)
H-119	STALE-ROW	seam returns no winner; B47.01 appends CLOSED; register --check calls the config.py quote FABRICATED	seam/wrappers/combat.py:9; v13_part1.md:50
H-120	SETTLED	every prize key is a contests: cell	rosters.yaml:2180
H-121	DIAL	default_store_kind grain ships	data/fixtures.py:664
H-122	DIAL	observation_deposit_mode actor, chosen by measurement	data/fixtures.py:638
H-147	SETTLED	field_degree_bands roster built	rosters.yaml:1294
H-148	HOME:B23.18	B23.18/B32.33 write field_grudge_weight, "H-148 owns the weight"; model ships scaled_by_degree	v12_part37.md:353; data/fixtures.py:916
H-149	SETTLED	closed roster [settlement, territory]	rosters.yaml:1392
H-150	DIAL	garrison unit assumed; fortification_of shipped at 20-iv	queries/world_q.py:3167
H-151	SETTLED	same-faction target resolves Unopposed (IN-13)	loop/sides.py:89,167
H-152	SETTLED	march total arm names deaths	state/gate.py:2163
H-153	STALE-ROW	fixture deleted at B27.25 yet grade stays assumption; R2 flags 2 pts	grep fixtures/rosters: none; register --check R2
H-154	STALE-ROW	same as H-153: both fixtures deleted, R2 flags 2 pts	grep fixtures/rosters: none; register --check R2
```

## 3. Patterns, orphans, register-vs-tree contradictions

**Patterns.**
1. Plan homes cluster on four open batches: B11F2.05 (H-25, 102, 103, 106 loop rows), B35.08/.10 (H-47, 62, 85 coherence writer and knowledge-kind gate), B47.01/.04 (H-56, 119, 132, 140 stale text; H-30 value flip), B36.01 (H-26 forcing arm). Sixteen HOME rows in all.
2. 29 DIAL rows are registered assumption fixtures that ship at a default (scene bounds H-76/77/78/124, body_step, pool_default, packing, view K); only H-49 (B98.31), H-146 (B98.88), H-111 (B98.05) and H-66 (B45.01) have a flip position. The rest have none and need none: the register's own sweep is their mechanism.
3. 12 STALE-ROW: rows closed in code but still graded assumption or naming deleted symbols (H-05, 153, 154 trip R2; H-107, 109, 22, 27, 65 name removed fields or branches).

**Orphans that matter.** H-92 (landholder witnesses every change to his rung; ladder step 5). H-136 (`to` still binds to giver's hearth, 628 of 900 transfers per its cite; refused cleanly, no carrier, V13-4 breach). H-44 (nine dispensation term types; ladder step 5). H-101 survives the ladder (canon placement is Jordan's content).

**Register contradicts tree.** H-107: Event has no subject field (carriers.py:258). H-109: is_title branch gone (predicates.py:667). H-57: its falsifier test_in12_forgive.py was deleted by #643, so the row cites a test that does not exist. H-02 cites 56 verbs, tree 72; H-01 40 rows, tree 44; H-05 83 persons, tree 86; H-132/131 line cites drifted. register --check also flags H-119 and H-136 quotes as FABRICATED and H-25/26/28/70 line numbers wrong.
