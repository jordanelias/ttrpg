import re,collections
exec(open('claims.py').read())
def base(r): return r.split(' ')[0].split('(')[0].strip()
OUT='/tmp/claude-0/s/289966943522/scratchpad/verify/'
# tsv
with open(OUT+'V07.tsv','w') as f:
    f.write('claim_id\tsource_rows\tresult\tcurrent_value\tran_or_read\tevidence_command_or_file_line\tnote\n')
    for c in C:
        cid,rows,claim,method,res,cur,rr,ev,note=c
        t=lambda s:s.replace('\t',' ').replace('\n',' ')
        f.write('\t'.join(map(t,[cid,rows,res,cur,rr,ev,note]))+'\n')
cnt=collections.Counter()
for c in C:
    r=c[4]
    k=('WRONG' if r.startswith('WRONG') else 'CHANGED' if r.startswith('CHANGED') else 'NOT REPRODUCED' if r.startswith('NOT') else 'UNVERIFIABLE' if r.startswith('UNVER') else 'CONFIRMED')
    cnt[k]+=1
print(cnt,len(C))
md=[]
md.append('# V07 verification of S-R05 (verbs built out and threadwork) and the section 2 verb ledger of workplan v15\n')
md.append('Tree: /home/user/ttrpg at e6d56c4 (main e041d6b + commit e6d56c4). Read-only. PYTHONHASHSEED=0. Baselines used: HEAD `scratchpad/baseline_main/aperture_2seasons_seeds012.txt` (seeds 0, 1, 2 complete; per-verb tables IDENTICAL to a5271c2 at all three seeds) and `aperture_4seasons_seeds012.txt` (only seed 0 complete when I wrote: identical to a5271c2 at seed 0); the a5271c2 baselines (`evidence/2026-12-15-v15-integration/baseline_a5271c2/`, seeds 0-2 at 2 and 4 seasons) were READ for the rest. I started no realm run.\n')
md.append('## Verdict\n')
md.append(f"{len(C)} claims checked: **CONFIRMED {cnt['CONFIRMED']}** (including claims with a stated correction and 2 added new facts, C11 and C45), **CHANGED {cnt['CHANGED']}**, **WRONG {cnt['WRONG']}**, **NOT REPRODUCED {cnt['NOT REPRODUCED']}**, **UNVERIFIABLE {cnt['UNVERIFIABLE']}**. S-R05 is accurate on its table, ledger, counts, deletion-target existence and plan-internal collisions. The corrections the plan must carry are in the last section: the 'offered to nobody' count is 18 not 17; `thread_read` is attempted at seed 2 and at every seed at 4 seasons (so 'never chosen' is a seeds-0-and-1, 2-season statement); one cited line is off (`Act.changes` read is resolve.py:931); the roster row moved to rosters.yaml:5250 (PR #682); and S-R05.03's `engine/reference/degree-sweep/` target re-raises a cut the v13 review marked KILLED. Threadwork rows are Jordan-held; their facts check out and are flagged below. PR #682 moved no number the report counts.\n")
md.append('## Claims\n')
md.append('| claim_id | source rows | claim | method | result | current value | ran/read | evidence |')
md.append('|---|---|---|---|---|---|---|---|')
for c in C:
    cid,rows,claim,method,res,cur,rr,ev,note=c
    e=lambda s:s.replace('|','\\|').replace('\n',' ')
    md.append('| '+' | '.join(map(e,[cid,rows,claim,method,res,cur+(' [NOTE: '+note+']' if note else ''),rr,ev]))+' |')

