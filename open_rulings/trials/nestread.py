import os,sys; sys.path.insert(0,os.environ.get("VTREE","."))
import pickle,sys,math,statistics as st
from collections import Counter,defaultdict
for name in sys.argv[1:]:
    d=pickle.load(open(f"out/nest/{name}_1.pkl","rb")); R=d["rows"]
    exp_i=Counter(); exp_k=Counter(); lead=0; tot=0; pk=Counter(); topv=Counter(); lead_i=[]; lead_k=[]; big=[]; first=Counter()
    for x in R:
        tau=x["tau"]; V=x["verbs"]
        mx=max(m for _,_,m in V.values())
        # chance the first pick is of a kind: today, one draw per (kind, subject); every subject of a kind is taken at that kind's best (an upper bound on crowding)
        first[x["pick"][0]]+=1; topv[x["top"][0]]+=1
        lead+= x["pick"][0]==x["top"][0]; tot+=1; big.append((x["n"],len(V),x["matters"]))
    acts=Counter(v for _,v,f in d["acts"]); n=sum(acts.values()); H=-sum(c/n*math.log(c/n) for c in acts.values())
    pp=defaultdict(Counter)
    for a,v,f in d["acts"]: pp[a][v]+=1
    print(name,"cpu",round(d["cpu"]),d["hash"][:6],"acts",n,"kinds tried",len(acts),"effective kinds",round(math.exp(H),1),"first pick is of the best-scored kind",f"{lead}/{tot}","list median",st.median(b[0] for b in big),"kinds",st.median(b[1] for b in big),"matters",st.median(b[2] for b in big))
    print("   first picks",first.most_common(12)); print("   best kinds ",topv.most_common(12)); print("   acts",acts.most_common(22))
    E=d["ev"]; print("   events",{k:E[k] for k in ("matter.determined","matter.dismissed","case.opened","petition.filed","tenure.opened","war.declared","fight.resolved","works.built","found.built","covenant.made","covenant.offered","office.conferred","sitting.scheduled","bond.made") if E[k]}, "kinds of event",len(E))
    # the three best kinds on each list (worth more than a tenth of the top): are they among the first twelve taken up?
    got=miss=0; missed=Counter(); near=0; wide=0; share=[]; reps=[]
    for x in R:
        V=x["verbs"]; ks=sorted(V,key=lambda k:-V[k][2])[:3]; top=V[ks[0]][2]; done=[v for v,_ in x["picks"]]
        for k in ks:
            if V[k][2]>max(0.1*top,x["tau"]):
                if k in done: got+=1
                else: miss+=1; missed[k]+=1
        near+= top<=2*x["tau"]; c=Counter(done); share.append(max(c.values())/len(done)); reps.append(len(c))
    print("   three best kinds: taken up",got,"left out of the first twelve",miss,missed.most_common(8),"| lists where nothing is worth much",near,"of",len(R),"| kinds among the first twelve, median",st.median(reps),"| largest single kind's share",round(st.mean(share),2))
