"""X5 arm runner (knowledge / social / fieldwork switches). usage: run.py ARM SEED SEASONS OUT.json
build_realm(seed, fixtures=REALM_FIXTURES + ARM overrides) (overrides at BUILD, never a repo edit), plays SEASONS on the shipped chooser
(boot.chooser, watch hook = observer only), records per-season content hash, attempts/made/refused per verb, event kinds, strife codes,
invariant violations (harness.invariants.violations, the m1 row's 8 predicates), deaths/turnover, plus the group's own fire counters:
notice draws by band, sittings (status/ended/faults/npc-decider calls), conviction moves (rule arm: silent), told chain histogram,
told self-claims, told concluded-claims, circles, ledger sizes, scars. Acts list saved for post-hoc paired comparison."""
import sys, json, time, traceback
from collections import Counter, defaultdict
sys.path.insert(0, '/home/user/ttrpg'); sys.path.insert(0, '/tmp/claude-0/s/820534643000/scratchpad/x5')
from arms import ARMS
arm, seed, seasons, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
t0 = time.time()
res = dict(arm=arm, seed=seed, seasons=seasons, ok=True)
C = defaultdict(Counter)   # group counters
try:
    from engine.season.data.fixtures import REALM_FIXTURES
    from engine.season.boot.realm import build_realm
    from engine.season.boot.chooser import chooser
    from engine.season.loop.driver import SeasonDriver, resolvable_verbs
    from engine.season.decision.choose import deciding_term, own_temperature, TERM_NAMES
    from engine.season.harness.corpus_run import attempts
    from engine.season.harness import invariants as INV
    from engine.season.harness import strife as ST
    import engine.season.loop.witness as WT
    import engine.season.loop.resolve as R
    import engine.season.seam.wrappers.sigma as SG
    ov = ARMS[arm]
    fx = REALM_FIXTURES
    for k, v in ov.items():
        if k not in fx._v: raise KeyError(f"no fixture {k}")
        fx = fx.sweep(k, v)
    res['overrides'] = {k: repr(v) for k, v in ov.items()}
    # --- fire counters (observers: call through, count, return the same value) ---
    from engine.season.data.rosters import COVERT_KINDS as COVERT
    _notice = WT.notice
    def notice_w(w_, pid, e, ch, trail=None):
        b = _notice(w_, pid, e, ch, trail)
        C['notice_band'][str(b)] += 1; C['notice_ch'][ch] += 1
        if b is not None:
            C['notice_ch_band'][f"{ch}:{b}"] += 1
            C['notice_kind_band'][f"{'covert' if e.kind in COVERT else 'open'}:{b}"] += 1
        return b
    WT.notice = notice_w
    _rp = SG._resolve_proceeding
    def rp_w(w_, claimants, rng, **kw):
        r = _rp(w_, claimants, rng, **kw)
        v = kw.get('verb')
        C['sit_status'][f"{v}:{r.get('status')}"] += 1
        o = r.get('proceeding')
        if o is not None:
            C['sit_ended'][f"{v}:{o.ended}:{o.ended_by}"] += 1
            for f in (getattr(o, 'faults', ()) or ()): C['sit_fault'][f"{v}:{f}"] += 1
            C['sit_beats'][v] += len(o.beats); C['sit_n'][v] += 1
            C['sit_arr'][str(r.get('arrangement'))] += 1
        return r
    SG._resolve_proceeding = rp_w
    _co = WT._circle_of
    def co_w(w_, act, rate):
        pay = getattr(act, 'payload', None)
        own = pay.get('in_confidence') if isinstance(pay, dict) else None
        C['circle_calls'][f"{getattr(act,'verb',None)}:own={own}"] += 1
        return _co(w_, act, rate)
    WT._circle_of = co_w
    _nd = SG._npc_decider
    def nd_w(w_, inp):
        d = _nd(w_, inp)
        def dd(view, me):
            ch = d(view, me); C['npc_decide'][str(getattr(ch, 'move', ch))] += 1; return ch
        return dd
    SG._npc_decider = nd_w
    if arm.startswith('bears_synth'):
        # CONSUMER-LIVENESS PROBE (not the design): where sigma.py:1998 hands `bears = {}`, substitute a content-free but matter-fixed
        # profile: each pursuit/conviction tag bears +-AMP on this topic by a keyed hash parity. Answers: does the matter's content reach a verdict at all?
        import hashlib
        AMP = 0.6
        _S = SG._Sitting
        def sitting_w(**kw):
            if not kw.get('bears') and kw.get('topic'):
                tags = set()
                for x in w_ref[0].persons.values():
                    tags |= set((x.conviction or {}).keys()) | set((x.pursuits or {}).keys())
                if arm == 'bears_synth_max':   # UPPER BOUND: every interest of every listener bears fully FOR the matter
                    kw['bears'] = {t: 1.0 for t in sorted(tags)}
                else:
                    kw['bears'] = {t: (AMP if int(hashlib.md5(f"{kw['topic']}|{t}".encode()).hexdigest(), 16) % 2 else -AMP) for t in sorted(tags)}
                C['bears_synth']['sittings'] += 1
            return _S(**kw)
        SG._Sitting = sitting_w
    w_ref = [None]
    _cc = R._conviction_crisis
    def cc_w(w_, token, a, broken_of, events):
        before = {pid: dict(w_.persons[pid].conviction or {}) for pid in broken_of}
        n0 = len(events)
        _cc(w_, token, a, broken_of, events)
        C['crisis']['asked'] += 1
        for pid in broken_of:
            aft = dict(w_.persons[pid].conviction or {})
            if aft != before[pid]:
                C['crisis']['moved_person_acts'] += 1; C['crisis_who'][pid] += 1
                b = before[pid]; held_b = {k: v for k, v in b.items() if v > 0}; held_a = {k: v for k, v in aft.items() if v > 0}
                top_b = max(sorted(held_b), key=lambda k: held_b[k]) if held_b else None
                top_a = max(sorted(held_a), key=lambda k: held_a[k]) if held_a else None
                if top_a != top_b:
                    low = top_a is not None and top_b is not None and b.get(top_a, 0) < 0.5 * held_b[top_b]
                    C['crisis']['top_changed'] += 1; C['crisis']['top_to_none'] += (top_a is None); C['crisis']['gate3_lowheld_heir'] += bool(low)
        for e in events[n0:]:
            C['crisis_band'][str(getattr(e, 'degree', None))] += 1
        C['crisis']['events_appended'] += len(events) - n0
    R._conviction_crisis = cc_w
    w = build_realm(seed, fixtures=fx)
    w_ref[0] = w
    res['build_hash'] = w.content_hash()
    conv0 = {pid: dict(p.conviction or {}) for pid, p in w.persons.items()}
    deciders = Counter(); nz = Counter(); stats = Counter()
    def watch(p, q, ranked, terms, sampled):
        stats['delib'] += 1; stats['cand'] += len(ranked)
        for t in terms:
            for i, x in enumerate(t):
                if x: nz[TERM_NAMES[i]] += 1
        if ranked:
            tot = [sum(t) for t in terms]
            if len(tot) > 1 and abs(tot[0] - tot[1]) <= 1e-9: stats['tied_top'] += 1
            d = deciding_term(ranked, terms, sampled[0] if sampled else None, own_temperature(p, w.fixtures))
            deciders[d['decider'] if d['decider'] != 'draw' else 'draw:' + str(d['draw_kind'])] += 1
    d = SeasonDriver(w)
    ch = chooser(w, verbs=resolvable_verbs(), watch=watch)
    res['season_hash'] = []; res['season_acts'] = []
    for s in range(seasons):
        r = d.season(ch, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
        res['season_hash'].append(w.content_hash()); res['season_acts'].append(r.get('acts'))
        if s < seasons - 1:   # snapshot after an inner season so a 1-season arm compares against this run's season 1
            ch_ = Counter(min(len(c.chain), 3) for p in w.persons.values() for c in (p.ledger or ()) if c.source == 'told_by')
            res.setdefault('per_season', []).append(dict(kinds=dict(Counter(e.kind for e in w.log)), C={k: dict(v) for k, v in C.items()},
                told_chain=dict(ch_), resolved=len(d.resolved), invariants=[str(x) for x in INV.violations(w)],
                attempted=dict(Counter(a.verb for a, m, no in attempts(w, s + 1))),
                refused=dict(Counter(a.verb for a, m, no in attempts(w, s + 1) if no)),
                made=dict(Counter(a.verb for a, m, no in attempts(w, s + 1) if m))))
    rows = attempts(w, seasons)
    att, made, ref = Counter(), Counter(), Counter()
    for a, m, no in rows:
        att[a.verb] += 1
        if m: made[a.verb] += 1
        if no: ref[a.verb] += 1
    res['attempted'] = dict(att); res['made'] = dict(made); res['refused'] = dict(ref)
    res['acts'] = [(a.actor, a.verb, str((a.payload or {}).get('subject')), str((a.payload or {}).get('to')), getattr(a, 'tick', None)) for a in d.resolved]
    kinds = Counter(e.kind for e in w.log)
    res['kinds'] = dict(kinds); res['n_events'] = len(w.log); res['resolved'] = len(d.resolved)
    res['deaths'] = kinds.get('person.died', 0)
    res['turnover'] = {k: v for k, v in kinds.items() if k.startswith(('tenure.', 'succession', 'office.'))}
    rd = ST.readers_for(w); seen, act, resid = Counter(), Counter(), Counter()
    for e in w.log: ST.count_event(e, rd, seen, act, resid)
    sig = {g['code'] for g in ST.SIGNATURES}
    codes = {}
    for row in ST.MOVES:
        stt, n = ST.grade(row, seen, act, row['code'] in sig)
        codes[row['code']] = (stt, n)
    res['strife_nonzero'] = sorted(c for c, (s_, n) in codes.items() if n)
    res['invariants'] = [str(x) for x in INV.violations(w)]
    res['deciders'] = dict(deciders); res['term_nonzero'] = dict(nz); res['stats'] = dict(stats)
    # --- knowledge state at the end ---
    chain = Counter(); src = Counter(); lsz = []; self_told = 0; conc_told = 0; circ = 0
    for p in w.persons.values():
        led = p.ledger or ()
        lsz.append(len(led))
        for c in led:
            src[c.source] += 1
            if c.source == 'told_by': chain[min(len(c.chain), 3)] += 1
            pr = str(c.predicate)
            if c.chain and pr.startswith('self:'): self_told += 1
            if c.chain and pr.startswith('concluded:'): conc_told += 1
            if isinstance(getattr(c, 'visibility', None), tuple): circ += 1
    lsz.sort()
    res['named_by_person'] = {pid: sum(1 for c in (p.ledger or ()) if c.chain) for pid, p in w.persons.items()}
    res['told_chain'] = dict(chain); res['sources'] = dict(src); res['ledger_median'] = lsz[len(lsz)//2] if lsz else 0
    res['ledger_total'] = sum(lsz); res['self_told'] = self_told; res['concluded_told'] = conc_told; res['circle_claims'] = circ
    conv_changed = sum(1 for pid, p in w.persons.items() if pid in conv0 and dict(p.conviction or {}) != conv0[pid])
    res['conviction_changed_persons'] = conv_changed
    sc = Counter(); mx = Counter()
    for p in w.persons.values():
        if p.scar: mx[min(max(p.scar.values()), 5)] += 1
    res['scar_max'] = dict(mx)
    res['C'] = {k: dict(v) for k, v in C.items()}
except Exception as e:
    res['ok'] = False; res['error'] = repr(e); res['tb'] = traceback.format_exc()[-3000:]
    res['C'] = {k: dict(v) for k, v in C.items()}
res['secs'] = round(time.time() - t0, 1)
json.dump(res, open(out, 'w'), indent=0, default=str)
print(arm, seed, seasons, 'ok' if res['ok'] else res.get('error'), res.get('season_hash'), res['secs'], flush=True)
