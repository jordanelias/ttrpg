"""Second Fable: the named-reds table of section 4.2, from one run of every lane on the branch tree."""
import re, os, collections
R = 'reds/'
def fails(name):
    p = R + name + '.txt'
    if not os.path.exists(p): return None, None
    t = open(p).read()
    ids = [re.sub(r' - .*', '', l[7:]).strip() for l in t.split('\n') if l.startswith('FAILED ') or l.startswith('ERROR ')]
    last = [l for l in t.strip().split('\n') if re.search(r'\d+ (passed|failed)', l)]
    return ids, (last[-1].strip('= ') if last else None)
PIN = set(l.strip() for l in open(R + 'shipped_pin_ids.txt') if '::' in l) if os.path.exists(R + 'shipped_pin_ids.txt') else set()
OWN = [  # (regex on test id, owner, why)
 (r'tests/valoria/test_export_mb_contact\.py', 'B52.05 (`T0.mb`)', 'the stored duel fingerprint is not the engine\'s; the re-measure and export repair it'),
 (r'test_mass_battle_partition\.py::test_partition_same_cells', 'B19.67, B19.68 (`R09.mb`)', 'row 1, both roles: DECLARED red under `ED-MB-0104` (`HANDOFF_MB.md`, Open row 1)'),
 (r'test_mass_battle_partition\.py::test_size_two_to_one', 'B19.67, B19.68 (`R09.mb`)', 'row 3: DECLARED red under `ED-MB-0104`'),
 (r'test_mass_battle_partition\.py::test_no_certain_matchup', 'B19.67, B19.68 (`R09.mb`)', 'row 5: DECLARED red under `ED-MB-0104`'),
 (r'test_mass_battle_partition\.py::test_shape_one_rank', 'B19.67, B19.68 (`R09.mb`)', 'row 2: moved by PR #659, the nominal grid (`9dd9455b7`; PR #688\'s bisect); not on the `ED-MB-0104` list, but `HANDOFF_MB.md`\'s nominal-grid row (`ED-MB-0102`) routes the partition rows to B19.67 and .68'),
 (r'test_strife_execution\.py', 'T0.05 (`T0.in/2`)', 'they fail at `fight` formation on the held party; red before PR #682; never bisected'),
 (r'test_cr17_odds_weighting', 'S-R08.02, S-R08.04 (`R08.in/1`)', 'the "largest" clause is red at every grid value until the slate is repaired'),
 (r'test_cr27_lie', 'B52.03 (`R04.c3/1`)', 'the hearer rule moved on purpose (B49.04); the fixture is repaired'),
 (r'test_cr37_deposition', 'B52.04 (`T0.in/2`)', 'bisect; a rate over draws, or revert the mover'),
 (r'test_scene_sequence\.py', 'B52.01 (`T0.in/1`)', 'a stale realm literal outside the marker (`ONE_INTERACTION_SEASON_1`)'),
 (r'test_cp_t03_08|test_cr28_propositions_heard|test_sc_hearing_sitting|test_u7_own', 'T0.05 (`T0.in/2`)', 'never bisected (PR #688, Since "Not bisected")'),
 (r'test_cr81_realm_acquaintances|test_cp_t09_allegiance|test_in12_give_rung|test_vb_d_orders', 'T0.05 (`T0.in/2`)', 'bisected by PR #688 to B49.04 (`7c0108b31`), the mover of `test_cr27_lie` too: repair the fixture if the rule moved on purpose, or revert'),
 (r'test_in10_record_operands', 'T0.05 (`T0.in/2`)', 'bisected by PR #688 to B49.02 (`275715691`)'),
 (r'test_odds_of', 'T0.05 (`T0.in/2`)', 'bisected by PR #688 to B49.07 (`c8060340e`), the mover of `test_cr37_deposition` too'),
 (r'test_in53_vacancy_need', 'T0.05 (`T0.in/2`)', 'bisected by PR #688 to B49.08 (`701c32b81`)'),
 (r'test_scene_store', 'T0.05 (`T0.in/2`)', 'red from the merge of `main` into the PR #672 branch (`ab43f4037`), green on both tips: an interaction (PR #688)'),
 (r'test_in12_arrest|test_sc01_the_bar|test_sc_hearing_ballots', 'T0.05 (`T0.in/2`)', 'bisected by PR #688 to PR #677 (`81e389745`)'),
 (r'test_season_shape', 'T0.05 (`T0.in/2`); B52.02 for the duplicate hole ids', 'bisected by PR #688 to PR #677 (`81e389745`): the row count, the alignment sweep, graded-by-contest'),
]
def owner(tid):
    if tid in PIN: return 'B52.01 (`T0.in/1`)', 'a stored realm pin (`shipped_pin`; deselected in lane runs and in CI): stale, re-recorded once'
    for pat, o, w in OWN:
        if re.search(pat, tid): return o, w
    return '**unowned**: T0.05 (`T0.in/2`) bisects it', 'not named by any row, verifier or PR read for this plan'
def md():
    out = []; rows = collections.OrderedDict(); notes = []
    for name, cmd in (('valoria', '`python -m pytest tests/valoria -q -n auto`'), ('season', '`python -m pytest engine/season/tests -q -n auto --dist worksteal`'), ('engine', '`python -m pytest engine/tests -q`')):
        ids, last = fails(name)
        tm = open(R + name + '.time').read().strip().split('wall ')[-1] if os.path.exists(R + name + '.time') else None
        if ids is None or last is None: notes.append(f'{cmd}: **not finished when this was written**; its reds are listed from the verifiers\' runs (V05, V11) and PR #688, marked so'); continue
        notes.append(f'{cmd}: {last}' + (f' (wall {tm})' if tm else ''))
        for t in ids:
            o, w = owner(t)
            f = t.split('::')[0]
            rows.setdefault((f, o, w), []).append(t.split('::', 1)[1] if '::' in t else t)
    npin = sum(len(ts) for (f, o, w), ts in rows.items() if 'stored realm pin' in w)
    L = ['One run of every lane on the branch tree at `8e3b90c` (2026-12-15, `PYTHONHASHSEED=0`, four cores; this is the reading T0.06 re-takes on the adopting commit). ' + ' '.join(n + '.' for n in notes) + f' {sum(len(ts) for ts in rows.values())} tests are red; {npin} of them are stored realm pins, which lane runs and CI deselect. Every red, with its owner or the ruling that declares it (commit ids from PR #688\'s bisect table; a shallow clone cannot open them):', '',
         '| test file | tests red | owner | why it is red, or the ruling that declares it |', '|---|---|---|---|']
    for (f, o, w), ts in rows.items():
        names = ', '.join(f'`{x[:70]}`' for x in ts[:4]) + (f' and {len(ts) - 4} more' if len(ts) > 4 else '')
        L.append(f'| `{f}` | {len(ts)}: {names} | {o} | {w} |')
    return L, notes, rows
if __name__ == '__main__':
    L, notes, rows = md()
    print('\n'.join(L)[:3000]); print(len(rows))
