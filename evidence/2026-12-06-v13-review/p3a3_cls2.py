import re,glob,yaml,json,collections
S='/tmp/claude-0/s/820534643000/scratchpad/'
files=sorted(glob.glob('workplans/*.md'))
allt='\n'.join(open(f).read() for f in files)
WC=collections.Counter(re.findall(r'[A-Za-z_][A-Za-z0-9_]*',allt))
IDC=collections.Counter(re.findall(r'(?<![\w-])((?:CR|CP-T\d+|CL|PC|IN|SE|SC|FA|WR|FI|MB|PP|ED-[A-Z]+|ED)-\d+[a-z]?|B\d+[a-z]?[A-Za-z0-9-]*\.\d+|B\d+[a-z]?)(?![\w])',allt))
rows={r['id']:r for r in yaml.safe_load(open('engine/season/hole_register.yaml'))['rows']}
gaps=[l.split('|')[0] for l in open(S+'x_gaps.md') if l.startswith('H-')]
# token -> rows containing
def toks(r):
    t=' '.join(str(r.get(k,'')) for k in ('hole','site','owner','default'))
    out=set()
    for m in re.findall(r'`([^`]{3,80})`',t):
        for w in re.findall(r'[A-Za-z_][A-Za-z0-9_]{4,}',m):
            if '_' in w: out.add(w)
    for w in re.findall(r'\b[a-z]+(?:_[a-z0-9]+)+\b',t): out.add(w)
    return out
TR=collections.Counter()
allr={i:toks(r) for i,r in rows.items()}
for i,ts in allr.items():
    for w in ts: TR[w]+=1
blocks=[]
for l in open('workplans/valoria_master_workplan_v12_part2_cont2.md'):
    m=re.match(r'\| (B\d+\S*) \| \S+ \| \S+ \S* \| H-(\d+)\.\.H-(\d+)',l)
    if m: blocks.append((m.group(1),int(m.group(2)),int(m.group(3))))
OPEN=set('B19 B12c B24a B41 B11F1 B20 B25 B27 B37 B11F2 B22 B26 B32 B37p B28 B21s B35 B23 B30 B33 B36 B31 B38 B39 B40 B98 B99 B47 B42 B43 B44f B44w B45'.split())
out={}
for g in gaps:
    r=rows[g]; n=int(g[2:])
    blk=[b for b,a,z in blocks if a<=n<=z]
    cite=str(r['cite']); hole=str(r['hole'])
    head=(cite[:160]+' '+hole[:200]).upper()
    closed=[k for k in ('CLOSED','DISCHARGED','SUPERSEDED','RETIRED','WRITTEN BY','BUILT AT','BUILT','LANDED','DONE IN CODE','STALE','ANSWERED') if k in head]
    dt=[w for w in toks(r) if TR[w]<=3 and WC.get(w)]
    pid=[x for x in set(re.findall(r'(?<![\w-])((?:CR|CL|CP-T\d+|IN|PC|SC|SE|FA|WR|FI|MB)-\d+[a-z]?|B\d+[a-z]?[A-Za-z0-9-]*\.\d+)(?![\w])',cite+' '+str(r['source'])+' '+hole)) if IDC.get(x)]
    out[g]=dict(g=r['grade'],t=r['tier'],k=r['kind'].split(' ')[0],blk=blk,closed=closed,dt=dt,pid=pid)
json.dump(out,open(S+'p3a3_sig.json','w'))
C=collections.Counter()
for g,o in out.items():
    C[(o['g'], 'blk' if o['blk'] else '-', 'closed' if o['closed'] else '-', 'tok' if o['dt'] else '-', 'pid' if o['pid'] else '-')]+=1
for k,v in sorted(C.items(),key=lambda x:-x[1]): print(v,k)
