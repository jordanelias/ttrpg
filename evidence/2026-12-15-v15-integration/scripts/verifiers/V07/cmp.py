import sys,json,re
sys.path.insert(0,'/tmp/claude-0/s/289966943522/scratchpad/verify/scratch/V07')
from funnel import parse
j=json.load(open('/tmp/claude-0/s/289966943522/scratchpad/verify/scratch/V07/ledger.json'))
live=set(j['live'])-{'evade','defy'}|{'evade / defy'}
rows={r[0]:r[1] for r in j['rows']}
P=sys.argv[1]
o=parse(P)
def st(v):
    return f"f{v['formed']}/o{v['offered']}/a{v['att']}/e{v['ex']}/r{v['ref']}"
def ledger_cell(c):
    # parse today cell
    c=c.strip()
    return c
print('seeds',list(o))
# state class
def cls(v):
    if v['formed']==0: return 'unformed'
    if v['offered']==0: return 'formed-not-offered'
    if v['att']==0: return 'offered-not-attempted'
    if v['ex']==0: return 'attempted-not-executed'
    return 'executed'
names=j['names']
diff=[]
for n in names:
    c=[cls(o[s]['verbs'][n]) if n in o[s]['verbs'] else 'MISSING' for s in o]
    tag='LIVE' if n in live else 'other'
    if len(set(c))>1: diff.append((n,tag,[st(o[s]['verbs'][n]) for s in o],c))
print('rows whose class differs by seed:',len(diff))
for d in diff: print(d)
for s in o:
    vs=o[s]['verbs']
    ex=[n for n in names if vs[n]['ex']>0]
    att0=[n for n in names if vs[n]['att']==0]
    unf=[n for n in names if vs[n]['formed']==0]
    nooff=[n for n in names if vs[n]['formed']>0 and vs[n]['offered']==0]
    print('seed',s,'executed',len(ex),'never attempted',len(att0),'formed0',len(unf),'formed>0 offered0',nooff, 'built',o[s].get('built_n'))
    print('  live ex0',[n for n in live if vs[n]['ex']==0],'| nonlive ex>0',[n for n in names if n not in live and vs[n]['ex']>0])
    print('  executed==LIVE?', set(ex)==live)
    print('  unformed',unf)
    print('  att0 formed',[n for n in att0 if vs[n]['formed']>0 and vs[n]['offered']>0])
    print('  built-out rows',sorted(n for n,b in o[s]['built'].items() if b))
    print('  live exec but not built',sorted(n for n in live if vs[n]['ex']>0 and not o[s]['built'].get(n)))
json.dump({s:o[s]['verbs'] for s in o},open(P.replace('/','_')+'.json' if False else '/tmp/claude-0/s/289966943522/scratchpad/verify/scratch/V07/'+sys.argv[2]+'.json','w'))
