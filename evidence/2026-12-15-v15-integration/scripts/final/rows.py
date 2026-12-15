"""Parse the edited draft's position tables into row records keyed by handle."""
import re, collections
import elib, edits_e1, edits_e2, edits_e3, edits_e4
assert not elib.FAIL, elib.FAIL
from final_map import TRACK, LAND, LAST, HELD, node
HP = r'B\d+[A-Za-z]*\d*[A-Za-z]?'
def expand(cell):
    m = re.search(r'\(less ([^)]*)\)', cell)
    cell_nl = re.sub(r'\(less [^)]*\)', '', cell)
    out = []
    for part in cell_nl.split(';'):
        part = part.strip().strip('`')
        pm = re.match(r'(%s)\.' % HP, part)
        if not pm: continue
        pre = pm.group(1)
        for t in re.split(r',\s*', part):
            t = t.strip()
            pm2 = re.match(r'^(%s)\.' % HP, t)
            if pm2:
                pre = pm2.group(1); t = '.' + t[len(pm2.group(0)):]
            rm = re.match(r'^\.?(\w+) to \.?(\w+)$', t)
            if rm:
                a, b = rm.groups()
                if a.isdigit() and b.isdigit():
                    w = len(a)
                    out += [f'{pre}.{n:0{w}d}' for n in range(int(a), int(b) + 1)]
                else: out += [f'{pre}.{a}', f'{pre}.{b}']
            else:
                mm = re.match(r'^\.?(\w+)$', t)
                if mm: out.append(f'{pre}.{mm.group(1)}')
    if m:
        for x in re.split(r',\s*', m.group(1)):
            x = x.strip()
            if x.startswith('.'):
                pre = out[0].split('.')[0]
                out = [o for o in out if o != f'{pre}{x}']
    return out
def handles_of(first):
    if first.startswith(('S-R0', 'GO.', 'T0.')):
        pre = None; hh = []
        for h in re.split(r',\s*', first):
            h = h.strip()
            if h.startswith(('S-R', 'GO.', 'T0.')): pre = h.rsplit('.', 1)[0]; hh.append(h)
            elif h.startswith('B'): hh += expand(h)
            else: hh.append(pre + h)
        return hh
    if first.startswith(('B52.', 'B99')) or first == 'B19.71' or first == 'B43.11': return [first]
    return expand(first)
ROWS = []   # dict(first, handles, line, owner, pointer, slice)
sl = None; shape = None
for ln in elib.T['t'].split('\n'):
    m = re.match(r'### (S-R0\d)\.', ln)
    if m: sl = m.group(1)
    if ln.startswith('## 3.'): sl = 'T0'
    if ln.startswith('## 5.'): sl = 'COUNT'
    if ln.startswith('## 6.'): sl = None
    if sl is None or not ln.startswith('|'): continue
    cells = [c.strip() for c in ln.strip().strip('|').split('|')]
    if cells[0] == 'handle': shape = cells; continue
    if not re.match(r'(B\d|S-R0\d\.|GO\.|T0\.)', cells[0]): continue
    if shape is None or len(cells) != len(shape): continue
    d = dict(zip(shape, cells))
    ROWS.append({'first': cells[0], 'handles': handles_of(cells[0]), 'line': d.get('one line', ''),
                 'owner': d.get('owner', d.get('owner file', d.get('falsifier', ''))), 'pointer': d.get('source pointer', ''), 'slice': sl,
                 'port': 'falsifier' in d})
if __name__ == '__main__':
    print(len(ROWS), 'rows;', sum(len(r['handles']) for r in ROWS), 'handles')
    seen = collections.Counter(h for r in ROWS for h in r['handles'])
    print('dup', [h for h, n in seen.items() if n > 1])
    print('in rows not in TRACK:', sorted(h for h in seen if h not in TRACK))
    print('in TRACK not in rows:', sorted(h for h in TRACK if h not in seen))
    for r in ROWS:
        ts = sorted({TRACK[h] for h in r['handles'] if h in TRACK})
        if len(ts) > 1: print('SPLIT', r['first'], ts, {t: [h for h in r['handles'] if TRACK.get(h) == t] for t in ts})
