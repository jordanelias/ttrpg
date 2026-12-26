"""Seat one person on the pipe for a season, stopping at every opening; pick acts by verb preference; print what the player is told. Args: seed person verb[,verb..]"""
import sys,os,json; sys.path.insert(0,os.environ.get("VTREE","."))
from collections import Counter
from engine.season.harness import play_surface as PS
seed,who,want=int(sys.argv[1]),sys.argv[2],sys.argv[3].split(',')
def fix(m):
    for r in (m.get('offer') or {}).get('rows',[]):
        if isinstance(r['reach'],list): r['reach']=dict(zip(RF,r['reach']))
    return m
class Pipe:
    def __init__(s): s.last=None; s.n=0; s.picked={}
    def write(s,t): 
        if t.strip(): s.last=fix(json.loads(t))
    def flush(s): pass
    def readline(s):
        m=s.last
        if 'approach' in m: print('  APPROACH',m['approach']); return '{"answer":"yes"}\n'
        if 'runs_on' in m: return '{"halt":true}\n'
        s.n+=1; rows=m['offer']['rows']; v=Counter(r['candidate']['verb'] for r in rows)
        forms=Counter(r['reach']['form'] for r in rows); odds=[r['odds'] for r in rows]
        print(f"STOP {s.n} day {m['stretch']['days']} why {m['why'][:4]} rows {len(rows)} KB {len(json.dumps(m))//1024} answers {len(m['page']['answers'])} folds {len(m['page']['folds'])} asked {len(m['situation']['asked'])} withheld {len(m['offer']['withheld'])}")
        if s.n==1: print('   row keys',list(rows[0]),'| reach',rows[0]['reach'],'| forms',dict(forms)); print('   withheld e.g.',m['offer']['withheld'][:4])
        print('   verbs',v.most_common(8)); print('   answers rows',Counter(rows[i]['candidate']['verb'] for i in m['page']['answers']))
        occ=[r for r in rows if any(t[0]=='occasion' and t[1] for t in (r['terms'] if isinstance(r['terms'][0],list) else [])) ] if rows and isinstance(rows[0]['terms'],list) else []
        t=rows[0]['terms']; idx=PS.TERM_NAMES.index('occasion') if 'occasion' in PS.TERM_NAMES else None
        pr=[r for r in rows if idx is not None and r['terms'][idx]]; print('   prompted by an occasion',len(pr),Counter(r['candidate']['verb'] for r in pr).most_common(8))
        for f in m['fates']: print('   FATE',f['fate'],f['verb'],f['key'][:60],json.dumps(f['why'])[:300])
        pick=[]
        for w in want:
            for r in rows:
                if r['candidate']['verb']==w and r['index'] not in pick and sum(rows[i]['candidate']['verb']==w for i in pick)<1:
                    pick.append(r['index']); print('   PICK',w,r['candidate']['subject'],{k:x for k,x in (r['candidate']['operands'] or {}).items() if k in('to','form','amount','kind')},'odds',r['odds'],'reach',r['reach']['form'],r['reach']['days'])
        return json.dumps({"pick":pick,"halt":True})+'\n'
from engine.season.data.days import Reach
RF=Reach._fields
p=Pipe(); h=PS.serve(seed,1,[who],rin=p,wout=p); m=p.last
print('END',h); [print('   FATE',f['fate'],f['verb'],f['key'][:60],json.dumps(f['why'])[:300]) for f in (m.get('fates') or {}).get(who,[])]
