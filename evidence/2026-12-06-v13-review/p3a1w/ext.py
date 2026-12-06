import json,re,subprocess,os
secs=json.load(open('/tmp/claude-0/s/820534643000/scratchpad/p3a1w/secs.json'))
tracked=set(subprocess.check_output(['git','ls-files']).decode().split('\n'))
def field(body,name):
    out=[];on=False
    for l in body:
        m=re.match(r'- ([A-Z][A-Z0-9 /\-]+?):\s?(.*)',l)
        if m:
            on=(m.group(1).strip()==name)
            if on: out.append(m.group(2))
        elif on and l.startswith('  '): out.append(l.strip())
        elif on and l.strip()=='' : on=False
    return ' '.join(out)
rows=[]
for s in secs:
    if not s['pos']: continue
    b=s['body']
    r={'batch':s['batch'],'pos':s['pos'],'f':s['file'][-8:-3],'line':s['line'],'head':s['head'][4:],
       'adv':field(b,'ADVANCES'),'cost':field(b,'COST and TIER'),'where':field(b,'WHERE'),'dep':field(b,'DEPENDS ON')}
    # existence
    miss=[]
    for src in (r['where'],r['dep']):
        for t in re.findall(r'`([^`]+)`',src):
            p=t.split('::')[0].split(' ')[0].rstrip(',;:.')
            if re.match(r'^[\w./\-]+\.(py|yaml|yml|json|md|jsonl)$',p) and '/' in p:
                # NEW marker preceding?
                idx=src.find('`'+t+'`')
                pre=src[max(0,idx-6):idx]
                if 'NEW' in pre: continue
                if p not in tracked and not any(x.endswith('/'+p) for x in tracked):
                    miss.append(p)
    r['miss']=sorted(set(miss))
    rows.append(r)
json.dump(rows,open('/tmp/claude-0/s/820534643000/scratchpad/p3a1w/rows.json','w'))
import collections
for r in rows:
    print(r['batch'][:8],r['pos'],'|ADV',r['adv'][:90],'|COST',r['cost'][:60],'|MISS',r['miss'])
