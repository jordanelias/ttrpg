"""v16 final placement: handle -> track, landing; states; extra edges for positions with no v14 text."""
import collections, re
from base import *
from base import dep_edges_full
from tracks_r1 import TRACK as R1
TRACK = dict(R1)
# ---- handles that leave the plan (done on main, or cut by a ruling the ladder finds)
DONE = {'S-R04.c5.04': 'H-350 closed by PR #682 (V06-06, V11 D17)'}
CUT_NEW = {'B38.61': 'D: ED-WR-0024 R-25 struck the vacancy mark (ERS-9, -21, -45; V01-71)',
           'B98.77': 'D: the flip of B38.61, struck with it'}
for h in list(DONE) + list(CUT_NEW) + ['S-R04.c2B44.R2']:
    TRACK.pop(h, None)
# ---- trunk split
for h in ('T0.02', 'T0.04'): TRACK[h] = 'T0.obs'
for h in ('B52.05', 'B19.71', 'B52.06'): TRACK[h] = 'T0.mb'
for h, t in list(TRACK.items()):
    if t == 'T0': TRACK[h] = 'T0.in'
TRACK['T0.05'] = 'T0.in'
# ---- v16 row moves (beyond r1's seven)
MOVES = {'B38.01': 'R01.readers', 'B37.11': 'R04.c5', 'B37.12': 'R04.c5', 'B22.13': 'R04.c6', 'B47.08': 'R04.c6', 'B36.07': 'R01.readers', 'B39.37': 'R04.c1',
         'B28.14': 'R04.c3', 'B98.92': 'R04.c3', 'B32.33': 'R04.c2', 'B37p.02': 'R04.c2', 'B23.18': 'R04.c4w',
         'B23.13': 'R04.c4', 'B23.14': 'R04.c4', 'B44.02': 'R04.c3', 'B37p.04': 'R04.c2d', 'B37p.05': 'R04.c2d'}
R1_MOVES = {'B51.21': 'R01.motion', 'B38.71': 'R01.motion', 'B51.13': 'R01.motion', 'B51.14': 'R01.motion',
            'B41.06': 'R04.c1', 'B37p.01': 'R04.c2', 'B28.03': 'R04.c3', 'B98.14': 'R02.ch'}
for h, t in MOVES.items():
    assert h in TRACK, h
    TRACK[h] = t
# ---- re-entries beyond r1's
TRACK['B26.08'] = 'R04.c7'          # V04-62: B26.09 DEPENDS ON B26.08
REENTER = {'B26.02': 'R04.c7', 'B26.04': 'R04.c7', 'B30.02': 'R04.c5', 'B30.03': 'R04.c5', 'B36.12': 'R01.readers'}   # each is a DEPENDS ON of a re-entered row
TRACK.update(REENTER)
# ---- new positions
NEW = {'S-R01.motion.04': 'R01.motion',   # ERS-43: a duty.* kind for a matured duty term
       'S-R04.c2.06': 'R04.c2',           # BR-6 plot terminal, design only, waits on Jordan
       'S-R04.c5.06': 'R04.c5'}           # PC688 F4 reach edge: reading at B37.18
TRACK.update(NEW)
# ================= second Fable (final judgment): moves, splits, removals =================
# -- rows that leave the schedule
F2_DEFERRED = {'B98.15': 'its unblock (B49.06 (b): `fight_estimate`\'s `actor_felled` tally) is held by no row (CHALLENGE I12)',
               'B98.54': 'it reads `MassBattleInput.entry_stamina`, whose writers are Batch B31\'s, wholly deferred (CHALLENGE I7)'}
F2_CI_DEFERRED = {'T0.01': 'a CI-only job: deferred to THE COUNT (CI posture, section 1.4.7)'}
F2_CUT_NEW = {'B52.99': 'N: there is no trunk close; each trunk track closes on its own lanes'}
for h in list(F2_DEFERRED) + list(F2_CI_DEFERRED) + list(F2_CUT_NEW): TRACK.pop(h, None)
# -- the readers other tracks wait on move into the observer trunk; R01.readers keeps the account readers
F2_MOVES = {'B36.01': 'T0.obs', 'B36.02': 'T0.obs', 'B36.04': 'T0.obs', 'B36.16': 'T0.obs', 'B36.17': 'T0.obs', 'B38.01': 'T0.obs', 'B38.02': 'T0.obs',
            'B52.03': 'R04.c3'}                            # the `test_cr27_lie` repair sits with the row that needs it (S-R04.c3.07)
