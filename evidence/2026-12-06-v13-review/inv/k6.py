import sys; sys.path.insert(0,'.')
import lib,groups,json,glob,collections,ast
i=lib.Idx(); g=lib.Graph(i)
aux=json.load(open('k2_aux.json'))
eff=aux['eff']
fn2verb={}
for v,l in eff.items():
    for x in l:
        pth,ln,nm=x.split(':'); fn2verb.setdefault((pth,nm),[]).append(v)
recs=[];n=0
files=sorted(glob.glob(lib.R+'/engine/season/loop/effects_*.py'))+[lib.R+'/engine/season/loop/matter.py']
for p in files:
    rel=p.replace(lib.R+'/','')
    if rel.endswith('effects.py'): continue
    for name,line,kd,cls,node in lib.defs_of(rel):
        if kd!='def': continue
        a=lib.analyze_eff(node)
        cl=g.closure(rel,node,depth=1)
        writes_any=bool(a['subjects'] or a['wcalls'] or a['attr_stores'] or a['event_kinds'] or 'write' in a['calls'] or '<Event>' in a['calls'] or '<Claim>' in a['calls'] or a['meth'])
        own,ext=lib.fn_refs(i,rel,name)
        vb=fn2verb.get((rel,name))
        fl=[]
        if vb is None: fl=lib.fn_flags(rel,own,ext,node)
        n+=1
        gr=groups.path_group(rel) or 9
        if vb: gr=groups.VERB_GROUP.get(vb[0],gr)
        recs.append(dict(id=f'K6.{n}',kind=6,group=gr,name=('effect['+','.join(vb)+'] ' if vb else 'fn ')+rel.split('/')[-1][:-3]+'.'+name,loc=f'{rel}:{line}',
          into=('operands: '+', '.join(a['operands']) if a['operands'] else '')+('; fx: '+', '.join(a['fx']) if a['fx'] else '')+('; world: '+', '.join(a['world_attrs'][:10]) if a['world_attrs'] else '')+('; queries(<=1 lvl): '+', '.join(cl['queries'][:10]) if cl['queries'] else '')+('; rosters: '+', '.join(a['rosters']) if a['rosters'] else ''),
          out=('subjects: '+', '.join(a['subjects']) if a['subjects'] else '')+('; attr-stores: '+', '.join(a['attr_stores'][:8]) if a['attr_stores'] else '')+('; gate calls: '+', '.join(a['wcalls']) if a['wcalls'] else '')+('; event kinds: '+', '.join(a['event_kinds']) if a['event_kinds'] else '')+('; builds: '+', '.join(c for c in a['calls'] if c.startswith('<')) if any(c.startswith('<') for c in a['calls']) else ''),
          readers={'in_file':own,'ext':dict(ext)},writers=None,flags=fl,note='writes-detected' if writes_any else 'no write/emit pattern detected'))
json.dump(recs,open('rec_k6.json','w'),indent=1)
print(len(recs),collections.Counter(r['group'] for r in recs))
print([ (r['name'],r['flags']) for r in recs if r['flags']])
