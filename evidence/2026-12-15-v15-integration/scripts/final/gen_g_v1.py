"""Sections 9 (dispositions), 10 (findings), and the cluster-to-landing map for CHANGES."""
from gen_f import *
import disp, csv, glob
from k688 import K
from base import clause
EV = '/home/user/ttrpg/evidence/2026-12-15-v15-integration/'
WHYDEF = {'B19': 'HELD: re-enters when a row adds a per-cell map', 'B12c': '`offer`: re-enters with a computed producer of an offer', 'B11F1': 'HELD cohort commitment',
 'B11F2': '.10 needs closed B21s and B21b; .11 is Jordan\'s AX-2 hunk', 'B27': 'pardon of a computed sentence: §11',
 'B26': 'a doubted paper\'s content, survey bounds: re-enter if R-07\'s imperfect-knowledge reading or R-04.c7 needs them',
 'B32': 'dignities, Church benches, the warrant list, convening; .21 widens `revoke` and waits with .19; re-enter if R-04.a reads `convene` or `confer` at 0',
 'B28': 'scene access and appointments, refinements of live verbs; re-enter through S-R03 if the lap needs access rules',
 'B23': 'the entry draw; treaties; scenario rows; the defender\'s way out (§11)', 'B30': 'the bridge and what lies beyond the grid',
 'B33': 'money institutions, levy, hands: none names a conjunct', 'B31': 'loadouts, party economy',
 'B38': 'opinion axes, accord, sway, caste tiers, stakes, LOOP rows (the "shipped 0 / switch off" half: re-enter only built on) and the closed-door chain .08 to .13 (each depends on B28.16 to .29\'s scene access or the missing `harness/access.py`)',
 'B39': 'procgen, prologue, cards, births, majority, abandonment: re-enter if a slice\'s realm line needs a generated world (§11 C3)', 'B40': 'scenarios',
 'B98': 'their holders are deferred; .32 `management_orders` is Jordan\'s content (§11 C10)'}