# -- R01.motion split: the era seat
ERA = ['B11F2.03', 'B11F2.06', 'B38.04', 'B38.05', 'B38.57', 'B38.58', 'B38.59', 'B38.60', 'B38.62', 'B38.63', 'B38.64',
       'B11F2.02', 'B11F2.05', 'B11F2.07', 'B11F2.08', 'B11F2.09', 'S-R01.motion.02', 'B38.71']
for h in ERA: F2_MOVES[h] = 'R01.era'
# -- R04.c3 split: the courts seat
COURTS = ['S-R04.c3.01', 'S-R04.c3.02', 'S-R04.c3.03', 'S-R04.c3.04', 'S-R04.c3.05', 'S-R04.c3.06', 'B27.13', 'B27.17', 'B27.18', 'B27.26', 'B27.28', 'B27.29',
          'B27.32', 'B27.33', 'B27.34', 'B32.22', 'B32.24', 'B32.25', 'B32.26', 'B33.51', 'B44.02', 'B98.93']
for h in COURTS: F2_MOVES[h] = 'R04.c3j'
# -- R04.c5 split: the squad grid seat
GRID = ['B30.01', 'B30.02', 'B30.03', 'B30.04', 'B30.05', 'B30.06', 'B30.07']
for h in GRID: F2_MOVES[h] = 'R04.c5g'
for h, t in F2_MOVES.items():
    assert h in TRACK, h
    TRACK[h] = t
# -- audit positions (PR #692): the audit id is the handle; each is one finding the critic confirmed, scheduled in the track that owns the function
AUDIT_POS = {'AUD-L09b-01': 'R04.c4', 'AUD-L09b-05': 'R04.c4'}
TRACK.update(AUDIT_POS)
TRACK['T0.06'] = 'T0.in'      # the named-reds list: a reading, taken first
HELD = {h for h, t in TRACK.items() if t == 'R05.thread'} | {'S-R05.05'}
LANE = {'T0.in': 'IN', 'T0.mb': 'MB', 'T0.obs': 'WR', 'R01.readers': 'WR', 'R01.motion': 'WR', 'R02.ch': 'IN', 'R03.in': 'IN',
        'R04.c1': 'GO', 'R04.c1g': 'GO', 'R04.c2': 'FA', 'R04.c2d': 'IN', 'R04.c3': 'SC', 'R04.c4': 'MB', 'R04.c4w': 'FA',
        'R04.c5': 'PC', 'R04.c6': 'SE', 'R04.c7': 'FI', 'R05.thread': 'WR', 'R05.del': 'IN', 'R06.ch': 'IN', 'R07.ch': 'IN',
        'R07.fi': 'FI', 'R08.in': 'IN', 'R01.era': 'WR', 'R04.c3j': 'SC', 'R04.c5g': 'MB', 'R09.engine': 'IN', 'R09.mb': 'MB', 'R09.kernel': 'GO', 'COUNT': 'IN', 'R04.closer': 'IN'}
SLICE = {'T0.in': 'T0', 'T0.mb': 'T0', 'T0.obs': 'T0', 'COUNT': 'COUNT', 'R04.closer': 'S-R04'}
for t in LANE:
    if t.startswith('R0'): SLICE[t] = 'S-' + t[:3]
# ---- landings (PR number inside a track); default 1
L2 = {'R04.c2d': {2: ['B37.16']},
      'R04.c3': {1: ['B52.03', 'B28.02', 'B28.05', 'S-R04.c3.07'], 2: ['B28.04', 'B28.08', 'B28.09', 'B50.01', 'B50.02', 'B51.20']},
      'R04.c3j': {1: ['S-R04.c3.06', 'S-R04.c3.01']},
      'R04.c4': {1: ['B22.28', 'B22.29', 'B22.30', 'B22.31']},
      'R04.c6': {1: ['B22.06', 'B22.07', 'B22.08', 'B22.09', 'B22.13', 'B98.33', 'B47.08', 'B11F1.01']},
      'R01.era': {1: ['B38.04', 'B38.05', 'B38.57', 'B38.58', 'B38.59', 'B38.60', 'B38.62', 'B38.63', 'B38.64'], 2: ['B11F2.02', 'B11F2.03', 'B11F2.05', 'B11F2.06', 'B11F2.07', 'B11F2.08', 'B11F2.09']},
      'R01.motion': {2: ['B51.05', 'B51.07', 'B51.10', 'B51.13', 'B51.14', 'B51.15']},
      'R04.c1': {2: ['B38.74', 'B38.75', 'B38.76', 'B38.77']},
      'R08.in': {1: ['S-R08.01', 'S-R08.02', 'S-R08.03', 'B51.17', 'S-R08.04']},
      'T0.in': {1: ['B52.01', 'B52.02', 'T0.06']},
      'R05.del': {2: ['S-R05.06']}}
