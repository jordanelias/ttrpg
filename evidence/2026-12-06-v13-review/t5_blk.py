import re,glob,sys
ids=sys.argv[1:]
files=sorted(glob.glob('valoria_master_workplan_v12_part44*.md'))
for f in files:
    L=open(f).read().split('\n')
    i=0
    while i<len(L):
        m=re.match(r'### (B98\.\d+) ',L[i])
        if m and m.group(1) in ids:
            j=i+1
            while j<len(L) and not L[j].startswith('### ') and not L[j].startswith('---'): j+=1
            print('#####',f[-12:],i+1,j-i)
            for l in L[i:j]:
                if l.strip(): print(l[:520])
            i=j
        else: i+=1
