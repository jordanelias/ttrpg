"""Mechanical checks on the WRITTEN plan files. Output goes verbatim into CHECKS.md."""
import re, glob, json, collections, subprocess, sys, io, datetime, yaml
from final_map import *
from final_map import OVERRIDE, MOVES
from base import dep_edges_full, gate_edges, clause
import dag, disp
from rows import handles_of
from where2 import CLASH
REPO = '/home/user/ttrpg/'
PARTS = sorted(glob.glob(REPO + 'proposals/2026-12-15-workplan-v16-definitive*.md'))
TXT = {p.split('/')[-1]: open(p).read() for p in PARTS}
ALL = '\n'.join(TXT[k] for k in sorted(TXT))
buf = io.StringIO()
def P(*a): print(*a, file=buf)
def head(n, title, cmd): P(f'\n## Check {n}. {title}\n\nMethod: {cmd}\n\n```')
def tail(cannot): P('```\n\nWhat it cannot see: ' + cannot)

# ---------- parse the plan: handle -> (track, PR)
PT = {}; PPR = {}; dup = []
cur = None; multi = False
for fn in sorted(TXT):
    for ln in TXT[fn].split('\n'):
        m = re.match(r'#### `([^`]+)` · ', ln)
        if m: cur = m.group(1); multi = False; continue
        if ln.startswith('#### S-R04\'s closer'): cur = 'R04.closer'; multi = False; continue
        if ln.startswith('## 8. After the nine'): cur = 'COUNT'; multi = False; continue
        if ln.startswith('## 9.'): cur = None
        if cur is None or not ln.startswith('|'): continue
        c = [x.strip() for x in ln.strip().strip('|').split(' | ')]
        if c[0] == 'handle': multi = (c[1] == 'PR'); continue
        if not re.match(r'(B\d|S-R0\d\.|GO\.|T0\.)', c[0]): continue
        hs = handles_of(c[0])
        prmap = {}
        if multi:
            cell = c[1]
            if cell == '—': prmap = {h: LAND.get(h, 1) for h in hs}
            elif re.fullmatch(r'\d', cell): prmap = {h: int(cell) for h in hs}
            else:
                rest = None
                for part in cell.split(';'):
                    k, v = part.strip().split(':', 1); k = int(k)
                    if v.strip() == 'the rest': rest = k
                    else:
                        for h in v.split(','): prmap[h.strip()] = k
                for h in hs: prmap.setdefault(h, rest)
        for h in hs:
            if h in PT: dup.append(h)
            PT[h] = cur; PPR[h] = prmap.get(h, 1)
for h in ('B44.08', 'B47.01', 'B45.03'):
    if re.search(r'Absorbs B44\.08, B47\.01, B45\.03', ALL): PT.setdefault(h, 'T0.in'); PPR.setdefault(h, 1)

