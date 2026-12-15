"""Sections 5 (the nine), 6 (verb ledger), 7 (lanes)."""
from gen_d import *
from f2blocks import BLOCKS_ED, BLOCKS_H
BASE2 = json.load(open('base2.json')); BASE4 = json.load(open('base4.json'))
def sec(sl):
    a = T.index(f'### {sl}.'); b = T.find('\n### S-R0', a + 5)
    if b < 0: b = T.index('## 5. After the nine')
    return T[a:b]
def para_all(sl, label):
    m = re.search(r'^\*\*' + re.escape(label) + r'.*$', sec(sl), re.M)
    return clean(m.group(0)) if m else ''
# ---------------- realm lines per track
LINES = {}
for m in re.finditer(r'^- \*\*(c\d\w*):\*\* (.*)$', sec('S-R04'), re.M):
    LINES['R04.' + m.group(1)] = clean(m.group(2))
c4 = LINES['R04.c4']; i = c4.index('**c4w:**')
LINES['R04.c4'] = c4[:i].strip() + ' R-04.c4\'s `argv` is read at 4 seasons, 2 of 3, naming the leaving clause (S-R04.c4.03, by S-R04\'s closer).'
LINES['R04.c4w'] = c4[i + len('**c4w:**'):].strip()
LINES['R04.c1g'] = 'GO.08 is not runnable in this repository and a person\'s play is a human act: it does not gate S-R04\'s close.'
r1 = para_all('S-R01', 'Realm falsifiers.').replace('**Realm falsifiers.** ', '')
i = r1.index('(2) At 4 seasons')
LINES['R01.readers'] = r1[:i].strip()
LINES['R01.motion'] = r1[i:].strip()
for sl, t in (('S-R02', 'R02.ch'), ('S-R03', 'R03.in'), ('S-R06', 'R06.ch'), ('S-R05', 'R05.del')):
    LINES[t] = para_all(sl, 'Realm falsifiers').split('** ', 1)[1]
