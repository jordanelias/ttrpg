import json,sys
j=json.load(open('/tmp/claude-0/s/289966943522/scratchpad/verify/scratch/V07/ledger.json'))
live=set(j['live'])-{'evade','defy'}|{'evade / defy'}
for f in sys.argv[1:]:
    o=json.load(open('/tmp/claude-0/s/289966943522/scratchpad/verify/scratch/V07/'+f+'.json'))
    seeds=list(o)
    print(f,'seeds',seeds)
    keep=[];dele=[]
    for n in j['names']:
        if n in live: continue
        exs=[o[s][n]['ex'] for s in seeds]
        nz=sum(1 for e in exs if e>0)
        # "executed at 0 seeds in 2 of 3": ex==0 in >=2 seeds
        (dele if sum(1 for e in exs if e==0)>=2 else keep).append((n,exs))
    print(' nonLIVE total',len(live ^ set(j['names']))-0, 'kept',len(keep),'deleted',len(dele))
    print(' keep',keep)
    print(' delete',[d[0] for d in dele])
    # live rows reading 0 in 2 of 3 seeds
    print(' LIVE rows ex==0 in >=2 seeds', [(n,[o[s][n]['ex'] for s in seeds]) for n in live if sum(1 for s in seeds if o[s][n]['ex']==0)>=2])
    print(' LIVE rows ex==0 in >=1 seeds', [(n,[o[s][n]['ex'] for s in seeds]) for n in live if sum(1 for s in seeds if o[s][n]['ex']==0)>=1])
