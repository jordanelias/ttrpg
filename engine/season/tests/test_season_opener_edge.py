"""B37.15 (UPR §6, D-41 B after A-16) -- THE OPENER OF AN UNEXPECTED ATTACK HAS AN EDGE ON HIS FIRST EXCHANGE.

Read through the code that carries it: `decision/options.py::expected_by` (every context reader of violence, asked from the
target's side about the actor), `seam/wrappers/combat.py::combat_input` (`opener_edge` is `Fixtures surprise_level` where the
target did not expect the actor, else `None`), and the combat module (`fight.py::fight_round` hands the edge to the fight's
first round only; `wrapper.engagement` adds it to the opener's net sigma on his first exchange, through `assemble_net_sigma`,
with one `surprise` event). The shipped level is `moderate` (B98.51, H-1323) and `None` is the control; these tests plant each by name.
"""
from __future__ import annotations

import dataclasses

import pytest

from engine.dice_engine.draw import H2, seeded
from engine.dice_engine.sigma_leverage import LEVEL_SIGMA
from engine.substrate import composition

from ..data import verbs as V
from ..data.matrix import Step, WriteClass
from ..epistemic import Seen
from ..harness import probes as P
from ..loop.driver import SeasonDriver, mint_token
from ..loop.witness import content_value
from ..queries import world_q
from ..queries.inputs import DuelRoundInput, DuelState
from ..queries.person_q import SEEN_PREDICATE
from ..seam.wrappers import combat
from ..state.carriers import Act, Claim, Tenure

ACT, TGT = "p_mid", "p_low"           # `probes.tiny_world`: both at the hearth `Hh`
LEVEL = "moderate"
FIGHTS = 60


def _world(level=LEVEL):
    w = P.tiny_world()
    w.fixtures = w.fixtures.sweep("surprise_level", level)
    return w


def _deal(inp, i: int):
    return composition.require("combat.fight")(inp, seeded(H2("opener_edge_test", i)))


def _surprises(trace) -> list:
    return [e for e in trace if e.get("kind") == "surprise"]


def test_a_hand_built_attack_on_an_unwarned_person_carries_surprise():
    """At the control level (`None`) an attack on a man who holds no context against the attacker carries no edge and no fight
    of it a `surprise` event; at `moderate` the same attack carries the level, and every fight dealt on it carries at most one
    `surprise`, by the attacker, in the first round, followed by his own roll."""
    inp = combat.combat_input(_world(None), [ACT, TGT], "fight")
    assert inp.opener_edge is None
    assert not any(_surprises(_deal(inp, i).trace) for i in range(FIGHTS)), "a `surprise` event at the control arm"
    inp = combat.combat_input(_world(), [ACT, TGT], "fight")
    assert inp.opener_edge == LEVEL
    carried = 0
    for i in range(FIGHTS):
        trace = list(_deal(inp, i).trace)
        got = _surprises(trace)
        assert len(got) <= 1, got
        if got:
            carried += 1
            at = trace.index(got[0])
            rnd = [e["round"] for e in trace[:at] if e.get("kind") == "round_start"][-1]
            assert got[0]["by"] == ACT and rnd == 1, (got[0], rnd)
            assert trace[at + 1]["kind"] == "roll" and trace[at + 1]["aggressor"] == ACT, trace[at + 1]
    assert carried >= FIGHTS // 2, carried


def _seen_blow(w, doer: str, victim: str) -> None:
    """What WITNESS deposits when `doer` wounds `victim` where he sees it: the deed claim on its patient and the sighting."""
    led = w.persons[victim].ledger
    led.append(Claim(f"c_wound_{victim}", victim, victim, "body.changed", True, 0, "firsthand", 100, "own"))
    led.append(Claim(f"c_seen_{victim}", victim, victim, SEEN_PREDICATE, Seen(stratum="contested_physical", who=doer), 0,
                     "firsthand", 100, "own"))


def test_the_same_attack_after_a_witnessed_threat_carries_none():
    """The target saw the attacker strike him this season (the `defence` reader, asked from his side): he expects him, and the
    same attack that carried `moderate` carries `None`. A blow he saw struck by somebody else leaves the edge.
    THE ATTACKER'S OWN ESTIMATE (B14.24, `believer`): what the target expects is the target's, so the attacker's believed input carries no edge
    and his believed estimate is the same whether or not the target saw the blow; the target as believer reads his own interior as the world's does.
    FALSIFIER: the edge read off the target's interior whoever believes it -- the clean world's believed input carries `moderate`."""
    w = _world()
    _seen_blow(w, "p_other", TGT)
    assert combat.combat_input(w, [ACT, TGT], "fight").opener_edge == LEVEL
    w = _world()
    _seen_blow(w, ACT, TGT)
    assert combat.combat_input(w, [ACT, TGT], "fight").opener_edge is None
    estimates = []
    for blow in (False, True):
        w = _world()
        SeasonDriver(w)
        if blow:
            _seen_blow(w, ACT, TGT)
        assert combat.combat_input(w, [ACT, TGT], "fight", believer=w.persons[ACT]).opener_edge is None, blow
        assert combat.combat_input(w, [ACT, TGT], "fight", believer=w.persons[TGT]).opener_edge == (None if blow else LEVEL), blow
        estimates.append(combat.fight_estimate(w, ACT, None, TGT, "fight", believed=True))
    assert estimates[0]["status"] == "ESTIMATED" and estimates[0] == estimates[1], estimates


