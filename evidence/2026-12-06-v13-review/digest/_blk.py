import re,sys,glob
ids=sys.argv[1:]
txt={f:open(f).read().split('\n') for f in glob.glob('/home/user/ttrpg/workplans/valoria_master_workplan_v1[23]*.md')}
for i in ids:
    pat=re.compile(r'^### '+re.escape(i)+r'\b')
    for f,L in txt.items():
        for n,l in enumerate(L):
            if pat.match(l):
                src=''; adv=''
                for m in L[n+1:n+6]:
                    if m.startswith('- SOURCE'): src=m
                    if m.startswith('- ADVANCES'): adv=m
                rul=sorted(set(re.findall(r'\b(?:A-\d+|ED-[A-Z]*-?\d+|[HR]-\d+|R-\d\d(?:\.\w)?|P-\d\d|J-\d+|CR-\d+)\b',src+adv)))
                print(i, f.split('plan_')[-1], n+1, '|', l[:90].split('·')[0][:70], '|', rul, '|ADV:', adv[:110])
