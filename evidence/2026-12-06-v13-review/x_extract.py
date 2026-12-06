import re, glob, os, json, sys
W = "/home/user/ttrpg/workplans"
files = sorted(glob.glob(W + "/valoria_master_workplan_v1[23]*.md"))
BH = re.compile(r'^## Batch (\S+) · lane (\S+) · wave (\S+) · step (\S+) · HASH (.*)$')
POS = re.compile(r'^\| (B[0-9A-Za-z]+\.[0-9]+[a-z]?) \|')
out = {"batches": [], "gates": [], "parallel": [], "serial": [], "layer": [], "leastcode": [], "census": []}
for f in files:
    rel = os.path.relpath(f, "/home/user/ttrpg")
    lines = open(f, encoding="utf-8").read().split("\n")
    cur = None
    for i, ln in enumerate(lines, 1):
        m = BH.match(ln)
        if m:
            cur = {"handle": m.group(1), "lane": m.group(2), "wave": m.group(3), "step": m.group(4), "hash": m.group(5), "file": rel, "line": i, "pos": set()}
            out["batches"].append(cur)
            continue
        if ln.startswith("## ") and not ln.startswith("## Batch"):
            cur = None if not ln.startswith("## B98") else cur
        if ln.startswith("GATE:"):
            out["gates"].append((rel, i, ln, cur["handle"] if cur else None))
        if ln.startswith("PARALLEL"):
            out["parallel"].append((rel, i, ln))
        if ln.startswith("SERIAL EDGES"):
            out["serial"].append((rel, i, ln))
        if re.match(r'^LAYER\b', ln):
            out["layer"].append((rel, i, ln))
        if re.match(r'^LEAST', ln):
            out["leastcode"].append((rel, i, ln))
        mp = POS.match(ln)
        if mp:
            pid = mp.group(1)
            out.setdefault("posrows", []).append((rel, i, pid, cur["handle"] if cur else None))
json.dump(out, open("/tmp/claude-0/s/820534643000/scratchpad/x_raw.json", "w"), default=list, ensure_ascii=False)
print("batches", len(out["batches"]), "gates", len(out["gates"]), "parallel", len(out["parallel"]), "serial", len(out["serial"]), "layer", len(out["layer"]), "leastcode", len(out["leastcode"]), "posrows", len(out.get("posrows", [])))
for b in out["batches"]:
    print(b["file"], b["line"], b["handle"], b["lane"], b["wave"], b["step"], b["hash"][:40])
