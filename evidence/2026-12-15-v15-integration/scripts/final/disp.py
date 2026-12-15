"""Dispositions of the 657 census rows: placed / deferred / cut, by batch; v15's own numbers re-derived as a control."""
import re, json, collections
from final_map import *
from base import dep_edges_full
V15 = open('/home/user/ttrpg/workplans/valoria_workplan_v15.md').read()
a = V15.index('| batch | open | placed'); b = V15.index('| **total**')
BATCH = []; CUT15 = {}; STATED = {}
for ln in V15[a:b].split('\n')[2:]:
    if not ln.startswith('|'): continue
    c = [x.strip() for x in ln.strip().strip('|').split('|')]
    name = c[0]; pre = re.match(r'(B\d+[A-Za-z]*\d*[a-z]?)', name).group(1)
    if name.startswith('B44f'): pre = 'B44'
    BATCH.append((name, pre)); STATED[pre] = (int(c[1]), c[2], c[3], c[4])
    cut = c[4]
    m = re.match(r'(\d+)\s*(.*)', cut); n = int(m.group(1)); rest = m.group(2).strip()
    got = {}
    if n:
        if rest in ('N',): got[pre + '.99'] = 'N'
        else:
            body = re.sub(r'\([^)]*\)', '', rest[1:-1] if rest.startswith('(') else rest)
            pend = []
            for tok in re.split(r'[,;]', body):
                tok = tok.strip()
                mm = re.match(r'\.(\w+)(?:\s+([PRNDST]))?(?::.*)?$', tok)
                assert mm, (name, tok)
                pend.append(mm.group(1))
                if mm.group(2):
                    for x in pend: got[f'{pre}.{x}'] = mm.group(2)
                    pend = []
            assert not pend, (name, pend)
        assert len(got) == n, (name, n, got)
    if 'B44.99' in got: got['B44f.99'] = got.pop('B44.99')
    CUT15.update(got)
def batch_of(h):
    p = h.split('.')[0]
    return p
V15PLACED = {r[0] for r in json.load(open('../xcheck/placed_raw.json'))} | {'B44.08', 'B47.01', 'B45.03', 'B44.R2'}
CUT = dict(CUT15); CUT.update({'B38.61': 'D', 'B98.77': 'D'})
PLACED = {h for h in TRACK if h in CENSUS}
DEFER = {h for h in CENSUS if h not in PLACED and h not in CUT}
def compress(hs):
    """['B26.02','B26.03','B26.04','B26.16'] -> '.02 to .04, .16'"""
    nums = sorted(hs, key=lambda h: (not h.split('.')[1].isdigit(), h.split('.')[1].zfill(4)))
    out = []; run = []
    def flush():
        if not run: return
        if len(run) >= 3: out.append(f'.{run[0]} to .{run[-1]}')
        else: out.extend(f'.{x}' for x in run)
    for h in nums:
        s = h.split('.')[1]
        if s.isdigit() and run and run[-1].isdigit() and int(s) == int(run[-1]) + 1 and len(s) == len(run[-1]): run.append(s)
        else:
            flush(); run = [s]
    flush()
    return ', '.join(out)
if __name__ == '__main__':
    # control: v15's own numbers from v15's own placement
    p15 = {h for h in V15PLACED if h in CENSUS}
    print('v15 control: placed', len(p15), 'cut', len(CUT15), 'deferred', len(CENSUS) - len(p15) - len(CUT15), '(v15 states 329 / 73 / 255)')
    print('cut rows placed in v15?', sorted(set(CUT15) & p15))
    print('v16: placed', len(PLACED), 'of which HELD', len(PLACED & HELD), 'deferred', len(DEFER), 'cut', len(CUT), 'sum', len(PLACED) + len(DEFER) + len(CUT), 'census', len(CENSUS))
    assert not (PLACED & set(CUT)), PLACED & set(CUT)
    # edges from scheduled rows to rows this plan does not place
    un = []
    for h in sorted(PLACED - HELD):
        for d in dep_edges_full(h):
            if d in CENSUS and d not in PLACED: un.append((h, d, 'cut ' + CUT[d] if d in CUT else 'deferred'))
    print(len(un), 'edges to unplaced rows:', collections.Counter(x[2].split()[0] for x in un))
    print('deferred targets:', sorted({d for h, d, k in un if k == 'deferred'}))
    for h, d, k in un: print(f'  {h}[{TRACK[h]}] -> {d} ({k})')