REASON = {'P': 'P', 'R': 'R', 'N': 'N', 'D': 'D', 'S': 'S', 'T': 'T'}
def sec9():
    L = ['## 9. Every v14 row\'s disposition', '',
         f'Counts are of the 657 open rows the census found at `81e389745` (a regex read of v14\'s 52 files). Every census row is placed, deferred or cut, exactly once (checked by script: {len(disp.PLACED)} + {len(disp.DEFER)} + {len(disp.CUT)} = {len(disp.PLACED) + len(disp.DEFER) + len(disp.CUT)}; the same script re-derives v15\'s own 329, 255 and 73 from v15\'s placement, as its control). {len(disp.PLACED & HELD)} of the placed rows are HELD (§1.1). **Cut** reasons: **P** a pointer row with no work; **R** retired in v14; **N** a `.99` close (the slice close takes its readings); **D** its subject deleted or given no target (Opus D2, D3, D6; a later ruling); **S** superseded by its own text; **T** plan-text repair whose subject died with v14. **Deferred** rows stay readable at `FORK:81e389745`; one re-enters only when a slice\'s coordinator adds it to a card, naming the slice outcome it serves; meanwhile any setting it alone would flip is deleted by S-R05.06.', '',
         '| batch | open | placed (track: n) | deferred | cut |', '|---|---|---|---|---|']
    tot = [0, 0, 0, 0]
    for name, pre in disp.BATCH:
        allh = [h for h in CENSUS if h.split('.')[0] == pre or (pre == 'B44' and h.split('.')[0] == 'B44f')]
        pl = collections.Counter(TRACK[h] for h in allh if h in disp.PLACED)
        held = [h for h in allh if h in disp.PLACED and h in HELD]
        de = [h for h in allh if h in disp.DEFER]; cu = [h for h in allh if h in disp.CUT]
        pcell = '; '.join(f'{t} {n}' for t, n in sorted(pl.items(), key=lambda kv: TRACK_ORDER.index(kv[0]) if kv[0] in TRACK_ORDER else 99)) or '—'
        if held: pcell += f' (**HELD**: {len(held)})'
        dcell = f'{len(de)} ({disp.compress(de)}: {WHYDEF.get(pre, "")})' if de else '0'
        if de and not WHYDEF.get(pre): dcell = f'{len(de)} ({disp.compress(de)})'
        byr = collections.defaultdict(list)
        for h in cu: byr[disp.CUT[h]].append(h)
        ccell = f'{len(cu)} (' + '; '.join(f'{disp.compress(v)} {r}' for r, v in sorted(byr.items())) + ')' if cu else '0'
        L.append(f'| {name} | {len(allh)} | {pcell} | {dcell} | {ccell} |')
        tot = [tot[0] + len(allh), tot[1] + sum(pl.values()), tot[2] + len(de), tot[3] + len(cu)]
    L.append(f'| **total** | **{tot[0]}** | **{tot[1]}** (of which {len(disp.PLACED & HELD)} HELD) | **{tot[2]}** | **{tot[3]}** |')
    newh = sorted(h for h in TRACK if h not in CENSUS)
    bytr = collections.Counter(TRACK[h] for h in TRACK)
    L += ['', f'**Rows no v14 batch owns** ({len(newh)}): ' + ', '.join(newh) + '.', '',
          f'**Against v15** (329 placed, 255 deferred, 73 cut): re-entered from deferred, each because a placed row\'s `DEPENDS ON` names it or its re-entry condition was met: B23.05; B26.02, .04, .05, .07, .08, .09; B28.08, .13; B30.01 to .07; B32.22; B36.12, .13; B38.02 (20 rows). Deferred from placed: B11F2.10, .11; B32.21; B98.32 (4). Cut from placed: B38.61, B98.77 (2). Left the plan as done on `main`: v15\'s S-R04.c5.04 (H-350, closed by PR #682) and S-R02.01 (absorbed into B98.14).', '',
          '### 9.1 `DEPENDS ON` lines that name a row this plan does not place', '']
    un = []
    for h in sorted(disp.PLACED - HELD):
        for d in dep_edges_full(h):
            if d in CENSUS and d not in disp.PLACED: un.append((h, d))
    cutE = [(h, d) for h, d in un if d in disp.CUT]; defE = [(h, d) for h, d in un if d not in disp.CUT]
    L += [f'{len(un)} edges run from a scheduled row to an open row no track holds (read by script from the whole `DEPENDS ON` line). **{len(cutE)} point at cut rows and need no decision:** ' + '; '.join(f'{h} → {d} ({disp.CUT[d]})' for h, d in cutE) + f'. **The other {len(defE)}, to {len({d for h, d in defE})} deferred rows, each decided** (§1.2 pt 5). (At v15\'s own placement, reading each line only to its first tree-symbol clause, the count was 40 edges, 15 to cut rows and 25 to 20 deferred rows; eight of those twenty targets are placed here, and the whole line is now read.)', '',
          '| edge (needs) | decision |', '|---|---|']
    DEC = [
     (['B22.29'], ['B28.10'], 'NOT AN ORDER: B28.10 is named as a precedent; B22.29 ships `field_defender` with the leave clause reading "no leave"'),
     (['B28.34', 'B28.35'], ['B28.10', 'B28.11'], 'DROP the edges: the gate reads scene access the slice does not need; B28.35 creates its own test file'),
     (['B32.14'], ['B32.13'], 'DROP the edge; B32.14 STOPS if it needs a symbol B32.13 would add'),
     (['B38.57', 'B38.59'], ['B38.17'], 'DROP the edges: B38.59 builds its named conditions without the creed-body branch, which waits with B38.17 `[ASSUMPTION; Jordan to correct]`'),
     (['B38.64'], ['B38.12', 'B38.18', 'B38.21', 'B38.22', 'B38.24'], 'DROP the edges: a serial order on one file, `harness/storybar.py`, through deferred rows; B38.64 follows B38.02 (R01.readers), the first of that order'),
     (['B38.71'], ['B38.18', 'B38.23', 'B38.70'], 'NARROW: B38.71 keys only the cascades whose rows exist; the regime, custom and LOOP-id rows wait with their holders'),
     (['B38.74'], ['B38.23'], 'DROP the edge: the `View` carries no `circle` slot until B38.23 re-enters'),
     (['B38.88'], ['B38.85'], 'DROP the edge: B38.88 reads B38.85\'s term at its neutral 1.0'),
     (['B39.11'], ['B39.10'], 'DROP the edge: its own text says re-read, not wait'),
     (['B39.20'], ['B39.17'], 'DROP the edge: B39.20 appends to the existing `covert_kinds` roster'),
     (['B51.07', 'B51.51'], ['B38.22', 'B38.23', 'B38.53'], 'DROP the edges: the deferred B38 rows are the "shipped 0" half; B51.07 and .51 read without them'),
     (['B98.36'], ['B33.30'], 'DROP the edge: its text names the B33 reading as soft'),
     (['B98.60'], ['B39.32'], 'DROP the edge: the deferred procgen row is not read by B98.60\'s line'),
    ]
    covered = set()
    for a, d, dec in DEC:
        es = [(x, y) for x, y in defE if x in a and y in d]
        covered |= set(es)
        L.append(f'| {"; ".join(f"{x} → {y}" for x, y in es)} | {dec} |')
    assert covered == set(defE), set(defE) - covered
    L += ['', '**Placed instead of decided** (a deferred row re-entered because a placed row needs it): B23.05 for B23.08, .10; B26.05 for B26.06, then B26.04 and B26.02 for B26.05; B26.07, .08, .09 for B26.10; B28.08 for B28.09 and B98.58; B28.13 for B28.14 and B28.31; B32.22 for B32.24; B36.13 for B36.14, then B36.12 for B36.13; B38.02 for B38.03; B30.02, .03 for B30.05, .07. B32.21 is deferred with B32.19: it widens `revoke`, and S-R04.c2.02 narrows formation instead.', '', '---', '']
    return L
