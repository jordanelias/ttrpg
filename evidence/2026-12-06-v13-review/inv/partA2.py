import sys; sys.path.insert(0,'.')
import lib,groups,yaml,json,collections
vs=yaml.safe_load(open(lib.R+'/engine/season/verb_table.yaml'))['verbs']
ros=yaml.safe_load(open(lib.R+'/engine/season/rosters.yaml'))['rosters']
out=[]; P=out.append
P('\n## PART A2 -- SUMMARY TABLES (kinds 1-3)\n')
# composition
d=yaml.safe_load(open(lib.R+'/references/module_contracts.yaml'))
cr=d['composition_roles']
ec=collections.Counter(r.get('entry','(none)') for r in cr.values())
P(f"**K1.** composition_roles rows: {len(cr)}; by `entry:` {dict(ec)}; `kind: value` rows: {sum(1 for r in cr.values() if r.get('kind')=='value')}. `modules:` list rows: {len(d['modules'])} (resolver mix {dict(collections.Counter(m.get('resolver') for m in d['modules']))}; wiring.build mix {dict(collections.Counter(m['wiring'].get('build') for m in d['modules']))}). Sub-entries stating IN/OUT: `combat.modules` 11 rows (2 with `in`/`out` lists, 9 without), `fieldwork.entries` 1 row (`fieldwork_input` -> `Findings`).\n")
# verbs
P(f"**K2.** verb rows: {len(vs)} (`verb_table.yaml`). Rows per group: "+', '.join(f"{groups.G[g].split()[0]}={sum(1 for v in vs if groups.VERB_GROUP[v['verb']]==g)}" for g in groups.G)+'. Rows per `stratum`: '+str(dict(collections.Counter(v['stratum'] for v in vs)))+'.\n')
P('Verb rows per group (names): '+'; '.join(f"{groups.G[g].split()[0]}: "+', '.join(v['verb'] for v in vs if groups.VERB_GROUP[v['verb']]==g) for g in groups.G)+'\n')
c=collections.Counter()
for v in vs: c.update(k for k in v if not k.endswith('_note'))
P('Key families on verb rows (count of rows carrying the key; `_note` keys omitted): '+', '.join(f'`{k}`={n}' for k,n in c.most_common())+'.\n')
nc=collections.Counter()
for v in vs: nc.update(k for k in v if k.endswith('_note'))
P(f'`*_note` keys (prose, not read by the fold): {sum(nc.values())} occurrences over {len(nc)} key names.\n')
forms=collections.Counter(); 
def walk(o):
    if isinstance(o,dict):
        if 'form' in o: forms[o['form']]+=1
        for x in o.values(): walk(x)
    elif isinstance(o,list):
        for x in o: walk(x)
for v in vs: walk(v.get('requires_typed'))
P('`requires_typed` cell forms (reads) over all rows: '+str(dict(forms))+'; rows with `requires_typed`: '+str(sum(1 for v in vs if v.get("requires_typed") not in (None,"none"))) +'.\n')
P('`beneficiary`: '+str(dict(collections.Counter(v['beneficiary'] for v in vs)))+'; `contests`: '+str(dict(collections.Counter(v['contests'] for v in vs if v.get('contests'))))+'; `counterparty`: '+str(dict(collections.Counter(v['counterparty'] for v in vs if v.get('counterparty'))))+'; `capability`: '+str(dict(collections.Counter(str(v['capability']) for v in vs if v.get('capability') not in (None,'none'))))+'; `difficulty`: '+str(dict(collections.Counter(v['difficulty'] for v in vs if v.get('difficulty'))))+'; `grade`: '+str(dict(collections.Counter(v['grade'] for v in vs)))+'; `public:true` rows: '+str(sum(1 for v in vs if v['public']))+'.\n')
wt=collections.Counter(); wd=0
for v in vs:
    ws=v['writes'] if isinstance(v['writes'],list) else sorted({x for l in v['writes'].values() for x in l})
    wt.update(ws); wd+= isinstance(v['writes'],dict)
P(f'`writes`: {len(wt)} distinct `Kind.field` targets across rows; {wd} rows declare `writes` by degree (a map), {len(vs)-wd} flat; rows with empty union: {sum(1 for v in vs if not (v["writes"] if isinstance(v["writes"],list) else sum(v["writes"].values(),[])))}. Writers per target (verb rows): '+', '.join(f'{k}={n}' for k,n in wt.most_common())+'.\n')
ev=json.load(open('k2_aux.json'))['evk']
P(f'`emits`+`emits_on_refusal`: {len(ev)} distinct event kinds (rows K2e.*); roster of all event kinds (`data/verbs.py::EVENT_KINDS`): {len(json.load(open("event_kinds.json")))}; kinds in the roster that no verb row emits: {len(set(json.load(open("event_kinds.json")))-set(ev))} ('+', '.join(sorted(set(json.load(open("event_kinds.json")))-set(ev)))+') (these are emitted by MATTER/CALENDAR/CENSUS/WITNESS/fold code, see kind 6).\n')
cs=ros['choice_sourced']['values']
P('`choice_sourced` (rosters.yaml, choice operands the chooser fans): '+'; '.join(f'{k}: {v}' for k,v in cs.items())+'. Operand vocabulary `requires_operands`: '+', '.join(ros['requires_operands']['values'])+' (K4d rows). `observes` rows: examine, research, surveil (3).\n')
# write matrix
w=yaml.safe_load(open(lib.R+'/engine/season/write_matrix.yaml'))
rows=w['rows']
P(f"**K3.** `write_matrix.yaml` rows: {len(rows)} + retired {len(w['retired'])}. Rows per `class`: {dict(collections.Counter(r['class'] for r in rows))}; per `social`: {dict(collections.Counter(str(r['social']) for r in rows))}; rows carrying `unproduced:` {sum(1 for r in rows if r.get('unproduced'))}. Direct (non-verb-fold) `World.write(..., record_kind=, fieldname=)` call sites: 47 total (core 28 in `loop/{{calendar,census,matter,resolve,witness}}.py`; harness `probes.py` 20 [counted only as harness]); the verb fold reaches the gate through the 2 dynamic sites at `loop/resolve.py:1617/1639` (`_apply_write`). `state/gate.py` public/guard functions enumerated as K3.51-K3.125 (75 defs/classes).\n")
open('partA2.md','w').write('\n'.join(out))
print('\n'.join(out)[:3000])
