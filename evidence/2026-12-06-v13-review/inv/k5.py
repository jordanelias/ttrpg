import sys; sys.path.insert(0,'.')
import lib,groups,json,glob,collections
i=lib.Idx()
recs=[];n=0
tot=collections.Counter()
for p in sorted(glob.glob(lib.R+'/engine/season/queries/*.py')):
    rel=p.replace(lib.R+'/','')
    for name,line,kd,cls,node in lib.defs_of(rel):
        if kd=='method': continue
        base=name
        if base.startswith('_'): continue
        a=lib.analyze(node) if kd=='def' else dict(args=[],fx=[],rosters=[],event_kinds=[],attr_stores=[],calls=[])
        own,ext=lib.fn_refs(i,rel,name)
        # distinct non-test files referencing it (excluding own)
        files=[q for q,nm in i.names.items() if q!=rel and nm.get(base,0) and lib.cat(q)=='core']
        hfiles=[q for q,nm in i.names.items() if q!=rel and nm.get(base,0) and lib.cat(q) in('harness','tools')]
        fl=lib.fn_flags(rel,own,ext,node)
        n+=1
        g={'faction_q':1,'clock':7}.get(rel.split('/')[-1][:-3]) or groups.name_group(name)
        tot[rel.split('/')[-1]]+=1
        recs.append(dict(id=f'K5.{n}',kind=5,group=g,name=('class ' if kd=='class' else 'q ')+rel.split('/')[-1][:-3]+'.'+name,loc=f'{rel}:{line}',
            into='args '+', '.join(a['args'])+('; fx: '+', '.join(a['fx']) if a['fx'] else '')+('; rosters: '+', '.join(a['rosters']) if a['rosters'] else ''),
            out=('event kinds named: '+', '.join(a['event_kinds']) if a['event_kinds'] else ''),
            readers={'core_files_outside':len(files),'core_refs_ext':ext.get('core',0),'in_file_refs':own,'harness+tools_files':len(hfiles),'test_refs':ext.get('test',0)},writers=None,flags=fl+(['no-core-caller-outside-own-file'] if not files and not fl else []),
            note='stores:'+','.join(a['attr_stores'][:6]) if a['attr_stores'] else ''))
json.dump(recs,open('rec_k5.json','w'),indent=1)
print(len(recs),tot)
print(collections.Counter(tuple(r['flags']) for r in recs))
