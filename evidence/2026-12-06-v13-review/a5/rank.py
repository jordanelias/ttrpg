"""A5: where do the turnover verbs rank when formed, and what decides a top (draw split, field_zero). One season, scratch."""
import sys, json
from collections import Counter, defaultdict
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.boot.chooser import chooser
from engine.season.decision import choose as CH
seed, n, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
w = build_realm(seed, None)
TURN = {'march','succeed','confer','seize','declare','migrate','move','restore','work','convene','establish','revoke','dispatch','recruit',
        'fight','arrest','requisition','retain','evade / defy','found','forgive','sabotage','raze','comply','pardon','give'}
kind = Counter(); fz = 0; nd = 0; tied_top = []; ranks = defaultdict(list); topscore = []; ncands = []; tiedverbs = Counter(); zero_share = []
def watch(p, q, ranked, terms, sampled):
    global fz, nd
    if not ranked: return
    nd += 1
    r = CH.deciding_term(ranked, terms, sampled[0], CH.own_temperature(p, w.fixtures))
    kind[(r['decider'] if r['decider'] != 'draw' else 'draw:' + str(r['draw_kind']))] += 1
    fz += r['field_zero']
    sc = [CH.score_total(t) for t in terms]
    best = sc[0]; topscore.append(best); ncands.append(len(sc))
    tied = [c for c, s in zip(ranked, sc) if abs(s - best) <= 1e-9]
    tied_top.append(len(tied))
    zero_share.append(sum(1 for s in sc if abs(s) <= 1e-9) / len(sc))
    for c in tied: tiedverbs[c.verb] += 1
    seen = set()
    for i, c in enumerate(ranked):
        if c.verb in TURN and c.verb not in seen:
            seen.add(c.verb); ranks[c.verb].append((i, len(ranked), round(sc[i], 3), round(best, 3)))
d = SeasonDriver(w); ch = chooser(w, verbs=resolvable_verbs(), watch=watch)
for i in range(n):
    d.season(ch, question=None, contest_max_depth=w.fixtures.get('contest_max_depth'))
import statistics as st
res = {'deliberations': nd, 'decider_split': dict(kind), 'field_zero': fz,
       'tied_at_top_median': st.median(tied_top), 'tied_at_top_mean': round(st.mean(tied_top), 1),
       'cands_median': st.median(ncands), 'top_score_median': round(st.median(topscore), 3),
       'share_of_cands_scoring_zero_median': round(st.median(zero_share), 3),
       'tied_top_verbs': dict(tiedverbs.most_common(15)),
       'turn_rank_pct_median': {v: (len(r), round(st.median([i / max(1, n_) for i, n_, _, _ in r]), 3), st.median([s for _, _, s, _ in r]), st.median([b for *_, b in r])) for v, r in sorted(ranks.items())}}
json.dump(res, open(out, 'w'), indent=1)
print(json.dumps(res, indent=1))
