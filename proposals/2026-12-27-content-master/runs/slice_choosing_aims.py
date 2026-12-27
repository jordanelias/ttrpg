from engine.season.boot.realm import build_realm
from engine.season.data import cast
import yaml,collections
w=build_realm(0)
w2=build_realm(0)
tie=w._tie_of
tc=collections.Counter(tie.values()); print('tie census',dict(tc))
rows={r['id']:r for r in yaml.safe_load(open('references/npc_registry.yaml'))['characters']}
for cid,r in rows.items():
    pid='p_npc_%s'%cid.split('-')[1]
    pr=w.propositions.get('prop_'+pid[2:]) if False else None
    props=[w.propositions[t.object] for t in w.tenures if t.subject==pid and t.kind=='commit' and t.live and t.object in w.propositions]
    own=[p for p in props if p.predicate in (r.get('goals') or [])+(r.get('beliefs') or [])]
    for p in own:
        s=w.persons.get(p.subject); print(cid, r.get('first_name'), '| aim:',p.predicate[:60],'| ABOUT', s.name if s else p.subject, '| tie', tie.get(cid))
    if not own: print(cid,'NONE',pid in w.persons)
print('names', [w.persons[p].name for p in ('p_npc_020','p_npc_087','p_npc_041') if p in w.persons])
import inspect
print('claims on p_npc_020 ledger', len(w.persons['p_npc_020'].ledger), collections.Counter(c.predicate for c in w.persons['p_npc_020'].ledger))
