"""premise_quick.py -- small reads for premises.md. PYTHONHASHSEED=0 python harness/premise_quick.py"""
import os, sys, collections
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import simlib as S
from engine.season.boot.realm import build_realm
from engine.season.state import gate
from engine.season.queries import world_q
w = build_realm(0); N = S.Namer(); N.refresh(w)
facs = [p.id for p in w.propositions.values() if p.id.startswith("fac_")]
print("WHO MAY DECLARE WAR (gate.may_declare), by faction:")
for f in facs:
    who = [N.n(p) for p in w.persons if gate.may_declare(w, p, f)]
    wag = [N.n(p) for p in w.persons if gate.may_wage(w, p, f)]
    print(f"  {N.n(f)}: declare={who or 'nobody'}; muster-seat holders={wag or 'nobody'}")
# a declaration by somebody who is not a head, put through the fold
from engine.season.harness import scenarios
from engine.season.state.carriers import Act
from engine.season.loop.driver import SeasonDriver
d = SeasonDriver(w); d.day = 1
enemy = "fac_hafenmark"
for actor, via, label in (("p_npc_036", "off_royal_marshal", "the Royal Marshal (a muster seat, not head)"), ("p_npc_088", None, "a copyist with no office"),
                          ("p_npc_020", "off_king", "the King (head)")):
    a = Act(id=f"w_{actor}", actor=actor, verb="declare", payload={"subject": enemy, "to": enemy}, **({"via": via} if via else {}))
    try:
        out = scenarios.step(w, d, a)
        print(f"  declare on Hafenmark by {label}: {[e.kind for e in out]}")
    except Exception as ex:
        print(f"  declare by {label}: {type(ex).__name__} {str(ex)[:200]}")
try:
    a = Act(id="u_war", actor="p_npc_020", verb="utter", payload={"subject": "fac_valorsmark", "value": "fac_hafenmark", "mood": "WAR", "to": "fac_hafenmark", "said": None, "cites": []}, via="off_king")
    out = scenarios.step(w, d, a)
    print("  the King utters a WAR on Hafenmark:", [e.kind for e in out])
except Exception as ex:
    print("  utter WAR:", type(ex).__name__, str(ex)[:300])

# a letter across the realm: only the King acts, and only by sending things in writing to far people
import quick
from engine.season.queries.world_q import road_days
for to in ("p_npc_052", "p_npc_089"):
    seen = {}
    run = quick.quiet_run(0, {"p_npc_020": quick.prefer("issue", "tell", test=lambda c, to=to: c.operands.get("to") == to, n=1, seen=seen)})
    log = []
    import engine.season.loop.witness as WT, engine.season.loop.post as PT
    def deliver(self, token, last, log=log):
        out = PT.deliver(self, token, last)
        log.extend((pid, e.kind, e.day, self.w.tick) for pid, e, _ch in out.read)
        return out
    WT.deliver = deliver
    dg = run.season()
    mine = [a for a in dg["acts"].values() if a["actor"] == "p_npc_020"]
    evs = [(e["kind"], e["day"]) for e in dg["events"] if e["act"] in dg["acts"] and dg["acts"][e["act"]]["actor"] == "p_npc_020"]
    where = {t.subject: t.object for t in run.w.tenures if t.live and t.kind == "contain"}
    print(f"LETTER King -> {N.n(to)} (rider road days now: {road_days(run.w, where.get('p_npc_020'), where.get(to), 'rider')}): acts {[(a['verb'], a['form'], a['day']) for a in mine]}; events {evs}; "
          f"letters read by addressees {[(N.n(p), k, 'day', d, 'season', t + 1) for p, k, d, t in log]}; still on the way {[(N.n(x.to), x.begun, x.until) for x in run.w.under_way]}")
