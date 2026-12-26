import sys,collections; sys.path.insert(0,'harness')
import simlib as S, render as R, analyze as A
forms=collections.Counter(); lag=collections.defaultdict(collections.Counter); kinds=collections.Counter(); ex={}
for n,ds in A.runs(['seed0','seed1','seed2','seed3']).items():
    for aid,(a,s,o,es) in R.outcomes(ds[1:]).items():
        forms[a['form'] or '-']+=1
        for e in es[:1]:
            lag[a['form'] or '-'][min(e['day']-a['day'], 99)]+=1
    for dg in ds[1:]:
        for e in dg['events']:
            if e['kind'].split('.')[0] in ('travel','approach','letter','news','compliance','order','dispensation','war','field','peace','levy','requisition','matter','stance','detention','succession','hunger','person'):
                kinds[e['kind']]+=1
print(forms)
for f,c in lag.items(): print(f, dict(sorted(c.items())[:15]), "max", max(c))
print(kinds)
