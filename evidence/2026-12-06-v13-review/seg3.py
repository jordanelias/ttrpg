import sys,glob
w=int(sys.argv[1])
for pos in sys.argv[2:]:
  for f in sorted(glob.glob('/home/user/ttrpg/workplans/valoria_master_workplan_v12_part*.md')):
    L=open(f).read().split('\n')
    for i,l in enumerate(L):
        if l.startswith('### '+pos+' '):
            j=i+1
            while j<len(L) and not L[j].startswith('### ') and not L[j].startswith('## '): j+=1
            print('=====',f.split('/')[-1][27:],i+1,j-i)
            keep=False
            for x in L[i:j]:
                if x.startswith('### ') or x.startswith('- ADVANCES') or x.startswith('- WHERE') or x.startswith('- DEPENDS') or x.startswith('- LEAST') or x.startswith('- HASH MOVERS'):
                    print(x[:500]); keep=False
                elif x.startswith('- INSTRUCTION'):
                    print(x[:w]); keep=True; c=0
                elif keep and x.startswith('  '):
                    c+=1
                    if c<=4: print(x[:w//2])
                else:
                    if not x.startswith('  '): keep=False
