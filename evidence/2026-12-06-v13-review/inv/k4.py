import sys; sys.path.insert(0,'.')
import lib,json,ast,collections
i=lib.Idx(); g=lib.Graph(i)
recs=[]; n=0
def add(**kw):
    global n; n+=1; kw['id']=f'K4.{n}'; kw['kind']=4; recs.append(kw)
# --- score terms
CH='engine/season/decision/choose.py'
defs={d[0]:d for d in lib.defs_of(CH)}
terms=[('pursuit','score_terms'),('stance','stance_term'),('fit','fit_term'),('aim','aim_term'),('risk','risk_term'),('duty','duty_term')]
for tn,fn in terms:
    d=defs[fn]
    cl=g.closure(CH,d[4],depth=2)
    own,ext=lib.fn_refs(i,CH,fn)
    # fixtures shipped values for the term gain
    add(group=9,name=f'score-term {tn} (via {fn})',loc=f'{CH}:{d[1]}',into='args '+', '.join(lib.analyze(d[4])['args'])+'; fx keys (<=2 call levels): '+', '.join(cl['fx']),out='float term in score_terms tuple (TERM_NAMES order)',
        readers={'fn refs in-file':own,'external':dict(ext)},writers=None,
        flags=[],note='queries/state fns reached (<=2 levels): '+', '.join(cl['queries'][:25])+('; rosters: '+', '.join(cl['rosters']) if cl['rosters'] else '')+('; event kinds named: '+', '.join(cl['kinds']) if cl['kinds'] else ''))
# --- every def in decision/*.py
import glob
for p in sorted(glob.glob(lib.R+'/engine/season/decision/*.py')):
    rel=p.replace(lib.R+'/','')
    if rel.endswith('__init__.py'): continue
    for name,line,kd,cls,node in lib.defs_of(rel):
        if kd=='method' : continue
        a=lib.analyze(node) if kd!='class' else dict(args=[],fx=[],rosters=[],consts=[],calls=[],event_kinds=[])
        own,ext=lib.fn_refs(i,rel,name)
        fl=lib.fn_flags(rel,own,ext,node)
        if rel.endswith('options.py') or rel.endswith('questions.py') or rel.endswith('budget.py') or True:
            pass
        add(group=9,name=('class ' if kd=='class' else 'fn ')+rel.split('/')[-1][:-3]+'.'+name,loc=f'{rel}:{line}',
            into='args '+', '.join(a['args'])+('; fx: '+', '.join(a['fx']) if a['fx'] else '')+('; rosters: '+', '.join(a['rosters']) if a['rosters'] else ''),
            out=('returns Candidate/etc (see def)' if kd!='class' else 'class'),readers={'in-file refs':own,'external':dict(ext)},writers=None,flags=fl,note=('event kinds named: '+', '.join(a['event_kinds']) if a['event_kinds'] else ''))
json.dump(recs,open('rec_k4.json','w'),indent=1)
print(len(recs)); 
for r in recs:
    if r['flags']: print(r['name'],r['flags'],r['readers'])