# ---------------- findings
def vjoin():
    """source row id -> list of (claim id, result)."""
    m = collections.defaultdict(list)
    for f in sorted(glob.glob(EV + 'verify/V*.tsv')):
        vid = f.split('/')[-1][:3]
        for r in csv.DictReader(open(f), delimiter='\t'):
            res = (r['result'] or '').strip()
            cid = r['claim_id'] if r['claim_id'].startswith('V') else f'{vid}-{r["claim_id"]}'
            for tok in re.split(r'[;,/]|\s+', r['source_rows'] or ''):
                tok = tok.strip().strip('()')
                if re.search(r'\d', tok) and len(tok) > 2: m[tok].append((cid, res))
    return m
VJ = vjoin()
def vclass(res):
    u = res.upper()
    if u.startswith('WRONG'): return 'wrong'
    if u.startswith('CHANGED'): return 'changed'
    if u.startswith('NOT REPRODUCED'): return 'not reproduced'
    if u.startswith('UNVERIFIABLE'): return 'unverified'
    if u.startswith('CONFIRMED') and ('WRONG' in u or 'CHANGED' in u or 'CORRECT' in u or 'NOT REPRODUCED' in u or 'UNVERIFIABLE' in u or 'FALSE' in u): return 'confirmed with a correction'
    if u.startswith('CONFIRMED') or u.startswith('PARTLY'): return 'confirmed'
    return 'other'