LAST = {'R04.c2d': 2, 'R04.c3': 3, 'R04.c3j': 2, 'R04.c4': 2, 'R04.c6': 2, 'R01.era': 3, 'R01.motion': 2, 'R04.c1': 2, 'R08.in': 2, 'T0.in': 2, 'R05.del': 2}
LAND = {}
for h, t in TRACK.items():
    n = 1
    if t in L2:
        named = {x: k for k, v in L2[t].items() for x in v}
        if h in named: n = named[h]
        else:
            ks = set(L2[t])
            n = LAST[t] if (1 in ks) else 1      # tracks that name landing 1 put the rest last; others put the rest first
    LAND[h] = n
def node(h):
    t = TRACK[h]
    return f'{t}/{LAND[h]}' if t in LAST else t
# ---- edges for positions with no v14 DEPENDS ON line, and edges a card states (kind HARD = merge order, READ = read-gate)
EXTRA = [
 ('S-R01.motion.02', 'B28.09', 'HARD', 'a raising act is read after covenants are drawn'),
 ('S-R01.motion.03', 'S-R08.02', 'READ', 'read on the repaired slate (a reading, not a merge order: `R08.in/1` is roster rows)'),
 ('S-R01.motion.04', 'B21s.04', 'HARD', 'the duty kind is placed with the strife instrument'),
 ('B51.01', 'S-R04.c3.07', 'HARD', 'one function, `proceeding_input`: c3 first'),
 ('B51.06', 'S-R04.c3.07', 'HARD', 'one function, `proceeding_input`: c3 first'),
 ('B51.06', 'B98.29', 'READ', 'its line reads once a B38.59 condition can open'),
 ('B38.59', 'B98.29', 'READ', '`dearth` has no emitter until the year\'s spell is drawn'),
 ('S-R04.c3.06', 'S-R08.02', 'READ', 'read on the repaired slate (a reading, not a merge order: `R08.in/1` is roster rows)'),
 ('S-R04.c3.07', 'B52.03', 'HARD', 'after the `test_cr27_lie` repair'),
 ('S-R04.c3.01', 'S-R04.c3.06', 'HARD', 'in-track order'),
 ('B28.36', 'S-R04.c3.06', 'READ', 'a re-reading: why the in-scope openers never attempt `open_case`, read once the formation decline is on `main`'),
 ('B38.03', 'B11F2.03', 'READ', 'its gate step 2 reads the span column against CR-97\'s control (CHALLENGE I6)'),
 ('B38.03', 'B11F2.06', 'READ', 'CR-99\'s strife guard, read with the same gate'),
 ('B28.03', 'B43.11', 'HARD', 'the order\'s draw follows the writ row'),
 ('S-R04.c2.02', 'S-R08.02', 'READ', 'read on the repaired slate (a reading, not a merge order: `R08.in/1` is roster rows)'),
 ('S-R04.c2.05', 'S-R04.c3.01', 'READ', 'waits on an election\'s `determine`'),
 ('S-R04.c2.01', 'S-R08.03', 'READ', 'read on the repaired slate (a reading, not a merge order: `R08.in/1` is roster rows)'),
 ('S-R04.c4.05', 'B22.29', 'HARD', 'the retreat edits the field fold after `field_defender`'),
 ('S-R04.c4.05', 'B23.09', 'HARD', 'in-track order (the Won fold)'),
 ('S-R04.c5.01', 'S-R08.02', 'READ', 'read on the repaired slate (a reading, not a merge order: `R08.in/1` is roster rows)'),
 ('S-R04.c6.05', 'B11F1.09', 'HARD', 'in-track order'),
 ('S-R08.04', 'S-R08.02', 'HARD', 'in-track order: the temperature is re-derived on the repaired slate'),
 ('S-R08.04', 'S-R08.03', 'HARD', 'in-track order'),
 ('B98.38', 'B52.05', 'HARD', 'the contact table is re-measured once on the stale base before a second track moves its inputs'),
 ('B30.03', 'B52.06', 'HARD', 'the field goldens are re-recorded once on the stale base before a second track moves them'),
 ('AUD-L09b-05', 'B22.29', 'HARD', 'in-track order (after the first PR)'),
 ('B52.04', 'T0.06', 'HARD', 'in-track order: the list first'),
 ('T0.05', 'T0.06', 'HARD', 'in-track order: the list first'),
 ('S-R03.03', 'B52.02', 'HARD', 'it cites the row B52.02 renames'),
 ('B11F2.02', 'B11F1.01', 'HARD', '`site_owner` and `faction_q.owner_of` (CR-106) are B11F1.01\'s; the carried line names them by batch'),
 ('B51.05', 'B11F2.07', 'HARD', '`flow_stakes_within` is B11F2.07\'s; the carried line names it by batch'),
 ('B32.04', 'B28.09', 'HARD', '`covenant_in_force` is B28.09\'s; the carried line names it by batch'),
 ('B39.11', 'B36.16', 'HARD', 'the arc reader\'s entry; the carried line names it by batch'),
 ('B98.55', 'B22.16', 'HARD', '`standing_ration` is B22.16\'s; the carried line names it by batch'),
 ('B27.17', 'B32.05', 'READ', '`construe` is live only once the instruments registry has merged'),
 ('B28.31', 'S-R04.c3.01', 'READ', 'its reading needs `determine` executing'),
 ('B51.20', 'S-R04.c3.06', 'READ', 're-read after the formation decline lands; cut if that closes the gap'),
 ('S-R04.c6.03', 'S-R04.c6.05', 'READ', 're-read when the walk flips'),
 ('B11F1.09', 'B50.02', 'READ', 'relief by `requisition` is refused until the licence route exists'),
 ('B11F1.08', 'B51.17', 'HARD', 'after the larder row'),
 ('B44.02', 'S-R04.c3.01', 'HARD', 'its gate fails until a matter is docketed'),
 ('B98.48', 'S-R04.c3.01', 'READ', 'no sentence is pronounced until a matter is docketed'),
 ('B38.07', 'B38.04', 'HARD', 'reads `believed_holder`'),
 ('S-R02.03', 'S-R08.02', 'READ', 'read on the repaired slate (a reading, not a merge order: `R08.in/1` is roster rows)'),
 ('B98.08', 'S-R08.02', 'READ', 'read on the repaired slate (a reading, not a merge order: `R08.in/1` is roster rows)'),
 ('S-R03.01', 'S-R08.02', 'HARD', 'a design row: it reads the cross-verb repeat table on the repaired slate before it is written'),
 ('S-R03.02', 'S-R03.01', 'HARD', 'in-track order'),
 ('S-R05.06', 'B36.09', 'HARD', '`Date.fired` is deleted after the calendar edit'),
 ('S-R09.mb.02', 'B52.05', 'HARD', 'after the contact table'),
 ('S-R09.mb.02', 'B52.06', 'HARD', 'after the field goldens'),
 ('B19.67', 'S-R09.mb.02', 'HARD', 'in-track order'),
 ('S-R09.mb.03', 'S-R09.mb.02', 'HARD', 'in-track order'),
 ('S-R09.mb.04', 'S-R09.mb.03', 'HARD', 'in-track order'),
 ('B22.36', 'B19.68', 'HARD', 'after the multiplier leaves'),
 ('GO.07e', 'B41.04', 'HARD', 'on the public encoder'),
 ('GO.08', 'GO.07e', 'HARD', 'the pipe'),
 ('GO.08', 'B41.13', 'HARD', 'the contract freeze'),
 ('GO.04', 'GO.03', 'HARD', 'the vectors'),
 ('B38.76', 'B36.06', 'HARD', '`chronicle.py::lines` after the readers'),
 ('B39.12', 'B36.16', 'HARD', '`arc.py` after the readers'),
 ('B38.71', 'B36.14', 'HARD', '`storybar.py` `SHAPES`, `ARMS` after the readers'),
 ('B21s.04', 'B36.02', 'HARD', '`strife.py` after the readers'),
 ('B37.04', 'B36.17', 'HARD', '`aperture.py` after the readers (the death census)'),
 ('S-R01.readers.01', 'T0.02', 'HARD', 'it composes on the L and D reader'),
 ('S-R06.ch.04', 'S-R08.02', 'READ', 'read on the repaired slate (a reading, not a merge order: `R08.in/1` is roster rows)'),
 ('S-R07.02', 'B38.07', 'READ', 'HELD for the `_bond` ruling'),
 ('B23.18', 'B22.29', 'HARD', 'the field fold'),
 ('S-R07.01', 'B23.18', 'READ', 'R-07.c reads a fought field with the loser\'s write'),
 ('S-R07.01', 'B22.29', 'READ', 'R-07.c reads a fought field'),
 ('B37p.03', 'B37.10', 'READ', 'an estate passes only once a holder dies'),
 ('B32.33', 'B37.10', 'READ', 'a landed claim follows a death'),
]

