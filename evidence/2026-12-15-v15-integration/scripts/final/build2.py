"""Second Fable: assemble the five parts. Output dir from V16OUT (default: scratch)."""
import os, sys, re, json
from gen_g import *
from f2sec4 import sec4, price_para, PRICE, NTRK as _N
from f2sec3 import sec3
import f2audit
OUT = os.environ.get('V16OUT', '/tmp/claude-0/s/289966943522/scratchpad/fable2/out/')
os.makedirs(OUT, exist_ok=True)
NAME = '2026-12-15-workplan-v16-definitive'
def edit(text, pairs, where):
    for old, new in pairs:
        n = text.count(old)
        assert n == 1, (where, n, old[:90])
        text = text.replace(old, new)
    return text
# ---------------- §11
def sec11():
    t = open('txt/jordan.md').read()
    t = edit(t, [
     ('**Design calls held from v14 §8.6, unchanged**',
      '**Answered on 2026-12-15 on the first draft of this plan (relayed) and applied:**\n'
      '- **Tests run by lane.** His question on the trunk close ("why are we testing so much, and aren\'t we testing in lane based suites now?") is answered by CLAUDE.md §0.4\'s ruling: every close in this plan runs the lanes its diff reaches (`tools/tests_for_diff.py`), and the trunk\'s deliverable is a named list of reds, not a green suite (§1.2 pt 3, pt 12; §4.2).\n'
      '- **CI is advisory until the tracks are built:** *"CI seems largely superfluous until we have a built out plan."* Applied as a posture, with no workflow edited (§1.4.7); what it costs and when CI is read again is C14.\n'
      '- **Maximal parallelism:** *"plan needs to maximize parallelization."* Applied as the test of §1.4.2: three things may order two PRs; every other serial rule was deleted or is kept in §3.7 with its evidence. What it costs is C4.\n'
      '- **The code audit is folded:** *"Final Fable to fold in PR#692 into workplan."* §14; two rows, 24 conditions, 33 deletions, the rest listed and not scheduled.\n\n'
      '**Design calls held from v14 §8.6, unchanged**'),
     ('- B98.08 row 9 (pending C6).',
      '- B98.08 row 9 (pending C6);\n'
      '- **B41.13 freezes the contract half only** (`ED-GO-0010`; `godot_decision.md` §7 steps 6 and 9): its carried line reads "B41.02 to B41.12", three of which sit at THE COUNT. Read the other way, the freeze and the Godot seat (GO.08) both move behind THE COUNT;\n'
      '- **two deletions the audit confirms and a ruling or a Layer-1 file stands against:** `BandExtension` (a seam `ED-SC-0032` ruled, 2026-08-15; v15\'s adoption lists it for deletion) and `person_q.entrenchment` (named by `architecture/holonic_ARCHITECTURE.md`). Both stay on S-R05\'s lists; say if either is kept;\n'
      '- `tests/sim/v32-combat-balance/` is kept (a test enrols five of its files as frozen parity oracles), on the degree-sweep precedent; the audit found no importer for the others (AUD-L15a-10);\n'
      '- B98.15 (danger enters the choice) and B98.54 (fatigue carried into a second field) are deferred: each waits on code no row builds (§9). R-02\'s outcome no longer says danger.'),
     ('S-R05.01\'s deletion of `confidence.broken` (with `telling_privacy`) collides with B35 if threadwork is revived;', '`telling_privacy` and `confidence.broken` were moved out of S-R05.01 to the closing group and are deleted only on a "delete" here, since B35 builds on them;'),
     ('- **C4. How many sessions at once.** §3.4 recommends twelve live to begin and all twenty non-trunk tracks once the trunk has closed (v15 assumed nine). Nothing in the graph caps it; the cost is merges on hot files and the coordinator\'s attention. Recommend: confirm, with the coordinator free to run fewer.',
      f'- **C4. How many sessions at once, and what maximal parallelism costs.** §3.4 recommends all {_N} tracks live from day one (v15 assumed nine; the first draft twelve rising to twenty). Nothing in the graph caps it: no PR waits on a slot. The costs (§3.12): more merge-conflict surface on `data/fixtures.py`, `rosters.yaml` and `queries/world_q.py`; more sessions to pay for and for one coordinator to follow; and, with lanes run by diff and no serial re-read, a cross-lane regression is seen at the next close that reaches the lane, or at THE COUNT, not at the merge. Recommend: confirm {_N}, with the coordinator free to run fewer (longest sessions first); accept the later detection, since each close reads its union and THE COUNT reads everything.'),
    ], '§11')
    # new rulings appended after C12
    i = t.index('**Decide or confirm (carried from v15):**')
    pp = price_para()
    new = ('- **C13. The nine-row re-read at every close (your "YES" of 2026-12-14 to amended A-114).** It is carried as ruled (§1.3) and run as cheaply as the words allow: each distinct command once, concurrently, one reading shared by closes at the same sha. Its price, measured: ' + pp + ' **Recommend:** at a slice close, re-run only the conjuncts of the closer\'s own row and of any row whose feeding tracks\' write sets the slice\'s union diff touches; run all nine rows once, at THE COUNT. The cost of the change: a regression in a row the diff does not reach is seen at THE COUNT and not at the next close. Until you rule, every close runs all nine.\n'
           '- **C14. CI\'s place until the tracks are built.** Your note is applied as a posture (§1.4.7): CI advisory; no track, close or merge waits on it; a red that is red on the base is named once and not chased; no workflow edited, no job disabled. Four CI-only items are deferred to THE COUNT with their trigger (the report-only `shipped_pin` job; the `export_mb_contact.py --check` CI line; re-selecting `shipped_pin`; five audit findings that need a workflow line changed). **What it costs:** CI is the only tier that runs the whole suite on every change, so a regression outside the lanes a diff reaches goes unseen until a close that reaches it, or THE COUNT. **Recommend:** confirm the posture as written; read CI again at THE COUNT, and decide there which jobs gate `main` (today none is a required check). Say if you want any workflow changed sooner: that is yours to rule and this plan proposes none.\n'
           '- **C15. Where the trunk\'s gate went.** The first draft, like v15, let no PR merge before a trunk close. This version has no trunk close (§3.6): `T0.obs` takes the base reading on its own branch; `T0.in/1` (three rows) re-records the stale pins once and is the only PR every hash-moving PR waits on; the reds on `main` are named, with owners, and not required to be zero. Five partition tests stay red until `R09.mb` (four of them, rows 1, 3 and 5, declared red under `ED-MB-0104`). Recommend: confirm. If you want a green `main` before any merge, say so: it restores one serial step in front of every track.\n\n')
    t = t[:i] + new + t[i:]
    t = edit(t, [
     ('6. **The Godot seat\'s timing.** Default taken: B41\'s contract half, GO.07e and the Godot seat (GO.08) open after the trunk\'s close; the seat\'s era and recap surfaces (B38.74 to .77) after `R01.motion/1`. Say if you want it later.',
      '6. **The Godot seat\'s timing.** Default taken: B41\'s contract half and GO.07e are built from day one in `R04.c1/1`, which merges after `T0.obs`; the Godot seat (GO.08, in `valoria-game`) opens when `R04.c1/1` has merged, on the contract half B41.13 freezes; the seat\'s era and recap surfaces (B38.74 to .77) after `R01.era/1` and `R01.readers`. It is the first thing a person can play and it gates nothing. Say if you want it later, or want it to gate S-R04.'),
     ('7. **The pin and CI rule\'s reading** of your P15 answer (blocking jobs keep `shipped_pin` deselected until THE COUNT; a report-only job runs it; closers re-record the union) (§1.3); and whether it reaches the module-scale roster fixtures PR #682 re-recorded.',
      '7. **The pin rule\'s reading** of your P15 answer (§1.3): `shipped_pin` stays deselected until THE COUNT and no CI job is added; `T0.in/1` re-records the stale stored pins once; closers re-record the union after that, including movers of slices still open (the groups CLAUDE.md §2 asks a plan to name are the nine slices and the history before adoption); and **a pin a lane test reads** (the contact table\'s fingerprint, the field pin vector, a module-scale fixture such as those PR #682 re-recorded) **is re-recorded by the PR that moves it**, declared, because a PR\'s lanes must be green to merge. The alternative is that only closers re-record anything, which leaves a lane red from the mover\'s merge to the slice\'s close.'),
    ], '§11b')
    # item 5: drafted content additions (F4)
    t = edit(t, [('the noise band (§1.1). `management_orders` (C10) and `legibility_curve` (C1) are not on this list.',
                  'the noise band (§1.1); the "for every verb" refusal line of R03.in; the re-derived `choice_temperature` (S-R08.04; reverts to 0.1); the owner of S-R01.motion.02; the era-turn, regime-and-strife and `field.won` lines (R01.era, R01.motion, R04.c4). `management_orders` (C10) and `legibility_curve` (C1) are not on this list.')], '§11c')
    t = t.rstrip('\n') + ('\n11. **B47.04\'s flip of `rival_precedence`.** The shipped value is `draw`; B47.04 ships `hash` on `ED-IN-0405` (1), which still reads `proposed` with `needs_jordan: true`. The ladder does not settle it: the row was carried by v15 on a ledger row you have not ruled. Recommend: rule `ED-IN-0405` (1); until then R08.in/2 ships the flip listed for overrule and reverts it on your word.\n'
                          '12. **R-04.c1\'s `argv`.** `python -m engine.season.harness.chronicle --seed 0` exits 2 today (`--seasons` is required). S-R04\'s closer corrects the conjunct\'s `argv` when it reads it; say if the conjunct should read something else.\n')
    return t.rstrip('\n').split('\n') + ['', '---', '']
