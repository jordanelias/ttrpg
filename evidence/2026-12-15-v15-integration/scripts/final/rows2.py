"""Final rows: the parsed rows with the hand splits and the new rows of v16."""
import re, collections
from rows import ROWS, handles_of
from final_map import TRACK, LAND, LAST, HELD, node
P12 = '`FORK:81e389745:workplans/valoria_master_workplan_v12_'
def R(first, line, owner, pointer): return {'first': first, 'handles': ([first] if first.startswith('AUD-') else handles_of(first)), 'line': line, 'owner': owner, 'pointer': pointer, 'slice': None, 'port': False}
SPLIT = {
 'B51.20, B37.11, .12': [
   R('B51.20', 'a computed `open_case` naming a person (a design file; re-read after S-R04.c3.06, and cut if that closes the gap); in the track\'s second PR, since R01.motion\'s B51.15 needs it', 'the design file', '`FORK:81e389745:workplans/valoria_master_workplan_v14_part4.md#B51.20`'),
   R('B37.11, .12', 'one roster of who guards a place (`guards_at`); the `detention` basis, the one detain an access-draw Failure admits. Both EQUAL; moved from R04.c3: B37.13 and B37.14 are their only dependants', '`rosters.yaml`, `queries/world_q.py`, `state/gate.py`', P12 + 'part32.md#B37.11`, `#B37.12`')],
 'B23.02, .04, .05, .08 to .10, .12 to .14, .17; B98.61': [
   R('B23.02, .04, .05, .08 to .10, .12, .17; B98.61', 'seized places close their seats; `seize_place`; the land a seat may take; which end state passes land; who defends reads leave; the acts that give a march its occasion (on); `give` of a place; a grievance can occasion a march. B23.05 (leave is not occupation; an unopposed entry read by one draw) is re-entered and shipped on, since B23.08 and .10 need it (§9.1)', '`queries/world_q.py`, `state/gate.py`, `data/verbs.py`, `verb_table.yaml` (`seize_place` new), `data/fixtures.py`', P12 + 'part37.md#B23.02` … `#B23.17` (and `#B23.05`); ' + P12 + 'part44_cont2.md#B98.61`'),
   R('B23.13, .14', '`marshal` on a front; `surrender` on a besieged place. Moved from R04.c4w: both need B22.32 and B22.34, so each of the two verbs has one track', '`data/verbs.py` (`FRONT_CLASS`, `BESIEGED_CLASS`), `rosters.yaml` (`referent_classes`, `occasion_only_classes`), `queries/world_q.py` (new `fronts_known`), `verb_table.yaml` (`marshal`, `surrender`)', P12 + 'part37.md#B23.13`, `#B23.14`')],
 'B12c.10, B28.14': [
   R('B12c.10', 'finding what is hidden (the place half)', '`[ENTRY]`', P12 + 'part28.md#B12c.10`'),
   R('B28.14', 'a negotiated exchange of stores, designed then built (`exchange`). Moved from R04.c6: it needs B28.13 (§9.1), and the offer moves are the negotiation scene\'s', '`[ENTRY: the `Offer` record\'s owner, by symbol]`, `decision/options.py`', P12 + 'part35.md#B28.14`')],
 'B44.02, .06, .R1; B98.06': [
   R('B44.06, .R1; B98.06', 'an unopposed inquiry\'s obstacle designed; H-224\'s window reading; a witness may connect what he holds', '`harness/scenarios.py`; `data/fixtures.py`', '`FORK:81e389745:workplans/valoria_master_workplan_v13_part4.md#B44.06`, `#B44.R1`; ' + P12 + 'part44.md#B98.06`'),
   R('B44.02', '`determine` joins the Cut A verb set. Its gate reads `{None: 20}` today and fails until S-R04.c3.01 dockets a matter; it names the conclusion-to-charge join (0 `open_case`, 0 `petition` in 20 inquiry runs). Moved from R04.c7 so that no other track waits on the docket', '`harness/scenarios.py::CUT_A_VERBS`', '`FORK:81e389745:workplans/valoria_master_workplan_v13_part4.md#B44.02`')],
 'B32.33, B23.18': [
   R('B32.33', 'a landed claim leaves its beaten rivals a grudge. It owns contest aftermath (succession, duel, argument, case and election leave no mark today; only the lost-field fold writes a grudge); after B32.14; its line is read once a holder has died (R04.c2d). Moved from R07.ch: `_eff_succeed` then has one track (B37p.03 edits it too); S-R07\'s closer reads the line', '`loop/effects_governance.py::_eff_succeed`, `verb_table.yaml` (`succeed`: `writes:`)', P12 + 'part34_cont.md#B32.33`'),
   R('B23.18', 'the loser\'s grudge names the victor. Moved from R07.ch: it edits the Won fold of `_eff_march`, the function B23.09 edits; S-R07\'s closer reads the line through T0.04', '`loop/effects_combat.py::_eff_march` (the stance write), `queries/world_q.py` (the holder read)', P12 + 'part37.md#B23.18`')],
}
REWORD = {
 'B37p.02': ('harm to kin weighs as harm to oneself: `kin_bond` drafted and on, read in `_bond` through the kin edge (one reading: the text\'s `_bond` edit and the card\'s setting are one change). Moved from R07.ch to sit with B37p.01; S-R07\'s closer reads the line', None),
 'B37p.01, .03': ('kin: a releasable `kin` kind and its edges; an estate passes by its heir\'s claim (its line is read once a holder has died, R04.c2d)', None),
 'B98.92': ('`ceiling_form` becomes `soft` only if the social calibration grid reads green (control: `hard`, today\'s). Moved from R09.engine: its operands are B98.02 and B98.58; S-R04\'s closer reads it, and it does not gate S-R09\'s close', None),
 'B36.07': ('the case thread, `case_thread` (EQUAL). Moved from R04.c3: it needs B36.06 and edits `chronicle.py`; R04.c3\'s case line and \'a verdict read by a later act\' are read through it, shown to read once on the hearing fixture (10 of 10 `case.opened`)', None),
 'B39.37': ('ARC-47 on the realm: her resolve armed by news, starved of it, armed by a lie. It owns the followable arc (12 of 86 complete want-act-write and 1 cites it, by `fable_rewrite.md` §D `[UNVERIFIED: not re-run]`). Moved from R06.ch: it needs B39.12\'s case schema; S-R06\'s closer reads the line', None),
 'B22.13': ('`train` is a lesson that may or may not take. Moved from R04.c1: it needs B22.09\'s `with` deposit; S-R04\'s closer reads R-04.c1\'s `train` half on it', '`verb_table.yaml` (`train`), `rosters.yaml` (composer rows), `seam/wrappers/sigma.py::contest_input` (one clause)'),
 'B47.08': ('a tension\'s goal rows belong to the world that drew them. Moved from R01.motion: B98.28 is its one dependant', None),
 'B41.08 to .10, .14': ('each module pinned at its own entry; the halt roster; the scenario worlds; the first behaviour pin and the exit lines (B41.06\'s export is R04.c1\'s)', None, 'PTR'),
}
NEWROWS = [
 R('T0.05', 'every red that no other row names is bisected to its mover; then the fixture is repaired if the shipped rule moved on purpose (B52.03\'s shape), or the mover reverted (P8); an expectation is never edited first. Known on merged `main`: the five `test_strife_execution.py` reds (they fail at `fight` formation on the held party, and were red before PR #682), the nine season-loop reds never bisected (`test_cp_t03_08` 1, `test_cr17_odds_weighting` 3, which is carried to S-R08, `test_cr28_propositions_heard` 1, `test_sc_hearing_sitting` 2, `test_u7_own` 2: 9 failed, 39 passed), and the movers PR #688 names for the rest (its bisect table cites commits a shallow clone cannot open: run `git fetch --unshallow` first). The trunk\'s lanes gain `combat`, `pc_season` and `fi_season` so its falsifier can read them', '`engine/season/tests/` (the files it names in its first commit)', 'PR #688 WP-4, Block D'),
 R('S-R01.motion.04', 'a matured duty term closes with a `duty.*` kind of its own, so the strife flow stops reading it as a seat lost (matured terms are 2 of 14, 5 of 14 and 5 of 13 strand moves at seeds 0, 1, 2 at four seasons, by PR #684\'s intersection file `[UNVERIFIED: dumps not kept]`). The kind goes in `never`, as `duty.probation`, `duty.refused` and `duty.taken` are; no ratified list is edited and `oblige` gets no special case; MOVER; recorded in this track\'s ED block with its revert `[ASSUMPTION; Jordan to correct]`', '`loop/matter.py` (the matured-term close), `rosters.yaml` (`strife_kinds.lists.never`), `verb_table.yaml`', 'PR #684 intersection file, rec. (b)'),
 R('S-R04.c2.06', 'DESIGN ONLY, waiting on §11 item C7: how a plot ends (`conspire` executes 97, 87, 101 times in two seasons and its product is read by nothing). Nothing is built before the ruling', 'proposal file', 'PR #684 BR-6'),
 R('S-R04.c5.06', 'a READING at B37.18: whether reach decides too many fights (a reach weapon beats an arming sword unless the swordsman is armoured: the direction is confirmed by the kept rank test; the magnitudes are the PR\'s `[UNVERIFIED]`). No re-tune is built; §11 item C11', 'reading', 'PR #688 F4'),
]
def ptr(hs):
    from base import FILES
    fs = []
    for h in hs:
        if FILES[h][0] not in fs: fs.append(FILES[h][0])
    out = []
    for f in fs:
        hh = [h for h in hs if FILES[h][0] == f]
        out.append('`FORK:81e389745:workplans/' + f + '#' + hh[0] + '`' + ''.join(', `#' + h + '`' for h in hh[1:]))
    return '; '.join(out)