md.append('\n## S-R05.03 targets: each exists; call sites and anchors (RAN: git grep -n -w per name, tests and docs separated)\n')
md.append('| # | target | where it is now | non-test callers | test, doc or register anchors |')
md.append('|---|---|---|---|---|')
T=[
('stubwire.py','engine/substrate/stubwire.py','none (tools/m1_acceptance.py:88 imports it for the stub row)','tests/valoria/test_stubwire.py; test_m1_acceptance_probe.py:44 asserts `m1._stubwire is not None`; REPO-ROOT conftest.py:100; skills/valoria-vector-audit/scripts/structure_audit.py:201; tools/build_engine_atlas.py:185 (doc); engine/substrate/__init__.py:6'),
('WEIGHT_CLASSES','modules/mass_battle/equipment/weapons.py:25','none','none'),
('agg_power','modules/mass_battle/hierarchy/units.py:2716','none','none'),
('agg_dr','modules/mass_battle/hierarchy/units.py:2719','none','none'),
('_cell_radius','modules/mass_battle/core/contact.py:691','none (units.py:107 is a comment that names it)','none'),
('_composed_terms','engine/season/seam/wrappers/sigma.py:1454','none','2 tests: test_fa_eligibility.py:80, test_u1_two_inputs.py:232'),
('answers_first','engine/season/queries/world_q.py:622','none (hearing_terms/_first_heard at :668,:630 are the live reader)','docs: seam/contest.py:194, sigma.py:1774,2208, inputs.py:614; hole_register.yaml:8837 (owner text)'),
('cited_kinds','world_q.py:656','none (_kinds_cited via hearing_terms)','docs: sigma.py:486,1774,1971,2209; seam/contest.py:194'),
('ending_verdicts','world_q.py:1005','none','tests: test_sc01_the_bar.py:103, test_sc_proceeding_host.py:851,1033; rosters.yaml:1097 prose; season_registries.json:3042 (generated prose)'),
('adjournments','world_q.py:1038','none','tests: test_sc_hearing_sitting.py:555-571; inputs.py:475 comment'),
('commitment_kept','world_q.py:4215','none','tests: test_wants_end.py:100,108'),
('sittings_failed','world_q.py:4760','none (queries/clock.py::sittings_failed_of is the live twin, called by person_q and harness/clocks.py)','tests: test_cr89_clocks.py:121-131; hole_register.yaml:8996 `site:` text; harness/clocks.py:10, queries/clock.py:16 docs; TRACE.query name'),
('room_as_held','queries/person_q.py:1019','none','tests: test_voices.py:183-188; harness/chronicle.py:291,300 docs'),
('witness_regard','harness/chronicle.py:296','none','tests: test_voices.py:181'),
('removal_arm','harness/storybar.py:649','none (the `--remove` CLI runs _removal_run / removal_report)','tests: test_storybar.py:303,304,328; storybar.py:18,442 docs'),
('effective_ob','engine/dice_engine/sigma_leverage.py:185','none','engine/tests/test_sigma_leverage_parity.py:413-417; sigma_leverage.py:41,51 docs; rosters.yaml:2229 prose'),
('BandExtension','engine/dice_engine/dice_engine.py:90','is the `extension=` parameter type of degree_from_net (dice_engine.py:230,304), default None, never passed by a game caller','tests: test_band_extension_seam.py, test_degree_ladder_single_owner.py:126,134,153, test_dice_engine_properties.py:158,165, engine/tests/test_sigma_leverage_parity.py:50,65,96; sigma_leverage.py:417; references/what_valoria_is_and_what_runs.md:90'),
('the two report functions','tenure_kinds_without_an_opener data/verbs.py:1669; rows_without_a_producer :3341; assume_partition_row data/matrix.py:222 (three have no caller; arrangements_without_a_disposal_opener, skills_without_a_verb, matrix_rows_without_a_field have test callers)','none','doc/comment refs only: rosters.yaml:119, effects_information.py:1774, hole_register.yaml:726, harness/report.py:287-293 (prints a "kept live" line for assume_partition_row)'),
('harness/obligee_report.py','engine/season/harness/obligee_report.py','none; no importer; `python -m` entry only; no test file in git ls-files','plan write set line 139; registers/handoffs/HANDOFF_IN.md:19 mentions it'),
('engine/reference/degree-sweep/','4 files (arm9_forking, arm9_subj, sweep_core, __init__), 1305 lines','none in engine/ or modules/','hole_register.yaml:2112,2277 `site:` and 629,2282,2312,2624 prose; DEGREE_SWEEP_DIR files.py:131 (no reader; D2 deletes it with the dir); 19 files in proposals/2026-09-04-degree-sweep import sweep_core/arm9_* (wd_acceptance.py:93 sys.path insert); v13 review marked the cut KILLED (dg_hygiene_gen.py:80-90)'),
('tools/definitions_store.py','tools/definitions_store.py','none (CLI)','tests/valoria/conftest.py:103,115; tests/valoria/test_engine_params_bridge.py:87'),
('conftest._build_the_layer','tests/valoria/conftest.py:107','called at :148,:160 by the `generated_layer` fixture; conftest.py:98 says no test requests the fixture now','.github/workflows/valoria-ci.yml:183 and .gitignore name the fixture; it runs build_engine_atlas.py and build_identifier_census.py (registry row references/ci_checks_registry.yaml:384, ci_job "")'),
]
for i,t in enumerate(T,1): md.append(f'| {i} | `{t[0]}` | {t[1]} | {t[2]} | {t[3]} |')
md.append('\nAll the named targets exist and none has a GAME caller. 12 of the 22 rows have a test anchor (stubwire, _composed_terms, ending_verdicts, adjournments, commitment_kept, sittings_failed, room_as_held, witness_regard, removal_arm, effective_ob, BandExtension, definitions_store); degree-sweep, sittings_failed and answers_first also have hole-register text, and `register --check` does not test that a `site:` path exists (register.py:210-221 tests non-empty only). `foreign_kinds` is correctly excluded: no caller, kept by plan line 312 (B36.17).\n')

