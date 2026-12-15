"""Shared model: v14 census text per handle, DEPENDS ON / GATE edges, r1 placement."""
import re, json, glob, collections, subprocess
HP = r'B\d+[A-Za-z]*\d*[A-Za-z]?'
V14 = '../xcheck/v14/'
FILES = {}
for f in sorted(glob.glob(V14 + '*.md')):
    L = open(f).read().split('\n')
    pat = re.compile(r'#{3,4} (%s\.[0-9A-Za-z]+)\b' % HP)
    idx = [(i, pat.match(l).group(1)) for i, l in enumerate(L) if pat.match(l)]
    for k, (i, h) in enumerate(idx):
        j = idx[k + 1][0] if k + 1 < len(idx) else len(L)
        end = j
        for q in range(i + 1, j):
            if re.match(r'#{1,3} ', L[q]):
                end = q; break
        FILES[h] = (f.split('/')[-1], L[i:end])
CENSUS = json.load(open('census.json'))

def _expand_full_ranges(text):
    # "B41.02 to B41.12" (both ends written in full) -> "B41.02 to .12", so the range reader below expands it
    return re.sub(r'(%s)\.(\d+)\s+to\s+\1\.(\d+)' % HP, lambda m: f'{m.group(1)}.{m.group(2)} to .{m.group(3)}', text)
def handles_in(text):
    text = _expand_full_ranges(text)
    out = []
    for m in re.finditer(r'(%s)\.(\w+)((?:\s*(?:,\s*and|/|,|and|to)\s*\.\w+)*)' % HP, text):
        pre, first, rest = m.group(1), m.group(2), m.group(3)
        seq = [first]
        for t in re.finditer(r'(,\s*and|/|,|and|to)\s*\.(\w+)', rest):
            if t.group(1) == 'to' and seq[-1].isdigit() and t.group(2).isdigit():
                a, b = int(seq[-1]), int(t.group(2)); w = len(t.group(2))
                seq += [f'{n:0{w}d}' for n in range(a + 1, b + 1)]
            else:
                seq.append(t.group(2))
        out += [f'{pre}.{s}' for s in seq]
    return out

def line_of(h, key):
    if h not in FILES: return ''
    ls = [l for l in FILES[h][1] if re.match(r'-\s*\**%s' % key, l)]
    return ' '.join(ls)

def dep_edges(h):
    txt = re.split(r'EXISTS-IN-TREE', line_of(h, 'DEPENDS ON'))[0]
    return sorted({d for d in handles_in(txt) if d != h})

def gate_edges(h):
    txt = line_of(h, 'GATE')
    return sorted({d for d in handles_in(txt) if d != h})

def dep_edges_full(h):
    """Every handle on the DEPENDS ON line(s), with no truncation at EXISTS-IN-TREE."""
    txt = line_of(h, 'DEPENDS ON')
    return sorted({d for d in handles_in(txt) if d != h})

def clause(h, d):
    txt = line_of(h, 'DEPENDS ON')
    suf = d.split('.')[1]; pre = d.split('.')[0]
    cs = [c for c in re.split(r';', txt) if re.search(r'\.%s\b' % re.escape(suf), c)]
    return ' / '.join(c.strip() for c in cs)