# ---------------- §12
def sec12():
    t = open('txt/adopt.md').read()
    t = edit(t, [
     ('2. **Move this plan** to `workplans/valoria_workplan_v16.md` and its three parts beside it (`_part2`, `_part3`, `_part4`)', '2. **Move this plan** to `workplans/valoria_workplan_v16.md` and its four parts beside it (`_part2` to `_part5`)'),
     ('   - the adoption row (IN, `T0.in`\'s block: `ED-IN-0412`), citing `ED-IN-0411` and this plan\'s sources;', '   - the adoption row (IN, `T0.in`\'s block: `ED-IN-0412`), citing `ED-IN-0411` and this plan\'s sources, and recording Jordan\'s three relayed notes of 2026-12-15 that shaped it (lanes, not the whole suite; CI advisory until the tracks are built; maximal parallelism) with whatever he rules on §11 C13 to C15;'),
    ], '§12')
    i = t.index('7. **`methodology-execute`**'); j = t.index('8. **Carried from v15, still owed:**')
    t = t[:i] + ('7. **`methodology-execute` and `methodology-close`** (`skills/methodology-execute/SKILL.md`, `skills/methodology-close/SKILL.md`, or their `.claude/skills/` copies, whichever is the owner): accept `Lane <L> Track <t>` and a PR number; resolve a row\'s text with `git show 81e389745:workplans/<file>`; read the track\'s card, write set, PRs and id blocks from this plan; allow several in-flight rows per lane keyed by track and key the resume check on the track and PR; open a track\'s next PR from `main`\'s tip after its earlier one has merged; report "ready to merge" with the four conditions of §1.4.3 quoted; read a read-gated line when the coordinator says the named row has landed; run a close on the lanes of the slice\'s union diff (`tools/tests_for_diff.py --base`), not on the whole suite; take one close per slice by the closer named in §5. The 20-minute checkpoint timer stays the skill\'s own, per session.\n') + t[j:]
    t = t.rstrip('\n') + ('\n9. **What adoption does not touch.** No file under `.github/workflows/` (§1.4.7; §11 C14). `references/lane_assignments.yaml` is not edited for the new tracks: nothing reads it and it is in the deletion group (AUD-L13-10). CLAUDE.md is not edited by this plan; if Jordan confirms §11 C14, the sentence of CLAUDE.md §8 that calls CI the authoritative tier is his to amend.\n'
                          '10. **The check scripts.** `CHECKS.md` was produced by scripts in the session scratchpad. The adopting commit copies them beside their output (`evidence/2026-12-15-v15-integration/scripts/v16final/`), or the folder\'s README says the checks cannot be re-run from the tree.\n')
    return t.rstrip('\n').split('\n') + ['', '---', '']
