"""Question 9. Groups of forms of one act toward one person, and how many scored exactly equal. <seasons> <world,world,...>"""
from common import *
import sys,pickle
from collections import Counter,defaultdict
n=int(sys.argv[1]); seeds=[int(x) for x in sys.argv[2].split(",")] if len(sys.argv)>2 else (0,1,2)
for s in seeds:
    rec=[r for r in pickle.load(open(f'{R}/s{s}_rec.pkl','rb')) if r['t']<n]   # the clock reads 0 during season 1
    print('seed',s,'deliberations',len(rec),'dec',Counter(r['dec'] for r in rec).most_common(9),'kind',Counter(r['kind'] for r in rec))
    f=Counter();e=Counter()
    for r in rec:
        for k,v in r['forms'].items(): f[k]+=v
        for k,v in r['eq'].items(): e[k]+=v
    print('  groups of same act/subject/person with >1 form:',{k:(f[k],e[k]) for k in f})
    print('  picks with tied forms',Counter(r['verb'] for r in rec if r['toptie'] and r['toptie'][1]>1).most_common(10), 'of', len(rec))
    print('  max |term| mean', [round(sum(r['maxt'][k] for r in rec)/len(rec),2) for k in range(6)])
