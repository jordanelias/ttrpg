import re, json, collections, subprocess
ROOT="/home/user/ttrpg"; S="/tmp/claude-0/s/820534643000/scratchpad"
D=json.load(open(S+"/x_raw.json"))
s14=D["s14"]
order=sorted(set([p[0] for p in D["posrows"]]+[g[0] for g in D["gates"]]+[h[0] for h in D["heads"]]))
def fidx(r): return order.index(r)
def esc(s): return s.replace("|","\\|").strip()
heads={}
for r,ln,g in D["heads"]:
    heads.setdefault(g[0],[]).append((r,ln,g))
def eff(r,own):
    if own: return own
    hs=[h for h,fl in s14.items() if any(x==r.split("/")[-1] for x in fl)]
    return hs[0] if len(hs)==1 else ("AMBIG:"+"+".join(hs) if hs else "UNMAPPED")
# first posrow per owner
first={}
for r,ln,l,pid,own in D["posrows"]:
    o=eff(r,own); k=(fidx(r),ln)
    if o not in first or k<first[o]: first[o]=k
# position counts
pc=collections.defaultdict(set); pcfile=collections.defaultdict(lambda: collections.Counter())
states=collections.Counter()
for r,ln,l,pid,own in D["posrows"]:
    o=eff(r,own); pc[o].add(pid); pcfile[o][r.split("/")[-1]]+=1
    cells=l.split("|"); 
    if len(cells)>5: states[cells[4].strip()]+=1
# batch rows
hd={}
for h,lst in heads.items():
    hd[h]=lst
batches=[]
for h in s14:
    pass
allh=[]
for r,ln,g in D["heads"]:
    allh.append((g[0],g[1],g[2],g[3],g[4],r,ln))
seen=[]; 
for x in allh:
    if x[0] in [s[0] for s in seen]: continue
    seen.append(x)
open(S+"/x_states.txt","w").write(repr(states.most_common()))
out=[]
def P(s=""): out.append(s)
# ---- section 1
P("## 1. OPEN BATCHES (every `## Batch` heading in the v13 and v12 body parts; one row per handle)")
P("")
P("Heading count: %d heading lines, %d distinct handles (B45-settings-and-nine heads twice, `valoria_master_workplan_v13_part5.md:18` and `:144`). Position count = distinct position ids in the batch's own segment (from its heading to the next Batch heading in the file) plus files that hold no heading and are listed under the batch in v13 §14. GATE column = batch-level GATE lines (those before the batch's first position row), verbatim, `file:line`. LAYER / LEAST CODE: no such line exists in any file scanned (0 matches). PARALLEL = batch-level `PARALLEL` line, verbatim." )
P("")
P("| handle | lane | file (heading file; §14 files) | position count | EST (COST/EST line verbatim, `file:line`) | GATE line text, batch level (`file:line`) | LAYER / PARALLEL / LEAST-CODE lines (verbatim, `file:line`) |")
P("|---|---|---|---|---|---|---|")
for g,ln,rest in [(x[0],x[1],x) for x in seen]:
    h=g; hfile=allh_file=[x for x in allh if x[0]==h][0]
    lane=hfile[1]; lane=hfile[1]
    handle=h
    files=", ".join(s14.get(h,[])) or hfile[5]
    cnt=len(pc.get(h,set()))
    cnt_by=", ".join(f"{k}:{v}" for k,v in pcfile[h].items())
    fp=first.get(h,(10**9,10**9))
    gates=[g2 for g2 in D["gates"] if eff(g2[0],g2[3])==h and (fidx(g2[0]),g2[1])<fp]
    gtxt="<br>".join(f"`{x[0]}:{x[1]}` {esc(x[2])}" for x in gates) or f"[NULL: GATE lines before first position row of `{h}` in its files — examined, nothing found]"
    costs=[x for x in D["cost"] if eff(x[0],x[3])==h]
    ctxt="<br>".join(f"`{x[0]}:{x[1]}` {esc(x[2])}" for x in costs) or f"[NULL: COST/EST line for `{h}` — examined, nothing found]"
    lp=[x for x in D["pars"] if eff(x[0],x[3])==h]+[x for x in D["serial"] if eff(x[0],x[3])==h and False]
    ptxt="<br>".join(f"`{x[0]}:{x[1]}` {esc(x[2])}" for x in lp) or "[NULL: PARALLEL line — examined, nothing found]"
    P(f"| {handle} | {lane} | {esc(files)} (heading `{hfile[5]}:{hfile[6]}`) | {cnt} ({cnt_by}) | {ctxt} | {gtxt} | LAYER: [NULL]; LEAST-CODE: [NULL]; {ptxt} |")
P("")
open(S+"/x_sec1.md","w").write("\n".join(out)); out.clear()
# ---- section 2 edges
P("## 2. EDGE LIST (every `GATE: Batch <X>` line, any level: edge X -> owner; then every `SERIAL EDGES:` line verbatim)")
P("")
P("| from -> to | stated reason (text after the handle, verbatim) | file:line | level |")
P("|---|---|---|---|")
n=0
for g in D["gates"]:
    m=re.search(r"GATE: Batch (\S+?)(?=[ (,;]|$)", g[2])
    if not m: continue
    own=eff(g[0],g[3]); to=own
    reason=g[2][m.end():].strip()
    lvl="batch" if (fidx(g[0]),g[1])<first.get(own,(10**9,10**9)) else "item"
    P(f"| {m.group(1)} -> {to} | {esc(reason)} | `{g[0]}:{g[1]}` | {lvl} |"); n+=1
P("")
P(f"SERIAL EDGES lines (verbatim): {len(D['serial'])}")
P("")
P("| owner | SERIAL EDGES line (verbatim) | file:line |")
P("|---|---|---|")
for s in D["serial"]:
    P(f"| {eff(s[0],s[3])} | {esc(s[2])} | `{s[0]}:{s[1]}` |")
P("")
open(S+"/x_sec2.md","w").write("\n".join(out)); out.clear()
print("edges", n, "serial", len(D["serial"]))