P(f'# CHECKS on workplan v16 (definitive)\n\nRun {datetime.date(2026, 12, 15).isoformat()} on the working tree of branch `claude/v16-integration-1781499000` (`main` `e041d6b` plus evidence commits; HEAD `' + subprocess.run(['git', '-C', REPO, 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip() + '`), by `checks.py` over the four written plan files. Every block below is the script\'s output, verbatim. The scripts are in the session scratchpad (`v16final/`): `base.py` (v14 text and edge readers), `final_map.py` (the track map and the hand-stated edges), `dag.py`, `where2.py`, `disp.py`, `checks.py`.')
P('\nFiles checked: ' + ', '.join(f'`{k}` ({TXT[k].count(chr(10))} lines)' for k in sorted(TXT)))

# 1
head(1, 'Placed handles: count and uniqueness', 'parse every row table under a `#### track` heading in the plan (and §8\'s tables); expand handle cells; compare with the track map the graph was computed from')
P('handles parsed from the plan      :', len(PT))
P('handles in the track map           :', len(TRACK))
P('placed more than once in the plan  :', sorted(set(dup)) or 'NONE')
P('in the map, not in the plan        :', sorted(set(TRACK) - set(PT)) or 'NONE')
P('in the plan, not in the map        :', sorted(set(PT) - set(TRACK)) or 'NONE')
P('track differs (plan vs map)        :', sorted(h for h in PT if h in TRACK and PT[h] != TRACK[h]) or 'NONE')
P('PR number differs (plan vs map)    :', sorted(h for h in PT if h in TRACK and TRACK[h] in LAST and PPR[h] != LAND[h]) or 'NONE')
P('by track:', ', '.join(f'{t} {n}' for t, n in sorted(collections.Counter(PT.values()).items())))
P('of them v14 census rows            :', len([h for h in PT if h in CENSUS]), '| rows no v14 batch owns:', len([h for h in PT if h not in CENSUS]), '| HELD:', len([h for h in PT if h in HELD]))
tail('a handle written in prose and not in a row table; B44.08, B47.01 and B45.03 are counted from T0.03\'s "Absorbs" clause.')

# 2
E = all_edges()
nodes, G, why = dag.build_full()
R = {}
def go(u):
    if u in R: return R[u]
    s = set()
    for v in G[u]: s |= {v} | go(v)
    R[u] = s; return s
for n in list(nodes): go(n)
head(2, 'Every DEPENDS ON edge and every card-stated edge, classified', 'whole `DEPENDS ON` line of each scheduled v14 row at 81e389745 (no cut at EXISTS-IN-TREE), plus the edges new rows\' cards state; classified under the plan\'s track and PR assignment')
cls = collections.Counter(); unord = []
for a, d, k, w in E:
    if PT.get(a) in ('COUNT', 'R04.closer') or PT.get(d) in ('COUNT', 'R04.closer'): cls['to or from close-time rows (THE COUNT, S-R04\'s closer)'] += 1; continue
    na, nd = node(a), node(d)
    if 'R05.del/2' in (na, nd): cls['to or from the closing deletion group (taken at S-R05\'s close)'] += 1; continue
    if k == 'NOT': cls['named on the line but not an order (listed below)'] += 1; continue
    if k == 'READ': cls['read-gate (orders a reading, not a merge)'] += 1; continue
    if na == nd: cls['same PR'] += 1
    elif TRACK[a] == TRACK[d]:
        if LAND[d] <= LAND[a]: cls['same track, earlier PR'] += 1
        else: cls['same track, LATER PR (inversion)'] += 1; unord.append((a, d))
    elif na in R.get(nd, ()): cls['other track, ordered (a path of arrows exists)'] += 1
    else: cls['other track, UNORDERED'] += 1; unord.append((a, d))
tot = 0
for k, v in sorted(cls.items(), key=lambda kv: -kv[1]): P(f'{v:5}  {k}'); tot += v
P(f'{tot:5}  edges in all, from {len({a for a, _, _, _ in E})} rows')
P('UNORDERED or inverted:', unord or 'NONE')
P('\nedges named on a DEPENDS ON line that are not orders (%d):' % len(OVERRIDE))
for (a, d), (k, w) in sorted(OVERRIDE.items()): P(f'  {a} -> {d}: {k}: {w}')
un = []
for h in sorted(disp.PLACED - HELD):
    for d in dep_edges_full(h):
        if d in CENSUS and d not in disp.PLACED: un.append((h, d))
P(f'\nedges to open rows the plan does not place: {len(un)} ({len([1 for h, d in un if d in disp.CUT])} to cut rows, {len([1 for h, d in un if d not in disp.CUT])} to {len({d for h, d in un if d not in disp.CUT})} deferred rows; each decided in the plan\'s section 9.1)')
p15 = {h for h in disp.V15PLACED if h in CENSUS}
u15 = [(h, d) for h in sorted(p15) for d in dep_edges(h) if d in CENSUS and d not in p15]
P(f'control, v15\'s own placement with each line cut at EXISTS-IN-TREE (the first cross-check\'s method): {len(u15)} edges, {len([1 for h, d in u15 if d in disp.CUT15])} to cut rows, {len([1 for h, d in u15 if d not in disp.CUT15])} to {len({d for h, d in u15 if d not in disp.CUT15})} deferred rows (V10 verified 40 / 15 / 25 to 20)')
hid = sum(len([d for d in set(dep_edges_full(h)) - set(dep_edges(h)) if d in CENSUS]) for h in CENSUS)
P(f'edges to open rows that a cut at the first EXISTS-IN-TREE clause would hide: {hid} (the first cross-check read 502 edges that way)')
ge = collections.Counter(); gl = []
for h in sorted(TRACK):
    if h in HELD or h not in FILES: continue
    for d in gate_edges(h):
        if d not in TRACK: ge['gate names a row not placed (or closed)'] += 1
        elif TRACK[d] == TRACK[h]: ge['gate names a row of the same track'] += 1
        elif node(h) in R.get(node(d), ()): ge['gate names a row of another track, already ordered before it'] += 1
        else: ge['gate names a row of another track, NOT ordered (a read-gate candidate)'] += 1; gl.append(f'{h}[{node(h)}] gate names {d}[{node(d)}]')
P('\nGATE: lines (handles named on a row\'s GATE line; informational):')
for k, v in sorted(ge.items(), key=lambda kv: -kv[1]): P(f'{v:5}  {k}')
for x in gl: P('   ', x)
tail('an order that no `DEPENDS ON` line and no card states; a `DEPENDS ON` clause that names a batch, a document or a symbol and no handle; whether a named handle is a true need (the %d overrides above were read by hand, clause by clause).' % len(OVERRIDE))

# 3
head(3, 'Cycle detection over the PR graph', 'Tarjan strongly connected components over every arrow: the two rule arrows (trunk close first; slate repair before realm-reading PRs), the HARD edges of check 2 lifted to PRs, and each track\'s own PR order')
P(dag.report()[0])
P('arrows in all:', sum(len(v) for v in G.values()))
tail('the row-level graph inside one PR is checked apart (a topological sort over the %d scheduled rows found no cycle once the overrides of check 2 were applied).' % len([h for h in TRACK if h not in HELD]))

# 4
head(4, 'Same function, same key: every identifier two or more tracks name', '(file, identifier) pairs from the `WHERE` lines of scheduled v14 rows and the owner cells of new rows, grouped by PR under the plan\'s map; each must have one owner or a named order (the plan\'s section 1.4.9 table prints the order)')
from gen_a import clash_rows
cr = clash_rows()
P(len(cr), 'identifiers named by two or more tracks')
kinds = collections.Counter(c[2].split(';')[0] + (' / ' + c[2].split('; ')[1] if ';' in c[2] else '') for c in cr)
for k, v in sorted(kinds.items()): P(f'{v:4}  {k}')
missing = [c[0] for c in cr if c[0].strip('`').split('::')[1] not in ALL]
P('identifiers of this list absent from the plan\'s table:', missing or 'NONE')
for a, b, c in cr: P(f'  {a}: {b} [{c}]')
tail('a function a `WHERE` line does not name (a row that names only a file); two tracks editing different functions that call each other.')

# 5
head(5, 'Every FORK pointer resolves', 'every `FORK:81e389745:workplans/<file>#<handle>` in the plan: `git cat-file -e 81e389745:workplans/<file>`, then the handle must be a heading of that file; then, for every scheduled v14 row, the file that holds its heading must be named in its own row\'s pointer cell')
ptrs = set(re.findall(r'FORK:81e389745:workplans/([A-Za-z0-9_\.]+\.md)#([A-Za-z0-9\.]+)', ALL))
files = sorted({f for f, _ in ptrs}); bad = []
content = {}
for f in files:
    r = subprocess.run(['git', '-C', REPO, 'show', f'81e389745:workplans/{f}'], capture_output=True, text=True)
    if r.returncode != 0: bad.append((f, 'file missing')); continue
    content[f] = r.stdout
nb = 0
for f, h in sorted(ptrs):
    if f in content and not re.search(r'^#{2,4} ' + re.escape(h) + r'\b', content[f], re.M): bad.append((f, h)); nb += 1
P('explicit pointers:', len(ptrs), '| distinct files:', len(files), '| unresolved:', bad or 'NONE')
P('other FORK: forms in the plan (prose, not row pointers):', sorted(set(re.findall(r'FORK:<[^`]*`|FORK:81e389745`', ALL))) or 'none')
# each census handle: its file named in its row
rowptr = {}
cur = None
for fn in sorted(TXT):
    for ln in TXT[fn].split('\n'):
        if not ln.startswith('|'): continue
        c = [x.strip() for x in ln.strip().strip('|').split(' | ')]
        if not re.match(r'(B\d|S-R0|T0\.)', c[0]) or 'FORK:' not in c[-1]: continue
        for h in handles_of(c[0]): rowptr[h] = c[-1]
        if c[0] == 'T0.03':
            for h in ('B44.08', 'B47.01', 'B45.03'): rowptr[h] = c[-1]
miss = []
for h in sorted(PT):
    if h not in CENSUS: continue
    f = FILES[h][0]
    cell = rowptr.get(h, '')
    stem = f.replace('valoria_master_workplan_', '').replace('.md', '')      # v12_part33_cont
    short = '_' + stem.split('_', 1)[1] if '_' in stem else stem             # _part33_cont
    if f in cell or (short + '.md') in cell or (stem + '.md') in cell: continue
    miss.append((h, f))
P('scheduled v14 rows whose source file is not named in their row\'s pointer cell:', len(miss))
for h, f in miss: P('   ', h, f)
tail('whether the heading\'s text is the text the row summarises.')

# 6
head(6, 'Id blocks against references/id_reservations.yaml and the lane ledgers', 'parse the plan\'s section 4.5 table; read `next_free` per lane; read the highest ED id per lane over registers/**/editorial_ledger*.jsonl; read the hole register\'s ids')
y = yaml.safe_load(open(REPO + 'references/id_reservations.yaml'))
nf = y['lane_ids']['lanes']
P('next_free today:', {k: v['next_free'] for k, v in nf.items()}); P('track_blocks map present in the file:', 'track_blocks' in open(REPO + 'references/id_reservations.yaml').read())
mx = {}
for f in glob.glob(REPO + 'registers/**/editorial_ledger*.jsonl', recursive=True):
    for l in open(f):
        for m in re.finditer(r'"(?:id|ed_id)"\s*:\s*"ED-([A-Z]{2})-(\d{4})"', l): mx[m.group(1)] = max(mx.get(m.group(1), 0), int(m.group(2)))
P('highest ED id per lane in the ledgers:', dict(sorted(mx.items())))
blocks = collections.defaultdict(list); hb = []
sec = ALL[ALL.index('### 4.5 The id blocks'):ALL.index('`next_free` after the blocks land')]
for m in re.finditer(r'([A-Z]{2})-(\d{4})\.\.(\d{4})', sec): blocks[m.group(1)].append((int(m.group(2)), int(m.group(3))))
for m in re.finditer(r'\b([A-Z]{2})-(\d{4})\b(?!\.\.)', sec):
    if m.group(1) in nf and not sec[m.end():m.end()+2] == '..': blocks[m.group(1)].append((int(m.group(2)), int(m.group(2))))
for m in re.finditer(r'H-(\d{4})\.\.(\d{4})', sec): hb.append((int(m.group(1)), int(m.group(2))))
ok = True
for ln in sorted(blocks):
    bs = sorted(set(blocks[ln])); flat = []
    for a, b in bs: flat += list(range(a, b + 1))
    contiguous = flat == list(range(flat[0], flat[-1] + 1)); nodup = len(flat) == len(set(flat))
    starts = flat[0] == nf[ln]['next_free']; clear = mx.get(ln, 0) < flat[0]
    ok &= contiguous and nodup and starts and clear
    P(f'{ln}: blocks {bs} | starts at next_free {nf[ln]['next_free']}: {starts} | contiguous: {contiguous} | no id twice: {nodup} | above ledger max {mx.get(ln)}: {clear} | next_free after: {flat[-1] + 1}')
hb = sorted(hb); hflat = [x for a, b in hb for x in range(a, b + 1)]
hr = open(REPO + 'engine/season/hole_register.yaml').read().split('\n')
ids = [(i + 1, re.match(r'\s*-?\s*id:\s*(H-\d+)', l).group(1)) for i, l in enumerate(hr) if re.match(r'\s*-?\s*id:\s*(H-\d+)', l)]
hmax = max(int(x[2:]) for _, x in ids)
P(f'hole blocks: {len(hb)} blocks H-{hflat[0]}..H-{hflat[-1]} | contiguous: {hflat == list(range(hflat[0], hflat[-1] + 1))} | no id twice: {len(hflat) == len(set(hflat))} | above the register\'s highest id H-{hmax}: {hmax < hflat[0]} | next free after: H-{hflat[-1] + 1}')
P('all lanes pass:', ok)
tail('an id cited in a file outside the ledgers and the register (v10 found the highest H id any v14 file cites is H-1030, below H-1101; not re-read here); a `next_free` that moves between this check and the adopting commit (the plan has the commit re-read it).')

# 7
head(7, 'Duplicate hole-register ids', 'read every `id:` line of engine/season/hole_register.yaml; list ids held by more than one row, with line numbers and the first words of each row\'s `hole:` text')
c = collections.Counter(x for _, x in ids)
P('rows:', len(ids), '| highest id: H-%d' % hmax)
for k in sorted(k for k, v in c.items() if v > 1):
    for ln, x in ids:
        if x == k:
            txt = ''
            for j in range(ln, min(ln + 12, len(hr))):
                mm = re.match(r'\s*hole:\s*(.*)', hr[j])
                if mm: txt = mm.group(1)[:90]; break
            P(f'  {k} at line {ln}: {txt}')
P('free ids the rename uses: H-952..H-955 present in the register:', [x for _, x in ids if x in ('H-952', 'H-953', 'H-954', 'H-955')] or 'NONE (free)')
P('the plan says which set is renamed:', 'B25\'s set is renamed **by line** to H-952 to H-955' in ALL)
tail('which of the two sets is "B25\'s": the plan takes the first set (about lines 9300 to 9339) from the verifiers\' reading of the rows\' text (V02-C35, V10).')

# 8
head(8, 'Counts reconcile: placed + deferred + cut = 657', 're-derive v15\'s own table from v15\'s placement as a control; then count the plan\'s placement over the 657 census rows; compare with the totals the plan prints in section 9')
p15 = {h for h in disp.V15PLACED if h in CENSUS}
P('control, v15 as written: placed', len(p15), '| deferred', len(CENSUS) - len(p15) - len(disp.CUT15), '| cut', len(disp.CUT15), '(v15 states 329 / 255 / 73)')
pl = {h for h in PT if h in CENSUS}; cu = set(disp.CUT); de = set(CENSUS) - pl - cu
P('v16 from the plan\'s tables: placed', len(pl), '(HELD %d)' % len(pl & HELD), '| deferred', len(de), '| cut', len(cu), '| sum', len(pl) + len(de) + len(cu), '| census', len(CENSUS))
P('a cut row that is also placed:', sorted(pl & cu) or 'NONE')
m = re.search(r'\| \*\*total\*\* \| \*\*(\d+)\*\* \| \*\*(\d+)\*\* \(of which (\d+) HELD\) \| \*\*(\d+)\*\* \| \*\*(\d+)\*\* \|', ALL)
P('the plan\'s printed totals (open, placed, HELD, deferred, cut):', m.groups() if m else 'NOT FOUND')
P('match:', bool(m) and (int(m.group(2)), int(m.group(3)), int(m.group(4)), int(m.group(5))) == (len(pl), len(pl & HELD), len(de), len(cu)))
tail('an open v14 row whose heading the census regex does not match (v15 section 9 named B12c and B43 items as likely closed).')

# 9
head(9, 'Thread rows are exempt from the deletion test', 'list the HELD handles; check the plan marks the thread track and the three verb rows HELD and says they are exempt')
P('HELD handles:', len(HELD), '| on R05.thread:', len([h for h in HELD if TRACK[h] == 'R05.thread']), '| elsewhere:', sorted(h for h in HELD if TRACK[h] != 'R05.thread'))
for v in ('knot', 'thread_read', 'tie'):
    mm = re.search(r'^\| `%s` \|.*$' % v, ALL, re.M)
    P(f'  verb row `{v}`: HELD marked: {bool(mm and "HELD" in mm.group(0))}; exempt stated: {bool(mm and "exempt" in mm.group(0))}')
P('the deletion test names the exemption:', 'for every row neither LIVE nor HELD' in ALL and 'are exempt until Jordan answers hold-or-delete' in ALL)
P('S-R05.05 is HELD in its row:', bool(re.search(r'^\| S-R05\.05 \| (?:— \| )?\*\*HELD', ALL, re.M)))
tail('whether a HELD setting is named by a scheduled row (S-R05.01\'s `confidence.broken` is flagged in the plan\'s C1).')

# 10
head(10, 'Verified-WRONG, CHANGED and NOT REPRODUCED claims are absent from the plan', 'case-sensitive search of the four parts for the wording of each false or superseded claim; 0 hits wanted')
WRONG = [
 ('0 wars, as today', 'V01-54: war.declared is 2, 1, 2'), ('seven to eight', 'V02-C85'), ('`scruple_temper`', 'the setting is scruple_temperature'), ('kill.refused', 'PR #682 renamed it'),
 ('effects_governance.py::_eff_comply', 'V03-42'), ('`effects_governance.py` (`_eff_comply`', 'V03-42'), ('rows 1 and 6', 'V05-B22: no row 6'), ('41 of 641', 'V08-33: 25'), ('8 of 34', 'V03-55: 9'),
 ('B41.07\'s display', 'V03-70: B41.11'), ('of the 18 test files', 'V06-57: 14'), ('40 of 257', 'V02-C37'), ('every kit is the default', 'V06-06'), ('kits are all the default', 'V11-D17'),
 ('5 of 27', 'V03-67, V09-60'), ('4 of 9', 'V03-13'), ('17 of 17', 'the reader\'s whole-cohort count, not carried'), ('offered to nobody', 'V07-C08'), ('never chosen', 'V07-C22'),
 ('control: parent sha, 0; `destroy_record`', 'V04-24'), ('`HANDOFF_MB.md:16`', 'V05-B19'), ('leaves `concludes`', 'V01-44'), ('out of concludes', 'V01-44'), ('read nowhere', 'V10-X33'),
 ('H-350 (PC content) drafted', 'V06-06: closed'), ('S-R04.c5.04 |', 'the row left the plan'), ('102 runs', 'not re-established'), ('42 existing settings', 'V10-X31'), ('RE:rosters\\.yaml:\\d', 'line cites into rosters.yaml'),
 ('rosters.yaml` (about :', 'line cites into rosters.yaml'), ('is fixed at build', 'S-R07: regard is computed when read'), ('built in B22.29', 'V05-A24'), ('any 0.5 turns', 'V09-19'), ('at a worth of 0.03', 'V09-07'),
 ('second most frequent', 'V01-62'), ('not found in the ledger', 'V05-B23'), ('era_mandatory_vacancy', 'V01-71: no such symbol'), ('a vacant head seat is a mandatory question', 'B38.61 cut'),
 ('no proceeding runs', 'V01-37'), ('No proceeding runs', 'V01-37'), ('person_q.py:990', 'line cite'), ('1 of 8 at seed 5', 'V09: restated as 3 of 40'), ('wave 0', 'not a wave'), ('§6.1', 'old section number'), ('§1.4.11', 'old section number'),
]
bad = 0
for pat, why in WRONG:
    n = len(re.findall(pat[3:], ALL)) if pat.startswith('RE:') else ALL.count(pat); bad += n
    P(f'{n:3}  {pat!r}  ({why})')
P('total hits:', bad)
tail('a false claim worded differently from these %d patterns. The claim-by-claim map is in CHANGES_v15_to_v16.md section 4.' % len(WRONG))

# 11
head(11, 'The base reading the plan quotes as "today"', 'parse evidence/2026-12-15-v15-integration/baseline_main_e041d6b/aperture_{2,4}seasons_seeds012.txt (PYTHONHASHSEED=0, seeds 0 1 2, merged main e041d6b; every CONTROL line reads content_hash EQUAL)')
for k in (2, 4):
    b = json.load(open(f'base{k}.json'))
    P(f'{k} seasons: acts', [b[s]['misc']['acts'] for s in '012'], '| verbs executed', [sum(1 for v in b[s]['verbs'].values() if v[3] > 0) for s in '012'], '| fields (won+lost+drawn, unopposed, loser stance receipts)', [b[s]['misc']['fields'] for s in '012'], '| deaths', [b[s]['misc']['deaths'] for s in '012'])
    for e in ('war.declared', 'field.won', 'field.lost', 'field.unopposed', 'transfer.made', 'covenant.offered', 'record.given', 'scar.taken', 'duty.refused', 'date.fired'):
        P(f'   {e:18}', [b[s]['events'].get(e, 0) for s in '012'])
    for v in ('accept', 'fight', 'challenge', 'capture', 'oblige', 'conspire', 'move', 'transfer', 'open_case', 'revoke', 'research', 'surveil', 'convene', 'confer', 'thread_read', 'tie', 'tend'):
        P(f'   {v:12} formed/offered/attempted/executed/refused', [tuple(b[s]['verbs'][v]) for s in '012'], 'via a seat', [b[s]['via'].get(v, ['-'])[0] for s in '012'])
tail('anything at 8 seasons or at seeds 3 and 4; a reading on the tree after the trunk\'s repairs (the trunk\'s close re-takes it).')

# 12
head(12, 'Tags and leftovers in the plan', 'count tags; search for review-provenance tags and unfilled placeholders that must not remain')
for t in ('[UNVERIFIED', '[NOT REPRODUCED', '[ASSUMPTION', '[ENTRY', '[GAP', '[CONFIDENCE'): P(f'{ALL.count(t):4}  {t}')
P('provenance tags left ([from H..], [H..], [V..], [ERS..]):', len(re.findall(r'\[(?:from )?(?:H\d{3}|V\d\d|ERS|PC688)', ALL)))
P('placeholders left:', re.findall(r'\{\{[A-Z]+\}\}', ALL) or 'NONE')
P('"TBD" in the plan:', ALL.count('TBD'))
P('em dashes used as punctuation in hand-written sections are not checked; deprecated-name hits:', ALL.count('Galb' + 'ados'))
tail('prose quality.')
open(REPO + 'evidence/2026-12-15-v15-integration/final/CHECKS.md', 'w').write(buf.getvalue().lstrip('\n') + '\n')
print(buf.getvalue()[:200]); print(len(buf.getvalue()))
