#!/usr/bin/env python3
"""Build digest/MERGED.jsonl from the 12 category files using mg/clusters.py, mg/xrefs.py, mg/flags.py, mg/adjud.py."""
import json,glob,os,re,sys,collections
S="/tmp/claude-0/s/820534643000/scratchpad"; D=S+"/digest"; M=S+"/mg"
sys.path.insert(0,M)
from clusters import CLUSTERS
from xrefs import XREFS
try: from flags import FLAGS, CARRIER_REMOVE
except ImportError: FLAGS={}; CARRIER_REMOVE={}
try: from adjud import ADJ
except ImportError: ADJ={}
CATS=["CHOOSER","GOVERN","WAR","SOCIAL","EPISTEMIC","COMBAT","ECONOMY","SEAMS","PLAN","HYGIENE","SWITCHES","EMERGENCE"]
rows=[];order=[]
for c in CATS:
    for l in open(f"{D}/{c}.jsonl",encoding="utf-8"):
        l=l.strip()
        if l: o=json.loads(l); rows.append(o)
byid={r["id"]:r for r in rows}
assert len(byid)==len(rows)
GR={"RAN":5,"FULL":4,"PARTIAL":3,"GREP":2,"CLAIM":1}
prim={}
for cl in CLUSTERS:
    for i in cl["m"]:
        assert i in byid, i
        assert i not in prim, ("in two clusters",i)
        prim[i]=cl["m"][0]
clmap={cl["m"][0]:cl for cl in CLUSTERS}
def P(i): return prim.get(i,i)
def uniq(seq):
    out=[]; s=set()
    for x in seq:
        k=json.dumps(x,sort_keys=True)
        if k not in s: s.add(k); out.append(x)
    return out
xr=collections.defaultdict(list)
for a,b,why in XREFS:
    assert a in byid and b in byid,(a,b)
    pa,pb=P(a),P(b)
    if pa==pb: continue
    xr[pa].append({"id":pb,"why":why}); xr[pb].append({"id":pa,"why":why})
out=[]; seen=set()
for r in rows:
    p=P(r["id"])
    if p in seen: continue
    seen.add(p)
    cl=clmap.get(p)
    mem=[byid[i] for i in (cl["m"] if cl else [p])]
    pr=mem[0]; o=dict(pr)
    o["merged_from"]=[m["id"] for m in mem]
    o["member_status"]={m["id"]:m["status"] for m in mem}
    o["member_kind"]={m["id"]:m["kind"] for m in mem}
    flags=list(FLAGS.get(p,[]))
    if cl:
        o["merge_note"]=cl["why"]
        for k in ("title","kind","status","owner"):
            if k in cl: o[k]=cl[k]
        if "title" in cl: flags.append("TITLE_COMPOSED_FROM_MEMBERS")
        o["scale"]=uniq(sum((m["scale"] for m in mem),[]))
        o["premise"]=uniq(sum((m["premise"] for m in mem),[]))
        ns=[x for m in mem for x in (m["ners"] or [])]; o["ners"]=uniq(ns) if ns else None
        ev=sorted(mem,key=lambda m:(GR[m["evidence"]["grade"]],m["evidence"].get("seasons") or 0),reverse=True)
        best=ev[0]["evidence"]
        o["evidence"]={"grade":best["grade"],"cites":uniq(sum((m["evidence"]["cites"] for m in ev),[])),
            "seeds":best.get("seeds"),"seasons":max([m["evidence"].get("seasons") or 0 for m in mem]) or None,
            "control":any(m["evidence"].get("control") for m in mem)}
        o["sources"]=uniq(sum((m["sources"] for m in mem),[]))
        o["verified_by"]=uniq(sum((m["verified_by"] for m in mem),[]))
        o["carrier"]=uniq(sum((m["carrier"] for m in mem),[]))
        o["needs_jordan"]=any(m["needs_jordan"] for m in mem)
        owners=uniq([m["owner"] for m in mem if m["owner"]])
        alt=[w for w in owners if w!=o["owner"]]
        if alt: o["owner_alternatives"]=alt; flags.append("OWNER_SPLIT")
        fa=[{"from":m["id"],"form":m["fix"]["form"],"est_lines":m["fix"]["est_lines"],"text":(m["fix"]["text"] or "")[:260]} for m in mem[1:] if (m["fix"]["text"] or "")!=(pr["fix"]["text"] or "")]
        if fa: o["fix_alternatives"]=fa
        mn={m["id"]:m["notes"] for m in mem[1:] if m.get("notes")}
        if mn: o["member_notes"]=mn
        sal=uniq([m["saliency"] for m in mem])
        if len(sal)>1: o["member_saliency"]={m["id"]:m["saliency"] for m in mem}
        if len(set(m["status"] for m in mem))>1: flags.append("STATUS_SPLIT")
        if len(set(m["kind"] for m in mem))>1: flags.append("KIND_SPLIT")
        kb=uniq(sum(([m["killed_by"]] if isinstance(m.get("killed_by"),str) else (m.get("killed_by") or []) for m in mem),[]))
        if kb: o["killed_by"]=kb
        cf=uniq(sum((m.get("conflicts") or [] for m in mem),[]))
        if cf: o["conflicts"]=cf
    for val,why in CARRIER_REMOVE.get(p,[]):
        kept=[c for c in o["carrier"] if not c.startswith(val)]
        if len(kept)!=len(o["carrier"]): o["carrier_removed"]=[{"value":val,"why":why}]; o["carrier"]=kept
    if any(m["status"]=="KILLED" for m in mem) and o["status"]!="KILLED": flags.append("KILLED_MEMBER")
    if any(m["kind"]=="HOLDS" for m in mem) and o["kind"]!="HOLDS": flags.append("HOLDS_MEMBER_IN_NON_HOLDS_ROW")
    deps=uniq([P(d) for m in mem for d in m["dependencies"] if d in byid or True])
    o["dependencies"]=[d for d in deps if d!=p]
    o["xref"]=uniq(xr.get(p,[]))
    if "conflicts" in o or o["kind"]=="CONFLICT":
        o.setdefault("conflicts",[]); o["adjudicated"]=ADJ.get(p)
    o["needs_verification"]=o["evidence"]["grade"] in ("GREP","CLAIM")
    o["flags"]=uniq(flags)
    out.append(o)
with open(f"{D}/MERGED.jsonl","w",encoding="utf-8") as f:
    for o in out: f.write(json.dumps(o,ensure_ascii=False)+"\n")
print("rows in",len(rows),"merged rows",len(out),"clusters",len(CLUSTERS),"members merged",sum(len(c['m']) for c in CLUSTERS))
