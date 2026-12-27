"""For every act logged as following another person's act: what carried the link."""
import collections as C
import analyze as Z
for d in Z.load():
    made = {}
    for a in d['acts']:
        for e in d['ev_of'].get(a['id'], []):
            for c in e['changes']:
                s = str(c[2])
                if s.startswith('rec:') and c[1] == 'exists': made.setdefault(s, a['id'])
    total = C.Counter(); verbs = C.defaultdict(C.Counter)
    for a in d['acts']:
        if a['refused']: continue
        ps = Z.parents(d, a)
        if not ps: continue
        recs = [str(a['payload'].get(k)) for k in ('subject', 'to', 'hearing', 'record')] if isinstance(a['payload'], dict) else []
        if any(made.get(r) in ps for r in recs): how = 'acts on an object the first act made'
        elif a['occasion'] and a['occasion'][0] == 'claim_landed': how = 'set off by news of it'
        else: how = 'other (a change of state the first act caused)'
        total[how] += 1; verbs[how][a['verb']] += 1
    n = sum(total.values())
    print('seed', d['seed'], n, 'linked acts:', {k: f"{v} ({100*v//n}%)" for k, v in total.most_common()})
    for k in total: print('    ', k, verbs[k].most_common(6))