NEWROWS += [
 R('B26.02, .04', 'one reader says which papers a person doubts; a name known only from a doubted paper is not a name heard (both EQUAL). Re-entered from deferred: B26.05 needs B26.04, which needs B26.02 (§9.1); B26.03 stays deferred', '`[ENTRY: their `WHERE` lines]`', ptr(['B26.02', 'B26.04'])),
 R('B30.02, .03', 'one function hands a module a nested entry, under the one depth cap (EQUAL); an officers\' duel is called by the field at a window (MOVER). Re-entered from deferred: B30.05 and B30.07 need them (§9.1)', '`[ENTRY: their `WHERE` lines]`', ptr(['B30.02', 'B30.03'])),
 R('B36.12', 'a cut arm and the noise floor; CALENDAR kept and marked unproven (EQUAL). Re-entered from deferred: B36.13 needs it (§9.1)', '`harness/storybar.py`', ptr(['B36.12'])),
]
DROP = {'S-R04.c5.04', 'T0.01', 'B52.99', 'B98.15'}
SPLIT.update({
 'B36.01, .03, .05, .06, .11': [
   R('B36.01', 'the story bar\'s forcing arms and edge null (EQUAL). In the observer trunk, since B36.02, .04, .16 and R01.readers\' rows all build on it; its weather arm takes a value that differs from the shipped `season_factor_draw` (today it equals it, so only \'all\' differs)', '`harness/storybar.py` (`ARMS`, `drive`, `edge_null`), `harness/chronicle.py` (`consequence_chains`, `render_chains`)', ptr(['B36.01'])),
   R('B36.03, .05, .06, .11', 'the chronicle prints why, what each act was about, starts from a close, takes a focalizer; situations; the turn; B36.06 names an act\'s subject by `subject_of`, not `anchor_of` (which returns the actor; the subject is set on 1,139 of 1,139 acts and is a person on 250 of them, seed 0, two seasons, so a bare id would print on about four lines in five)', '`harness/storybar.py`, `harness/chronicle.py`', ptr(['B36.03', 'B36.05', 'B36.06', 'B36.11']))],
 'B32.01 to .05, .22, .24 to .26': [
   R('B32.01 to .05', 'the instruments registry, its forms and readers; `issue` and `covenant` may name a form (makes `construe` live: Opus D3). B32.04 reads `covenant_in_force`, which B28.09 builds (it is not in the tree): it lands after this track\'s second PR', '`instruments.yaml` (new), `data/instruments.py` (new), `data/verbs.py`', ptr(['B32.01', 'B32.02', 'B32.03', 'B32.04', 'B32.05'])),
   R('B32.22, .24 to .26', 'one convening per seat (B32.22, re-entered: B32.24 needs it, §9.1); `determine` forms only on a party before the bench; `pardon` formed on a restrained person and drawn', '`effects_governance.py::pardon`, `queries/world_q.py` (`parties_before`)', ptr(['B32.22', 'B32.24', 'B32.25', 'B32.26']))],
 'B98.02, .58, .93': [
   R('B98.02, .58', '`stakes_ob`\'s first values; six social obstacle steps leave 0', '`data/fixtures.py`', ptr(['B98.02', 'B98.58'])),
   R('B98.93', '`sworn_bond` binds the judge', '`data/fixtures.py`', ptr(['B98.93']))],
})
SPLIT['B98.39, .40, .44, .53 to .57; B39.19'] = [
   R('B98.39, .40, .44, .53, .55 to .57; B39.19', 'an order obeyed by a draw; contact obeys less; `window_responses` and army recovery drafted and on; treasury feeding (after B22.16, which ships `standing_ration`); a leaderless army thins; the military obstacle terms; a besieged town\'s larder [from H145] B98.44 and .53 (`window_responses`, army recovery) are `BLOCKED` (content) in their `FORK:` headings: each states a drafted, marked value with its owner and realm line here, or is deferred (§1.2 pt 2). B98.54 (fatigue carried into a second field) is deferred: it reads `MassBattleInput.entry_stamina`, whose writers are Batch B31\'s, and B31 is deferred whole (§9)', '`data/fixtures.py`; `effects_economy.py`', '`FORK:81e389745:workplans/valoria_master_workplan_v12_part44_cont.md#B98.39`, `#B98.40`, `#B98.44`, `#B98.53`, `#B98.55`, `#B98.56`, `#B98.57`; `FORK:81e389745:workplans/valoria_master_workplan_v12_part42_cont.md#B39.19`')]