r7 = para_all('S-R07', 'Realm falsifiers.').replace('**Realm falsifiers.** ', '')
a = r7.index('; a teller\'s choice read in events'); b = r7.index(' **Re-readings')
LINES['R07.fi'] = r7[a + 2:b].strip().rstrip('.') + '; a notice drawn (B98.18), read through T0.04.'
LINES['R07.ch'] = (r7[:a] + '.' + r7[b:]).strip()
r8 = para_all('S-R08', 'Realm falsifiers').split('** ', 1)[1]
LINES['R08.in'] = r8
r9 = para_all('S-R09', 'Re-readings')
a = r9.index('B19.68\'s six-arm criterion'); b = r9.index(' **The closer\'s Phase 1**')
LINES['R09.mb'] = r9[a:b].strip() + ' The closer\'s Phase 1 adds the mass-battle premise sentences (terrain, training, supply, order of battle, cavalry, pursuit), each run by execution with a control; no result is claimed for them now.'
x = r9[:a].replace('**Falsifiers:** GO.04: every draw vector bit-exact in headless gdUnit, keys at or above 2^63 included (control: one flipped key bit changes the word); ', '')
LINES['R09.engine'] = x.strip().replace('**Re-readings (they hold or read `yes` today), not falsifiers of slice work:** ', 'Re-readings (they read `yes` on their stored trees), not falsifiers of slice work: ') + ' GO.03\'s exporter: `--check` green and the two test files read the JSON (control: a vector edited by hand turns `--check` red).'
LINES['R09.kernel'] = 'GO.04: every draw vector bit-exact in headless gdUnit, keys at or above 2^63 included (control: one flipped key bit changes the word).'
LINES['T0.in'] = 'See §4.2: no red but the named clause of `test_cr17_odds_weighting.py`; `register --check` R0 = 0, CITATIONS = 0; `-m shipped_pin` green on the re-recorded tree and running in the report-only job (control: its first run on the parent sha reads the stale pins red).'
LINES['T0.mb'] = '`python tools/export_mb_contact.py --check` green (control: it refuses on the parent sha, where the stored fingerprint does not match the engine\'s); the field goldens green after the re-record, with the mover named; the partition gate re-run after the export and its reds listed by row for R09.mb.'
LINES['T0.obs'] = 'Each row of the L and D reader and the regard reader reads above 0 on a planted positive, quoted in the PR body (run once, not kept); the arc base above 0 at seeds 0, 1, 2 (control: the parent sha\'s call with `on_thrust=None`, which reads 0 for everyone); content hash EQUAL at seed 0, two seasons, before and after.'
LINES['R05.thread'] = 'None while HELD.'
# ================= second Fable: realm lines of the changed and new tracks =================
_old_readers = LINES['R01.readers']; _old_motion = LINES['R01.motion']; _old_c3 = LINES['R04.c3']; _old_c5 = LINES['R04.c5']
LINES['T0.in'] = 'T0.06: the named-reds list is in the commit body, every red with an owner or the ruling that declares it (§4.2 lists the reds read on the branch tree). B52.01: `-m shipped_pin` 13 of 13 green on the re-recorded tree (control: its first run on the parent sha reads the stale pins red), and a planted one-line mover turns no lane test red outside the marker (shown once, not kept). `register --check` R0 = 0, CITATIONS = 0 after B52.02 and T0.03. Each red T0.05 repairs is green in its lane, or its mover is reverted; a red it could not place stays on the list marked unowned. Nothing here waits on CI (§1.4.7).'
LINES['T0.mb'] = '`python tools/export_mb_contact.py --check` and `tests/valoria/test_export_mb_contact.py` green (control: both refuse on the parent sha, where the stored fingerprint `e3394cacb70c` is not the engine\'s `32c4cee2531c`); `python tools/ci_golden_modes_check.py` green on all three modes after the re-record (control: the parent sha, where `unit_field_mor0`, `cell_field_mor0` and `cell_legacy_mor1` each read `[BYTE-EXACT FAIL]`), with the mover named; the seed-0 realm hash before and after quoted (a MOVER if a field is fought); `tests/valoria/test_mass_battle_partition.py` re-run after the export and its reds listed by row against the named-reds list (all five are B19.67 and .68\'s in `R09.mb`: rows 1, 3 and 5 declared red under `ED-MB-0104`, row 2 moved by PR #659 and routed there by `HANDOFF_MB.md`\'s nominal-grid row).'
LINES['T0.obs'] = 'Each row of the L and D reader and the regard reader reads above 0 on a planted positive, quoted in the PR body (run once, not kept); the arc base above 0 at seeds 0, 1, 2 (control: the parent sha\'s call with `on_thrust=None`, which reads 0 for everyone); content hash EQUAL at seeds 0, 1, 2, two seasons, before and after (B38.01 routes one owner at its control reading; B36.17 prints). **The base reading** (§4.2) is taken on this branch, after the rows above and before the PR merges: the tree is the adopting commit plus EQUAL readers, so its realm is the adopted realm. The rows of the L and D reader are frozen at this PR\'s merge: a later row that would change what one counts adds a reader row and does not alter an old one.'
LINES['R01.readers'] = _old_readers
_m = _old_motion
_i2 = _m.index('(2) At 4 seasons'); _i3 = _m.index('(3) Each motion link'); _i4 = _m.index('(4) **Era, regime and strife moving play**'); _i5 = _m.index('(5) R-01.a')
LINES['R01.era'] = ('At 4 seasons: strands concluded above 0 in 2 of 3, each strand\'s closing kind quoted and `covenant.offered` and `dispensation.issued` closures counted apart (control: parent sha; the tip read 0 of 2 strands concluded at seed 0, two seasons; the 8-season reading of 1 to 2 is `[UNVERIFIED: dumps not kept]`); an era turn: a second era opened by a rule or condition turn after the first season in 2 of 3 (B38.57 to .59; control: the parent sha, one era) `[ASSUMPTION; Jordan to correct]`; everyone under a held seat believes a holder, and a change of holder reaches those the Event reaches (B38.04, .05: `believed_holder` set for the persons under each held seat; control: the parent sha, where the field is unset); B38.71\'s cascade census prints a count or `n/a (no emitter)` for each cascade whose rows exist (R-05.c\'s reader; S-R05\'s closer reads it). The era-turn line is a read-gate on a spell Event (R04.c6\'s B98.29) and on a war the realm fights (R04.c4): S-R01\'s closer reads it once those are on `main`, and §1.2 pt 4 reverts nothing for a 0 that only an unmerged row can lift.')
LINES['R01.motion'] = ('At 4 seasons: world-caused acts (L1) counted above the parent\'s count with its spread, in 3 of 3 (the share is 1 to 1.8%, so a share band would pass a tiny move); one chain whose `causes[]` path runs from a hunger to a gathering, a cause and not an order in time (control: the parent sha; a MATTER shortfall emits nothing today, and B38.59\'s `dearth` opens only on the realm\'s spell Event, R04.c6\'s B98.29, so the control is not \'the `dearth` row off\'). Each motion link has its own realm line, read at 4 seasons in 2 of 3 beside its control: a petition whose cause is a wrong (B51.04, .08), a petition from hunger (S-R01.motion.03), a gathering (B51.11, B38.84), defiance with a write (B51.15, .16). **Regime and strife moving play** `[ASSUMPTION; Jordan to correct]`: a proceeding resolved under a strife row other than `peace` in 2 of 3 (control: B51.06\'s switch at its control value, where every `proceeding_input` call reads `peace`, as all 1,012 do today at seed 0, two seasons), a read-gate on R04.c6\'s spell Event and on a war the realm fights; the count of constitutions in force quoted, and, **HAND**, one act refused `unlawful` under one constitution and admitted under another (a shipped realm reads one, `crown`, until B51.52\'s Record route is built). ' + _m[_i5:].replace('(5) ', ''))
LINES['R02.ch'] = LINES['R02.ch'].replace(' a bodily act chosen differently with the risk term on (with `risk_gain` 0.5 the term is nonzero in 0 of 650 first picks, and no bodily verb is ever a first pick: seed 0, two seasons);', '')
assert 'risk_gain' not in LINES['R02.ch']
LINES['R04.c3'] = '`petition.carried` above 0 in 2 of 3 (control: parent sha; `carry` is formed 1, 1, 0 and attempted 0 at two seasons); `record.given` above 0 and a covenant in force in 2 of 3 (`covenant.offered` reads 74, 87, 99 at four seasons and `record.given` 0, 1, 0; none is in force; control: parent sha); a spoken lie\'s false item reaches a sitting (S-R04.c3.07: `false_items` above 0 on a lie whose row item is false; control: the parent sha, where PR #687 read 0 on 30 lies; its seed and horizon are not recorded `[UNVERIFIED]`); `exchange` executed above 0 in 2 of 3 once B28.13 and .14 land (control: parent sha; attempted 1, 0, 1 and executed 0 at four seasons).'
LINES['R04.c3j'] = '`case.opened` and `matter.determined` above 0 in 2 of 3 (control: parent sha: `open_case` attempted 2 and refused 2 at each seed, 3 and 3 at four seasons; `determine` formed 0); a case whose `causes[]` reach a deed, read through B36.07\'s `case_thread` (a count alone cannot tell a case on a wrong from any case; control: parent sha); a verdict read by a later act (an appeal, a regard, a record) above 0; both are read through R01.readers\' B36.07 (a read-gate on that PR); `open_case` and `determine` executed via a seat (R-04.a); R-04.c3\'s `argv` (re-reading: it exits 0 on this tree, 2026-12-15).'
LINES['R04.c4'] = LINES['R04.c4'] + ' **A Won field** `[ASSUMPTION; Jordan to correct]`: `field.won` above 0 in 2 of 3 at 4 seasons (control: the parent sha, 0 at every seed, at two and at four seasons). R04.c4w\'s lines are conditioned on a Won field, so without this line "the beaten side leaves" can reach S-R04\'s close unread; one repair round (B22.29\'s defender read, S-R04.c4.01\'s residence), and if it still reads 0 the closer reports the leaving clause unread and does not flip R-04.c4 on it.'
_c5 = _old_c5
assert '(iii)\'s grid read through B30\'s rows (its `test_squad_field.py` does not exist today)' in _c5
LINES['R04.c5'] = _c5.replace('R-04.c5 (i) to (iii), (iii)\'s grid read through B30\'s rows (its `test_squad_field.py` does not exist today)', 'R-04.c5 (i) and (ii); (iii) is R04.c5g\'s') + ' **The contact table:** this track edits `modules/combat/`, which the duel fingerprint hashes, so its PR re-runs `calibrate_mb_contact.py` and both exporters and declares `MOVER (fields)` (§1.4.9); `tests/valoria/test_export_mb_contact.py` is green on its branch.'
LINES['R04.c5g'] = 'R-04.c5 (iii): the grid\'s test file exists and passes (`test_squad_field.py` does not exist today; control: the parent sha, where the conjunct names an absent file); an officers\' duel called by a field at a window above 0 on a hand-built field (HAND; control: the window arm off); the three field-golden digests before and after quoted for B30.03, declared; S-R04\'s closer re-records them (§1.3 (b), (d)).'
_r9 = LINES['R09.mb']
_old9 = 'the partition gate\'s row 1 green in both roles with the mirror arm (the gate has rows 1 to 5; five tests are red on merged `main`: row 1 in both roles, 2, 3 and 5)'
assert _old9 in _r9
LINES['R09.mb'] = _r9.replace(_old9, '`tests/valoria/test_mass_battle_partition.py` green in all five rows, row 1 in both roles with the mirror arm (five of its six tests are red on merged `main`, re-run 2026-12-15: row 1 in both roles, rows 2, 3 and 5; rows 1, 3 and 5 are declared red under `ED-MB-0104`); a row still red after one repair round is reported at S-R09\'s close with its measurement and stays on the named-reds list against B19.69, to THE COUNT')
def needs_md(t):
    out = []
    for n in sorted({node(h) for h in TRACK if TRACK[h] == t and h not in HELD and node(h) in LAY}, key=lambda n: n):
        ps = [p for p in preds(n) if tr_of(p) != t]
        ws = []
        for p in ps:
            if all(w.startswith('rule') for w in WHY[(p, n)]): continue
            ws.append(f'`{p}` ({"; ".join(w for w in WHY[(p, n)] if not w.startswith("rule"))})')
        own = [p for p in preds(n) if tr_of(p) == t]
        mover = 'T0.in/1' in preds(n) and t != 'T0.in'
        bits = []
        if mover: bits.append('`T0.in/1` (it moves a hash: the marker and the one base re-record first)')
        bits += [w for w in ws if not w.startswith('`T0.in/1` (') or not mover]
        if mover:   # merge the rule and a row reason on T0.in/1 into one entry
            extra = [w for w in ws if w.startswith('`T0.in/1` (')]
            if extra: bits[0] = extra[0][:-1] + '; and it moves a hash)'; bits = [bits[0]] + [b for b in bits[1:] if not b.startswith('`T0.in/1` (')]
        if own: bits.append('its own earlier PR')
        if not bits: out.append(f'  - `{n}` waits on nothing: it merges when its lanes are green (§1.4.3). Layer 0.'); continue
        out.append(f'  - `{n}` waits on ' + '; '.join(bits) + f'. Layer {LAY[n]}.')
    return out
