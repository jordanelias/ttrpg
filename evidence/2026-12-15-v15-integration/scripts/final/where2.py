"""Write sets and same-identifier clashes from the v14 WHERE lines under the final track map."""
import re, collections
from final_map import *
from rows2 import FINAL
ID = re.compile(r'`([A-Za-z_][A-Za-z0-9_]*)`')
PATH = re.compile(r'`((?:S/|engine/|modules/|tools/|references/|systems/|tests/)?[A-Za-z0-9_/\.\-]+\.(?:py|yaml|json))`')
import glob as _g
_BARE = {}
for _f in _g.glob('/home/user/ttrpg/engine/season/**/*.*', recursive=True):
    _BARE.setdefault(_f.split('/')[-1], []).append(_f.replace('/home/user/ttrpg/', ''))
def norm(p):
    if '/' not in p and len(_BARE.get(p, [])) == 1: return _BARE[p][0]
    if p.startswith('S/'): p = 'engine/season/' + p[2:]
    if '/' not in p or p.split('/')[0] in ('loop', 'queries', 'decision', 'data', 'state', 'harness', 'seam', 'boot', 'manifest', 'cases'):
        p = 'engine/season/' + p
    return p
def skip(p):
    return '/tests/' in p or p.split('/')[-1].startswith('test_') or p.endswith('hole_register.yaml') or p.startswith('tests/valoria')
WS = collections.defaultdict(set); USE = collections.defaultdict(lambda: collections.defaultdict(set))
for h in sorted(TRACK):
    if h in HELD or h not in FILES: continue
    txt = line_of(h, 'WHERE')
    for seg in re.split(r';', txt):
        fm = PATH.search(seg)
        if not fm: continue
        p = norm(fm.group(1))
        if skip(p): continue
        WS[TRACK[h]].add(p)
        idents = set(ID.findall(seg))
        for m in re.finditer(r'`[^`]*::([A-Za-z_][A-Za-z0-9_]*)`', seg): idents.add(m.group(1))
        idents = {i for i in idents if len(i) > 3 and not i.startswith('test_')}
        for i in idents: USE[(p, i)][TRACK[h]].add(h)
for r in FINAL:                      # new rows: owner cells
    if any(h in FILES for h in r['handles']): continue
    for m in PATH.finditer(r['owner']):
        p = norm(m.group(1))
        if not skip(p) and r['track'] not in ('R05.thread',): WS[r['track']].add(p)
    for m in re.finditer(r'`([A-Za-z0-9_/\.]+\.(?:py|yaml))::([A-Za-z_][A-Za-z0-9_]*)`', r['owner']):
        USE[(norm(m.group(1)), m.group(2))][r['track']].update(r['handles'])
CLASH = sorted(((k, v) for k, v in USE.items() if len(v) >= 2), key=lambda kv: (kv[0][0], kv[0][1]))
if __name__ == '__main__':
    for t in sorted(WS): print(t, len(WS[t]))
    print(len(CLASH), 'identifier clashes')
    for (f, i), v in CLASH:
        print(f'{f.replace("engine/season/","")}::{i}: ' + ' | '.join(f'{t}: {",".join(sorted(hs))[:40]}' for t, hs in sorted(v.items())))
