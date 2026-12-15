"""Sections 5 (the nine), 6 (verb ledger), 7 (lanes)."""
from gen_d import *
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
def needs_md(t):
    out = []
    for n in sorted({node(h) for h in TRACK if TRACK[h] == t and h not in HELD and node(h) in LAY}, key=lambda n: n):
        ps = [p for p in preds(n) if p not in ('T0',) and tr_of(p) != t]
        ws = []
        for p in ps:
            if all(w.startswith('rule') for w in WHY[(p, n)]): continue
            ws.append(f'`{p}` ({"; ".join(w for w in WHY[(p, n)] if not w.startswith("rule"))})')
        slate = 'R08.in/1' in preds(n) and n != 'R08.in/1'
        base = 'the trunk\'s close' + (', the slate repair' if slate else '')
        if LAY[n] == 0: out.append(f'  - `{n}` starts on `main` and waits on nothing; the trunk\'s close waits on it. Layer 0.'); continue
        out.append(f'  - `{n}` waits on {base}' + ('; ' + '; '.join(ws) if ws else '') + f'. Layer {LAY[n]}.')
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
    L.append(f'- **Lane** {LANE[t]} · **serves** {"the trunk" if sv == "T0" else sv.replace("S-R", "R-")} · **tests** {k["tests"]} · **hash class** {k["hash"]} · **ids** {BLOCKS_ED[t]}; {BLOCKS_H[t]} · **rows** {len(hs)}.')
    L.append('- **PRs.** ' + ' '.join(f'**`{t}/{n}`**: {d}.' if len(k['prs']) > 1 else f'One PR: {d}.' for n, d in k['prs'].items()))
    if t not in EXTERNAL and t != 'R05.thread':
        L.append('- **Waits on** (the handle that needs it, and the handle needed):'); L += needs_md(t)
        gv = gives_md(t)
        L.append('- **Provides** (who waits on which row): ' + ('; '.join(gv) if gv else 'no other track waits on a row of this one') + '.')
        rg = [f'{a} is read once {d} (`{node(d)}`) is on `main` ({w})' for a, d, w in READS.get(t, [])]
        if rg: L.append('- **Read-gates:** ' + '; '.join(rg) + '.')
    L.append(f'- **Functions and keys** (owned or shared under §1.4.9): {k["seats"]}.')
    if WS.get(t) and not t.startswith('T0.'): L.append(f'- **Write set** (the files its rows\' `WHERE` lines name at `81e389745`, tests and generated exports left out; under `engine/season/` unless rooted): {ws_md(t)}.')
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
            L += ['**Closer duties of this lane.** The trunk\'s close (`T0.in`\'s session, §4.2); the closes of S-R08, S-R02, S-R03, S-R06, S-R07, S-R09 and S-R05, each by the track named in §5; S-R04\'s close, by the last R04 track of this repository to merge (whatever its lane), with S-R04.c4.03; and THE COUNT (§8).', '']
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
