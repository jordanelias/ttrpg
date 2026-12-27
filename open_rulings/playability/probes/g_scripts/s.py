import json,sys,re,html,datetime
D='/tmp/claude-0/s/236039572914/scratchpad/g_dl/'
def load(a):
    return json.load(open(D+f'n_{a}.json'))['appnews']['newsitems']
def clean(t):
    t=re.sub(r'\[img\].*?\[/img\]','',t,flags=re.S)
    t=re.sub(r'\[/?[a-z0-9*]+[^\]]*\]',' ',t)
    t=re.sub(r'<[^>]+>',' ',t)
    return re.sub(r'\s+',' ',html.unescape(t))
if __name__=='__main__':
    mode,app=sys.argv[1],sys.argv[2]
    items=load(app)
    if mode=='titles':
        pat=re.compile(sys.argv[3],re.I)
        for n in items:
            if pat.search(n['title']):
                print(n['gid'],datetime.date.fromtimestamp(n['date']),n['title'])
    elif mode=='grep':
        pat=re.compile(sys.argv[3],re.I); ctx=int(sys.argv[4]); lim=int(sys.argv[5])
        c=0
        for n in items:
            t=clean(n['contents']); last=-1
            for m in pat.finditer(t):
                if m.start()<last: continue
                last=m.end()+ctx
                print(f"## {n['gid']} {datetime.date.fromtimestamp(n['date'])} {n['title']}\n  …{t[max(0,m.start()-ctx):m.end()+ctx]}…")
                c+=1
                if c>=lim: sys.exit()