md.append('\n## Extra duty: the section 2 verb ledger re-derived, by seed\n')
md.append('Names and counts (C01-C04): 72 rows; section 2 = LIVE 29 + table 43 = 72, no overlap, none missing; all 43 "today" cells equal the seed-0 two-season reading, on a5271c2 and on HEAD. PR #682 renamed `kill.refused` to `fight.refused` (verb_table.yaml fight row `emits_on_refusal`); `git grep kill.refused` over engine, modules, tools, tests, references is empty, and the never-emitted list now names `fight.refused`; no per-verb figure moved.\n')
md.append('Reading key: formed / offered / attempted / executed, 2 seasons, seeds 0 ; 1 ; 2 (HEAD baseline = a5271c2 baseline, row for row). Rows whose state class differs by seed (20 at 2 seasons):\n')
md.append('| row | in section 2 as | seed 0 ; 1 ; 2 (f/o/a/e) | state by seed |')
md.append('|---|---|---|---|')

import json
j=json.load(open('ledger.json'))
live=set(j['live'])-{'evade','defy'}|{'evade / defy'}
def cls(v):
    if v['formed']==0: return 'unformed'
    if v['offered']==0: return 'not offered'
    if v['att']==0: return 'offered, never attempted'
    if v['ex']==0: return 'attempted, 0 executed'
    return 'executed'
def table(f,title):
    o=json.load(open(f+'.json')); S=list(o); rows=[]
    for n in j['names']:
        cs=[cls(o[s][n]) for s in S]
        if len(set(cs))>1: rows.append('| `%s` | %s | %s | %s |'%(n,'LIVE' if n in live else 'table',' ; '.join('%d/%d/%d/%d'%(o[s][n]['formed'],o[s][n]['offered'],o[s][n]['att'],o[s][n]['ex']) for s in S),' ; '.join(cs)))
    return rows