FINAL = []
for r in ROWS:
    if r['first'] in DROP: continue
    if r['first'] in SPLIT:
        for x in SPLIT[r['first']]: x['slice'] = r['slice']; FINAL.append(x)
        continue
    if r['first'].startswith('B30.01, .04'):
        r = dict(r); r['line'] = r['line'].replace('`[ASSUMPTION: the grid half is these five; .02, .03, .08 to .10 stay deferred]`', '(with B30.02 and .03 below; B30.08 to .10 stay deferred)')
    if r['first'] in REWORD:
        line, owner = REWORD[r['first']][:2]
        r = dict(r); r['line'] = line
        if len(REWORD[r['first']]) > 2:
            from base import FILES as _F
            fs = []
            for h in r['handles']:
                if _F[h][0] not in fs: fs.append(_F[h][0])
            r['pointer'] = '; '.join('`FORK:81e389745:workplans/' + f + '#' + [h for h in r['handles'] if _F[h][0] == f][0] + '`' + ''.join(', `#' + h + '`' for h in [h for h in r['handles'] if _F[h][0] == f][1:]) for f in fs)
        if owner: r['owner'] = owner
    FINAL.append(r)
FINAL += NEWROWS
# ================= second Fable: new rows and row-text changes =================
CRIT = '`evidence/2026-12-15-code-audit/critics/out/'
FINAL += [
 R('T0.06', 'THE NAMED-REDS LIST, a reading taken first, on the adopting commit: every lane and suite run once (`python tools/tests_for_diff.py --all`, the one full run before THE COUNT), each red written into the body of this PR\'s commit (so `git log` carries it) with its owner (a track and row of this plan) or the ruling that declares it; §4.2 lists what was red on the branch tree on 2026-12-15. From then a track compares its lanes with this list and with its own open sha (CLAUDE.md §0.4)', 'reading (the commit body; `registers/handoffs/HANDOFF_IN.md` points to the commit)', 'this row (Jordan, 2026-12-15, relayed: lane-scoped closes; a base whose reds are attributable)'),
 R('AUD-L09b-01', '`place_posts` raises `NameError`: `math.floor` is used and the one `import math` sits inside the module docstring (reproduced: `place_posts([{}], [\'left\'], \'line\', \'A\', 195)`). Add the import, delete the stray line; one kept test calls `place_posts`. Hash class: expected none: `math.floor` is reached only where `extent` is `None`; whether the season path always passes an extent was not shown `[UNVERIFIED]`, so the PR quotes the field digests before and after', '`modules/mass_battle/orderofbattle.py::place_posts`', CRIT + 'C4.md` AUD-L09b-01 (CONFIRMED)'),
 R('AUD-L09b-05', 'terrain\'s speed half is inert: `Army.speed` is written by two terrain branches and read by nothing (`massbattle.py` says so in its own docstring). The two branches and `SPEED_TIERS` are deleted (about 12 lines), or the design row of S-R04\'s terrain premise sentence gives `speed` a reader; `Army.speed` itself stays until its about 12 oracle sites and `test_mass_battle_rout.py` are edited with it. Hash class: EQUAL to be shown (no content hash reads `Army.speed`: checked by the seed-0 field goldens before and after). AUD-L09b-08 (the terrain branches as one table) follows it, only if the walls sweep stays', '`modules/mass_battle/massbattle.py::_run_and_grade`, `terrain.py::SPEED_TIERS`', CRIT + 'C4.md` AUD-L09b-05 (CONFIRMED), AUD-L09b-08'),
]
def _sub(first, old, new, count=1):
    rr = [r for r in FINAL if r['first'] == first]
    assert len(rr) == 1, (first, len(rr))
    assert rr[0]['line'].count(old) == count, (first, old[:50], rr[0]['line'].count(old))
    rr[0]['line'] = rr[0]['line'].replace(old, new)
