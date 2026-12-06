import sys; sys.path.insert(0,'.')
import lib,groups,yaml,json,collections
i=lib.Idx()
w=yaml.safe_load(open(lib.R+'/engine/season/write_matrix.yaml'))
rows=w['rows']
txt=open(lib.R+'/engine/season/write_matrix.yaml').read().splitlines()
vs=yaml.safe_load(open(lib.R+'/engine/season/verb_table.yaml'))['verbs']
vw=collections.defaultdict(list)
for v in vs:
    ws=v['writes'] if isinstance(v['writes'],list) else sorted({x for l in v['writes'].values() for x in l})
    for x in ws: vw[x].append(v['verb'])
sites=json.load(open('k3_sites.json'))
recs=[]
fg={'Person':None}
def grp(kind,field):
    k=f'{kind}.{field}'
    m={'Person.stance':1,'Person.weight':6,'Person.body':4,'Person.scar':4,'Person.conviction':8,'Person.coherence':8,'Person.axis_count':8,'Person.claim_ledger':2,'Person.pursuits':1,'Person.exists':1,'Person.travel_leg':6,'Person.captive':1,'Person.convictions':8,'Person.beliefs':2}
    if k in m: return m[k]
    return {'Tenure':1,'DocketItem':1,'Record':1,'Date':7,'Rung':6,'Site':6,'Act[]':9,'Event[]':9}.get(kind,9)
for n,r in enumerate(rows,1):
    key=f"{r['kind']}.{r['field']}"
    ln=None
    for k,l in enumerate(txt,1):
        if l.strip().startswith('- kind:') and k<len(txt) and ':' in txt[k] and ':' in l and l.split(':',1)[1].strip().strip('"\'')==r['kind'] and txt[k].split(':',1)[1].strip().strip('"\'')==r['field']: ln=k
    vwr=vw.get(key,[])
    ds=[s for s in sites if s['cat']=='core' and s['record_kind'] in(r['kind'],) and s['fieldname']==r['field']]
    dsh=[s for s in sites if s['cat']=='harness' and s['record_kind']==r['kind'] and s['fieldname']==r['field']]
    dyn=[s for s in sites if s['cat']=='core' and s['record_kind'].startswith('<')]
    tok=i.counts(r['field'],strs=False)
    flags=[]
    if not vwr and not ds: flags.append('zero-writer(no verb row lists it, no direct core w.write(record_kind,fieldname) site)')
    if not vwr and not ds and dsh: flags.append('harness-only-writer')
    if r.get('unproduced'): flags.append('unproduced:'+str(r['unproduced']))
    recs.append(dict(id=f'K3.{n}',kind=3,group=grp(r['kind'],r['field']),name='write-row '+key,loc=f"engine/season/write_matrix.yaml:{ln}",
      into=f"steps={r['steps']} class={r['class']} social={r['social']}; by: {str(r['by'])[:140]}",
      out=f"emits: {str(r['emits'])[:100]}",
      readers={'field-name token refs (Attribute/Name/str)':dict(tok)},
      writers={'verb rows':vwr,'direct core write sites':[f"{s['file']}:{s['line']}" for s in ds],'harness-only sites':[f"{s['file'].split('/')[-1]}:{s['line']}" for s in dsh]},
      flags=flags))
n=len(recs)
# retired
for r in w['retired']:
    n+=1
    nm=r if isinstance(r,str) else r['name']
    recs.append(dict(id=f'K3.{n}',kind=3,group=9,name='retired-row '+nm,loc='engine/season/write_matrix.yaml (retired:)',into='',out='',readers={},writers={},flags=['retired']))
json.dump(recs,open('rec_k3.json','w'),indent=1)
print(len(recs))
for r in recs: print(r['id'],r['name'],len(r['writers'].get('verb rows',[])) if r['writers'] else '-',len(r['writers'].get('direct core write sites',[])) if r['writers'] else '-',[f[:40] for f in r['flags']])
