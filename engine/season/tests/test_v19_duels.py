"""v19 DUELS (ED-SC-0106): what is a serious wrong, and what a duel accepted leaves behind."""
from __future__ import annotations

from ..data.fixtures import DEFAULT_FIXTURES
from ..data.rosters import PURSUIT_AXES
from ..data.verbs import align_kind
from ..epistemic import Seen
from ..loop import effects_information
from ..queries.person_q import grievance_against, serious_wrong
from ..state.carriers import Act, Claim, Person, Tenure
from .test_in12_covenant import DUKE, OTHER, _world

FX = DEFAULT_FIXTURES


def _saw(p: Person, kind: str, subject: str, doer: str, when: int = 0) -> None:
    """`p` saw `doer` do `kind` to `subject`: the deed and the sighting that pairs it, as WITNESS deposits them."""
    n = len(p.ledger)
    p.ledger.append(Claim(f"d{n}", p.id, subject, kind, True, when, "firsthand", 100, "own"))
    p.ledger.append(Claim(f"s{n}", p.id, subject, "seen", Seen(stratum="contested_physical", who=doer), when, "firsthand", 100, "own"))


def _reads(p: Person, q: str = "p_q") -> float:
    return grievance_against(p, q, FX, 0).deeds


def test_a_kinsman_killed_is_a_serious_wrong_a_duel_accepted_is_none_and_one_march_is_one_wrong():
    """game-state. Whatever he holds dear (here nothing). CONTROLS: the same death of a stranger; the same wound outside a duel."""
    kin, none = Person("p_p"), Person("p_p")
    kin.tenures.append(Tenure("k", "p_p", "p_brother", "kin", since=0))
    for p in (kin, none):
        _saw(p, "person.died", "p_brother", "p_q")
    assert _reads(kin) == 1.5 and serious_wrong(kin, "p_q", FX, 0), _reads(kin)
    assert _reads(none) == 0.0, "a stranger's death is weighed by what he holds dear"
    assert serious_wrong(kin, "p_q", FX, 40) and grievance_against(kin, "p_q", FX, 40).deeds < 1.5, "felt less with the years, it is still a killing"
    heard = Person("p_p")
    heard.tenures.append(Tenure("h", "p_p", "p_brother", "kin", since=0))
    _saw(heard, "person.died", "p_brother", "p_q")
    heard.ledger[0].confidence = 40
    assert serious_wrong(heard, "p_q", FX, 0) and _reads(heard) < 1.5, "doubted, it is felt less and is no less a killing"
    many = Person("p_p")
    many.pursuits = {"doctrine": 5}
    for n, kind in enumerate(("record.forged", "plot.laid", "exchange.made")):
        many.ledger += [Claim(f"a{n}", "p_p", "p_p", kind, True, 0, "firsthand", 100, "own"), Claim(f"q{n}", "p_p", "p_q", kind, True, 0, "firsthand", 100, "own")]
    assert _reads(many) >= 1.5 and not serious_wrong(many, "p_q", FX, 0), ("small wrongs do not add up to a serious one", _reads(many))

    assert all(align_kind("duel.fought", axis) == 0.0 for axis in PURSUIT_AXES), "a duel fought is judged by nobody, on any axis"

    hurt, fought = Person("p_p"), Person("p_p")
    for p in (hurt, fought):
        _saw(p, "body.changed", "p_p", "p_q")
    fought.ledger.append(Claim("f", "p_p", "p_p", "duel.fought", True, 0, "firsthand", 100, "own"))
    _saw(fought, "body.changed", "p_p", "p_r", 0)
    fought.ledger[-2].lap = fought.ledger[-1].lap = 1
    assert _reads(hurt) >= 1.5 and _reads(fought) == 0.0 and _reads(fought, "p_r") >= 1.5, (_reads(hurt), _reads(fought), _reads(fought, "p_r"))

    marched = Person("p_p")
    marched.pursuits = {"doctrine": 5}
    for kind in ("army.arrived", "field.unopposed"):
        marched.ledger.append(Claim(f"m{kind}", "p_p", "p_q", kind, True, 0, "firsthand", 100, "own"))
    one = Person("p_p")
    one.pursuits = dict(marched.pursuits)
    one.ledger.append(marched.ledger[-1])
    assert _reads(marched) == _reads(one), (_reads(marched), _reads(one))


def test_a_failed_call_out_is_laughed_off_only_for_a_reason_the_room_can_name(monkeypatch):
    """game-state. The room on the challenged's side, or rank over a small wrong; over a serious one rank is not enough. CONTROL: with none of these it lands."""
    w, _ = _world()
    a = Act(id="x", actor=DUKE, verb="challenge", payload={"subject": OTHER})
    gap, sides, grave = {OTHER: 0, DUKE: 0}, [0.0], [False]
    monkeypatch.setattr(effects_information, "_rank_gap_of", lambda w, via, who: gap[who])
    monkeypatch.setattr(effects_information, "reception", lambda w, target, seen, actor: sides[0] if target == OTHER else 0.0)
    monkeypatch.setattr(effects_information, "serious_wrong", lambda *_: grave[0])
    why = lambda: effects_information._laughed_off(w, a, OTHER)
    assert why() is None
    gap.update({OTHER: 1, DUKE: 1})
    assert why() is None, "equals: the challenger's own seat counts"
    gap[DUKE] = 0
    assert why() == "rank"
    grave[0] = True
    assert why() is None, "rank alone does not shield the great over a serious wrong"
    sides[0] = 1.0
    assert why() == "room"
