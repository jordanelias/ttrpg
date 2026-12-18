"""B10.55 (edit 5) -- THE ROOM A PERSON BELIEVES HE STOOD IN: `person_q.regard_parts` sums to `person_q.regard`. Lane: the season loop."""
from __future__ import annotations

from engine.substrate.descriptors import AFFILIATION_CONCERNS, HERITAGE_ENGAGES, PURSUITS

from ..boot.realm import seed_self_knowledge
from ..data import goals as goals_data
from ..data import verbs as V
from ..data.fixtures import DEFAULT_FIXTURES
from ..data.affiliations import AFFILIATION_CEILING
from ..data.rosters import REGARD_UNITS, SEEN_PREDICATE
from ..epistemic import Seen
from ..harness import probes as P
from ..queries import person_q as PQ
from ..state.carriers import Claim, Person, Question, Tenure

_SUBJECT, _TO = "p_vc_subject", "p_vc_to"


def _person():
    """Fifteen pursuits at distinct weights (so no part is hidden by a tie), a stance on `_SUBJECT`, a live commit to the first goal, and a seat of
    that goal's faction (B21d.05: so the `duty` term, an officer's, is observed owning a part)."""
    goal = goals_data.goals()[0]
    p = Person(id="p_vc", name="p_vc", pursuits={e: 1.0 + 0.1 * i for i, e in enumerate(sorted(PURSUITS))}, stance=[(_SUBJECT, 3, 2), (_TO, 2, 4)])
    p.tenures.append(Tenure("t_vc", p.id, goal.id, "commit", 0))
    p.tenures.append(Tenure("t_vc_seat", p.id, PQ.SEATS_OF_FACTION[goals_data.org_faction(goal.org_kind, goal.org)][0], "hold", 0))
    w = P.tiny_world()
    w.persons[p.id] = p
    seed_self_knowledge(w)      # B10.65: he recognises every pursuit he holds, as the realm builds him
    return p, Question(f"q:need:{goal.id}", "need", (_SUBJECT,), goal.id, occasions=(("seat_vc", "vacancy"),))      # v14 B48.03: `confer` on `seat_vc` answers the vacancy, so `occasion` owns a part


def _judging_person():
    """A person who regards `_SUBJECT` by every addend: a stance row, a firsthand deed claim, a told one, and a sighting that names a heritage
    whose concern he stands wholly for."""
    p, _ = _person()
    axis_w = PQ.projected_axes(p, 0.0)
    kinds = [k for k in sorted(V.DEED_KINDS) if k not in PQ.PAIRED_KINDS
             and PQ.deed_term(p, axis_w, Claim("k", p.id, _SUBJECT, k, True, 2, "firsthand", 100, "own")) != 0.0]
    assert len(kinds) >= 2, "the tables moved: fewer than two unpaired deed kinds score for this person"
    heritage = sorted(HERITAGE_ENGAGES)[0]
    for a in AFFILIATION_CONCERNS[HERITAGE_ENGAGES[heritage]]:
        p.conviction[a] = AFFILIATION_CEILING
    p.ledger += [Claim("d1", p.id, _SUBJECT, kinds[0], True, 2, "firsthand", 100, "own"),
                 Claim("d2", p.id, _SUBJECT, kinds[1], True, 2, "told_by", 100, "own", chain=(_TO,)),
                 Claim("s1", p.id, _SUBJECT, SEEN_PREDICATE, Seen(who=_SUBJECT, marks=(heritage,)), 2, "firsthand", 100, "own")]
    return p


def test_regard_parts_sum_to_regard():
    p = _judging_person()
    assert PQ.regard_parts(p, _SUBJECT).stored == PQ.regard(p, _SUBJECT) == PQ.stance_toward(p, _SUBJECT)       # no `fx`: the stored half exactly
    for unit in sorted(REGARD_UNITS):
        fx = DEFAULT_FIXTURES.sweep("regard_unit", unit)
        parts = PQ.regard_parts(p, _SUBJECT, fx)
        judged, told, *_ = (PQ.deeds_judged_steps if unit == "stance" else PQ.deeds_judged)(p, _SUBJECT, fx.get("scar_weight_shift"), fx.get("sworn_bond"),
                                                                                              fx.get("deed_counterparty"))
        assert parts.judged == fx.get("judged_gain") * judged and parts.told == fx.get("told_valence_gain") * told, unit
        assert parts.heritage == PQ.heritage_regard(p, _SUBJECT, fx), unit
        assert 0.0 not in (parts.stored, parts.judged, parts.told, parts.heritage), (unit, parts)           # every addend is observed carrying something
        assert PQ.regard(p, _SUBJECT, fx) == parts.stored + parts.judged + parts.told + parts.heritage, unit    # exactly, in the one addition order
