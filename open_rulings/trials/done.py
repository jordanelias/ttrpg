"""Of the kinds worth most at each choosing, how many were DONE in that stretch (day 1-18 = stretch 0 ...)."""
import sys; sys.path.insert(0,__import__("os").environ.get("VTREE","."))
import pickle
from collections import defaultdict,Counter
for m in sys.argv[1:]:
    a=b=g=q=0; same=0; forms=Counter(); n=0; per=[]
    for s in (0,1,2):
        try: d=pickle.load(open(f"out/n2/{m}{s}_1.pkl","rb"))
        except FileNotFoundError: continue
        did=defaultdict(set); num=defaultdict(int)
        for who,v,*_,day,pl in d["pay"]: did[(who,(day-1)//18)].add(v); num[(who,(day-1)//18)]+=1
        for x in d["rows"]:
            V=x["verbs"]; ks=sorted(V,key=lambda k:-V[k][2])[:3]; D=did[(x["p"],x["lap"])]; per.append(num[(x["p"],x["lap"])])
            b+=1; a+=x["top"][0] in D
            for k in ks:
                if V[k][2]>max(0.1*V[ks[0]][2],x["tau"]): q+=1; g+=k in D
        G=Counter((w,v,u,t,on) for w,v,u,t,on,_,_ in d["pay"] if v=="covenant"); same+=sum(c-1 for c in G.values()); n+=sum(G.values())
        for (v,f),c in d["ways"].items():
            if v=="covenant": forms[f]+=c
    if b: print(m,"worthiest kind done",a,b,round(100*a/b),"| three worthiest done",g,q,round(100*g/q),"| agreements",n,"same offer repeated",same,dict(forms),"| acts a choosing",round(sum(per)/len(per),1))
