import sys, pickle, time
from collections import Counter, defaultdict
sys.path.insert(0,'/home/user/ttrpg')
t0=time.time()
w,d = pickle.load(open('/tmp/claude-0/s/820534643000/scratchpad/a1_w_0.pkl','rb'))
print('loaded', round(time.time()-t0),'s tick', w.tick, 'persons', len(w.persons), 'events', len(w.log), 'acts', len(d.resolved))
from engine.season.queries.person_q import heritage_regard, regard_parts, known_persons, refused_before

fx=w.fixtures
from engine.season.data.rosters import SEEN_PREDICATE as SEEN
# (a) heritage
seen_with_marks=0; seen_total=0
for p in w.persons.values():
    for c in p.ledger:
        if c.predicate==SEEN and not c.chain:
            seen_total+=1
            if getattr(c.value,'marks',None): seen_with_marks+=1
from engine.season.queries import person_q as PQ
her_nz=0; pairs=0
conv_nonempty=sum(1 for p in w.persons.values() if p.conviction)
for p in w.persons.values():
    for q in known_persons(p.ledger, p.id):
        pairs+=1
        if heritage_regard(p,q,fx)!=0: her_nz+=1
print('(a) heritage: seen claims', seen_total, 'with marks', seen_with_marks, '| known pairs', pairs, 'heritage nonzero', her_nz, '| persons with conviction', conv_nonempty)
marks=Counter(m for p in w.persons.values() for c in p.ledger if c.predicate==SEEN and not c.chain for m in (getattr(c.value,'marks',None) or ()))
print('   marks seen (top)', marks.most_common(8)); print('   HERITAGES', sorted(PQ.HERITAGES)[:10], 'ENGAGES', dict(list(PQ.HERITAGE_ENGAGES.items())[:6]))
# (b) refusals repeated
acts={a.id:a for a in d.resolved}
ref_ev=[e for e in w.log if e.kind.endswith('.refused')]
by=Counter(); 
for e in ref_ev:
    a=acts.get(e.causes[0]) if e.causes else None
    if a is None: continue
    subj=(a.payload or {}).get('subject') if isinstance(a.payload,dict) else None
    by[(a.actor,a.verb,subj,(a.payload or {}).get('to') if isinstance(a.payload,dict) else None)]+=1
rep=Counter(min(v,6) for v in by.values())
print('(b) refusals:', len(ref_ev), 'distinct (actor,verb,subject,to)', len(by), 'repeat-count histogram', sorted(rep.items()))
print('   most repeated', by.most_common(5))
verbrep=Counter()
for (actor,verb,s,t),n in by.items():
    if n>=2: verbrep[verb]+=n
print('   refusals that are repeats (n>=2) by verb', verbrep.most_common(8))
# (c) scars
sc=Counter(); maxs=Counter()
for p in w.persons.values():
    for k,v in (p.scar or {}).items(): sc[min(v,5)]+=1
    if p.scar: maxs[min(max(p.scar.values()),5)]+=1
print('(c) scar counts per (person,element)', sorted(sc.items()), '| persons by max scar', sorted(maxs.items()))
print('   scar.taken events', sum(1 for e in w.log if e.kind=='scar.taken'), 'conviction-change kinds', {k:v for k,v in Counter(e.kind for e in w.log).items() if 'convic' in k or 'crisis' in k or 'creed' in k})
# (e) told chains
ch=Counter(); src=Counter()
for p in w.persons.values():
    for c in p.ledger:
        src[c.source]+=1
        if c.source=='told_by': ch[len(c.chain)]+=1
print('(e) sources', dict(src), '| told_by chain lengths', dict(ch))
print('   tell/lie acts', Counter(a.verb for a in d.resolved if a.verb in ('tell','lie','argue','speak','determine','forgive','utter','declare')))
print('   kinds', {k:v for k,v in Counter(e.kind for e in w.log).items() if k.startswith(('news.','tell','lie','argument','pursuit','stance','forgive','confidence'))})
# (f) regard parts across known pairs
nz=Counter(); mag=defaultdict(float)
for p in w.persons.values():
    for q in known_persons(p.ledger, p.id):
        r=regard_parts(p,q,fx)
        for i,n in enumerate(('stored','judged','told','heritage')):
            if r[i]!=0: nz[n]+=1; mag[n]+=abs(r[i])
print('(f) regard parts over', pairs, 'known pairs: nonzero', dict(nz), 'mean|.| where nz', {k: round(mag[k]/nz[k],3) for k in nz})
# stance rows: total, kinds
print('   stance rows', sum(len(p.stance) for p in w.persons.values()))
pickle.dump(None, open('/dev/null','wb'))
