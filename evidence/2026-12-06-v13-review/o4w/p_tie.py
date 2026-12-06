"""O4: at each person's first season-2 deliberation, for the candidates tied at the top score: do the person's own claims about
their subjects differ (count, deed claims, regard computed)? And which verbs' candidates disappear when told claims are removed."""
import sys, json, dataclasses
from collections import Counter
sys.path.insert(0, '/home/user/ttrpg')
from engine.season.harness.populated import build_realm
from engine.season.harness import probes as P
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.decision.choose import make_ranker
from engine.season.state.ids import draw_factory
from engine.season.queries.person_q import attributed_deeds, regard
seed = int(sys.argv[1])
w = build_realm(seed); d = SeasonDriver(w); verbs = resolvable_verbs(); ch = P.chooser(w, verbs=verbs)
d.season(ch, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
fx = w.fixtures; draw = draw_factory(w.world_seed, lambda: w.tick); cap = {}
def watch(p, q, ranked, terms, sampled): cap.update(ranked=ranked, terms=terms, sampled=sampled)
rank = make_ranker(fx, verbs, draw, watch)
done = set(); out = dict(tied=0, tied_subjects_distinct=0, tied_claimcount_differs=0, tied_deeds_differ=0, tied_same_verb=0, n=0, lost_by_verb=Counter(), formed_by_verb=Counter(), tiesizes=[])
def is_told(c): return bool(c.chain) or c.source == 'told_by'
def wrapped(me, v, s, ab):
    if me.id not in done and getattr(v, 'question', None) is not None:
        done.add(me.id); cap.clear(); rank(me, v)
        if cap.get('ranked'):
            out['n'] += 1
            tot = [sum(t) for t in cap['terms']]
            tied = [c for c, x in zip(cap['ranked'], tot) if abs(x - tot[0]) < 1e-12]
            base = Counter(c.verb for c in cap['ranked']); out['formed_by_verb'].update(base)
            if len(tied) >= 2:
                out['tied'] += 1; out['tiesizes'].append(len(tied))
                subs = [c.subject or '' for c in tied]
                if len(set(subs)) > 1:
                    out['tied_subjects_distinct'] += 1
                    cnt = {s: sum(1 for c in me.ledger if c.subject == s) for s in set(subs)}
                    if len(set(cnt.values())) > 1: out['tied_claimcount_differs'] += 1
                    dd = {s: sum(1 for _ in attributed_deeds(me.ledger, s)) for s in set(subs)}
                    if len(set(dd.values())) > 1: out['tied_deeds_differ'] += 1
                if len(set(c.verb for c in tied)) == 1: out['tied_same_verb'] += 1
            cap.clear(); rank(dataclasses.replace(me, ledger=tuple(c for c in me.ledger if not is_told(c))), v)
            abl = Counter(c.verb for c in cap.get('ranked', []))
            for vb, n in base.items():
                if abl.get(vb, 0) < n: out['lost_by_verb'][vb] += n - abl.get(vb, 0)
    return ch(me, v, s, ab)
d.season(wrapped, question=None, contest_max_depth=fx.get("contest_max_depth"))
out['lost_by_verb'] = out['lost_by_verb'].most_common(12); out['formed_by_verb'] = out['formed_by_verb'].most_common(15)
out['tiesizes'] = sorted(Counter(out['tiesizes']).items())
print(json.dumps(out, indent=0, default=str))
