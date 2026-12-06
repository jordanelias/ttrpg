import sys; sys.path.insert(0,'.')
import lib,groups,json,glob,collections,ast
i=lib.Idx()
recs=[];n=0
files=sorted(glob.glob(lib.R+'/engine/season/seam/wrappers/*.py'))+[lib.R+'/engine/season/seam/contest.py',lib.R+'/engine/season/seam/ladder.py',lib.R+'/engine/season/manifest/providers.py']
for p in files:
    rel=p.replace(lib.R+'/','')
    if rel.endswith('__init__.py'): continue
    for name,line,kd,cls,node in lib.defs_of(rel):
        if kd=='method': continue
        prov=None
        if kd=='def':
            for d in node.decorator_list:
                if isinstance(d,ast.Call) and getattr(d.func,'id','')=='provider':
                    prov=tuple(ast.unparse(x) for x in d.args)
            a=lib.analyze_eff(node)
        else: a=dict(args=[],fx=[],rosters=[],event_kinds=[],world_attrs=[],calls=[],attr_stores=[],operands=[],subjects=[])
        own,ext=lib.fn_refs(i,rel,name)
        fl=lib.fn_flags(rel,own,ext,node)
        if prov and 'zero-reader' in ' '.join(fl): fl=[f+' (provider-registered)' for f in fl]
        n+=1
        base=rel.split('/')[-1][:-3]
        g=groups.path_group(rel) or 8
        recs.append(dict(id=f'K7.{n}',kind=7,group=g,name=('PROVIDER'+str(prov)+' ' if prov else '')+('class ' if kd=='class' else 'fn ')+base+'.'+name,loc=f'{rel}:{line}',
            into='args '+', '.join(a['args'])+('; world: '+', '.join(a['world_attrs'][:10]) if a['world_attrs'] else '')+('; fx: '+', '.join(a['fx'][:10]) if a['fx'] else '')+('; rosters: '+', '.join(a['rosters'][:6]) if a['rosters'] else ''),
            out=('event kinds: '+', '.join(a['event_kinds']) if a['event_kinds'] else '')+('; builds: '+', '.join(c for c in a['calls'] if c.startswith('<')) if any(c.startswith('<') for c in a['calls']) else ''),
            readers={'in_file':own,'ext':dict(ext)},writers=None,flags=fl,note=''))
json.dump(recs,open('rec_k7.json','w'),indent=1)
print(len(recs),collections.Counter(r['group'] for r in recs))
print([(r['name'],r['flags']) for r in recs if r['flags']])
print([r['name'] for r in recs if r['name'].startswith('PROVIDER')])