# ---------------- §13
def sec13(plan_text):
    tag = lambda s: plan_text.count(s)
    return ['## 13. Unverified and uncertain', '',
     f'**Tags in this plan** (counted by script over the five parts): `[UNVERIFIED` {tag("[UNVERIFIED")}, `[NOT REPRODUCED` {tag("[NOT REPRODUCED")}, `[ASSUMPTION` {tag("[ASSUMPTION")}, `[ENTRY` {tag("[ENTRY")}, `[GAP` {tag("[GAP")}, `[CONFIDENCE` {tag("[CONFIDENCE")}. An `[UNVERIFIED]` figure gates nothing and is no control; the track or closer that needs it reads it itself.', '',
     '**What the eleven verifiers could not re-establish, by horizon.**',
     '- **Eight seasons, seeds 1 to 4** (PR #684\'s dumps, not kept): accepts and duels by seasons 2 to 5; 12 to 13 cohort deaths at seasons 5 to 7; the repeat-refusal table (16.2% and 12.5% of acts) and its per-verb counts; `covenant.offered` 181 to 192 and the content of Records; eras, strands and concluded strands; the matured-term share of strand moves; the draw split at seeds 1 and 2. THE COUNT\'s 8-season reading settles them; a track that needs one earlier reads it at 4 seasons.',
     '- **Three and six seasons** (PR #685\'s runs): the arc reader\'s 18 of 86, the persuasion rates, the scar counts over three seasons, `conviction.moved` over six.',
     '- **Stored readings.** Every conjunct command was run once on the branch tree for §4.4\'s price table: 26 of 28 exit 0, and their outputs were not compared with each conjunct\'s `expects`, so "holds" is still each closer\'s to read. Read from those runs\' last lines only: R-02.b (513; stored 95; 550 on `a5271c2`) and R-04.c2 (`responded 0`, `closed False`, as the plan\'s control says). Not re-read at all: the 99.8% of hearsay naming no teller (2026-12-06).',
     '- **PR #683:** the probes behind F-01, F-02, F-05 and F-12 are not in the tree; its revoke rates and its `confer` coverage figure did not reproduce and are not carried.',
     '- **PR #686:** seeds 3 and 4, the side-arm controls and the seed-0 four-season hash were not re-run; its parity control did not reproduce (S-R09.mb.02 carries that).',
     '- **PR #688 and PR #682:** the rank magnitudes and the module-scale yield split did not reproduce (the directions did); the bisect table names commits a shallow clone cannot open.',
     '- **PR #687:** the figure of 30 lies reading 0 and "4 of 4 refused `open_case`" carry no recorded seed or horizon.',
     '- **One code reading:** that a loser\'s field write is labelled `body` (T0.04) needs a fielded battle.', '',
     '**What of the code audit (PR #692) is not folded.**',
     '- **The 26 audit-group reviews themselves are not in the repository.** Only their critic stage is. A finding is known here only as the critic restates it.',
     '- **Findings the critic never attacked.** Only eight kinds of finding were sent to the critic (§14). Anything a review tagged otherwise (naming, comments, test style, performance) is neither confirmed nor carried. The critic\'s own side note, about 225 KB of `*_note` prose in `verb_table.yaml`, has no finding and no row.',
     '- **The spot-check is 36 of 215.** The other 179 rows rest on the critic\'s reading; five of the 36 differed in a detail (§14).',
     '- **No audit fix has been run.** "EQUAL" on a condition means the critic expects no hash to move; the row that applies it shows it.', '',
     '**What is uncertain in the plan itself.**',
     '- **The census is a regex** over v14\'s files: 657 rows. A missed open row is placed on a card by the first closer to find one.',
     '- **The edges** are the `DEPENDS ON` lines, read whole with ranges expanded, and what cards state; §3.13 says what that cannot see. New rows\' edges are written by hand. Five edges were found only by reading batch-named clauses (§9.2); the 11 clauses marked RE-READ AT OPEN name no symbol and were not resolved further, and the 26 marked FOUND rest on a word search.',
     '- **Write sets** are the files `WHERE` lines name; owner files marked `[ENTRY]` are read by symbol at the track\'s open, and such a track names its functions in its first commit. The splits of §3.10 were cut on `DEPENDS ON` edges and batches, not on a reading of each function.',
     '- **No falsifier in this plan has been run.** Every count is a count above zero, not a balance claim (CLAUDE.md §7); the noise band is an assumption until a parent-against-parent spread is measured.',
     '- **Every "today"** was read on `e041d6b` before any trunk repair; `T0.obs` re-takes the base (§4.2). The named-reds table of §4.2 and the price table of §4.4 were read on the branch tree at `8e3b90c` in one container; another machine will time differently.',
     '- **Session lengths are unknown.** Layers count merges, not hours; the session count of §3.4 is an assumption. How long `calibrate_mb_contact.py` takes was not measured, and three tracks may each re-run it.',
     '- **Whether `gh pr merge` prompts** in the coordinator\'s permission mode was not tried.',
     '- **Drafted by this plan and marked for correction:** the era-turn and regime-and-strife lines; B38.59\'s war reader; B21s.04\'s kind placements; S-R01.motion.04\'s kind; the shape of B43.11\'s second edit; `argue`\'s pool owner; the homes of the two trunk readers; the `field.won` line; the reading of P15 for pins a lane reads; the session count.',
     '- **The S-R09 field line\'s count** is `[GAP]`; R09.mb names it at its open, with a control.', '']
