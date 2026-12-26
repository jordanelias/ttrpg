import os
import json,sys
for t in sys.argv[1:]:
    for s in (0,1,2):
        R=[json.loads(l) for l in open(os.environ.get('RUNS','runs')+f'/{t}_s{s}.jsonl')]
        st=[r['bands'].get('starving',0) for r in R]; n=len(R)-1
        q=lambda k:sum(r['ev'].get(k,0) for r in R)
        print(t,s,'len',n,'heads',R[0]['heads'],'->',R[-1]['heads'],'min',min(r['heads'] for r in R),'| mean hungry',round(sum(st[1:])/n,2),'seasons with any',sum(x>0 for x in st[1:]),'worst',max(st),'which',[i for i,x in enumerate(st) if x],'| H end',R[-1]['cond']['harbour'],'low',min(r['cond']['harbour'] for r in R),'F end',R[-1]['cond']['field'],'| grain',R[-1]['grain'],'low',min(r['grain'] for r in R),'salt',R[-1]['salt'],'riots',q('riot.made'),'/',q('riot.put_down'),'died',q('person.died'))
