import re,glob,json,os,collections
W='/home/user/ttrpg/workplans/'
O=json.load(open('p3b_open.json'))
exec(open('p3b_census.py').read().split("cur=None")[0].split("files=sorted(")[0].split("open_b=json.load")[0]) if False else None
# init map as in census
init={}
for l in open('x_plan.md').read().split('\n')[62:100]:
    c=[x.strip() for x in l.split('|')]
    if len(c)>3 and c[1] in O:
        for fn in re.findall(r'valoria_master_workplan_\w+\.md',c[3].split('(heading')[0]):
            hd=re.findall(r'heading `workplans/(valoria_master_workplan_\w+\.md)',c[3])
            if fn not in hd and fn not in init: init[fn]=c[1]
files=sorted(glob.glob(W+'valoria_master_workplan_v12_part*.md')+glob.glob(W+'valoria_master_workplan_v13_part*.md'))
seg=collections.defaultdict(list) # batch -> (file,lineno,item,text)
for f in files:
    cur=init.get(os.path.basename(f)); item=None
    for i,l in enumerate(open(f).read().split('\n'),1):
        m=re.match(r'^## Batch (\S+)',l)
        if m: cur=m.group(1); item=None; continue
        if re.match(r'^## B98\b',l): cur='B98-dials'; continue
        m=re.match(r'^### (B\w+\.\w+)',l)
        if m: item=m.group(1)
        if cur in O: seg[cur].append((os.path.basename(f),i,item,l))
json.dump(seg,open('p3b_seg.json','w'))
def cites(dst,src):
    sh=src.split('-')[0]
    rx=re.compile(r'(?<![A-Za-z0-9])'+re.escape(sh)+r'(?![A-Za-z0-9])')
    items=collections.OrderedDict();other=[]
    for f,i,it,l in seg[dst]:
        if l.startswith('GATE:') or 'SERIAL EDGES' in l: continue
        if rx.search(l):
            if it: items.setdefault(it,[]).append((f,i,l.strip()[:200]))
            else: other.append((f,i,l.strip()[:200]))
    return items,other
if __name__=='__main__':
    import sys
    red=[(a,b) for a,b in [tuple(x.split('>')) for x in json.load(open('p3b_edgecls.json'))]]
    npos={d:len(set(it for f,i,it,l in seg[d] if it)) for d in O}
    for a,b in sorted(red):
        items,other=cites(b,a)
        print(a.split('-')[0],'->',b.split('-')[0],'| dst items',npos[b],'| items citing src:',len(items),list(items)[:8],'| non-item lines',len(other))
