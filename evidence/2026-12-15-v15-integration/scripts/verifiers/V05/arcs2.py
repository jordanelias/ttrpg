import sys, collections
sys.path.insert(0,'/home/user/ttrpg')
from f3 import *
from modules.mass_battle import orchestration as orch
cnt={'A':collections.Counter(),'B':collections.Counter()}
orig=orch._pair_reads
def wrapped(p,ua,ub,t):
    out=orig(p,ua,ub,t)
    if getattr(ua,'_bout',0)==1:
        for r in out:
            struck='B' if r[0]=='a' else 'A'
            cnt[struck][r[5]]+=1
    return out
orch._pair_reads=wrapped
def go(wa,wb,seeds=range(4),**kw):
    for k in cnt: cnt[k].clear()
    for s in seeds: field(wa,wb,s,max_bouts=1,**kw)
    for k,w in (('A',wa),('B',wb)):
        n=sum(cnt[k].values()); c=cnt[k]
        print(f'  struck {k} ({len(w)} units): n={n} front={c["front"]} flank={c["flank"]} rear={c["rear"]}')
if __name__=='__main__':
    for wa,wb in (((4,4,4),(2,)*6),((12,),(2,)*6),((6,6),(2,)*6),((2,)*6,(2,)*6),((4,4,4),(4,4,4))):
        print(wa,'vs',wb); go(wa,wb)
