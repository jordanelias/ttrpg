import re,sys,json
def parse(path, season_label=None):
    txt=open(path).read().split('\n')
    out={}  # seed -> dict
    cur=None; mode=None
    for l in txt:
        m=re.match(r'REALM — seed (\d+), (\d+) season',l)
        if m: cur=int(m.group(1)); out[cur]={'verbs':{},'built':{},'null':None,'hdr':l,'ctrl':None,'never':None}; mode=None; continue
        if re.match(r'SPINE — ',l): cur=None; continue
        if cur is None: continue
        if 'CONTROL' in l and out[cur]['ctrl'] is None: out[cur]['ctrl']=l.strip()
        if l.startswith('  PER VERB'): mode='pv'; continue
        if l.startswith('  BUILT OUT'): mode='bo'; continue
        if l.startswith('  NULL SCENES'): mode='ns'; continue
        if l.startswith('  POOLS ROLLED'): mode=None; continue
        if re.match(r'  [A-Z]',l) and not l.startswith('  PER') : 
            if mode in('pv','bo'): mode=None
        if mode=='pv':
            m=re.match(r'    (\S.*?)\s+(R|S|\S)\s+elig\s+(\d+)/(\d+)\s+formed\s+(\d+)\s+offered\s+(\d+)\s+att\s+(\d+)\s+ex\s+(\d+)\s+ref\s+(\d+)\s+both\s+(\d+)\s+graded\s+(\d+)\s+neither\s+(\d+)',l)
            if m:
                g=m.groups(); out[cur]['verbs'][g[0].strip()]=dict(formed=int(g[4]),offered=int(g[5]),att=int(g[6]),ex=int(g[7]),ref=int(g[8]))
        if mode=='bo':
            m=re.match(r'    (\S.*?)\s+clean\s+(\d+)\s+kinds (\w+)\s+wrote (\w+)\s+one (\w+)\s+via\s+(\d+)\s+(BUILT OUT)?',l)
            if m: out[cur]['built'][m.group(1)]=bool(m.group(7))
            m2=re.match(r'    built out (\d+) of (\d+)',l)
            if m2: out[cur]['built_n']=(int(m2.group(1)),int(m2.group(2)))
        if mode=='ns' and 'null_scenes' in l: out[cur]['null']=l.strip()
        if l.startswith('  DECLARED KINDS NEVER EMITTED'): out[cur]['never']=l[:80]
    return out
if __name__=='__main__':
    o=parse(sys.argv[1])
    for s,v in o.items(): print(s,len(v['verbs']),v.get('built_n'),v['null'],v['ctrl'][:120] if v['ctrl'] else None)
