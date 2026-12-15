import re, json, collections
exec(open('edges.py').read().split("edges=[]")[0])   # reuse parsing: track, placed, FILES
ID=re.compile(r'`([A-Za-z_][A-Za-z0-9_]*)`')
use=collections.defaultdict(lambda: collections.defaultdict(set))  # (file,ident) -> track -> {handles}
for h in sorted(placed):
    if h not in FILES: continue
    body=FILES[h][1]
    wl=[l for l in body if re.match(r'-\s*WHERE',l)]
    if not wl: continue
    txt=' '.join(wl)
    # split into file-led segments at ';'
    for seg in re.split(r';|\. ',txt):
        fm=re.search(r'`((?:engine/|modules/|tools/|references/|systems/)?[A-Za-z0-9_/\.]+\.(?:py|yaml|json|md))`',seg)
        if not fm: continue
        fpath=fm.group(1)
        # normalise: bare name -> keep
        idents=set(ID.findall(seg))-{fpath}
        idents={i for i in idents if not re.search(r'\.(py|yaml|json|md)$',i) and not i.isupper() or (i.isupper() and len(i)>3)}
        # '::name' forms
        for m in re.finditer(r'`[^`]*::([A-Za-z_][A-Za-z0-9_]*)`',seg): idents.add(m.group(1))
        for i in idents: use[(fpath.split('/')[-1],i)][track[h]].add(h)
clash=[(k,v) for k,v in use.items() if len(v)>=2]
print(len(clash),'(file, identifier) pairs named by 2+ tracks')
for (f,i),v in sorted(clash, key=lambda kv:(-len(kv[1]),kv[0])):
    print(f'{f}::{i}: '+' | '.join(f'{t}: {",".join(sorted(hs))[:60]}' for t,hs in sorted(v.items())))
