#!/usr/bin/env python3
"""Validate digest/*.jsonl against SCHEMA.md; report per-category counts, duplicates, missing fields, dead cites, GREP/CLAIM-only rows without needs_verification."""
import json,sys,glob,os,re
CATS={"CHOOSER","GOVERN","WAR","SOCIAL","EPISTEMIC","COMBAT","ECONOMY","SEAMS","PLAN","HYGIENE","SWITCHES","EMERGENCE"}
KINDS={"DEFECT","DEAD","ARBITRARY","UNREACHED","MISOWNED","STALE","PLAN-DEFECT","HOLDS","CONFLICT","GAP"}
STAT={"OPEN","KILLED","NARROWED","SUPERSEDED"}
GRADES={"RAN","FULL","PARTIAL","GREP","CLAIM"}
FORMS={"CLOSE","DATA","CUT","REUSE","NEW","NONE"}
REQ=["id","cat","title","kind","subsystem","scale","premise","ners","evidence","sources","verified_by","status","owner","layer","fix","carrier","dependencies","saliency","needs_jordan"]
here=os.path.dirname(os.path.abspath(__file__)); root="/home/user/ttrpg"
bad=0; ids={}; counts={}
for f in sorted(glob.glob(os.path.join(here,"*.jsonl"))):
    for n,l in enumerate(open(f,encoding="utf-8"),1):
        l=l.strip()
        if not l: continue
        try: o=json.loads(l)
        except Exception as e: print(f"{os.path.basename(f)}:{n} BAD JSON {e}"); bad+=1; continue
        loc=f"{os.path.basename(f)}:{n}"
        for k in REQ:
            if k not in o: print(loc,"missing",k); bad+=1
        if o.get("cat") not in CATS: print(loc,"bad cat",o.get("cat")); bad+=1
        if o.get("kind") not in KINDS: print(loc,"bad kind",o.get("kind")); bad+=1
        if o.get("status") not in STAT: print(loc,"bad status",o.get("status")); bad+=1
        ev=o.get("evidence") or {}
        if ev.get("grade") not in GRADES: print(loc,"bad grade",ev.get("grade")); bad+=1
        if (o.get("fix") or {}).get("form") not in FORMS: print(loc,"bad fix.form"); bad+=1
        if ev.get("grade") in("GREP","CLAIM") and not o.get("needs_verification"): print(loc,"GREP/CLAIM without needs_verification"); bad+=1
        i=o.get("id")
        if i in ids: print(loc,"dup id",i,"also",ids[i]); bad+=1
        ids[i]=loc
        own=o.get("owner")
        if own and not own.startswith(("/tmp","evidence")) and "*" not in own and not os.path.exists(os.path.join(root,own.split(":")[0].split(" ")[0])): print(loc,"owner path not found",own)
        counts[o.get("cat")]=counts.get(o.get("cat"),0)+1
print("rows by cat:",counts,"total",sum(counts.values()),"problems",bad)
sys.exit(1 if bad else 0)
