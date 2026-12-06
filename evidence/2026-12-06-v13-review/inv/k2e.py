import sys; sys.path.insert(0,'.')
import lib,groups,json,subprocess,re,collections
i=lib.Idx()
aux=json.load(open('k2_aux.json'))
evk=aux['evk']
recs=json.load(open('rec_k2.json'))
vg={r['name'][5:]:r['group'] for r in recs}
yfiles=['engine/season/rosters.yaml','engine/season/offices.yaml','engine/season/arrangements.yaml','engine/season/goals.yaml','engine/season/tensions.yaml','engine/season/cohorts.yaml','engine/season/npcs.yaml','engine/season/venues.yaml','engine/season/governance_spine.yaml','engine/season/ENDINGS_CLASSIFIED.yaml','engine/season/write_matrix.yaml']
ytxt={f:open(lib.R+'/'+f).read() for f in yfiles}
out=[]
for n,(k,vs) in enumerate(sorted(evk.items()),1):
    py=i.counts(k,strs=True)
    # exclude py occurrences that are only in data/verbs.py? keep
    yc={f.split('/')[-1]:len(re.findall(r'(?<![\w.])'+re.escape(k)+r'(?![\w])',t)) for f,t in ytxt.items()}
    yc={a:b for a,b in yc.items() if b}
    flags=[]
    if not py.get('core'): flags.append('zero-reader(code-literal,core)')
    if not py.get('core') and not yc: flags.append('zero-reader(any code or season yaml roster)')
    if not py.get('core') and not py.get('harness') and not yc and py.get('test'): flags.append('test-only-caller')
    out.append(dict(id=f'K2e.{n}',kind='2e',group=vg[vs[0]],name='event-kind '+k,loc='emitted by verbs: '+', '.join(vs),readers={'py':dict(py),'yaml':yc},flags=flags))
json.dump(out,open('rec_k2e.json','w'),indent=1)
print(len(out),collections.Counter(tuple(o['flags']) for o in out))
for o in out:
    if o['flags']: print(o['name'],o['loc'][:60],o['readers'],o['flags'])
