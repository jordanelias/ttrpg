import re,os,subprocess,sys,collections
root='/home/user/ttrpg'
files="""v12_part37 v12_part37_cont v12_part38 v12_part39 v12_part39_cont v12_part40 v12_part41 v12_part42 v12_part43 v12_part44 v12_part44_cont v12_part44_cont2 v12_part44_cont3 v13_part1 v13_part2 v13_part3 v13_part4 v13_part5""".split()
# corpus
corp=[]
for d in ['engine','modules','tools','references','systems','registers','tests','architecture','canon']:
    for dp,dn,fn in os.walk(os.path.join(root,d)):
        for f in fn:
            if f.endswith(('.py','.yaml','.yml','.json','.jsonl','.md')) and 'archive' not in dp:
                p=os.path.join(dp,f)
                try: corp.append(open(p,errors='ignore').read())
                except: pass
code='\n'.join(corp)
print('corpus',len(code),file=sys.stderr)
out=[]
for f in files:
    p=f"{root}/workplans/valoria_master_workplan_{f}.md"
    cur=None;buf=collections.OrderedDict()
    for l in open(p):
        m=re.match(r"### (B\d+[a-zA-Z]*\.[\dR]+[a-z]?|B44w\.99|B44f\.99)",l)
        if m: cur=m.group(1); buf[cur]=[]; continue
        if cur: buf[cur].append(l)
    for pos,ls in buf.items():
        txt=''.join(ls)
        wm=re.findall(r"^- WHERE:(.*)$",txt,re.M)
        for w in wm:
            for tok in re.findall(r"`([^`]+)`",w):
                # split on ( etc
                t=tok.strip()
                isnew=False
                idx=w.find('`'+tok+'`')
                pre=w[max(0,idx-40):idx]
                if 'NEW' in pre or 'NEW' in w[idx+len(tok):idx+len(tok)+25]: isnew=True
                if re.match(r"^[\w./-]+\.(py|yaml|md|json|jsonl|yml)$",t):
                    ex=os.path.exists(os.path.join(root,t)) or os.path.exists(os.path.join(root,'engine/season',t)) or any(t.split('/')[-1] in c for c in [])
                    kind='path'
                    if not ex:
                        # try basename search
                        b=os.path.basename(t)
                        found=subprocess.run(['git','ls-files','--','*'+b],capture_output=True,text=True,cwd=root).stdout.strip()
                        out.append((f,pos,kind,t,'NEW' if isnew else '','MISSING' if not found else 'elsewhere:'+found.split('\n')[0]))
                    else:
                        if isnew: out.append((f,pos,kind,t,'NEW','ALREADY EXISTS'))
                else:
                    for s in re.findall(r"[A-Za-z_][\w]*(?:::[\w]+)*",t):
                        pass
                    sym=t.split('(')[0].split('::')[-1].strip()
                    if re.match(r"^[A-Za-z_]\w{3,}$",sym):
                        ex=re.search(r"\b"+re.escape(sym)+r"\b",code) is not None
                        if isnew and ex: out.append((f,pos,'sym',t,'NEW','ALREADY EXISTS'))
                        elif not isnew and not ex: out.append((f,pos,'sym',t,'','MISSING'))
for o in out: print('|'.join(o))