def gives_md(t):
    by = collections.defaultdict(list)
    for a, d, w in GIVES.get(t, []):
        by[(node(d), node(a))].append(f'{d} for {a}')
    return [f'`{nd}` → `{na}`: {"; ".join(sorted(set(v)))}' for (nd, na), v in sorted(by.items())]
def ws_md(t):
    ps = sorted(WS.get(t, []))
    return ', '.join('`' + p.replace('engine/season/', '') + '`' for p in ps)
def track_card(t):
    k = TRK[t]; L = []
    sv = SLICE.get(t, '')
    L.append(f'#### `{t}` · {k["title"]}')
    L.append('')
    hs = [h for h in TRACK if TRACK[h] == t]
    L.append(f'- **Lane** {LANE[t]} · **serves** {"every lane (trunk)" if sv == "T0" else sv.replace("S-R", "R-")} · **tests** {k["tests"]} · **hash class** {k["hash"]} · **ids** {BLOCKS_ED[t]}; {BLOCKS_H[t]} · **rows** {len(hs)}.')
    L.append('- **PRs.** ' + ' '.join(f'**`{t}/{n}`**: {d}.' if len(k['prs']) > 1 else f'One PR: {d}.' for n, d in k['prs'].items()))
    if t not in EXTERNAL and t != 'R05.thread':
        L.append('- **Waits on** (the handle that needs it, and the handle needed):'); L += needs_md(t)
        gv = gives_md(t)
        L.append('- **Provides** (who waits on which row): ' + ('; '.join(gv) if gv else 'no other track waits on a row of this one') + '.')
        rg = [f'{a} is read once {d} (`{node(d)}`) is on `main` ({w})' for a, d, w in READS.get(t, []) if not w.startswith('read on the repaired slate')]
        if rg: L.append('- **Read-gates:** ' + '; '.join(rg) + '.')
    L.append(f'- **Functions and keys** (owned or shared under §1.4.9): {k["seats"]}.')
    if k.get('ws'): L.append(f'- **Write set** (stated by hand, since some or all of its rows carry no `WHERE` line; under `engine/season/` unless rooted): {k["ws"]}.')
    elif WS.get(t): L.append(f'- **Write set** (the files its rows\' `WHERE` lines name at `81e389745`, tests and generated exports left out; under `engine/season/` unless rooted): {ws_md(t)}' + (f'; {k["ws2"]}' if k.get('ws2') else '') + '.')
    if k.get('audit'): L.append(f'- **From the code audit** (PR #692; the critic\'s corrected figure and adjusted fix govern; a condition binds only when the row edits that function; §14): {k["audit"]}')
    L.append(f'- **Realm lines** (each with its control; FIRES unless marked): {LINES.get(t, "—")}')
    L.append('')
    multi = len(k['prs']) > 1
    L.append('| handle | ' + ('PR | ' if multi else '') + 'one line | owner | source pointer |')
    L.append('|---|' + ('---|' if multi else '') + '---|---|---|')
    for r in BYTRACK[t]:
        pr = ''
        if multi:
            if len(r['prs']) == 1: pr = f'{r["prs"][0]} | '
            else:
                parts = []
                for n in r['prs']:
                    hh = [h for h in r['handles'] if LAND[h] == n]
                    parts.append(f'{n}: {", ".join(hh)}' if len(hh) <= 8 else f'{n}: the rest')
                pr = '; '.join(parts) + ' | '
        held = '**HELD** ' if any(h in HELD for h in r['handles']) and t != 'R05.thread' and not r['line'].startswith('**HELD') else ''
        if multi and any(h in HELD for h in r['handles']): pr = '— | '
        L.append(clean(f'| {r["first"]} | {pr}{held}{r["line"]} | {r["owner"]} | {r["pointer"]} |'))
    L.append('')
    return L
