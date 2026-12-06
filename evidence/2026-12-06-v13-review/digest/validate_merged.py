#!/usr/bin/env python3
"""Validate digest/MERGED.jsonl (the cross-category merged register) against SCHEMA.md plus the merge fields,
and check COVERAGE: every original id in the 12 category files appears in exactly one merged row's merged_from.
Adapted from validate_findings.py (which is left unedited; note it globs *.jsonl and so also reads MERGED.jsonl)."""
import json,sys,glob,os
CATS={"CHOOSER","GOVERN","WAR","SOCIAL","EPISTEMIC","COMBAT","ECONOMY","SEAMS","PLAN","HYGIENE","SWITCHES","EMERGENCE"}
KINDS={"DEFECT","DEAD","ARBITRARY","UNREACHED","MISOWNED","STALE","PLAN-DEFECT","HOLDS","CONFLICT","GAP"}
STAT={"OPEN","KILLED","NARROWED","SUPERSEDED"}
GRADES={"RAN","FULL","PARTIAL","GREP","CLAIM"}
FORMS={"CLOSE","DATA","CUT","REUSE","NEW","NONE"}
REQ=["id","cat","title","kind","subsystem","scale","premise","ners","evidence","sources","verified_by","status","owner","layer","fix","carrier","dependencies","saliency","needs_jordan",
     "merged_from","member_status","member_kind","xref","flags","needs_verification"]
GR={"RAN":5,"FULL":4,"PARTIAL":3,"GREP":2,"CLAIM":1}
here=os.path.dirname(os.path.abspath(__file__)); root="/home/user/ttrpg"
orig={}
for f in sorted(glob.glob(os.path.join(here,"*.jsonl"))):
    if os.path.basename(f)=="MERGED.jsonl": continue
    for l in open(f,encoding="utf-8"):
        l=l.strip()
        if l: o=json.loads(l); orig[o["id"]]=o
bad=0; ids={}; seen={}; counts={}
def P(*a):
    global bad; print(*a); bad+=1
rows=[json.loads(l) for l in open(os.path.join(here,"MERGED.jsonl"),encoding="utf-8") if l.strip()]
for n,o in enumerate(rows,1):
    loc=f"MERGED.jsonl:{n}"
    for k in REQ:
        if k not in o: P(loc,"missing",k)
    if o.get("cat") not in CATS: P(loc,"bad cat",o.get("cat"))
    if o.get("kind") not in KINDS: P(loc,"bad kind",o.get("kind"))
    if o.get("status") not in STAT: P(loc,"bad status",o.get("status"))
    ev=o.get("evidence") or {}
    if ev.get("grade") not in GRADES: P(loc,"bad grade",ev.get("grade"))
    if (o.get("fix") or {}).get("form") not in FORMS: P(loc,"bad fix.form")
    if ev.get("grade") in("GREP","CLAIM") and not o.get("needs_verification"): P(loc,"GREP/CLAIM without needs_verification")
    if len(o.get("title",""))>120 and "TITLE_COMPOSED_FROM_MEMBERS" in o.get("flags",[]): P(loc,"composed title over 120")
    i=o.get("id")
    if i in ids: P(loc,"dup id",i,"also",ids[i])
    ids[i]=loc
    mf=o.get("merged_from") or []
    if not mf or mf[0]!=i: P(loc,"merged_from must start with the row's own id",i,mf)
    for m in mf:
        if m not in orig: P(loc,"merged_from names an id not in any category file",m)
        if m in seen: P(loc,"original id in two merged rows",m,"also",seen[m])
        seen[m]=loc
        if m in orig:
            # traceability: every source/cite/verdict of each member survives
            om=orig[m]
            for s in om["sources"]:
                if s not in o["sources"]: P(loc,"lost source",m,s)
            for v in om["verified_by"]:
                if v not in o["verified_by"]: P(loc,"lost verdict",m,v)
            for c in om["evidence"]["cites"]:
                if c not in o["evidence"]["cites"]: P(loc,"lost cite",m,c[:60])
            if GR[om["evidence"]["grade"]]>GR[ev.get("grade","CLAIM")]: P(loc,"grade lower than member",m)
            if o["member_status"].get(m)!=om["status"]: P(loc,"member_status mismatch",m)
            if om["status"]=="KILLED" and o["status"]!="KILLED" and "KILLED_MEMBER" not in o["flags"]: P(loc,"KILLED member hidden",m)
            if om["needs_jordan"] and not o["needs_jordan"]: P(loc,"needs_jordan dropped",m)
    if o.get("kind")=="CONFLICT" and not o.get("conflicts"): P(loc,"CONFLICT without conflicts")
    if o.get("conflicts") is not None and "adjudicated" not in o: P(loc,"conflicts without adjudicated key")
    own=o.get("owner")
    if own and not own.startswith(("/tmp","evidence")) and "*" not in own and not os.path.exists(os.path.join(root,own.split(":")[0].split(" ")[0])): print(loc,"owner path not found (warning)",own)
    counts[o.get("cat")]=counts.get(o.get("cat"),0)+1
for o in rows:
    for d in o["dependencies"]:
        if d not in ids:
            if __import__("re").match(r"^[A-Z]+-\d{3}$",d): P(o["id"],"dependency id not a merged id",d)
            else: print(o["id"],"dependency is not a finding id (carried from the original row; warning):",d)
    for x in o["xref"]:
        if x["id"] not in ids: P(o["id"],"xref not a merged id",x["id"])
import re as _re
for o in rows:
    for fl in o["flags"]:
        for x in _re.findall(r"(?:BY|_BY):([A-Z]+-\d{3})",fl):
            if x not in ids: P(o["id"],"flag names an id that is not a merged id",fl)
missing=sorted(set(orig)-set(seen))
for m in missing: P("COVERAGE: original id in no merged row",m)
print(f"COVERAGE: {len(seen)} of {len(orig)} original ids each in exactly one merged row; missing {len(missing)}")
print("merged rows by cat:",counts,"total",len(rows),"problems",bad)
sys.exit(1 if bad else 0)
