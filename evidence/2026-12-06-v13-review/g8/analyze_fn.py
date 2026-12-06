"""G8 analysis of a run pickle (w, resolved, rows). Reads only."""
import sys, pickle
from collections import Counter, defaultdict
from engine.season.queries import world_q as Q
from engine.season.data import rosters as R
from engine.season.boot.realm import build_realm
def analyze(w, resolved, rows, seed=0):
    CH = R.church_faction()
    print('church faction', R.church_faction(), CH)
    print('seasons', [(r['season'], r['ci'], r['turmoil'], r['endings'], r['near']) for r in rows])
    fac = {pid: Q.faction_holding(w, pid) for pid in w.persons}
    members = {p for p,f in fac.items() if f == CH}
    print('persons', len(w.persons), 'church members (end)', len(members), 'faction sizes', Counter(fac.values()).most_common())
    byv = defaultdict(Counter); nact = Counter()
    for a in resolved:
        g = 'church' if fac.get(a.actor)==CH else 'other'
        byv[g][a.verb]+=1; nact[g]+=1
    for g in ('church','other'):
        n = len(members) if g=='church' else len(w.persons)-len(members)
        print(f'{g}: acts {nact[g]} per-person {nact[g]/max(1,n):.2f} top', byv[g].most_common(12))
        print(f'   seize/establish/open_case', {v: byv[g][v] for v in ('seize','establish','open_case')})
    # clock feeders that fired
    row = R.clocks()['church_influence']
    ce = Q.clock_events(w, [e for e in w.log if e.kind in {f.kind for f in row.feeders}])
    hits = Counter()
    for e in ce:
        for f in row.feeders:
            if f.kind==e.kind and (f.actor_faction is None or f.actor_faction==e.actor_faction) and (f.against is None or f.against in e.against):
                hits[(f.kind, f.sign, 'actor=church' if f.actor_faction else 'against=church')] += 1
    print('CI feeder hits', dict(hits))
    trow = R.clocks()['turmoil']
    te = Q.clock_events(w, [e for e in w.log if e.kind in {f.kind for f in trow.feeders}])
    th = Counter()
    for e in te:
        for f in trow.feeders:
            if f.kind==e.kind: th[(f.kind,f.sign)]+=1
    print('Turmoil feeder hits', dict(th))
    # kinds of interest
    K = Counter(e.kind for e in w.log)
    print('kinds', {k: K[k] for k in ('scar.taken','scar.healed','conviction.moved','commitment.made','commitment.ended','matter.determined','matter.undetermined','rung.seized','war.declared','field.won','person.died','arrest.made','pardon','ban.ended','succession.claimed','tenure.opened','tenure.closed')})
    # ban tenures, church arrangements
    bans = [t for t in w.tenures if t.kind=='ban']
    print('ban tenures', len(bans), 'live', sum(t.live for t in bans))
    arr = Counter(d.get(Q.DOCKET_ARRANGEMENT) for d in w.docket)
    print('docket arrangements', dict(arr))
    # King, territories
    off = next((o for o in sorted(w.offices) if w.offices[o].post=='King'), None)
    kh = Q.hold_force(w, off) if off else None
    print('King seat', off, 'holder', kh.subject if kh else None, 'faction', fac.get(kh.subject) if kh else None)
    inside = {r for x in w.rungs if w.rungs[x].kind=='realm' for r in Q.descendants(w, x)}
    terr = [r for r in inside if w.rungs[r].kind=='territory' and any(x in w.rungs and w.rungs[x].kind=='settlement' for x in Q.descendants(w, r))]
    hf = {}
    for r in sorted(terr):
        h = Q.governing_hold(w, r)
        hf[r] = fac.get(h.subject) if h and h.subject in w.persons else (h.subject if h else None)
    print('settled territories', len(terr), 'holder factions', Counter(hf.values()).most_common())
    # conviction / scar diversity vs build
    w0 = build_realm(seed)
    conv_changed = [pid for pid,p in w.persons.items() if pid in w0.persons and dict(p.conviction)!=dict(w0.persons[pid].conviction)]
    held = [p for p in w.persons.values() if any(v>0 for v in (p.conviction or {}).values())]
    print('persons holding any affiliation (end)', len(held), 'of', len(w.persons), '; conviction changed since build', len(conv_changed), conv_changed[:6])
    print('distinct conviction vectors (build/end)', len({tuple(sorted(p.conviction.items())) for p in w0.persons.values()}), len({tuple(sorted(p.conviction.items())) for p in w.persons.values()}))
    scars = [tuple(sorted(p.scar.items())) for p in w.persons.values() if p.scar]
    print('persons with scars', len(scars), 'distinct scar dicts', len(set(scars)), 'most common share', Counter(scars).most_common(1)[0][1] if scars else 0)
    aff = set(R.AFFILIATIONS) if hasattr(R,'AFFILIATIONS') else set()
    crisis_ready = [pid for pid,p in w.persons.items() if any(p.scar.get(a,0)>=3 and p.conviction.get(a,0)>0 for a in p.conviction)]
    print('persons with a HELD affiliation at scar>=3 (crisis-ready, unresolved)', len(crisis_ready))
    affscar = Counter(a for p in w.persons.values() for a,c in p.scar.items() if a in aff)
    print('scar counts on affiliations (sum by aff)', dict(affscar))
