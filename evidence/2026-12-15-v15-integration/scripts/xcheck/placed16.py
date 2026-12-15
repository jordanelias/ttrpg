"""Check 1a: parse the plan's placed handles, their tracks, and each handle's v14 DEPENDS ON edges."""
import re, json, glob, sys, collections
PLAN = open('/tmp/claude-0/s/289966943522/scratchpad/harmonise/valoria_workplan_v16_DRAFT.md').read().split('\n')

def expand(cell):
    """'B22.01 to .05, .11, .14 to .37 (less .13); B33.51' -> list of handles."""
    cell = re.sub(r'\(less [^)]*\)', lambda m: m.group(0), cell)
    less = set()
    m = re.search(r'\(less ([^)]*)\)', cell)
    cell_nl = re.sub(r'\(less [^)]*\)', '', cell)
    out=[]
    for part in cell_nl.split(';'):
        part = part.strip().strip('`')
        pm = re.match(r'(B\d+[A-Za-z]*\d*[A-Za-z]?)\.', part)
        if not pm: 
            # GO.nn / S-R.. / T0.nn handled by caller
            continue
        pre = pm.group(1)
        toks = re.split(r',\s*', part)
        last = None
        i=0
        while i < len(toks):
            t = toks[i].strip()
            pm2 = re.match(r'^(B\d+[A-Za-z]*\d*[A-Za-z]?)\.', t)
            if pm2:
                pre = pm2.group(1)
                t = '.' + t[len(pm2.group(0)):]
            rm = re.match(r'^\.?(\w+) to \.?(\w+)$', t)
            if rm:
                a,b = rm.groups()
                if a.isdigit() and b.isdigit():
                    w=len(a)
                    for n in range(int(a), int(b)+1): out.append(f'{pre}.{n:0{w}d}')
                else:
                    out += [f'{pre}.{a}', f'{pre}.{b}']
            else:
                mm = re.match(r'^\.?(\w+)$', t)
                if mm: out.append(f'{pre}.{mm.group(1)}')
            i+=1
    if m:
        for x in re.split(r',\s*', m.group(1)):
            x=x.strip()
            if x.startswith('.'):
                # attach prefix of first handle
                pre = out[0].split('.')[0] if out else ''
                out = [o for o in out if o != f'{pre}{x}']
    return out

# --- locate sections and slice -> track defaults
SOLE = {'S-R02':'R02.ch','S-R03':'R03.in','S-R06':'R06.ch','S-R08':'R08.in'}
rows=[]  # (handle, slice, track, lineno, rawcell)
slice_=None
col_track=None
for ln, line in enumerate(PLAN, start=1):
    m = re.match(r'### (S-R0\d)\.', line)
    if m: slice_=m.group(1); col_track=None
    if line.startswith('## 3.'): slice_='T0'
    if line.startswith('## 5.'): slice_='COUNT'
    if line.startswith('## 6.'): slice_=None
    if slice_ is None or not line.startswith('|'): continue
    cells=[c.strip() for c in line.strip().strip('|').split('|')]
    if cells[0] in ('handle','verb','track','file (under `engine/season/` unless rooted)') or set(cells[0])<=set('-: '):
        if cells[0]=='handle': col_track = cells.index('track') if 'track' in cells else None
        continue
    first=cells[0]
    if slice_ in ('T0','COUNT') or re.match(r'(B\d|S-R0\d\.|GO\.|T0\.)', first):
        pass
    else: continue
    # track
    if slice_ in SOLE: tr=SOLE[slice_]
    elif slice_=='T0': tr='T0'
    elif slice_=='COUNT': tr='COUNT'
    elif col_track is not None and col_track < len(cells): tr=cells[col_track]
    else: tr='?'
    # S-R04 rows have track as col index 2 ('track') in its tables
    handles=[]
    if first.startswith(('S-R0','GO.','T0.')):
        handles=[h.strip() for h in re.split(r',\s*', first)]
        # 'S-R04.c3.03, .04'
        pre = None; hh=[]
        for h in handles:
            if h.startswith(('S-R','GO.','T0.')): pre=h.rsplit('.',1)[0]; hh.append(h)
            else: hh.append(pre+h)
        handles=hh
    elif first.startswith('B52.') or first=='B19.71':
        handles=[first]
    else:
        handles=expand(first)
        if first.startswith('B99'): handles=[first]
    for h in handles: rows.append((h, slice_, tr, ln, first))
json.dump(rows, open('placed16_raw.json','w'))
print(len(rows), 'placed handle-rows;', len({r[0] for r in rows}), 'distinct')
bh=[r for r in rows if r[0].startswith('B')]
print('B-handles', len({r[0] for r in bh}))
c=collections.Counter(r[0] for r in rows)
print('placed more than once:', [(h,n) for h,n in c.items() if n>1][:20])
print(collections.Counter(r[2] for r in rows))