# ---- edges on a DEPENDS ON line that are not merge-order edges (read at the clause; see CHECKS)
OVERRIDE = {
 ('B19.71', 'B19.67'): ('NOT', 'a re-run rule, not a dependency'),
 ('B51.06', 'B51.15'): ('NOT', '"(lane order)": v14\'s one-batch queue, dropped with it'),
 ('B22.05', 'B22.16'): ('NOT', 'its own text: "until then" the term reads false; B22.05 lands first'),
 ('B22.05', 'B22.21'): ('NOT', 'its own text: "until then" the recall arm reads nothing; B22.05 lands first'),
 ('B22.05', 'B22.26'): ('NOT', 'its own text: "until then" the recall arm reads nothing; B22.05 lands first'),
 ('B37.19', 'B37.08'): ('NOT', 'its own text: B37.08 lands after it'),
 ('B38.57', 'B38.59'): ('NOT', 'named as the user of a deferred row\'s symbol, not as a dependency'),
 ('B38.51', 'B38.82'): ('NOT', 'its own text: B38.82 is built after it'),
 ('B22.29', 'B23.05'): ('NOT', 'its own text: an absent term, not a blocker'),
 ('B22.29', 'B28.08'): ('NOT', 'ships with the leave clause reading "no leave" until then'),
 ('B22.29', 'B28.10'): ('NOT', 'named as a precedent in the same clause'),
 ('B44.06', 'B22.01'): ('NOT', 'cited as a precedent'),
 ('B45.03', 'B98.94'): ('NOT', 'a register row naming the item it describes'),
 ('B51.52', 'B32.01'): ('READ', 'a design file; "through Batch B38"; it reads the registry once merged'),
 ('B51.52', 'B32.05'): ('READ', 'a design file; "through Batch B38"; it reads the registry once merged'),
 ('B51.52', 'B32.02'): ('READ', 'a design file; "through Batch B38"; it reads the registry once merged'),
 ('B51.52', 'B32.03'): ('READ', 'a design file; "through Batch B38"; it reads the registry once merged'),
 ('B51.52', 'B32.04'): ('READ', 'a design file; "through Batch B38"; it reads the registry once merged'),
 ('B41.13', 'B41.08'): ('NOT', 'the freeze covers the contract half: `godot_decision.md` section 7 steps 6 and 9, recorded as `ED-GO-0010`, place B41.13 with the contract items and the behaviour pins at THE COUNT'),
 ('B41.13', 'B41.09'): ('NOT', 'the same decision; the `halts` roster B41.09 builds is added under B41.13\'s own rule (a change to a contract item writes an `ED-GO-` row)'),
 ('B41.13', 'B41.10'): ('NOT', 'the same decision; a behaviour pin re-runs `--build` in its own commit and writes no ledger row'),
 ('B98.94', 'B45.03'): ('NOT', 'it names a register row\'s text (H-483), which T0.03 edits; B98.94 cites the row by id and reads the realm'),
 ('B51.18', 'B51.17'): ('READ', 'a reading: `requisition` through a seat is read once the larder row is on `main`'),
}
def all_edges():
    """(a, d, kind, why) over placed, not-HELD positions: a needs d."""
    out = []
    for h in sorted(TRACK):
        if h in HELD or h not in FILES: continue
        for d in dep_edges_full(h):
            if d in TRACK and d not in HELD:
                k, w = OVERRIDE.get((h, d), ('HARD', 'DEPENDS ON'))
                out.append((h, d, k, w))
    for a, d, k, w in EXTRA:
        if (a, d) not in {(x, y) for x, y, _, _ in out}: out.append((a, d, k, w))
    return out
