import sys; sys.path.insert(0,__import__("os").environ.get("VTREE","."))
import pickle,math
from collections import Counter
for m in ("today","kind","matter","way"):
    a=b=g=q=0; n=[];cpu=[];ek=[]
    for s in (0,1,2):
        d=pickle.load(open(f"out/nest/{m}{s}_1.pkl","rb")); R=d["rows"]; cpu.append(round(d["cpu"]))
        for x in R:
            a+=x["pick"][0]==x["top"][0]; b+=1; V=x["verbs"]; ks=sorted(V,key=lambda k:-V[k][2])[:3]; done=[v for v,_ in x["picks"]]
            for k in ks:
                if V[k][2]>max(0.1*V[ks[0]][2],x["tau"]): q+=1; g+=k in done
        c=Counter(v for _,v,_ in d["acts"]); t=sum(c.values()); n.append(t); ek.append(round(math.exp(-sum(z/t*math.log(z/t) for z in c.values())),1))
    print(m,"best kind first",a,b,round(100*a/b),"| three best taken up",g,q,round(100*g/q),"| acts",n,"cpu",cpu,"effective kinds",ek)
