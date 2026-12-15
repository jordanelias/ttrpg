import json, statistics as st
from collections import Counter
D = json.load(open("/tmp/claude-0/s/289966943522/scratchpad/verify/scratch/V09/watch_s0_1.json"))
rows = D["rows"]
pob = [r for r in rows if r["pick"] and r["pick"][0]=="oblige"]
print("oblige picks", len(pob))
ps=[]; ptop=0; tiedcnt=[]; slate_top=[]
for r in pob:
    sc = {(c[0], c[1]): c[2] for c in r["c"]}
    s = sc[tuple(r["pick"])]; ps.append(s)
    top = max(sc.values()); slate_top.append(top)
    ptop += abs(s-top)<1e-9
    tiedcnt.append(sum(1 for c in r["c"] if abs(c[2]-s)<1e-9))
print("score of the picked oblige: median", st.median(ps), "mean", round(st.mean(ps),3), "p10", sorted(ps)[len(ps)//10], "p90", sorted(ps)[9*len(ps)//10])
print("slate top score on those slates: median", st.median(slate_top))
print("picked oblige was a top-score candidate in", ptop, "of", len(pob))
print("number of candidates sharing the picked oblige's exact score: median", st.median(tiedcnt), "max", max(tiedcnt))
# distinct oblige scores per slate
nd=[]; 
for r in rows:
    o=[c[2] for c in r["c"] if c[0]=="oblige"]
    if o: nd.append((len(o), len(set(o))))
print("oblige candidates / distinct scores per slate: median", st.median(a for a,b in nd), st.median(b for a,b in nd))
# oblige score vs others: share of slates in which every oblige candidate scores below the slate top
below = sum(1 for r in rows if any(c[0]=="oblige" for c in r["c"]) and max(c[2] for c in r["c"] if c[0]=="oblige") < max(c[2] for c in r["c"])-1e-9)
print("slates where best oblige < slate top:", below, "of", sum(1 for r in rows if any(c[0]=="oblige" for c in r["c"])))
# what is the slate top verb when oblige picked but not top
alt=Counter()
for r in pob:
    sc = {(c[0], c[1]): c[2] for c in r["c"]}
    top = max(sc.values())
    if abs(sc[tuple(r["pick"])]-top)>1e-9:
        alt[tuple(sorted({c[0] for c in r["c"] if abs(c[2]-top)<1e-9}))[:2]] += 1
print("when oblige picked below the top, top verbs:", alt.most_common(6))
# same for non oblige: what share of non-oblige picks are non-top
nonob=[r for r in rows if r["pick"] and r["pick"][0]!="oblige"]
nt=0
for r in nonob:
    sc = {(c[0], c[1]): c[2] for c in r["c"]}
    nt += abs(sc[tuple(r["pick"])]-max(sc.values()))>1e-9
print("non-oblige picks not at the top:", nt, "of", len(nonob))
# source of question
print("by question source (oblige picks):", Counter(r["src"] for r in pob).most_common(5))
print("by question source (all):", Counter(r["src"] for r in rows).most_common(6))
# individual: ties among zero
zt = 0
for r in rows:
    sc=[c[2] for c in r["c"]]
    if sc and abs(max(sc))<1e-9: zt+=1
print("slates where the top score is exactly 0 (a tie among zeros):", zt)
# top tie: is the top tie between nonzero?
tt_nz=0; tt_z=0
for r in rows:
    sc=[c[2] for c in r["c"]]
    if not sc: continue
    top=max(sc); k=sum(1 for s in sc if abs(s-top)<1e-9)
    if k>1:
        if abs(top)<1e-9: tt_z+=1
        else: tt_nz+=1
print("slates with >1 candidate at the top: nonzero top", tt_nz, "; zero top", tt_z)
# different persons same slate? persons vs picks: distinct persons choosing different
print("persons", len({r['p'] for r in rows}))
