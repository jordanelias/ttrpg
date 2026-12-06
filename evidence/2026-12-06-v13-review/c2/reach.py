import sys,os,json,time
sys.setrecursionlimit(10000)
os.environ['PYTHONHASHSEED']='0'
root=os.getcwd()
called=set()
def prof(frame,event,arg):
    if event=='call':
        co=frame.f_code; f=co.co_filename
        if f.startswith(root) and '/tests/' not in f:
            called.add((os.path.relpath(f,root),co.co_name,co.co_firstlineno))
sys.setprofile(prof)
t=time.time()
from engine.season.harness import headless, populated
headless.run(seasons=2,seed=0)
populated.run(seasons=1,seed=0)
sys.setprofile(None)
print('secs',time.time()-t,'called',len(called))
json.dump(sorted(called),open('/tmp/claude-0/s/820534643000/scratchpad/c2/called.json','w'))
