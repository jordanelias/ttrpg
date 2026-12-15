"""Generated pieces: text helpers, the PR graph, the seats table, sections 2 to 4."""
import re, collections, json
from final_map import *
from final_map import MOVES, R1_MOVES, NEW, DONE, CUT_NEW, OVERRIDE
from base import dep_edges_full
HID = sum(len([d for d in set(dep_edges_full(h)) - set(dep_edges(h)) if d in CENSUS]) for h in CENSUS)
import dag
from rows2 import FINAL, BYTRACK
from where2 import WS, CLASH
from trk import TRK, LANE_INTRO, LANE_ORDER, TRACK_ORDER

TAG = re.compile(r'\s*\[(?:from )?(?:H\d{3}|V\d\d|ERS|PR #6|PC688)[^\]]*\]')
def clean(s):
    """Strip review provenance tags (keeping the sentence whole); remap section numbers to v16's."""
    out = []; pos = 0
    for m in TAG.finditer(s):
        out.append(s[pos:m.start()])
        before = ''.join(out).rstrip()[-1:]
        after = s[m.end():].lstrip()[:1]
        if after and after not in '|.;,:)' and before and before not in '.;:,(|':
            out.append(';')
        pos = m.end()
    out.append(s[pos:])
    s = ''.join(out)
    s = s.replace('§6.1', '§9.1')
    s = re.sub(r'(?<!` )§7(?= C\d| item|\)|\'s|,|\.| \(|;| at zero)', '§11', s)
    s = re.sub(r'(?<!` )(?<!v14 )(?<!v15 )§6(?=\)|\'s|:|,| )', '§9', s)
    s = re.sub(r'(?<!` )(?<!v14 )§8(?=\)|,| )', '§12', s)
    s = re.sub(r'(?<!` )(?<!plan )§2(?=\'s| row|\)| neither)', '§6', s)
    s = s.replace('plan §2 prose', 'plan §6 prose')
    s = s.replace('| `valoria-game` | §7 step 4 |', '| `valoria-game` | `godot_decision.md` §7 step 4 |')
    s = s.replace('write set §1.4.11', 'write set below').replace('§1.4.11', 'its write set')
    s = s.replace('  ', ' ')
    return s

# ---------------- the PR graph
NODES, G, WHY = dag.build_full()
LAY, PRED = dag.layers(NODES, G)
CYC = dag.sccs(NODES, G)
EXTERNAL = {'R04.c1g', 'R09.kernel'}
def reach(G):
    R = {}
    def go(u):
        if u in R: return R[u]
        s = set()
        for v in G[u]: s |= {v} | go(v)
        R[u] = s; return s
    for n in list(NODES): go(n)
    return R
RCH = reach(G)
# arrows that are not the two rules and not implied by another path
RULE = lambda a, b: a in ('T0', 'T0.in', 'T0.mb', 'T0.obs') and b == 'T0' or a == 'T0' and all('rule' in w for w in WHY[(a, b)]) or a == 'R08.in/1' and all('rule' in w for w in WHY[(a, b)])
def reduced():
    out = []
    for a in sorted(G):
        for b in sorted(G[a]):
            if all(w.startswith('rule') or w.startswith('the trunk') for w in WHY[(a, b)]): continue
            # implied by another path a -> x -> b ?
            if any(b in RCH.get(x, ()) for x in G[a] if x != b): 
                implied = True
            else: implied = False
            out.append((a, b, implied))
    return out
ARROWS = reduced()
def why_text(a, b, n=3):
    ws = [w for w in WHY[(a, b)] if not w.startswith('rule')]
    return '; '.join(ws[:n]) + (f' (+{len(ws)-n})' if len(ws) > n else '')
def preds(n):
    return sorted(a for a in G if n in G[a])
def direct_waits(n):
    """Predecessors of n not implied through another predecessor."""
    ps = preds(n)
    return [p for p in ps if not any(p in preds2 for q in ps if q != p for preds2 in [set(a for a in NODES if q in RCH.get(a, ()))])]
NPR = len([n for n in NODES if n != 'T0' and n not in EXTERNAL])
CP = max(LAY.values()) + 1

def tr_of(n): return n.split('/')[0]
def handles_in_pr(n):
    return sorted(h for h in TRACK if h not in HELD and TRACK[h] not in ('COUNT', 'R04.closer') and node(h) == n)
CLOSE_TIME = {'S-R05.06', 'S-R08.04', 'S-R04.c4.03', 'S-R07.01', 'B52.99'}

