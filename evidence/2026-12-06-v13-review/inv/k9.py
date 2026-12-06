import sys; sys.path.insert(0,'.')
import lib,groups,json,glob,collections,ast,os,yaml
i=lib.Idx()
# module graph
def modname(p): 
    m=p[:-3].replace('/','.')
    return m[:-9] if m.endswith('.__init__') else m
path_of={modname(p):p for p in i.src}
def imports(p):
    t=ast.parse(i.src[p]); out=set()
    pkg=modname(p) if p.endswith('__init__.py') else modname(p).rsplit('.',1)[0]
    for n in ast.walk(t):
        if isinstance(n,ast.Import):
            for a in n.names: out.add(a.name)
        elif isinstance(n,ast.ImportFrom):
            base=n.module or ''
            if n.level:
                parts=pkg.split('.')
                parts=parts[:len(parts)-(n.level-1)]
                base='.'.join(parts+([n.module] if n.module else []))
            out.add(base)
            for a in n.names: out.add(base+'.'+a.name)
    return out
roles=yaml.safe_load(open(lib.R+'/references/module_contracts.yaml'))['composition_roles']
role_targets={r['target'].split(':')[0] for r in roles.values()}
edges={}
for p in i.src:
    if lib.cat(p)=='test': continue
    ims=set()
    for m in imports(p):
        # resolve to longest existing module prefix
        parts=m.split('.')
        for k in range(len(parts),0,-1):
            c='.'.join(parts[:k])
            if c in path_of: ims.add(path_of[c]); break
    edges[p]=ims
# string-resolved roles
role_files={path_of[m] for m in role_targets if m in path_of}
def reach(roots,with_roles=True):
    seen=set(); st=list(roots)
    while st:
        p=st.pop()
        if p in seen: continue
        seen.add(p)
        for q in edges.get(p,()): 
            # package __init__ imports lead to submodules only when imported; accept
            st.append(q)
        # any engine/season file also reaches role targets via composition at runtime if it names a role? keep separate
    return seen
season_core=[p for p in i.src if p.startswith('engine/season/') and lib.cat(p)=='core']
static=reach(['engine/season/loop/driver.py','engine/season/boot/realm.py'])
# runtime: add role target files & their static closure
rt=set(static)
for f in role_files: rt|=reach([f])
json.dump(dict(static=sorted(static),runtime=sorted(rt),role_files=sorted(role_files)),open('k9_reach.json','w'))
for pref in ('modules/','systems/'):
    fs=[p for p in i.src if p.startswith(pref) and lib.cat(p)=='core']
    print(pref,len(fs),'static-reach',sum(1 for p in fs if p in static),'with roles',sum(1 for p in fs if p in rt))
