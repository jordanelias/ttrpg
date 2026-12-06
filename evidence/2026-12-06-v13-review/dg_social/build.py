import json,sys,re
exec(open('gen1.py').read()); exec(open('gen2.py').read()); exec(open('gen3.py').read())
ids={}
TT=json.load(open('titles.json'))
for r in ROWS:
    if r['key'] in TT: r['title']=TT[r['key']]
for i,r in enumerate(ROWS,1): ids[r['key']]=f"SOCIAL-{i:03d}"
out=[]
bad=0
for r in ROWS:
    o={"id":ids[r['key']],"cat":"SOCIAL"}
    for k in ["title","kind","subsystem","scale","premise","ners","evidence","sources","verified_by","status","owner","layer","fix","carrier"]:
        o[k]=r[k]
    deps=[]
    for d in r["dependencies"]:
        if d.startswith("SOCIAL-"):
            k=d[7:]
            if k not in ids: print("BAD DEP KEY",d,r['key']); bad+=1; continue
            deps.append(ids[k])
        else: deps.append(d)
    o["dependencies"]=deps
    o["saliency"]=r["saliency"]; o["needs_jordan"]=r["needs_jordan"]; o["notes"]=r["notes"]
    if r["needs_verification"]: o["needs_verification"]=True
    for k in ("conflicts","adjudicated"):
        if k in r: o[k]=r[k]
    # resolve SOCIAL-key refs in free text
    def sub(s): return re.sub(r"SOCIAL-([a-z_0-9]+)", lambda m: ids.get(m.group(1), m.group(0)), s) if isinstance(s,str) else s
    o["fix"]=dict(o["fix"]); o["fix"]["text"]=sub(o["fix"]["text"]); o["notes"]=sub(o["notes"])
    if len(o["title"])>120: print("TITLE LEN",len(o["title"]),r['key']); bad+=1
    if len(o["fix"]["text"])>400: print("FIX LEN",len(o["fix"]["text"]),r['key']); bad+=1
    if o["notes"] and len(o["notes"])>300: print("NOTES LEN",len(o["notes"]),r['key']); bad+=1
    out.append(o)
with open('/tmp/claude-0/s/820534643000/scratchpad/digest/SOCIAL.jsonl','w',encoding='utf-8') as f:
    for o in out: f.write(json.dumps(o,ensure_ascii=False)+"\n")
print(len(out),"rows; length/dep problems:",bad)
