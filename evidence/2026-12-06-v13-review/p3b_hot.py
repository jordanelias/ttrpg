import json,collections,itertools
O=json.load(open('p3b_open.json')); M=json.load(open('p3b_meta.json')); lane=M['lane']
R=json.load(open('p3b_where.json')); ind=json.load(open('p3b_ind.json'))
short=lambda h:h.split('-')[0]
F=collections.defaultdict(lambda:collections.defaultdict(set))
for b,fn,s,loc in R:
    F[b][fn]|={x.strip() for x in s if len(x)<60 and ' ' not in x}
lanes=lambda h:set(lane[h].split('+'))
# concurrently-schedulable = independent in DAG and lane-disjoint
conc=[(a,b,fo,so,files) for a,b,fo,so,files in ind if not (lanes(a)&lanes(b))]
print('independent pairs',len(ind),'; lane-disjoint among them (the concurrently schedulable pairs):',len(conc))
withfile=[c for c in conc if c[2]>0]; withsym=[c for c in conc if c[3]>0]
print('of those: sharing >=1 WHERE file',len(withfile),'| sharing file+symbol',len(withsym),'| file-disjoint',len(conc)-len(withfile))
perfile=collections.Counter(); persym=collections.Counter()
for a,b,fo,so,files in conc:
    for fn in files:
        perfile[fn]+=1
        if F[a][fn]&F[b][fn]: persym[fn]+=1
print('\nfile | concurrent pairs sharing it | of which share a symbol/key | batches touching (open)')
for fn,n in perfile.most_common(22):
    bs=sorted(short(b) for b in O if fn in F[b])
    print(f'{fn} | {n} | {persym[fn]} | {len(bs)}: {",".join(bs)}')
json.dump([(a,b,fo,so) for a,b,fo,so,_ in conc],open('p3b_conc.json','w'))
# top conflicting concurrent pairs
print('\ntop concurrent pairs by shared files')
for a,b,fo,so,files in sorted(conc,key=lambda c:-c[2])[:15]:
    print(short(a),lane[a],short(b),lane[b],'files',fo,'sym',so)
