"""v17 NEWS/3: an account names whom it concerns, so the delivery prompt offers its holder `give` to that person."""

from __future__ import annotations

from ..data.verbs import SAID_KEY
from ..decision import assemble
from ..decision.options import opening_set
from ..harness import probes as P
from ..loop.effects_information import _eff_create_record
from ..epistemic import Seen
from ..queries.person_q import SEEN_PREDICATE
from ..seam.contest import Resolution
from ..state.carriers import Act, Claim, Question, Record, Said


def _write(w, key, subject):
    said = Said(subject, "condition:granary", 7, 1, ())
    a = Act(id=key, actor="p_low", verb="create_record", payload={"subject": subject, SAID_KEY: said})
    _eff_create_record(w, a, Resolution("Success", {})).apply()
    return w.records[f"rec:{key}"]


def test_an_account_about_a_person_names_him_and_one_about_a_place_names_nobody():
    w = P.tiny_world()
    assert _write(w, "about_man", "p_mid").subject_matter["to"] == ["p_mid"]
    assert "to" not in _write(w, "about_place", "Hh").subject_matter
    assert "to" not in _write(w, "about_self", "p_low").subject_matter


def test_an_old_account_without_the_key_still_loads():
    Record("rec:old", "Hh", "account", subject_matter={"terms": "p_mid", "said": {}}, stages=[])


def test_the_writer_is_offered_give_to_the_person_his_account_concerns():
    from ..data.matrix import WriteClass
    from ..loop.driver import SeasonDriver, mint_token
    from .test_in12_covenant import DUKE, OTHER, _world
    for seed in range(20):      # the writing is drawn: take the first seed at which the paper comes out
        w, d = _world()
        w.world_seed = seed
        w.persons[DUKE].ledger.append(Claim("c_saw", DUKE, OTHER, SEEN_PREDICATE, Seen("uncontested_material", (), OTHER, None), w.tick,      # he has seen him here: a tender asks it
                                             "firsthand", 1, "own"))
        said = Said(OTHER, "condition:granary", 7, 1, ())
        a = Act(id="acc", actor=DUKE, verb="create_record", payload={"subject": OTHER, SAID_KEY: said})
        out = d.resolve(mint_token(w, WriteClass.ACTS), [a], contest_max_depth=w.fixtures.get("contest_max_depth"))
        if "rec:acc" in w.records:
            break
    assert "rec:acc" in w.records, [e.kind for e in out]
    w.log.extend(out)
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    p = w.persons[DUKE]
    q = Question("q:n3", "claim_landed", ("S",), None)
    gives = [c for c in opening_set(p, assemble(p, q, 12), q, w.fixtures) if c.verb == "give" and c.subject == "rec:acc"]
    assert [c.operands.get("to") for c in gives] == [OTHER], ([e.kind for e in out], gives)