md.extend(table('new2',''))
md.append('\nPer-seed totals (2 seasons, HEAD = a5271c2): executed 29 / 28 / 29; never attempted 36 / 36 / 36; formed for nobody 17 / 19 / 20; offered to nobody (formed 0 plus knot) 18 / 20 / 21; built out 20 / 18 / 23; null scenes 0 / 0 / 0. LIVE rows reading 0 executed: seed 0 none; seed 1 commit convene march surveil train; seed 2 move petition convene surveil. Non-LIVE rows executed: seed 0 none; seed 1 give research restore tie; seed 2 migrate restore research thread_read.\n')
md.append('4 seasons (a5271c2 baseline READ; HEAD seed 0 identical, seeds 1 and 2 not yet written when I finished), rows whose class differs by seed (14):\n')
md.append('| row | in section 2 as | seed 0 ; 1 ; 2 (f/o/a/e) | state by seed |')
md.append('|---|---|---|---|')
md.extend(table('old4',''))
md.append('\nPer-seed totals (4 seasons): executed 32 / 29 / 31; built out 23 / 19 / 24. The close bar applied (non-LIVE row executed at 0 in at least 2 of 3 seeds is deleted): 40 of the 43 are deleted (kept: restore, research, tie); at 2 seasons 41 (kept: restore, research). LIVE rows reading 0 in 2 of 3 seeds at 4 seasons: convene [3,0,0], surveil [3,0,0]; commit [20,0,8] and train [1,0,4] read 0 at seed 1.\n')
md.append('\n## Threadwork rows (HELD by Jordan\'s ruling: facts verified, rows flagged, nothing proposed)\n')
md.append('| flagged row | fact checked | result |')
md.append('|---|---|---|')
md.append('| R-S-R05-7, -8, -9, -10 (thread_read, B35.07/.10-.19, falsifier) | Person.coherence absent; coherence.changed has no emitter (C18-C20); thread_read gate and execution (C23); no v15 position names a chooser for it (C24); B35.07 ENTRY CHECK conditional (C25); B35.17 writes coherence at every band (C26) | CONFIRMED. One FALSE generalisation: thread_read is attempted at seed 2 (2 seasons) and at all three seeds at 4 seasons (C22). HELD |')
md.append('| R-S-R05-12 (S-R05.05 vs B35.09/.24/.28/.30) | squash commit, the B25 split in DEPENDS, B35.28 HELD and "on tie\'s shape" (C28, C29) | CONFIRMED with correction (B35.24/.28 depend through .09/.30). tie executes at 2 of 3 seeds at 4 seasons (C30). HELD |')
md.append('| R-S-R05-13 (S-R05.01 vs B35.02, confidence.broken) | B35.02 text, resolve.py:561,963, plan line 455 (C27) | CONFIRMED. HELD |')
md.append('| R-S-R05-14 (legibility_curve "drafted") | plan 463, 625; B98.64; B35.25 (C31) | CONFIRMED. HELD |')
md.append('| R-S-R05-23 (idle positions) | a judgement about reach, not a fact | not checked |')
md.append('\n## Corrections the plan must carry\n')
for i,t in enumerate([
 "Say 18, not 17, for rows offered to nobody at seed 0 (17 unformed plus `knot`); it is 20 and 21 at seeds 1 and 2. (C08)",
 "Do not write that `thread_read` is never chosen. At 2 seasons it is attempted 0 at seeds 0 and 1 but 2 attempted / 2 executed at seed 2; at 4 seasons (a5271c2 reading) it is attempted 3 / 1 / 4 and executed 0 / 0 / 3. The \"no position owns a chooser\" finding is a statement about plan text and stands (C22, C24). [thread row: held]",
 "The section 2 ledger is a seed-0 snapshot and the three-seed picture is now available: 13 rows change executed-or-not across seeds at 2 seasons, 8 at 4 seasons. Quote the per-seed table above when the closer's bar is written. Applied literally at 4 seasons the bar deletes 40 of 43 non-LIVE rows and keeps restore, research and tie, and it leaves convene and surveil (LIVE) reading 0 in 2 of 3 seeds. (C11, C12, C46)",
 "Cite `Act.changes`'s reader as `loop/resolve.py:931` (the report says :925, wrong at a5271c2 too) and `loop/effects_economy.py:91`. Architecture 04 B.9's Act line (04_CODE_ARCHITECTURE.md:426) lists none of changes, contests, stratum, reads, so the card's \"only if 04 B.9 does not list them\" is met for all, yet Act.changes has two readers. (C35)",
 "Cite the roster gain row by content, not by line: it is `rosters.yaml:5250`, not 5244 (PR #682 shifted it). The stubwire regex is in the REPO-ROOT `conftest.py:100`. (C34, C43)",
 "S-R05.03: `engine/reference/degree-sweep/` was ruled KEPT/KILLED at the v13 review with \"Do not re-raise the ~1305-line cut\" (evidence/2026-12-06-v13-review/dg_hygiene_gen.py:80-90) and 19 proposals scripts import it. D2 (2026-12-14) postdates it; the plan must say the later ruling governs, or hold the target. Also add the register anchors (hole_register.yaml:8996 sittings_failed, :8837 answers_first) and the three no-caller report functions by name; D2's \"2 no-ref / 4 test-only\" reads 3 / 3 by grep. (C41, C43, C45)",
 "Link 7: a `scale:` key on a verb row is refused by the loader by Layer-1 design (data/verbs.py:971-973; 04:191,:502). \"No code reads a verb's scale\" is true but no position may fix it by adding the column; a scale is the scope of the seat exercised (`Act.via`). (C16)",
 "R-05.a (`corpus_run --seasons 2`, \"WHERE THE 72 GO\") is still unread on every tree; the HEAD 4-season baseline had only seed 0 when I finished. (C48, C49)",
],1): md.append(f'{i}. {t}')

open(OUT+'V07.md','w').write('\n'.join(md)+'\n')
