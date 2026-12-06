import sys; sys.path.insert(0,'.')
import lib,json,glob,collections
i=lib.Idx()
recs=[];n=0
for p in sorted(glob.glob(lib.R+'/engine/dice_engine/*.py')+glob.glob(lib.R+'/engine/substrate/*.py')):
    rel=p.replace(lib.R+'/','')
    if lib.cat(rel)=='test' or rel.endswith('__init__.py'): continue
    for name,line,kd,cls,node in lib.defs_of(rel):
        if kd=='method' or name.startswith('_'): continue
        a=lib.analyze(node) if kd=='def' else dict(args=[],fx=[],rosters=[])
        own,ext=lib.fn_refs(i,rel,name)
        eng=sum(1 for q,nm in i.names.items() if q!=rel and nm.get(name,0) and q.startswith('engine/season/') and lib.cat(q)=='core')
        fl=lib.fn_flags(rel,own,ext,node)
        n+=1
        recs.append(dict(id=f'K9p.{n}',kind=9,group=8,name=('class ' if kd=='class' else 'fn ')+rel.split('/')[-1][:-3]+'.'+name,loc=f'{rel}:{line}',into='args '+', '.join(a['args']),out='',readers={'in_file':own,'ext':dict(ext),'engine_season_core_files':eng},writers=None,flags=fl))
json.dump(recs,open('rec_k9p.json','w'),indent=1)
print(len(recs),[ (r['name'],r['flags']) for r in recs if r['flags']])