@pytest.fixture
def _a_dispute_behind_the_challenge(monkeypatch):
    """`challenge` asks a dispute (`person_q.holds_dispute`, CR-87); this test's subject is the duel, not the dispute."""
    monkeypatch.setattr(world_q, "holds_dispute", lambda p, referent, *read, **kw: True)


def test_no_edge_on_accept_or_resisted_arrest(_a_dispute_behind_the_challenge):
    """A DUEL: the challenged man accepts a challenge the challenger issued through the fold; the challenger holds it, or has
    served it by `give` and still knows it, so he expects the acceptor and `accept` carries no edge. FALSIFIER: `expected_by`
    reading held Records alone reads `moderate` after the give. AN ARREST RESISTED: the man a warrant addressed to its holder names
    attacks the holder; the holder expects him. Each against the same pair with no Record between them, which carries it."""
    w = _world()
    assert combat.combat_input(w, [ACT, TGT], "accept").opener_edge == LEVEL
    d = SeasonDriver(w)
    d.matter(mint_token(w, WriteClass.MATTER), [])
    w.step, w.frozen = Step.RESOLVE, False
    out = d.resolve(mint_token(w, WriteClass.ACTS), [Act(id="ch0", actor=TGT, verb="challenge", payload={"subject": ACT})],
                    w.fixtures.get("contest_max_depth"))
    assert [e.kind for e in out] == ["challenge.issued"], out
    w.log.extend(out)
    d.witness(mint_token(w, WriteClass.INTERIOR), out)     # the challenger reads what his Record says (WITNESS's content deposit)
    assert any(t.kind == "hold" and t.subject == TGT and t.object == "rec:ch0" and t.live for t in w.tenures)
    assert combat.combat_input(w, [ACT, TGT], "accept", "rec:ch0").opener_edge is None
    # SERVED BY A REAL `give` (folded at Success through `_fold`, `_eff_give`'s hold transfer, then WITNESS): the challenger no longer
    # holds his Record, and still expects the man he called out -- his own reading of it is what he knows.
    from ..seam import Resolution
    w.step, w.frozen = Step.RESOLVE, False
    given = d._fold(w, mint_token(w, WriteClass.ACTS), Act(id="g0", actor=TGT, verb="give", payload={"subject": "rec:ch0", "to": ACT}),
                    Resolution("Success", {}))
    assert [e.kind for e in given] == ["record.given"], given
    w.log.extend(given)
    d.witness(mint_token(w, WriteClass.INTERIOR), given)
    assert [t.subject for t in w.tenures if t.kind == "hold" and t.object == "rec:ch0" and t.live] == [ACT]
    assert combat.combat_input(w, [ACT, TGT], "accept", "rec:ch0").opener_edge is None
    w = _world()
    kind = next(iter(sorted(set(V.WARRANT_SOURCED.values()))))
    w.add_tenure(Tenure("t_w", TGT, "rec:w", "hold", since=0))
    w.persons[TGT].ledger.append(Claim("c_w", TGT, "rec:w", f"content:{kind}",
                                       content_value({"terms": ACT, "to": (TGT,), "at": None, "force": None, "warrant": True}), 0, "firsthand", 100, "own"))
    assert combat.combat_input(w, [ACT, TGT], "fight").opener_edge is None


def test_the_edge_ends_after_the_first_exchange():
    """The edge is the opener's first exchange of the first round and nothing after it. Round 2 of a fight fought with the edge
    is the round without it, state for state and event for event. In the first round, everything before the `surprise` event is
    the control's, and the roll it opens is the control's roll with `LEVEL_SIGMA[moderate]` added to its net sigma; the opener
    rolls again in some of those fights, and no second `surprise` comes."""
    fight, fight_round = composition.require("combat.fight"), composition.require("combat.round")
    edge = combat.combat_input(_world(), [ACT, TGT], "fight")
    none = dataclasses.replace(edge, opener_edge=None)
    assert edge.opener_edge == LEVEL
    for i in range(FIGHTS // 3):
        r2 = [fight_round(DuelRoundInput(fighters=inp, states=(DuelState(), DuelState()), plans=({}, {}), round=2),
                          seeded(H2("opener_edge_round", i))) for inp in (edge, none)]
        assert r2[0] == r2[1] and not _surprises(r2[0].trace), i
    shifted = again = 0
    for i in range(FIGHTS):
        a, b = (list(fight(inp, seeded(H2("opener_edge_test", i))).trace) for inp in (edge, none))
        got = _surprises(a)
        if not got:
            assert a == b, i
            continue
        at = a.index(got[0])
        assert a[:at] == b[:at], i
        assert a[at + 1]["net_sigma"] == pytest.approx(b[at]["net_sigma"] + LEVEL_SIGMA[LEVEL], abs=2e-3), (a[at + 1], b[at])
        shifted += 1
        again += any(e.get("kind") == "roll" and e.get("aggressor") == ACT for e in a[at + 2:])
        assert len(got) == 1, i
    assert shifted >= FIGHTS // 2 and again >= 1, (shifted, again)
