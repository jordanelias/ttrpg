"""G3 P7: a case runs with no hand in it and reports a status; proxy off-arm (withhold the case's authored `cast`) as the control the plan's beats would need."""
import sys, time, copy
from engine.season.boot.realm import load_cases
from engine.season.harness import corpus_run as CR
cid=sys.argv[1]; seed=int(sys.argv[2]); cap=int(sys.argv[3]); t0=time.time()
lane='NPC' if cid.startswith('NPC') else 'ARC'
case=next(c for c in load_cases(lane) if str(c['id'])==cid)
print('case',cid,'keys',sorted(case.keys())[:30])
print('cast' in case, case.get('cast'))
r=CR.run_case(case,seed,lane,cap)
print('ON  status',r['status'],'seasons',r['seasons'],'persons',r.get('persons'),'checks',r['checks'],'\n    executed',r['executed'],'\n    refused',r['refused'],'\n    why',r['why'][:200])
print('overlay cast for case',CR.CAST.get(cid))
saved=CR.CAST.get(cid); CR.CAST.pop(cid,None)
r2=CR.run_case(case,seed,lane,cap)
if saved is not None: CR.CAST[cid]=saved
print('OFF status',r2['status'],'persons',r2.get('persons'),'checks',r2['checks'],'\n    executed',r2['executed'])
print('executed differ?',r['executed']!=r2['executed'],'only ON',sorted(set(r['executed'])-set(r2['executed'])),'only OFF',sorted(set(r2['executed'])-set(r['executed'])))
r3=CR.run_case(case,seed,lane,cap); print('same seed twice: status equal',r3['status']==r['status'],'executed equal',r3['executed']==r['executed'])
print('wall',round(time.time()-t0,1))
