import sys,re
from s import load,clean
app=sys.argv[1]; gid=sys.argv[2]
for n in load(app):
    if n['gid']==gid:
        t=clean(n['contents']); print('=====',n['title'],len(t))
        if len(sys.argv)>3:
            for m in re.finditer(sys.argv[3],t,re.I):
                print('…',t[max(0,m.start()-500):m.end()+700],'…\n'); 
        else: print(t)
