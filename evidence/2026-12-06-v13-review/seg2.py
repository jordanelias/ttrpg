import sys,glob
pos=sys.argv[1]; w=int(sys.argv[2]) if len(sys.argv)>2 else 600
for f in sorted(glob.glob('/home/user/ttrpg/workplans/valoria_master_workplan_v12_part*.md')):
    L=open(f).read().split('\n')
    for i,l in enumerate(L):
        if l.startswith('### '+pos+' '):
            j=i+1
            while j<len(L) and not L[j].startswith('### ') and not L[j].startswith('## '): j+=1
            print('==',f.split('/')[-1],i+1,j-i)
            for x in L[i:j]:
                print(x[:w])