# ---------------- the named reds
def reds_md():
    import mkreds
    L, notes, rows = mkreds.md()
    season_done = any(f.startswith('engine/season/tests') for (f, o, w) in rows) or os.path.exists('reds/season.time')
    if not season_done:
        L += ['| `engine/season/tests/test_strife_execution.py` | 5, by verifier V05\'s run on `e041d6b` | T0.05 (`T0.in/2`) | they fail at `fight` formation on the held party; red before PR #682; never bisected |',
              '| `engine/season/tests/` five files (`test_cp_t03_08_tend_on_the_wounded`, `test_cr17_odds_weighting`, `test_cr28_propositions_heard`, `test_sc_hearing_sitting`, `test_u7_own`) | 9 of 48 (1, 3, 1, 2, 2), by verifier V05\'s run on `e041d6b` | T0.05 (`T0.in/2`); `test_cr17_odds_weighting`\'s 3 are S-R08.02 and .04\'s (`R08.in/1`) | never bisected; the `cr17` "largest" clause is red at every grid value until the slate is repaired |',
              '| `engine/season/tests/test_cr27_lie.py` | 7 of its tests (re-run 2026-12-15) | B52.03 (`R04.c3/1`) | the hearer rule moved on purpose (B49.04); the fixture is repaired |',
              '| `engine/season/tests/test_cr37_deposition.py` | 1 (re-run 2026-12-15) | B52.04 (`T0.in/2`) | bisect; a rate over draws, or revert the mover |',
              '| `engine/season/tests/test_scene_sequence.py` | 1 of 7 (re-run 2026-12-15) | B52.01 (`T0.in/1`) | a stale realm literal outside the marker (`ONE_INTERACTION_SEASON_1`) |',
              '| the 13 `shipped_pin` tests | 13 `[stale by the plan\'s sources; deselected in lane runs and CI]` | B52.01 (`T0.in/1`) | stored realm pins, re-recorded once |']
    L += ['| `python tools/ci_golden_modes_check.py` (a tool; CI job `field-goldens`) | 3 of 3 modes `[BYTE-EXACT FAIL]` (re-run 2026-12-15) | B52.06 (`T0.mb`) | the stored field digests are stale; the mover is bisected and they are re-recorded once |',
          '| `python tools/export_mb_contact.py --check` (a tool; no CI job runs it) | refuses: `32c4cee2531c` against `e3394cacb70c` | B52.05 (`T0.mb`) | the same stale fingerprint as the three tests above |',
          '| R-04.c1\'s conjunct command (`chronicle --seed 0`) | exits 2 | S-R04\'s closer (`R04.c2d`) | `--seasons` became a required argument; the conjunct\'s `argv` is corrected when it is read |',
          '', 'Two tests `HANDOFF_MB.md` lists as red under the same ruling are green on this tree (`test_mass_battle_module.py::test_realm_weight_pairs_vary_by_seed`, `test_army_phase5.py::test_a_lost_army_costs_the_cohorts_at_home_their_bodies`): they are not on the list. **What a track does with this list:** nothing, unless it is named as owner. A red that is not here, in a track\'s own lanes, is that track\'s unless its open sha shows it too.']
    return '\n'.join(L)
