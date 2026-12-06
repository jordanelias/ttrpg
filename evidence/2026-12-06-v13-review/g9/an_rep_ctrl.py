import json,sys
from collections import defaultdict
d=json.load(open(sys.argv[1])); rec=d['rec']
done=set(); by_t=defaultdict(list)
for r in rec: by_t[r['t']].append(r)
for t in sorted(by_t):
    ch_rep=ch_n=0; top_rep=top_n=0; top_all_rep=0; nrows=0
    for r in by_t[t]:
        if not r['chosen']: continue
        p=r['p']; v,s,_=r['chosen']
        ch_n+=1; ch_rep+= (p,v,s) in done
        tops=[(p,c[0],c[1]) for c in r['top']]
        top_n+=len(tops); top_rep+=sum(x in done for x in tops)
        nrows+=1; top_all_rep+= all(x in done for x in tops)
    print(f"t{t}: chosen repeat {ch_rep}/{ch_n} = {ch_rep/max(ch_n,1):.0%} | top-6 candidates repeat share {top_rep}/{top_n} = {top_rep/max(top_n,1):.0%} | deliberations whose top-6 are ALL repeats {top_all_rep}/{nrows}")
    for r in by_t[t]:
        if r['chosen']: done.add((r['p'],r['chosen'][0],r['chosen'][1]))
