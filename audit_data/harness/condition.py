"""Mean condition (0-1000) of producing places by season, people acting against nobody acting, from the saved runs; and which places were mended."""
import sys,pickle,glob; sys.path.insert(0,'harness'); import simlib
from collections import defaultdict,Counter
for r in ('NobodyActs','seed0','seed1','seed2'):
    for f in sorted(glob.glob(f'runs/{r}/s*.pkl')):
        s=int(f[-6:-4]); o=pickle.load(open(f,'rb')); st=o['state']; by=defaultdict(list)
        for k,(kind,_,c) in st['sites'].items(): by[kind].append(c)
        if s==1 and r=='NobodyActs': print({k:len(v) for k,v in by.items()})
        if s in (1,4,6,8,10,12,14):
            heads=sum(p['weight'] for p in st['persons'].values() if p['cohort'])
            print(r,'s',s,'heads',heads,'starving',sum(1 for v in st['hunger'].values() if v[0]=='starving'),{k:(sum(v)//len(v),min(v)) for k,v in by.items() if k in ('harbour','fields','field','farm','salt_works','mine','fishery','pasture','quarry','workshop')})
