import re, glob, os, json, subprocess
ROOT = "/home/user/ttrpg"; W = ROOT + "/workplans"
S = "/tmp/claude-0/s/820534643000/scratchpad"
def esc(s): return s.replace("|", "\\|").strip()
def rel(f): return os.path.relpath(f, ROOT)
files = sorted(glob.glob(W + "/valoria_master_workplan_v1[23]*.md"))
BH = re.compile(r'^## Batch (\S+) · lane (\S+) · wave (\S+) · step (\S+) · HASH (.*)$')
POS = re.compile(r'^\| (B[0-9A-Za-z]+\.[0-9]+[a-z]?) \|')
# ---- section 14 map
s14 = {}
txt = open(W + "/valoria_master_workplan_v13.md", encoding="utf-8").read().split("\n")
st = next(i for i, l in enumerate(txt) if l.startswith("## 14. The index"))
for ln in txt[st:st+40]:
    if not ln.startswith("| B"): continue
    cells = [c.strip() for c in ln.strip().strip("|").split("|")]
    hs = [h.strip() for h in cells[0].split(",")]
    toks = re.findall(r'`([^`]+)`', cells[1])
    fl = []
    base = None
    for t in toks:
        if t.startswith("valoria_"): base = t[:t.index("_part")] if "_part" in t else t; fl.append(t)
        else: fl.append(("valoria_master_workplan_v12" if not t.startswith("valoria") else "") + t)
    fl = [f if f.startswith("valoria") else f for f in fl]
    for h in hs:
        s14.setdefault(h, [])
        for f in fl:
            if h.startswith("B99") and "cont3" not in f and "B98" in cells[0] and "B99" in cells[0] and False: pass
            s14[h].append(f)
# fix: row 'B98-dials, B99-nine-retake' gives cont3 to B99 only
for h in list(s14):
    if h.startswith("B98"): s14[h] = [f for f in s14[h] if "cont3" not in f]
    if h.startswith("B99"): s14[h] = [f for f in s14[h] if "cont3" in f] or ["valoria_master_workplan_v12_part44_cont3.md"]
# ---- per file scan
gates=[]; pars=[]; serial=[]; cost=[]; req=[]; where=[]; posrows=[]; heads=[]; layerlines=[]
for f in files:
    r = rel(f); L = open(f, encoding="utf-8").read().split("\n")
    bidx = [i for i, l in enumerate(L) if BH.match(l)]
    bidx_all = bidx + [len(L)]
    for hi in bidx:
        m = BH.match(L[hi]); heads.append((r, hi+1, m.groups()))
    for i, l in enumerate(L):
        # owner segment
        own = None
        for k, hi in enumerate(bidx):
            end = bidx_all[k+1]
            if hi <= i < end: own = BH.match(L[hi]).group(1); break
        if own is None and bidx and i < bidx[0]: own = None
        if l.startswith("GATE:"):
            gates.append((r, i+1, l, own))
        if l.startswith("PARALLEL"): pars.append((r, i+1, l, own))
        if l.startswith("SERIAL EDGES"): serial.append((r, i+1, l, own))
        if re.match(r'^(COST|EST)\b', l) or l.startswith("EST:") : cost.append((r, i+1, l, own))
        if l.startswith("REQUIREMENT:"): req.append((r, i+1, l, own))
        if l.startswith("- WHERE:"): where.append((r, i+1, l, own))
        mp = POS.match(l)
        if mp: posrows.append((r, i+1, l, mp.group(1), own))
json.dump(dict(s14=s14, gates=gates, pars=pars, serial=serial, cost=cost, req=req, where=where, posrows=posrows, heads=heads), open(S + "/x_raw.json", "w"), ensure_ascii=False)
print("ok", len(gates), len(pars), len(serial), len(cost), len(req), len(where), len(posrows), len(heads))
print({k: v for k, v in s14.items()})
