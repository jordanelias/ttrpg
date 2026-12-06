import sys; sys.path.insert(0,'.')
import lib,groups,json,glob,collections,ast,os
i=lib.Idx()
R=json.load(open('k9_reach.json')); rt=set(R['runtime']); rf=set(R['role_files'])
import yaml
roles=yaml.safe_load(open(lib.R+'/references/module_contracts.yaml'))['composition_roles']
tgt={r['target'] for r in roles.values()}
recs=[];n=0
perfile=[]
for p in sorted(q for q in i.src if (q.startswith('modules/') or q.startswith('systems/')) and lib.cat(q)=='core'):
    try: dd=lib.defs_of(p)
    except Exception: continue
    pubs=[d for d in dd if d[2] in('def','class') and not d[0].startswith('_')]
    reach=p in rt
    zero=[]; rows=[]
    for name,line,kd,cls,node in pubs:
        own,ext=lib.fn_refs(i,p,name)
        c=ext.get('core',0); 
        # refs from files in same subsystem dir vs engine/season
        sub=collections.Counter()
        for q,nm in i.names.items():
            if q==p: continue
            k=nm.get(name,0)
            if k:
                cq=lib.cat(q)
                tag=('engine_season' if q.startswith('engine/season/') and cq=='core' else 'same_subsystem' if q.split('/')[:2]==p.split('/')[:2] and cq=='core' else 'other_core' if cq=='core' else cq)
                sub[tag]+=k
        mod=p[:-3].replace('/','.')
        is_role=(f"{mod}:{name}" in tgt)
        fl=[]
        tot_nonown_nontest=sum(v for k,v in sub.items() if k in('engine_season','same_subsystem','other_core','harness','tools'))
        if own==0 and tot_nonown_nontest==0 and sum(sub.values())==0 and not is_role: fl.append('zero-reader')
        elif own==0 and tot_nonown_nontest==0 and not is_role: fl.append('test-only-caller')
        elif sub.get('engine_season',0)==0 and not is_role and p.startswith('modules/') : fl.append('no-engine_season-ref(by name)')
        rows.append((name,line,kd,own,dict(sub),is_role,fl))
    perfile.append(dict(file=p,n_public=len(pubs),reachable_via_season=reach,is_role_file=p in rf,rows=rows))
json.dump(perfile,open('k9_files.json','w'),indent=1)
for f in perfile:
    if f['file'].startswith('modules/'):
        z=[r[0] for r in f['rows'] if 'zero-reader' in r[6]]; t=[r[0] for r in f['rows'] if 'test-only-caller' in r[6]]
        print(f['file'],f['n_public'],'reach' if f['reachable_via_season'] else 'NOREACH','role-file' if f['is_role_file'] else '', 'zero',len(z),'testonly',len(t))
