import re,glob,sys
files=sorted(glob.glob('valoria_master_workplan_v1*.md'))
txt={f:open(f).read().split('\n') for f in files}
handles=sys.argv[1:]
for h in handles:
    found=False
    for f,lines in txt.items():
        for i,l in enumerate(lines):
            if re.match(r'^###\s+'+re.escape(h)+r'\b',l):
                found=True
                j=i+1
                out=[l[:200]]
                while j<len(lines) and not lines[j].startswith('### '):
                    s=lines[j]
                    if s.startswith(('- GATE','- DEPENDS','- HASH MOVERS','- WHERE','- FALSIFIER')): out.append('   '+s[:300])
                    j+=1
                print('['+f.replace('valoria_master_workplan_','')+']'); print('\n'.join(out)); print()
    if not found: print('ABSENT',h,'\n')
