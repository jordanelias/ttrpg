import json,glob,os,re,collections
D="/tmp/claude-0/s/820534643000/scratchpad/digest"
rows=[]
for f in sorted(glob.glob(D+"/*.jsonl")):
    if os.path.basename(f) in ("MERGED.jsonl",): continue
    for l in open(f):
        l=l.strip()
        if l: rows.append(json.loads(l))
byid={r["id"]:r for r in rows}
