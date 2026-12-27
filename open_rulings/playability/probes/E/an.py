import re,sys,collections
L=open(sys.argv[1]).read().split('\n')
delib=[];cur=None
for l in L:
    if l.startswith('-- deliberation'):
        cur={'h':l,'rows':[],'asked':[],'pick':None,'learned':0,'withheld':[]};delib.append(cur)
    elif cur is None: continue
    elif re.match(r'\s+\[\d+\] ',l):
        cur['rows'].append(l.strip())
    elif l.strip().startswith('pick '): cur['pick']=l.strip()
    elif l.strip().startswith('asked '): cur['asked'].append(l.strip())
    elif l.strip().startswith('learned '): cur['learned']+=1
    elif 'withheld' in l.lower(): cur['withheld'].append(l.strip())
print('deliberations',len(delib))
for i,d in enumerate(delib):
    verbs=collections.Counter(r.split()[1] for r in d['rows'])
    terms=collections.Counter()
    for r in d['rows']:
        m=r.split(' · for ')[0]
    pk=d['pick']
    n=len(re.findall(r'\d+',pk)) if pk else 0
    print(i+1,'opts',len(d['rows']),'verbs',len(verbs),'picked',n,'learned',d['learned'],'asked',len(d['asked']),'|',dict(verbs.most_common(8)))
allv=collections.Counter(r.split()[1] for d in delib for r in d['rows'])
print('ALL',sum(allv.values()),len(allv),allv)