# ---------------- needs / provides by handle
EDGES = all_edges()
NEEDS = collections.defaultdict(list); GIVES = collections.defaultdict(list); READS = collections.defaultdict(list)
for a, d, k, w in EDGES:
    if TRACK[a] in ('COUNT', 'R04.closer') or TRACK[d] in ('COUNT', 'R04.closer'): continue
    if node(a) == node(d): continue
    if k == 'HARD' and TRACK[a] != TRACK[d]:
        NEEDS[TRACK[a]].append((a, d, w)); GIVES[TRACK[d]].append((a, d, w))
    elif k == 'READ':
        READS[TRACK[a]].append((a, d, w))

def fmt_handles(hs):
    return ', '.join(hs)

# ---------------- seats table (hand rows + generated clashes)
HOT = [
 ('`rosters.yaml`', '`occasion_answers` existing rows, `narrows:` rows, `steps:`', 'R08.in', '—', 'others never edit an existing row'),
 ('same', '`occasion_answers` new rows', 'the track that needs the row', 'R01.motion (S-R01.motion.03), R04.c2 (S-R04.c2.01), R04.c3 (B27.32), R04.c6 (B11F1.08), R04.c7 (B26.18)', 'appended at the block\'s end after `R08.in/1`; keep both on conflict'),
 ('same', '`strife_kinds.lists`', 'R01.motion', 'R04.c3, R04.c4w', 'a kind is appended once by the track that emits it; moving a kind between lists is R01.motion\'s'),
 ('same', 'any other block (`graded_tasks`, `referent_classes`, `record_kinds`, `choice_sourced`, `contest_owed`, `covert_kinds`, `observation_terms`)', '—', 'the tracks listed below', 'append-only blocks: append at the block\'s end, keep both on conflict'),
 ('`verb_table.yaml`', 'one row per verb', 'the track §6 names', '—', 'edit your verbs\' rows only; new rows at the family block\'s end; deletions only by R05.del'),
 ('`data/fixtures.py`', 'one `Fixtures` field per setting', 'the track whose row names it', 'twenty tracks', 'distinct fields; S-R05.01 deletes only fields no other track names; `rival_gain` is R07.ch\'s (B98.16 keeps it on)'),
 ('same', '`withheld_verbs` (one key)', 'R04.c4', 'R04.c6 (`craft`), R04.c7 (B26.06, .10, .13)', 'each track removes only its own verbs, one unmerged splice at a time; S-R05.06 deletes the key once empty'),
 ('`queries/world_q.py`', '`questions_for`', 'R08.in', 'R01.motion, R04.c2, R04.c3, R04.c4, R04.c7', 'a named term appended at the end, one unmerged splice at a time, after `R08.in/1`; other functions by function, new functions appended'),
 ('`decision/choose.py`, `decision/options.py`', '`OCCASION_NARROWS`, `opening_set`, temperature, scoring', 'R08.in', 'choose: R01.motion, R02.ch, R03.in, R04.c5; options: R01.motion, R04.c2, R04.c3, R04.c4, R04.c4w, R04.c5, R04.c7', '**`R08.in/1` merges first** (fixed); then one unmerged splice at a time in `opening_set` (free)'),
 ('`arrangements.yaml`, `data/arrangements.py`', 'all', 'R01.motion', 'R04.c3', 'one owner: R04.c3 submits B28.04\'s `petition_venue` rows by name to R01.motion, which appends them'),
 ('`npcs.yaml`', 'keys per person', '—', 'R04.c2d (ages, `home:`), R04.c4 (members resident, S-R04.c4.01)', 'append-only rows keyed by person; one key set by two tracks is STOPPED'),
 ('`references/npc_registry.yaml`', '`manner:` keys', 'R06.ch (S-R06.01)', '—', 'one owner'),
 ('`loop/calendar.py`', '`Date` due test; `Date.fired`', 'R03.in', 'R05.del (S-R05.06 deletes `Date.fired`)', '**R03.in merges first** (fixed)'),
 ('`loop/matter.py`', '`matter()`', 'R04.c2d (the body pass, the spell)', 'R01.motion (the matured-term close, S-R01.motion.04); R04.c3 (the docket producer: a new function); R04.c4 and R04.c6 (provisioning and stock hunks)', 'one owner of the body pass; each other track names its hunk in its first commit; one unmerged splice at a time (free order)'),
 ('`harness/storybar.py`, `strife.py`, `arc.py`, `chronicle.py`, `aperture.py`', 'the functions on R01.readers\' card', 'T0.obs, then R01.readers', 'R01.motion, R04.c1, R04.c2d', '**T0.obs, then R01.readers, merge first** (fixed); the others then add or edit by function'),
 ('`references/test_lane_caps.yaml`, `references/season_test_suites.yaml`, `conftest.py`', 'lines', '—', 'every track adding a test file; T0.in (`shipped_pin` marker), R05.del (`_build_the_layer`)', 'append-only; keep both on conflict; each track names its added warrant lines in its PR body'),
 ('`references/module_contracts.yaml`, `descriptor_registry.yaml`, `troops.yaml`', 'rows', '—', 'the tracks whose write sets list them', 'by key; `troops.yaml`: R09.mb before `R04.c4/2` (fixed)'),
 ('`engine/engine_params/*.json`', 'generated', '—', 'all', 'never hand-merge: take `main`\'s and re-run its exporter on the merged source'),
 ('`engine/engine_params/mb_contact.json`, `tools/ci_golden_modes_check.py`', 'the contact table; `FIELD_PINS`', 'T0.mb', 'R09.mb', 'T0.mb first (fixed); R09.mb reads, S-R09\'s closer re-records (§1.3)'),
 ('`hole_register.yaml`', 'rows by id', 'T0.in renames and trims first', 'all', 'append-only, own block only'),
 ('`requirements.yaml`', 'a row\'s `holds`/`status`/`reading`/`argv`', 'that row\'s closer', '—', 'union rule (d); S-R06\'s closer deletes R-06.c and R-06.b; B22.35\'s own re-pin and reading lines are void (§1.3)'),
 ('`_realm_goldens.py`, `results.json`', '—', 'closers only (the trunk\'s close once)', '—', 'union rule (d)'),
 ('permanent surface: ED ledgers, `references/id_reservations.yaml`, `references/restructure_ledger.md`, `CURRENT.md`, handoffs', '—', 'each track appends', 'all', 'append-only, own ids only, keep both'),
]
BLOCKS = {'graded_tasks', 'referent_classes', 'record_kinds', 'choice_sourced', 'contest_owed', 'covert_kinds', 'observation_terms', 'occasion_answers'}
def clash_rows():
    out = []
    for (f, i), v in CLASH:
        fs = f.replace('engine/season/', '')
        if i == 'emits_on_refusal': kind = 'a key name in different verb rows: no clash'
        elif i in BLOCKS: kind = 'append-only block'
        elif f.endswith('.yaml'): kind = 'one row'
        elif f.endswith('fixtures.py'): kind = 'one setting'
        else: kind = 'one function'
        byn = collections.defaultdict(list)
        for t, hs in v.items():
            for h in hs: byn[node(h)].append(h)
        if i == 'proceeding_input': byn['R04.c3/1'].append('S-R04.c3.07')
        pref = {'contest_input': 'R04.c3/1', 'proceeding_input': 'R04.c3/1'}.get(i)
        parts = sorted(((0 if n == pref else 1, LAY.get(n, 99), n, tr_of(n), sorted(hs)) for n, hs in byn.items()))
        parts = [p[1:] for p in parts]
        fixed = all(parts[k + 1][1] in RCH.get(parts[k][1], ()) for k in range(len(parts) - 1))
        order = ', then '.join(f'`{p[1]}` ({", ".join(p[3])})' for p in parts)
        if kind.startswith('append-only') or kind.startswith('a key name'): rule = kind
        else: rule = f'{kind}; ' + ('**fixed**' if fixed else 'free')
        out.append((f'`{fs}::{i}`', order, rule))
    return out
def seats_md():
    L = ['| file (under `engine/season/` unless rooted) | key or function | owner | others | rule |', '|---|---|---|---|---|']
    L += [f'| {a} | {b} | {c} | {d} | {e} |' for a, b, c, d, e in HOT]
    L += ['', f'**Every identifier that two or more tracks\' rows name** ({len(CLASH)}; read by script from the `WHERE` lines at `81e389745` and the owner cells of new rows, under this plan\'s track map; the first PR listed owns the function or key; a `WHERE` line that names a function loosely may hide a clash only a track\'s first commit reveals):', '',
          '| identifier | PRs that edit it, in order (rows) | kind; order |', '|---|---|---|']
    L += [f'| {a} | {b} | {c} |' for a, b, c in clash_rows()]
    return '\n'.join(L)
if __name__ == '__main__':
    print('NPR', NPR, 'CP', CP, 'cycles', CYC)
    for a, b, imp in ARROWS:
        if not imp: print(f'  {a} -> {b}: {why_text(a,b)}')
    print(len([1 for x in ARROWS if not x[2]]), 'non-implied arrows;', len(ARROWS), 'in all')
    print(seats_md()[-1500:])