H = list(csv.DictReader(open(EV + 'harmonise/HARMONISED.tsv'), delimiter='\t'))
DROPWHY = {'H071': 'documented design D-21; nothing to build (ladder 3)', 'H088': 'optional by its own text; no row edits `_eff_requisition` (ladder 5)', 'H095': 'hand-built only, deliberate, or one cause (ladder 3)',
 'H128': 'lying is covered: record, contradicted tellers, caught (ladder 3)', 'H129': 'ruled and built (A-79, A-80, H-695); the backstep size is §11 item 8 (ladder 1)', 'H131': 'reachability not shown; the ceiling is deliberate (H-213); no guard (ladder 3)',
 'H132': 'one round, then stop (CLAUDE.md §0; ladder 4)', 'H138': 'departs, as ruled (LF-3; ladder 1)', 'H158': 'owned by S-R04.c5.02, .03 under the flee ruling (ladder 1)', 'H170': 'each named gap is owned by a placed row (ladder 3)',
 'H241': 'each overlap is carried by its own cluster', 'H242': 'procedure and extractor notes, carried by the clusters they name', 'H243': 'scar saturation is owned by B98.08\'s cap (§11 C6; ladder 3)', 'H244': 'out of scope or not defects (ladder 3)'}
JOR = {'H094': '§11, design calls held', 'H100': '§11 C7', 'H202': '§11 C8', 'H237': '§11 C5', 'H245': '§11 C1', 'H246': '§11 C2', 'H247': '§11 C3'}
TREMAP = {'T0': 'the trunk'}
def first_handle(s):
    m = re.search(r'(B\d+[A-Za-z]*\d*[A-Za-z]?\.[0-9A-Za-z]+|S-R0\d\.[A-Za-z0-9\.]+|T0\.\d\d|GO\.\d+\w?|B52\.\d\d)', s or '')
    return m.group(1).rstrip('.') if m else None
HFIX = {'S-R04.c5.04': 'done on `main` (PR #682)', 'S-R02.01': 'B98.14'}
def cluster_row(r):
    cid = r['cluster_id']; disp_ = r['disposition']
    h = first_handle(r['v16 handle']); tr = None
    if h == 'GO.07': h = 'GO.07e'
    if h and h in TRACK: tr = TRACK[h]
    elif h and h.startswith('S-R06.0') and ('S-R06.ch.' + h[-2:]) in TRACK: h = 'S-R06.ch.' + h[-2:]; tr = TRACK[h]
    owner = clean(r['v16 handle'].strip()) or '—'
    if disp_ == 'DROP': st = 'cut: ' + DROPWHY.get(cid, 'no build')
    elif disp_ == 'RULING-FOR-JORDAN': st = 'held for Jordan: ' + JOR.get(cid, '§11')
    elif disp_ == 'THREADWORK-HELD': st = 'held with threadwork (§11 C1)'
    elif disp_ == 'READING': st = 'reading; no build' + (f' (read on `{tr}`)' if tr else '')
    elif h == 'S-R04.c5.04': st = 'built: PR #682 closed H-350; the row leaves the plan'
    elif tr: st = f'planned in `{tr}`' + (' (HELD)' if h in HELD else '')
    elif disp_ == 'REGISTER-ROW': st = 'planned: a register or ledger row (T0.03, or adoption §12)'
    else:
        t0 = (r['v16 track'] or '').strip()
        st = 'planned: ' + (t0.replace('T0', 'the trunk') if t0 else 'plan text (§1)')
        if t0.startswith('PLAN') or not t0: st = 'landed in the plan\'s rules (§1) or cards'
    vs = []
    for tok in re.split(r'[,;]\s*', r['source_rows'] or ''):
        vs += VJ.get(tok.strip(), [])
    cls = collections.Counter(vclass(x[1]) for x in vs)
    bad = sorted({x[0] for x in vs if vclass(x[1]) in ('wrong', 'changed', 'not reproduced')})
    if not vs: vtxt = 'not re-checked'
    else:
        vtxt = ', '.join(f'{k} {n}' for k, n in cls.most_common())
        if bad: vtxt += ' (' + ', '.join(bad[:4]) + ')'
    return f'| {cid} | {clean(r["summary (<=30 words)"])} | {owner} | {st} | {vtxt} |', tr

