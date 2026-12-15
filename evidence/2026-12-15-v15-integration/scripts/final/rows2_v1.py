"""Final rows: the parsed rows with the hand splits and the new rows of v16."""
import re, collections
from rows import ROWS, handles_of
from final_map import TRACK, LAND, LAST, HELD, node
P12 = '`FORK:81e389745:workplans/valoria_master_workplan_v12_'
def R(first, line, owner, pointer): return {'first': first, 'handles': handles_of(first), 'line': line, 'owner': owner, 'pointer': pointer, 'slice': None, 'port': False}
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
    f = FILES[hs[0]][0]
    return '`FORK:81e389745:workplans/' + f + '#' + hs[0] + '`' + ''.join(', `#' + h + '`' for h in hs[1:])
NEWROWS += [
 R('B26.02, .04', 'one reader says which papers a person doubts; a name known only from a doubted paper is not a name heard (both EQUAL). Re-entered from deferred: B26.05 needs B26.04, which needs B26.02 (§9.1); B26.03 stays deferred', '`[ENTRY: their `WHERE` lines]`', ptr(['B26.02', 'B26.04'])),
 R('B30.02, .03', 'one function hands a module a nested entry, under the one depth cap (EQUAL); an officers\' duel is called by the field at a window (MOVER). Re-entered from deferred: B30.05 and B30.07 need them (§9.1)', '`[ENTRY: their `WHERE` lines]`', ptr(['B30.02', 'B30.03'])),
 R('B36.12', 'a cut arm and the noise floor; CALENDAR kept and marked unproven (EQUAL). Re-entered from deferred: B36.13 needs it (§9.1)', '`harness/storybar.py`', ptr(['B36.12'])),
]
DROP = {'S-R04.c5.04'}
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
