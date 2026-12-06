import re, json, subprocess, collections
ROOT="/home/user/ttrpg"; W=ROOT+"/workplans"; S="/tmp/claude-0/s/820534643000/scratchpad"
D=json.load(open(S+"/x_raw.json")); s14=D["s14"]
order=sorted(set([p[0] for p in D["posrows"]]+[g[0] for g in D["gates"]]))
def fidx(r): return order.index(r)
def esc(s): return s.replace("|","\\|").strip()
def eff(r,own):
    if own: return own
    hs=[h for h,fl in s14.items() if r.split("/")[-1] in fl]
    return hs[0] if len(hs)==1 else ("AMBIG:"+"+".join(hs) if hs else "UNMAPPED")
out=[]
def P(s=""): out.append(s)
def rows_between(path, start_pat, end_pat):
    L=open(path,encoding="utf-8").read().split("\n")
    a=next(i for i,l in enumerate(L) if re.match(start_pat,l))
    b=next((i for i in range(a+1,len(L)) if re.match(end_pat,L[i])), len(L))
    return [(i+1,L[i]) for i in range(a,b)], a+1, b
# ---- section 3 census
P("## 3. FILE CENSUS")
P("")
P("### 3.1 v12 part2 §5.4 census table, verbatim (`workplans/valoria_master_workplan_v12_part2_cont.md`, §5.4 at line 78)")
rows,a,b=rows_between(W+"/valoria_master_workplan_v12_part2_cont.md", r"^### 5\.4", r"^## ")
P(f"(section lines {a}-{b-1}; table rows below)")
P("")
for ln,l in rows:
    if l.startswith("|"): P(f"- `valoria_master_workplan_v12_part2_cont.md:{ln}` {esc(l)}")
P("")
P("### 3.2 Per batch: every `- WHERE:` bullet in the batch's own segment (verbatim; `file:line`)")
P("")
P("| batch | WHERE bullet (verbatim) | file:line |")
P("|---|---|---|")
byo=collections.defaultdict(list)
for r,ln,l,own in D["where"]:
    byo[eff(r,own)].append((r,ln,l))
for h in sorted(byo):
    for r,ln,l in byo[h]:
        P(f"| {h} | {esc(l[len('- WHERE:'):])} | `{r}:{ln}` |")
P("")
P("## 4. REQUIREMENT MAP")
P("")
P("### 4.1 Batch-level `REQUIREMENT:` lines (verbatim)")
P("")
P("| batch | REQUIREMENT line (verbatim) | file:line |")
P("|---|---|---|")
rq=collections.defaultdict(list)
for r,ln,l,own in D["req"]: rq[eff(r,own)].append((r,ln,l))
for h in sorted(rq):
    for r,ln,l in rq[h]: P(f"| {h} | {esc(l)} | `{r}:{ln}` |")
for h in s14:
    if h not in rq: P(f"| {h} | [NULL: `REQUIREMENT:` line — examined, nothing found] | — |")
P("")
rows,a,b=rows_between(W+"/valoria_master_workplan_v12_part2_cont2.md", r"^## 10\. ", r"^## 11\. ")
P(f"### 4.2 v12 part2 cont2 §10 (requirement map and milestones, `valoria_master_workplan_v12_part2_cont2.md` lines {a}-{b-1}), table rows verbatim")
P("")
for ln,l in rows:
    if l.startswith("|"): P(f"- `valoria_master_workplan_v12_part2_cont2.md:{ln}` {esc(l)}")
P("")
P("## 5. HELD TABLE")
P("")
P("### 5.1 v12 part2 cont2 §8 held table, verbatim (`valoria_master_workplan_v12_part2_cont2.md` §8, lines 367-468)")
P("")
rows,a,b=rows_between(W+"/valoria_master_workplan_v12_part2_cont2.md", r"^## 8\. ", r"^## 9\. ")
n=0
for ln,l in rows:
    if l.startswith("|") and not re.match(r"^\|\s*-", l): P(f"- `valoria_master_workplan_v12_part2_cont2.md:{ln}` {esc(l)}"); n+=1
P(f"(held-table data rows: {n} including header)")
P("")
P("### 5.2 Position rows whose state cell is HELD, BLOCKED or BL (verbatim cells; reason = the item's own text, not the row)")
P("")
P("| batch | pos | item (verbatim) | state (verbatim) | hash | gates on | file:line |")
P("|---|---|---|---|---|---|---|")
cnt=0
for r,ln,l,pid,own in D["posrows"]:
    c=l.split("|")
    if len(c)<7: continue
    st=c[4].strip()
    if re.match(r"^(HELD|BLOCKED|BL\b|DEFERRED)", st):
        cnt+=1
        P(f"| {eff(r,own)} | {pid} | {esc(c[2])} | {esc(st)} | {esc(c[5])} | {esc(c[6])} | `{r}:{ln}` |")
P(f"(position rows with a HELD/BLOCKED/BL/DEFERRED state: {cnt})")
P("")
P("## 6. CITED IDS")
P("")
g=subprocess.run(["git","-C",ROOT,"grep","-onE",r"\b(H|R|J|CR)-[A-Z0-9-]+|ED-[A-Z]{2}-[0-9]{4}|ED-[0-9]{4}","--","workplans/"],capture_output=True,text=True)
first={}
for line in g.stdout.splitlines():
    m=re.match(r"^([^:]+):(\d+):(.*)$", line)
    if not m: continue
    f,ln,idv=m.group(1),m.group(2),m.group(3)
    if idv not in first: first[idv]=f"{f}:{ln}"
P(f"git grep exit={g.returncode}; matches={len(g.stdout.splitlines())}; unique ids={len(first)}")
P("")
P("```")
for idv in sorted(first): P(f"{idv} | {first[idv]}")
P("```")
open(S+"/x_sec_rest.md","w").write("\n".join(out))
print("held state rows", cnt, "unique ids", len(first), "git rc", g.returncode, "req lines", len(D["req"]), "where", len(D["where"]))