SUMFIX = {
 'H034': 'Three PR items are carried in their own clusters: B38.60\'s covenant clause (no list move); S-R04.c2.02 narrows formation; B26.07 and .09 re-admitted; the retry rule goes to S-R03.01.',
 'H230': '`unit._friction` has no consumer of its value (its one read is the redraw guard); the stale sigma 1.1 row of `HANDOFF_MB.md` is fixed in S-R09.mb.02\'s commit; B19.68\'s control is the deleted draw.',
 'H231': '§1.2 pt 4 closes on realm lines; R09.mb\'s card gains the partition gate\'s row 1 green in both roles (mirror arm), T-9 at a fixed unit count and on the headcount path, and a FIRES line on fields fought in the realm.',
 'H140': 'The beaten side does not leave: `_withdrawal` re-homes only a defender the attacker may muster, and B22.29 holds no retreat; S-R04.c4.05 builds it.',
 'H026': 'draw_kind (tie or outvoted) has one live owner, `decision_spread`; B51.14 adds it to `arc --threads` (not printed today) and S-R08\'s closer quotes the split.',
 'H030': 'A matured duty term\'s `tenure.closed` reads as breach or revocation; B21s.04 conditions the signatures on the verb (not EQUAL: eight kinds must be placed); no kind is moved between the strife lists.',
 'H044': 'R-01.a to .c hold on their stored trees and touch none of the unowned links; each motion link gets its own realm line on the card.',
 'H054': 'With `aim_gain` on, only org goals with a live commit lean (25 of 641 deliberations); B98.14 must say whose aims lean or it ships nothing.',
 'H066': 'Retry after a refusal is deliberate (the driver\'s comment; H-943 is a RULING row) yet the outcome reverses it; S-R03.01\'s design decides; S-R03.03 carries the renamed row. The per-verb repeat counts are unverified.',
 'H074': '`management_orders` is BLOCKED content (CL-MGMT, A-104) with no realm line; v15 listed it as drafted content; v16 neither drafts nor builds it.',
 'H083': 'B28.03 gains a state-difference gate (an `oblige` edge against a stance row) and the distant issuer\'s ledger holds the answer; the owner is `loop/effects_migration.py::_eff_comply`.',
 'H105': '41 edges run to rows this plan does not place: 16 to cut rows, 25 to 17 deferred rows, each decided in §9.1.',
 'H123': 'Owner is the inquiry band lists of `rosters.yaml`, read by `loop/witness.py`; drop "or is removed" from the line (a removed band shows no difference).',
 'H136': 'The 2-of-3 field line is not met today: `field.won + field.lost` reads 1, 0, 0 at four seasons.',
 'H144': 'R-07.c\'s counter reads `Receipt.field == \'stance\'` and reads 0 on the one fought field; a relabel alone would pass on winners; read the loser\'s regard toward the victor.',
 'H145': 'B98.30, .44, .53 and row 37 of B98.31 are BLOCKED (content) in their `FORK:` text, B98.95 on its carrier; each states a drafted, marked value with owner and realm line, or is deferred.',
 'H149': 'The c5 line as written may already hold at longer horizons (the reading at seeds 1, 3, 4 is unverified; `accept` is attempted 0 at seeds 0 to 2 at four seasons): it reads a duel\'s ending cited by a later Event.',
 'H151': 'Weight-1 persons are exempt from the mend loop; B37p.05 mends named persons, in R04.c2d, the one owner of `matter()`.',
 'H157': 'PR #682 closed H-350 (four distinct kits ship): S-R04.c5.04 leaves the plan; B98.38\'s write set gains `tools/export_engine_params.py`.',
 'H163': 'With `famine_loss` 0 a short cohort dies whole; with it on it thins before it dies; the line reads survivors and body, not "deaths above 0".',
 'H169': '`scarce.governed` takes the fixtures it is handed; tests needing the old walk sweep their own arm; stop if more than six of the 14 test files that import it need it.',
 'H179': 'Coherence has no producer or field; `thread_read` does execute at some seeds; held, not counted as defects (threadwork is left dead for now).',
 'H184': 'Zero weight is not no reader; four settings have no live reader; `competence_gain`\'s reader is the roster gain row, which leaves with it.',
 'H185': 'Strike `Act.changes` (it has two readers); `Rung.dates/sites/records` stay listed for overrule, since editing `04` §B.3 to match code is barred (CLAUDE.md §0.05).',
 'H217': 'B43.11\'s row edit alone fails its falsifier (3 of 40 worlds still give both answers); the second answer forms at `evade / defy`\'s own row: a second edit there.',
 'H218': '`read_decisions`\' common set excludes `oblige`; read the slate share directly; H-96\'s rule has no solution on today\'s slate.',
 'H226': 'The falsifier names two people doing the same act at different pools across a season; the one blind verb is `argue`.',
 'H135': '`war.declared` already reads above 0 (2, 1, 2), so v15\'s control was false; the line gates on fields fought; S-R04.c4.01 is re-aimed to residence.',
 'H174': 'The LIVE set is a seed-0 snapshot: seven LIVE rows execute 0 at some seed and six rows below the line execute at some seed (two seasons).',
 'H175': 'Built out reads 20, 18, 23 of 72 at two seasons; R-05.b counts a built row that never executes as built; read per verb as executed.',
 'H009': 'The id blocks were never landed (`id_reservations.yaml` has no `track_blocks`); every block starts exactly at its lane\'s `next_free`, so nothing collides yet; the adopting commit lands them first.',
 'H008': 'H-943 to H-946 are each held by two rows; B25\'s four are renamed by line to H-952 to H-955.',
}
def sec10():
    rows_ = []
    for r in H:
        r = dict(r)
        if r['cluster_id'] in SUMFIX: r['summary (<=30 words)'] = SUMFIX[r['cluster_id']]
        vs = VJ.get(r['cluster_id'], [])
        line, tr = cluster_row(r)
        sl = SLICE.get(tr, '') if tr else ''
        rows_.append((sl or 'zz', LANE.get(tr, 'zz') if tr else 'zz', r['cluster_id'], line, tr))
    st = collections.Counter()
    def req(sl): return {'T0': 'trunk', 'zz': 'plan', 'COUNT': 'COUNT'}.get(sl, sl.replace('S-R', 'R-'))
    L = ['## 10. Where each finding landed', '',
         f'The full view by finding. {len(H)} clusters were made from the nine premise-check reports, the cross-check, the efficacy critique and PRs #683 to #687 (466 source rows, each in exactly one cluster), and {len(K)} more from PR #688 and the era, regime and strife file (131 rows). One row each: the finding in a sentence, what owns it, its status, and what the verifiers found when they re-established its source rows on the merged tree (a count per result; the claim ids in brackets are the ones that were wrong, changed or not reproduced, and the sentence here is the corrected one). "Not re-checked" means no verifier row names the cluster\'s sources. Sorted by requirement, then lane.', '',
         '| requirement | lane | cluster | finding | owner | status | verifiers |', '|---|---|---|---|---|---|---|']
    for sl, ln, cid, line, tr in sorted(rows_):
        cells = line.strip('|').split(' | ')
        L.append(f'| {req(sl)} | {ln if ln != "zz" else "—"} | ' + line.strip().lstrip('|').strip())
        s = line.split(' | ')[-2]
        st[s.split(':')[0].split(' in ')[0].split(';')[0].split(' (')[0].strip()] += 1
    L += ['', f'**From PR #688 and the era, regime and strife file** ({len(K)} clusters over 131 rows; key: owner file and function, and the observable that is wrong):', '',
          '| cluster | finding | rows | owner track | status | where |', '|---|---|---|---|---|---|']
    for k, f, rs, s, wh, tr in K:
        pre = rs[0].split('-')[0]
        L.append(f'| {k} | {f} | {pre}-' + ', '.join(x.split('-')[1] for x in rs) + f' | {("`"+tr+"`") if tr != "—" else "—"} | {s} | {wh} |')
        st['688:' + s] += 1
    L += ['', '**Counts by status.** Of the 247: ' + '; '.join(f'{k} {v}' for k, v in sorted(st.items()) if not k.startswith('688:')) + '. Of the 27: ' + '; '.join(f'{k[4:]} {v}' for k, v in sorted(st.items()) if k.startswith('688:')) + '.', '', '---', '']
    return L, st
