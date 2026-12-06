import sys; sys.path.insert(0,'.')
import lib,groups,json,collections,ast
i=lib.Idx()
import importlib
R=json.load(open('k9_reach.json'))
def modname(p): 
    m=p[:-3].replace('/','.')
    return m[:-9] if m.endswith('.__init__') else m
path_of={modname(p):p for p in i.src}
# importers per file (non-own)
imp=collections.defaultdict(lambda: collections.defaultdict(set))
for p,s in i.src.items():
    try:t=ast.parse(s)
    except: continue
    pkg=modname(p) if p.endswith('__init__.py') else modname(p).rsplit('.',1)[0]
    for n in ast.walk(t):
        names=[]
        if isinstance(n,ast.Import): names=[a.name for a in n.names]
        elif isinstance(n,ast.ImportFrom):
            base=n.module or ''
            if n.level:
                parts=pkg.split('.'); parts=parts[:len(parts)-(n.level-1)]; base='.'.join(parts+([n.module] if n.module else []))
            names=[base]+[base+'.'+a.name for a in n.names]
        for m in names:
            parts=m.split('.')
            for k in range(len(parts),0,-1):
                c='.'.join(parts[:k])
                if c in path_of:
                    q=path_of[c]
                    if q!=p: imp[q][lib.cat(p)].add(p)
                    break
out=[]
for p in sorted(q for q in i.src if q.startswith('systems/') and lib.cat(q)=='core'):
    dd=lib.defs_of(p) if True else []
    pubs=[d for d in dd if d[2] in('def','class') and not d[0].startswith('_')]
    im={c:sorted(v) for c,v in imp[p].items()}
    # exclude intra-systems importers (same subsystem) from 'core'
    core_out=[x for x in im.get('core',[]) if x.split('/')[:2]!=p.split('/')[:2]]
    core_in=[x for x in im.get('core',[]) if x.split('/')[:2]==p.split('/')[:2]]
    season=[x for x in im.get('core',[]) if x.startswith('engine/season/')]
    out.append(dict(file=p,n_public=len(pubs),import_core_outside_subsystem=core_out,import_same_subsystem=core_in,import_engine_season=season,import_harness=im.get('harness',[]),import_tools=im.get('tools',[]),import_tests=len(im.get('test',[])),entry_points=[d[0] for d in pubs if d[0] in('main','run','simulate','sim','walkthrough')]))
json.dump(out,open('k9_systems.json','w'),indent=1)
for o in out: print(o['file'],o['n_public'],'core-out',len(o['import_core_outside_subsystem']),'season',len(o['import_engine_season']),'harness',len(o['import_harness']),'tools',len(o['import_tools']),'tests',o['import_tests'])
