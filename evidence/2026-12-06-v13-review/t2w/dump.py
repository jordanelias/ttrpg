import re,sys,json
W='/home/user/ttrpg/workplans/valoria_master_workplan_v12_'
files={'B25':['part30_cont'],'B27':['part31','part31_cont'],'B37':['part32'],'B22':['part33','part33_cont'],'B26':['part33_cont'],'B37p':['part34_cont']}
pref=sys.argv[1]
n=int(sys.argv[2]) if len(sys.argv)>2 else 700
txt=''
for f in files[pref]:
    txt+=open(W+f+'.md').read()+'\n'
secs=re.split(r'(?m)^(?=### B\d)',txt)
for s in secs:
    m=re.match(r'### (B\d+p?\.\d+)',s)
    if not m: continue
    pid=m.group(1)
    if not pid.startswith(pref+'.'): continue
    lines=s.split('\n')
    out=[lines[0][:200]]
    for l in lines[1:]:
        if re.match(r'- (ADVANCES|WHERE|COST and TIER|DEPENDS ON|GATE)',l):
            out.append(l[:int(n*1.6) if l.startswith('- WHERE') else n])
    # instruction
    i=s.find('- INSTRUCTION')
    j=s.find('\n- WHERE',i)
    ins=s[i:j] if i>=0 and j>i else ''
    out.insert(1,'  INS: '+re.sub(r'\s+',' ',ins)[:n*2])
    print('\n'.join(out));print()
