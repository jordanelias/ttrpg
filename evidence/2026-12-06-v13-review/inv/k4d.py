import sys; sys.path.insert(0,'.')
import lib,json,yaml,collections,ast,re
i=lib.Idx()
ros=yaml.safe_load(open(lib.R+'/engine/season/rosters.yaml'))['rosters']
vs=yaml.safe_load(open(lib.R+'/engine/season/verb_table.yaml'))['verbs']
ops=ros['requires_operands']['values']
use=collections.defaultdict(set); forms=collections.defaultdict(collections.Counter)
def walk(o,v):
    if isinstance(o,dict):
        if 'of' in o: use[o['of']].add(v); forms[o['of']][o.get('form')]+=1
        if o.get('to') : use[str(o['to'])].add(v) if isinstance(o.get('to'),str) else None
        for x in o.values(): walk(x,v)
    elif isinstance(o,list):
        for x in o: walk(x,v)
for v in vs: walk(v.get('requires_typed'),v['verb'])
srcs={}
for k in ('known_person_operands','record_sourced_operands','choice_sourced','vocation_sourced','shortfall_sourced_operands','terms_sourced','warrant_sourced'):
    srcs[k]=ros[k]
def src_of(op):
    out=[]
    kp=ros['known_person_operands']['values']; 
    if op in kp: out.append('known_person_operands')
    rs=ros['record_sourced_operands']['values']
    kinds=[k for k,v in rs.items() if isinstance(v,dict) and op in v]
    if kinds: out.append('record_sourced_operands['+','.join(kinds)+']')
    ss=ros['shortfall_sourced_operands']
    if op in (ss.get('values') if isinstance(ss,dict) else []): out.append('shortfall_sourced_operands')
    return out
recs=[]
for op in ops:
    cn=i.counts(op,strs=True)
    fl=[]
    if not use[op]: fl.append('bound-by-no-verb-cell(no requires_typed `of:` names it)')
    recs.append(dict(op=op,verbs=sorted(use[op]),forms=dict(forms[op]),sourced=src_of(op),refs=dict(cn),flags=fl))
json.dump(recs,open('k4d.json','w'),indent=1)
for r in recs: print(r['op'],len(r['verbs']),r['forms'],r['sourced'],r['flags'])
# choice_sourced verbs
cs=ros['choice_sourced']; print({k:v for k,v in cs.items() if k not in('source','note')})
for k in ('vocation_sourced','warrant_sourced','terms_sourced','shortfall_sourced_operands','known_person_operands'):
    v=ros[k]; print(k,{a:str(b)[:100] for a,b in v.items() if a not in('source','note')})