POST = {  # part index -> [(old, new)]
 1: [
  ('what was done to a person weighs on his later choices: scars, danger and aims enter the choice', 'what was done to a person weighs on his later choices: scars and aims enter the choice (danger does not yet: B98.15 is deferred, §9)'),
  ('**Outcome:** people stop spending half their season pressing duties on one another (`oblige`: 48.3%, 60.5% and 49.9% of acts at seeds 0, 1, 2, two seasons;', '**Outcome:** people stop spending half their season pressing duties on one another (`oblige`: 48.3%, 60.5% and 49.9% of attempted acts at seeds 0, 1, 2, two seasons: 513 of 1,063, 654 of 1,081, 544 of 1,090;'),
  ('`oblige`\'s share of acts below a 3-seed control on today\'s tree by the noise band (48.3%, 60.5%, 49.9% today)', '`oblige`\'s share of attempted acts below a 3-seed control on today\'s tree by the noise band (48.3%, 60.5%, 49.9% today)'),
  ('**Inside R04.c3\'s third PR, S-R04.c3.06 and then S-R04.c3.01 land first**; B27.17 stays held until `construe` is live.', '**`R04.c3j/1` is S-R04.c3.06 and then S-R04.c3.01**; B27.17 stays held until `construe` is live (a read-gate on `R04.c3/3`).'),
  ('(1,018 of 4,330 candidates carry 0)', '(1,018 of 4,330 candidates carry 0, seed 0)'),
  ('(46 of 46 cast already refuse `forge`, `construe`, `evade / defy`)', '(46 of 46 cast already refuse `forge`, `construe`, `evade / defy`, at each of seeds 0, 1, 2)'),
 ],
 2: [
  ('(4 of 4 refused today are `case.unauthorized`)', '(4 of 4 refused are `case.unauthorized` in PR #687\'s reading, seed and horizon not recorded `[UNVERIFIED]`; on merged `main` `open_case` is attempted 2 and refused 2 at each seed at two seasons)'),
  ('(30 lies read 0 today)', '(PR #687 read 0 on 30 lies; seed and horizon not recorded `[UNVERIFIED]`)'),
  ('(4 of 4 refused `revoke.unauthorized`)', '(4 of 4 refused `revoke.unauthorized`: seeds 0, 1, 2 pooled, two seasons)'),
  ('(hash equal; 2 of 86 persons marked unaware)', '(hash equal; 2 of 86 persons marked unaware, by its own reading, seed and horizon not recorded `[UNVERIFIED]`)'),
 ],
}
def build():
    os.system(f'{sys.executable} mkhead.py > /dev/null')
    head = open('txt/head2.md').read()
    aper = [r for r in PRICE if r['argv'].endswith('aperture 2 --seeds 0 1 2')]
    head = head.replace('{{SEATS}}', seats_md()).replace('{{NPR}}', str(NPR)).replace('{{CP}}', str(CP)).replace('{{NTRK}}', str(NTRK)).replace('{{NMULTI}}', str(NMULTI))
    head = head.replace('{{PRICE}}', price_para()).replace('{{APER2}}', f'{aper[0]["seconds"] / 60:.0f} minutes' if aper else '`[not measured]`')
    head = head.replace('which hid 127 edges', f'which hid {HID} edges')
    p1 = head.rstrip('\n') + '\n\n' + '\n'.join(sec2() + sec3() + sec4())
    p1 = p1.replace('{{REDS}}', reds_md())
    hdr = lambda n, what: f'# Valoria workplan v16, part {n} of 5: {what}\n\n## Status: PROPOSED; part of `proposals/{NAME}.md`, whose head (§1) governs. Reference only until adopted (CLAUDE.md §0.05).\n\n'
    p2 = hdr(2, 'the nine acceptance cards, the verb ledger, lanes IN and WR') + '\n'.join(sec5()) + '\n---\n\n' + '\n'.join(sec6()) + '\n## 7. The nine lanes\n\nOne section per lane, each written to be read alone by a session that opens it. Owner paths are under `engine/season/` unless they start with another root. A row\'s one line is a summary; its full text is at its source pointer. "Today" figures are from merged `main` (`e041d6b`, `PYTHONHASHSEED=0`, seeds 0, 1, 2) at the horizon stated. A PR "waits on" only what its card lists (§1.4.2); every realm line is read once the slate repair is on `main` (§3.9).\n\n' + '\n'.join(sec7(['IN', 'WR']))
    p3 = hdr(3, 'lanes SC, FA, MB, PC, FI, SE and GO; after the nine') + '\n'.join(sec7(['SC', 'FA', 'MB', 'PC', 'FI', 'SE', 'GO'])) + '\n---\n\n' + '\n'.join(sec8())
    s10, st = sec10()
    body4 = '\n'.join(sec9()) + '\n---\n\n' + '\n'.join(s10) + '\n' + '\n'.join(sec11()) + '\n' + '\n'.join(sec12()) + '\n'
    p4 = hdr(4, 'dispositions, findings, for Jordan, adoption, unverified') + body4
    p5 = hdr(5, 'the code audit of 2026-12-15 (PR #692), finding by finding') + '\n'.join(f2audit.sec103())
    parts = [p1, p2, p3, p4, p5]
    # post edits (asserted unique in their part)
    for k, pairs in POST.items():
        parts[k] = edit(parts[k], pairs, f'part {k + 1}')
    GLOBAL = [('R-05.a\'s `corpus_run --seasons 2` is unread on every tree', 'R-05.a\'s `corpus_run --seasons 2` ran to exit 0 in 23 min 35 s on the branch tree on 2026-12-15, its output not compared with the conjunct\'s `expects`; no earlier run of it had finished', 2),
              ('a re-run on `a5271c2` read 550 `[UNVERIFIED on merged main: not re-run]`', 'a re-run on `a5271c2` read 550; a run on the branch tree on 2026-12-15 ended on the lines "R-01.c others\' acts differing: 513" and "R-02.b differing at a later (season, round): 513" (three seeds in one run; which seed the last lines are for was not parsed)', 1),
              (' (after S-R08)', ' (its line is read after the slate repair)', 5), (' merges after S-R08', ' its line is read after the slate repair', 1),
              ('after the slate repair; whether a starving cohort', 'read after the slate repair; whether a starving cohort', 1),
              ('attempted 0 today), after the slate repair; B28.03', 'attempted 0 today), read after the slate repair; B28.03', 1),
              ('is not narrowed; after the slate repair; before S-R04.c3.01 and B28.36', 'is not narrowed; its line is read after the slate repair; it lands before S-R04.c3.01', 1),
              ('realm line above 0 in 2 of 3; after S-R08\'s slate repair', 'realm line above 0 in 2 of 3, read after S-R08\'s slate repair', 1),
              ('only through them; after the slate repair (B51.17);', 'only through them; B11F1.08 lands after the `larder` row (B51.17, `R08.in/1`);', 1)]
    for old_, new_, least in GLOBAL:
        n = sum(p.count(old_) for p in parts)
        assert n >= least, (old_, n)
        parts = [p.replace(old_, new_) for p in parts]
    base3 = parts[3]
    for _ in range(4):      # the count line names the tags it counts: iterate to a fixed point
        parts[3] = base3 + '\n'.join(sec13('\n'.join(parts)))
    return parts, st
if __name__ == '__main__':
    parts, st = build()
    names = [OUT + NAME + '.md'] + [OUT + NAME + f'_part{i}.md' for i in (2, 3, 4, 5)]
    for n, p in zip(names, parts):
        open(n, 'w').write(p.rstrip('\n') + '\n'); print(n.split('/')[-1], len(p), p.count('\n'))
    allt = '\n'.join(parts)
    print('leftover tags:', re.findall(r'\[(?:from )?(?:H\d{3}|V\d\d|ERS|PC688)[^\]]{0,40}\]', allt)[:10])
    print('placeholders:', re.findall(r'\{\{[A-Z0-9]+\}\}', allt))
    print('status counts:', dict(st))