def sec7(lanes, start=1):
    L = []
    for ln in lanes:
        i = LANE_ORDER.index(ln) + 1
        name, intro = LANE_INTRO[ln]
        ts = [t for t in TRACK_ORDER if LANE[t] == ln]
        L += [f'### 7.{i} Lane {ln}: {name}', '',
              f'**Purpose and scope.** {intro[0].upper() + intro[1:]}', '',
              f'**Tracks** ({len(ts)}): ' + ', '.join(f'`{t}`' for t in ts) + f'. **Claims and next actions:** `registers/handoffs/HANDOFF_{ln}.md`, one in-flight row per track. **Ledger:** `registers/editorial_ledger_{ln.lower()}.jsonl`. A session of this lane reads this section, §1, its requirement\'s card in §5 and §4.5; each row\'s full text is at its pointer (`git show 81e389745:workplans/<file>`).', '']
        if ln == 'IN':
            L += ['**Closer duties of this lane.** The closes of S-R08, S-R02, S-R03, S-R06, S-R07, S-R09, S-R04 and S-R05, each by the track named in §5 (S-R04\'s closer is R04.c2d, with S-R04.c4.03); and THE COUNT (§8). The trunk has no close of its own: each trunk track closes on its own lanes, and the base reading is T0.obs\'s (§4.2).', '']
        for t in ts: L += track_card(t)
        if ln == 'IN':
            L += ['#### S-R04\'s closer', '', '| handle | one line | owner | source pointer |', '|---|---|---|---|']
            for r in BYTRACK['R04.closer']: L.append(f'| {r["first"]} | {clean(r["line"])} | {clean(r["owner"])} | {r["pointer"]} |')
            L.append('')
    return L
if __name__ == '__main__':
    t = '\n'.join(sec7(LANE_ORDER))
    print(len(t), t.count('\n'))
    i = t.index('#### `R04.c5`'); print(t[i:i + 3000])
