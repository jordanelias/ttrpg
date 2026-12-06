import json, sys
from collections import Counter, defaultdict
D=json.load(open(sys.argv[1]))
rec=D['rec']; acts={a['id']:a for a in D['acts']}; ev=D['ev']; strands=D['strands']
evix={e[0]:e for e in ev}
print('deliberations',len(rec),'acts',len(acts),'resolved',len(D['resolved']))
print('chosen verbs (first sampled):',Counter(r['chosen'][0] for r in rec if r['chosen']).most_common(25))
# petition: which question source formed it
pq=Counter((r['src']) for r in rec if r['chosen'] and r['chosen'][0]=='petition')
print('petition chosen by q.source',pq)
# strands
if isinstance(strands,str): print('strands err',strands)
else:
    print('strands',len(strands))
    for s in strands:
        kinds=Counter(evix[m][1] if m in evix else '?' for m in s['moves'])
        verbs=Counter(evix[m][4] if m in evix else '?' for m in s['moves'])
        actors=Counter(evix[m][5] if m in evix else '?' for m in s['moves'])
        print(' strand',s['id'],'rung',s['rung'],'moves',len(s['moves']),'kinds',dict(kinds),'actors',actors.most_common(5),'parties',s['parties'][:6])
        # petition payloads in strand
        pays=Counter()
        for m in s['moves']:
            e=evix.get(m)
            if e and e[3] in acts:
                a=acts[e[3]]; p=a['payload'] or {}
                pays[(a['actor'],p.get('to'),p.get('subject'),p.get('from'))]+=1
        print('   top (actor,to,subject,from):',pays.most_common(6))
