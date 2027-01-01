"""WHOEVER GOES TO SPEAK TO SOMEBODY IN THEIR TOWN FINDS THEM (`proposals/2027-01-01-fieldwork-visit/`, sections 3 and 5; ED-IN-0630: walking inside a town is free).

On `tiny_world`: `p_low`, `p_mid` and `p_other` stand in the hearth `Hh`, which is in the town `S`; `p_high` stands in the town at large; `p_king` in `R`, in no town."""
from __future__ import annotations

import pytest

from ..data.matrix import Step, WriteClass
from ..data.verbs import VERB_TABLE
from ..decision.budget import Allowance
from ..decision.choose import Candidate, Ranked, pack_scenes
from ..harness import probes as P
from ..loop.driver import SeasonDriver, mint_token
from ..queries import world_q
from ..queries.person_q import said_of
from ..state.carriers import Act, Claim, Person, Tenure
from ..seam import Resolution

pytestmark = pytest.mark.notice_off


def _world():
    w = P.tiny_world()
    w.persons["p_low"].ledger.append(Claim("c_held", "p_low", "Hh", "stores:grain", 8, 0, "firsthand", 37, "own"))
    return w, SeasonDriver(w)


def _tell(w, to):
    return Act(id=f"a_{to}", actor="p_low", verb="tell",
               payload={"subject": "Hh", "to": to, "said": said_of(w.persons["p_low"].ledger, "Hh", w.fixtures)})


def _told(w, pid):
    return [c for c in w.persons[pid].ledger if c.chain == ("p_low",) and c.predicate == "stores:grain"]


def test_a_caller_finds_whoever_is_elsewhere_in_the_town_and_is_heard_there():
    """The hearer, and who else is where the hearer is, hear it; who was left behind does not; the caller stands where they stood. Nobody is found outside the town."""
    w, d = _world()
    w.step = Step.RESOLVE
    for t in w.tenures:                      # one more stands with the hearer, and two stay where the caller set out from
        if t.subject == "p_other" and t.kind == "contain":
            t.until = 0
    w.add_tenure(Tenure("t_by", "p_other", "S", "contain", since=0))
    a = _tell(w, "p_high")
    ok, kinds, _ = d._admits(w, a, VERB_TABLE["tell"])
    assert ok, f"turned away with {kinds}"
    w.acts.append(a)
    out = d._fold(w, mint_token(w, WriteClass.ACTS), a, Resolution("Success", {}))
    w.log.extend(out)
    d.act_of.update({e.id: a for e in out})
    assert [world_q.event_place(w, e) for e in out] == ["S"]
    w.step = Step.WITNESS
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    assert (len(_told(w, "p_high")), len(_told(w, "p_other")), len(_told(w, "p_mid"))) == (1, 1, 0)
    assert world_q.place_of(w, "p_low") == "Hh"


@pytest.mark.parametrize("why", ["another town", "kept in custody"])
def test_a_caller_who_cannot_get_there_is_turned_away(why):
    w, d = _world()
    to = "p_king"
    if why == "kept in custody":
        to = "p_high"
        w.add_tenure(Tenure("t_held", "p_low", "off_duke", "detain", since=0))
    w.step = Step.RESOLVE
    out = d.resolve(mint_token(w, WriteClass.ACTS), [_tell(w, to)], contest_max_depth=w.fixtures.get("contest_max_depth"))
    assert [e.kind for e in out] == ["tell.refused"]


def test_force_needs_them_in_the_same_spot():
    """Only a word is carried across a town: who means to fight must stand where the other does."""
    w, _ = _world()
    assert world_q.calls_on(w, "tell", "p_low", "p_high") == "S"
    assert world_q.calls_on(w, "fight", "p_low", "p_high") is None


# ---- THE VISIT (ED-FI-0059): one day, the whole town, one of the five.
PEOPLE = ("p_mid", "p_other", "p_high", "p_a", "p_b")


def _town():
    """`p_low` among five others of the town `S`, in its hearth or at large, and with a word for each."""
    w, d = _world()
    for pid in ("p_a", "p_b"):
        w.persons[pid] = Person(pid, pid)
        w.add_tenure(Tenure(f"t_{pid}", pid, "S", "contain", since=0))
    w.offices.clear()                # nobody stands above anybody
    return w, d


def _packed(w, n, met=5, verb="tell"):
    p = w.persons["p_low"]
    words = [Candidate(verb, who, {}) if verb == "tie" else Candidate(verb, "Hh", {"to": who}) for who in PEOPLE[:n]]
    allow = Allowance(met, wrote=5, day=1, last=18, end=90, talks=5, reach=world_q.reach_query(w, p, {}))
    return pack_scenes(p, words, allow, w.fixtures, lambda pid, v, k: f"{v}:{k}")


def test_words_with_three_or_more_of_a_town_are_one_days_visit_and_cost_one_scene():
    w, _ = _town()
    (visit,) = _packed(w, 5)
    assert (visit.visit, visit.days, visit.met, visit.talk, {a.payload["to"] for a in visit.acts}) == (True, 1, 1, 0, set(PEOPLE))
    assert not any(sc.visit or sc.met for sc in _packed(w, 2)), "two people are not a visit"
    assert not any(sc.visit for sc in _packed(w, 5, met=0)), "with no scene left there is no visit"


def test_a_visit_holds_only_what_the_visitor_leans_to():
    w, _ = _town()
    p = w.persons["p_low"]
    words = Ranked([Candidate("tell", "Hh", {"to": who}) for who in PEOPLE])
    words.leans = lambda c: c.operands["to"] != "p_b"
    allow = Allowance(5, wrote=5, day=1, last=18, end=90, talks=5, reach=world_q.reach_query(w, p, {}))
    (visit,) = pack_scenes(p, words, allow, w.fixtures, lambda pid, v, k: f"{v}:{k}")
    assert visit.visit and {a.payload["to"] for a in visit.acts} == set(PEOPLE) - {"p_b"}


def test_one_who_will_not_see_a_visitor_does_not_end_the_visit():
    w, d = _town()
    d.day = 1
    (visit,) = _packed(w, 3, verb="tie")
    for a in visit.acts:
        a.scene, a.day, a.form = visit.id, 1, "met"
    visit.noes = ("p_mid",)
    d.w.frozen = False
    out = d.resolve(mint_token(w, WriteClass.ACTS), visit.acts, scenes={visit.id: visit})
    refused = {d.act_of[e.id].payload["subject"] for e in out if e.kind == "approach.refused"}
    assert refused == {"p_mid"}
    assert {d.act_of[e.id].payload["subject"] for e in out if e.kind != "approach.refused"} == {"p_other", "p_high"}