def _app(first, new):
    rr = [r for r in FINAL if r['first'] == first]
    assert len(rr) == 1, (first, len(rr))
    rr[0]['line'] = rr[0]['line'].rstrip() + new
def _own(first, new):
    rr = [r for r in FINAL if r['first'] == first]; assert len(rr) == 1, first; rr[0]['owner'] = new
_app('B52.01', '. **The one base re-record:** the 13 stored pins and `engine/season/runs/results.json` are re-recorded once here, on this branch, with every stale mover named from `git log` since each pin\'s commit (the committed `results.json` no longer matches a regenerated report: QUERY 30,033 against 36,036, WRITE 2,304 against 3,426; AUD-L13-01); the six realm literals of `test_task_draw.py` move beside `SHIPPED` (AUD-L14c-03). Every PR that moves a hash merges after this one (§1.4.3)')
_sub('B43.04, B51.18', 'R04.c2\'s closer amends H-259 (residue F-07c only), H-615 (2) (replaced by B43.04\'s after-reading: responded 0) and closes H-294 (a ban does not reach seats already held)', 'R04.c2 amends H-259 (residue F-07c only) and H-615 (2) (replaced by B43.04\'s after-reading: responded 0) in its own PR; H-294 (a ban does not reach seats already held) is T0.03\'s to delete, its one owner')
_sub('B43.04, B51.18', 'B51.18: `requisition` through a seat waits on S-R08\'s B51.17', 'B51.18 is a reading, taken once S-R08\'s B51.17 is on `main` (a read-gate):  `requisition` through a seat')
_sub('B52.05', '`export_mb_contact.py --check` added to CI (held back loudly if CODEOWNERS gates CI) [from H006] ', 'its CI line is CI-only and deferred to THE COUNT (§1.4.7): the lane test `tests/valoria/test_export_mb_contact.py` reads the same fingerprint, so the `mass_battle` lane sees a stale table without it [from H006] ')
_app('B52.05', '. A re-measure moves mass-battle results and may move seeded pins: declared `MOVER (fields)`, before and after quoted (AUD-L13-02; two commits since the stored fingerprint touched its inputs). `tools/export_sim_params.py` stops copying the generated contact table into `sim_params.json` (57,044 lines, 1,419,114 bytes today, read by nothing) by a ROW-LEVEL exclusion: the existing carve-out is whole-directory, and `test_export_sim_params.py` pins it (AUD-L09c-01, AUD-L13-04)')
_app('S-R08.04', '. It lands in the slate repair\'s PR, after S-R08.02 and .03, so every realm reading in this plan waits on one slate and one temperature, not two')
_app('B47.04', '. The shipped value is `draw` (`data/fixtures.py`); `ED-IN-0405` still reads `proposed` with `needs_jordan: true`, so the flip is listed for Jordan (§11 item 11) and reverts to `draw` on his word')
_sub('S-R05.01', 'delete 10 settings: ', 'delete 9 settings: ')
_sub('S-R05.01', '`telling_privacy` (with `Claim.visibility`\'s arm and `confidence.broken`), ', '')
_app('S-R05.01', '. `telling_privacy` (with `Claim.visibility`\'s arm and `confidence.broken`) leaves this list for S-R05.06: R07.fi\'s B98.89 quotes `confidence.broken` counts, and the held thread rows build on it (§11 C1). `nerve_gain` stays here (its only other mention was B98.15\'s gate, and B98.15 is deferred, §9). `entrenchment` is named by `architecture/holonic_ARCHITECTURE.md`, a Layer-1 file, so its deletion is listed for overrule beside `Rung.dates/sites/records` (AUD-L06b-06)')
_sub('S-R05.02', '`Act.contests`, `.stratum` only if `04` §B.9 does not list them. [from H185] `Act.changes` is struck: it has two readers (in `loop/resolve.py` and `loop/effects_economy.py`), though `04` §B.9\'s Act line lists none of `changes`, `contests`, `stratum`, `reads`', '`Act.contests` and `.stratum` (`04` §B.9\'s Act line lists neither, so the condition v15 set is met). `Act.changes` is struck: it has two readers (in `loop/resolve.py` and `loop/effects_economy.py`)')
_sub('S-R05.03', '; `removal_arm` is deleted after R01.readers merges (it is test-called only) [H049]', '; `removal_arm` (test-called only) leaves this list for S-R05.06, because B36.01\'s text keeps what B02 added')
_app('S-R05.03', '. **Conditions from the code audit (PR #692; the critic\'s corrected scope governs):** `effective_ob`: only the three true aliases (`sigma_N`, `eff_sigma`, `effective_ob`) and `_phi` go; `eff_ob` and `sigma_space_ob_shift` stay (a ruled roster row cites `eff_ob`, and deleting it needs the parity goldens regenerated) (AUD-L04-04). `assume_partition_row` goes with `PARTITION_ASSUMED`, `ASSUMPTIONS_USED` and the report section; `partition_lookup` stays (`state/world.py` calls it) (AUD-L05a-09). `answers_first`, `cited_kinds` and `answered_over` go and their helpers fold into `hearing_terms`, which stays (`seam/contest.py` and `sigma.py` call it) (AUD-L06a-02). `BandExtension` is a seam Jordan ruled (`ED-SC-0032`), and `proposals/2026-09-04-degree-sweep/arm5_social.py` names it: its deletion is listed for overrule (AUD-L04-03). `stubwire` goes with its test and the `m1_acceptance` row together (AUD-L04-08). **Added to the list** (each critic-confirmed, no game caller; EQUAL unless said): the six unread path constants of `data/files.py` and, with a `FORK:` row, `ENDINGS_CLASSIFIED.yaml` (AUD-L05a-07, AUD-L13-08); six unused arm names in `data/fixtures.py` (AUD-L05a-08); `CAPABILITY_ROLES`, an unused import and a re-export in `data/rosters.py` and `data/verbs.py` (AUD-L05b-08); `Offer`, `holdings`, `WAR_MOOD` (AUD-L06b-07); `ladder_error` and four descriptor fields (AUD-L04-13); `load_error()` only, keeping `_probe` and `engine()` (AUD-L04-12); unused imports in `loop/effects.py` and `loop/deliberate.py` (AUD-L01a-08) and in `harness/probes.py`, `register.py`, `strife_data.py` (AUD-L07b-08); the eight markdown renderers of `harness/report.py`, keeping its `__main__` and the `results.json` writer (AUD-L07b-02); three dead lines of `core/volley.py::fire` (AUD-L09a-15); `REACH_SHORT` (AUD-L09c-11); `MECHANICS` and `mechanics_selftest` (AUD-L09c-06); `evidence.py::standing` (AUD-L10-12); `tests/valoria/golden_element_parity.json`, 50,320 bytes read by nothing (AUD-L15a-01); `references/lane_assignments.yaml` and the `d10_success_probabilities` pair, with `FORK:` rows (AUD-L13-10); `systems/overview/sim/ms_track.py`, once `SEASONS_PER_YEAR` has a live owner (AUD-L10-04). `harness/loops.py` is not deleted here: B11F2.05 (R01.era) repairs it')
_app('S-R05.04', '. Read with them, from the code audit: the dead branch of `broken_dependency_checker.py` behind `_gate_jobs()`, which returns `[]` (AUD-L11a-02); the dead rule and prefixes of `ci_co_file_checker.py` and `ci_editorial_checker.py` (AUD-L11a-05); and the tools whose subject has died, deleted with their `FORK:` rows (CLAUDE.md §3, RULED): `tools/build_engine_atlas.py`, `tools/build_identifier_census.py` and `tools/definitions_store.py` with the `generated_layer` fixture pair of `tests/valoria/conftest.py` (AUD-L11a-03, AUD-L15a-02); `tools/registry.py`, 423 lines with no importer (AUD-L11b-02); `tools/vocab_store.py` with its views and source (AUD-L11b-03, AUD-L13-05); the Key-substrate graph code of `skills/valoria-vector-audit/` (`ED-IN-0232`; AUD-L12-02). A deletion that needs a line of `.github/workflows/` changed (`ci_generation_consistency.py`, AUD-L11a-04; `compliance_check.py`\'s `--check-only`, AUD-L11a-08) is not made here: it is on the deferred CI list (§1.4.7)')
_app('S-R05.06', '. Also taken here: `removal_arm` (R01.readers and T0.obs have merged by then); `telling_privacy` with `Claim.visibility`\'s arm and `confidence.broken`, only if §11 C1 is answered "delete" (HELD with threadwork otherwise); `risk_gain` and `risk_unknown_chance` if B98.15 is still deferred; `decision/score_parts.py` with its two test readers and the `HEARD_FLOOR` row of `sim_params.json`, which no production code imports (AUD-L03-04) but which B43.04\'s reading in R04.c2 prints from, so it goes only after that reading')
_app('B38.71', '; its carried gate drops the `storybar --world warden` clause (B35.22 is a HELD thread row, §1.2 pt 8)')
_app('B41.02 to .05, .07, .11 to .13', '. **B41.13 freezes the contract half** (`godot_decision.md` §7 steps 6 and 9, recorded as `ED-GO-0010`: the behaviour pins B41.08 to .10 and .14 are THE COUNT\'s): its row names each contract item that has an owner in the tree at its commit; the `halts` roster is added by B41.09 at THE COUNT under the row\'s own rule (a change to a contract item writes an `ED-GO-` row); its gate reads `validate_ed_citations.py` at 0 violations and `export_oracle_pins.py --check`, and drops "the last `ED-GO-` row is this one" (three tracks hold GO blocks). B41.02\'s provider list has one authored head, the `composition_roles:` rows of `references/module_contracts.yaml`, exported so the engine reads the artifact (AUD-L11b-12)')
_app('B98.12, .88', '. B98.12\'s text lists `harness/obligee_report.py` among the readers of `degree` to adjust; S-R05.03 deletes that file, so B98.12 does not edit it')
_app('B38.03, .14, .52', '; B38.03\'s gate step 2 (the span column against CR-97\'s control, with CR-99\'s guard) is read once `R01.era/1` has merged (B11F2.03, .06): a read-gate, not a merge order')
_app('B19.67 to .69', '; each arm of B19.68\'s six-arm table is set through `variant.built(cfg)` or read as `config.X` at the point of use: a flag rebound on one module\'s star-imported copy is a fake arm (11 rebind sites today; AUD-L09b-04). B19.67 and .68 own the partition file\'s reds: rows 1 (both roles), 3 and 5 are declared red under `ED-MB-0104` (`HANDOFF_MB.md`), and row 2 was moved by PR #659, the nominal grid (PR #688\'s bisect), whose open list in `HANDOFF_MB.md` routes the partition rows here')
_app('S-R09.mb.03', '; the new `trace_event` and its draw key reproduce the existing sites\' strings byte for byte (a keyed-draw helper is HIGH risk if a string differs; AUD-L09b-12)')
BYTRACK = collections.defaultdict(list)
for r in FINAL:
    ts = sorted({TRACK[h] for h in r['handles']})
    assert len(ts) == 1, (r['first'], ts)
    r['track'] = ts[0]
    ls = sorted({LAND[h] for h in r['handles']})
    r['prs'] = ls
    BYTRACK[ts[0]].append(r)
if __name__ == '__main__':
    hs = collections.Counter(h for r in FINAL for h in r['handles'])
    print(len(FINAL), 'rows', len(hs), 'handles; missing from rows:', sorted(set(TRACK) - set(hs)), 'extra:', sorted(set(hs) - set(TRACK)))
    for t in sorted(BYTRACK): print(t, len(BYTRACK[t]), sum(len(r['handles']) for r in BYTRACK[t]), [(r['first'][:20], r['prs']) for r in BYTRACK[t] if len(r['prs']) > 1])
