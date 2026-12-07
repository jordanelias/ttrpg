"""v12 B25.04 (`14_VERBS_SOCIAL2_B_a_word_with_content` §4): A PERSON KNOWS THE SEATS OVER HIS HOME, AND SWEARING TO A SEAT IS DRAWN.

Lane: the season loop's governance acts (game-state: each test observes the acts a person forms and the Events and edges the fold leaves).

  * `test_oblige_forms_and_admission_is_drawn` -- the gate's §4 line, `build_realm(s)`, s = 0-2, two seasons: `oblige` is formed at every seed and attempted; the
    draw refuses some joiner (a graded loss: `duty.refused` at the Failure band) and the oaths that stand are `duty.taken` or `duty.probation`; planted at each
    band the fold opens the edge a Success band opens (full term), a Partial band opens (half the term, `duty.probation`) and a Failure opens none;
  * `test_no_seat_reaches_his_home_no_oblige` -- the falsifier §4: a person whose home no seat's purview reaches is told of seats and is offered no `oblige`.

The realm readings (the hash, the counts) are commit-body readings, never assertions here.
"""
from __future__ import annotations

from engine.season.boot.realm import build_realm
from engine.season.data.matrix import Step, WriteClass
from engine.season.decision import assemble
from engine.season.decision.options import opening_set
from engine.season.harness import aperture as A
from engine.season.loop.driver import SeasonDriver, mint_token, resolvable_verbs
from engine.season.queries import world_q
from engine.season.seam.contest import Resolution
from engine.season.state.carriers import Act

MAN = "p_npc_002"        # a Varfell man who holds no seat and no oath (`test_cp_t09_retain`'s man)


def _seat_of(w):
    """The first seat MAN is told of that reaches his home (`seats_named`): the seat his `oblige` is formed on."""
    return world_q.seats_named(w, w.persons[MAN])[0]


def _oaths(w, seat, man=MAN):
    return [t for t in w.tenures if t.kind == "oblige" and t.subject == man and t.object == seat and t.live]


def _planted(degree):
    """The realm at seed 0 with MAN's `oblige` to SEAT folded at a PLANTED band: the real fold and gate at RESOLVE, the Events as the barrier logs them."""
    w = build_realm(0)
    d = SeasonDriver(w)
    w.step, w.frozen = Step.RESOLVE, False
    seat = _seat_of(w)
    assert _oaths(w, seat) == [] and seat not in {t.object for t in w.persons[MAN].tenures if t.kind == "hold" and t.live}, "control failed -- the man is sworn already, or holds the seat"
    out = d._fold(w, mint_token(w, WriteClass.ACTS), Act(f"a_obl_{degree}", MAN, "oblige", payload={"subject": seat}), Resolution(degree, {}))
    w.log.extend(out)
    return w, seat, out


def test_oblige_forms_and_admission_is_drawn():
    lost = kept = 0
    for seed in range(3):
        m = A.measure_world(build_realm, seed, 2)
        c = A.verb_counts(m, ["oblige"], resolvable_verbs())["oblige"]
        assert c["formed"] > 0 and c["att"] >= 1, (seed, c)
        lost += c["graded"]
        kept += sum(m["kinds"]["counts"].get(k, {}).get("events", 0) for k in ("duty.taken", "duty.probation"))
    assert lost >= 1, "no joiner lost the draw at any seed: admission is still a fiat"
    assert kept >= 1, "no oath stood at any seed"
    # planted: the bands, on one man and one seat
    w_s, seat, out_s = _planted("Success")
    (edge_s,) = _oaths(w_s, seat)
    assert [e.kind for e in out_s] == ["duty.taken"] and MAN in world_q.establishment_of(w_s, seat) and edge_s.degree == "Success"
    w_p, seat, out_p = _planted("Partial")
    (edge_p,) = _oaths(w_p, seat)
    assert [e.kind for e in out_p] == ["duty.probation"] and 0 < edge_p.term.matures_at - w_p.tick < edge_s.term.matures_at - w_s.tick
    w_f, seat, out_f = _planted("Failure")
    assert [e.kind for e in out_f] == ["duty.refused"] and _oaths(w_f, seat) == [] and MAN not in world_q.establishment_of(w_f, seat), "a planted Failure opened an edge"


def _oblige_formed(w, pid):
    p = w.persons[pid]
    return [c for q in world_q.questions_for(w, p) for c in opening_set(p, assemble(p, q, 12), q, w.fixtures) if c.verb == "oblige"]


def test_no_seat_reaches_his_home_no_oblige():
    """The falsifier §4: a person the seat news never reached (his ledger names no seat, `seats_named` empty) is offered no `oblige`. The control: the same person with
    the news `seed_seat_news` gives him is offered one."""
    w = build_realm(0)
    d = SeasonDriver(w)
    d.matter(mint_token(w, WriteClass.MATTER), [])
    p = w.persons[MAN]
    assert world_q.seats_named(w, p) and _oblige_formed(w, MAN), "control failed -- the man, told of the seats over him, is offered no oblige"
    p.ledger[:] = [c for c in p.ledger if c.subject not in w.offices]
    assert world_q.seats_named(w, p) == (), "the seat news is held in a claim this test did not strip"
    assert _oblige_formed(w, MAN) == [], "a person whose home no seat reaches was offered an oblige"
