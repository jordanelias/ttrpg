"""WHAT A POST ASKS FOR AND HOW WHOEVER FILLS IT WEIGHS A CANDIDATE (ED-FA-0158, B04.22), and what a founding declares (B04.23). The loader is pointed at a throwaway copy of the shipped file."""
from __future__ import annotations

import pytest
import yaml

from ..data import files, rosters
from ..decision import assemble
from ..decision import choose as CH
from ..gaps import Unspecified
from ..queries import person_q, world_q
from ..state.carriers import Candidate, Claim
from .test_fi_referents import hears_of
from .test_g3_not_yours import _gov_world


def _real() -> dict:
    return rosters.load_yaml(files.OFFICES_YAML.read_text(encoding="utf-8"))


def _load_with(tmp_path, monkeypatch, doc: dict) -> dict:
    path = tmp_path / "offices.yaml"
    path.write_text(yaml.safe_dump(doc), encoding="utf-8")
    monkeypatch.setattr(rosters, "OFFICES_YAML", path)
    return rosters._load_offices()


def test_every_post_asks_for_defined_skills_or_is_said_to_ask_for_none(tmp_path, monkeypatch):
    """ED-FA-0158 (`offices.yaml: post_kinds`): a kind naming a skill nobody has, a post in no kind, one in two, and one no seat has are each refused by name; the shipped file loads."""
    real = _real()
    assert len(_load_with(tmp_path, monkeypatch, real)["seats"]) == len(real["seats"]) + 3  # control: the unchanged file loads, plus SEA-3's three fragment seats
    lord, judge = real["post_kinds"]["town_lord"], real["post_kinds"]["judge"]
    for name, kinds in (("town_lord", {"town_lord": dict(lord, main="swordplay")}), ("town_lord", {"town_lord": dict(lord, also=["management"])}), ("Lord", {"town_lord": dict(lord, posts=[])}),
                        ("Lord", {"judge": dict(judge, posts=[*judge["posts"], "Lord"])}), ("Reeve", {"judge": dict(judge, posts=[*judge["posts"], "Reeve"])})):
        with pytest.raises(Unspecified) as red:
            _load_with(tmp_path, monkeypatch, dict(real, post_kinds={**real["post_kinds"], **kinds}))
        assert "post_kinds" in str(red.value) and name in str(red.value), str(red.value)


def test_no_one_skill_serves_every_post():
    mains = [rosters.post_skills(s)[0] for s in rosters.SEAT_ROW_BY_ID if rosters.post_skills(s)]
    assert len(set(mains)) >= 6 and max(map(mains.count, set(mains))) < len(mains) / 2
    assert rosters.post_skills("off_lord_terr_T1") == ("management", ("law", "command", "argue", "inquiry")) and rosters.post_skills("off_heir") == rosters.post_skills("off_reeve") == ()


# ======================================================================================
# B04.22 -- the conferrer weighs the candidate, behind `confer_fit_weight` (shipped 0.5 since v14 B49.07)
# ======================================================================================
# `decision/choose.py::score_terms` gains a `fit` term over a seating row's `to` operand: the conferrer's regard for him
# (`person_q.regard`) and, where the seat's row names a skill, the skill his own ledger holds of the candidate
# (`person_q.believed_capability`, the claim read `sigma.believed_input` also makes). The weight is one fixture.

_OFFICE = "off_reeve"


def _vacancy_world():
    """`_gov_world`'s vacant `off_reeve`, and `p_king`, who may fill it, knowing `p_mid` and `p_low`; he holds a stance row
    of +4 weight 2 on `p_mid` and none on `p_low` (so he regards `p_mid` higher), and none on himself."""
    w, _ = _gov_world()
    king = w.persons["p_king"]
    for i, o in enumerate(("p_mid", "p_low")):
        king.ledger.append(Claim(f"c_k{i}", "p_king", o, "exists:Person", 1, 0, "firsthand", 100, "own"))
    king.stance.append(("p_mid", 4, 2))
    hears_of(king, _OFFICE, "p_gone", kind="tenure.closed", when=-2)     # v12 B11.08: the vacancy is his ledger's, heard long ago
    return w


def _conferees(w, weight):
    """The `to` of every `confer` on `off_reeve` the conferrer's real ranking orders, best first, at `confer_fit_weight`
    `weight` (`make_ranker`: formed, scored, sampled; nothing packed)."""
    fx = w.fixtures.sweep("confer_fit_weight", weight).sweep("choice_temperature", 0.0)   # the order is the score order, undrawn
    p = w.persons["p_king"]
    q = world_q.questions_for(w, p)[0]   # the first question carries the vacancies (`questions_for`)
    ranked = CH.make_ranker(fx, verbs=frozenset({"confer"}))(p, assemble(p, q, 12))
    tos = [c.operands["to"] for c in ranked if c.subject == _OFFICE]   # one per seat he may confer through (`via`)
    return [x for x in dict.fromkeys(tos) if not x.startswith("p_of_")]     # v19 JOINING: beside the known, somebody of the place may be raised


def test_confer_fit_weight_zero_is_positional():
    known = ["p_low", "p_mid"]
    zero = _conferees(_vacancy_world(), 0.0)
    assert sorted(zero) == ["p_king", *known], zero  # control: all three candidates form
    assert zero[0] == min(known), zero  # at 0.0 the lowest id he knows is seated (himself is formed last)

    # the control observes the failure it excludes: with no stance row at all the order is the same
    bare = _vacancy_world()
    bare.persons["p_king"].stance.clear()
    assert _conferees(bare, 0.0) == zero

    for weight in (0.5, 1.0):
        order = _conferees(_vacancy_world(), weight)
        assert order[0] == "p_mid" and order[0] != zero[0], (weight, order)  # the higher-regard candidate is seated


def test_the_fit_term_is_the_third_of_score_terms_and_is_exactly_zero_at_weight_zero():
    w = _vacancy_world()
    p = w.persons["p_king"]
    q = world_q.questions_for(w, p)[0]   # the first question carries the vacancies (`questions_for`)
    fx = w.fixtures.sweep("confer_fit_weight", 0.0)
    view = assemble(p, q, 12)
    cands = [c for c in CH.opening_set(p, view, q, fx) if c.verb == "confer" and c.subject == _OFFICE and not c.operands["to"].startswith("p_of_")]     # v19 JOINING: the newcomer aside
    memo = CH.deliberation_memo(p, fx)
    checked = 0
    for c in cands:
        terms = CH.score_terms(p, c, fx, memo)
        assert len(terms) == len(CH.TERM_NAMES) and terms[2] == 0.0, terms     # B10.30: `aim` follows `fit`; B21d.05: `duty` is the fifth; v14 B48.03: `occasion` the sixth
        checked += 1
    assert checked == 6     # three conferees through each of the conferrer's two seats
    # another verb's candidate reads no fit term even at weight 1.0: the term follows the row's shape, not a verb name
    fx1 = w.fixtures.sweep("confer_fit_weight", 1.0)
    other = [c for c in CH.opening_set(p, view, q, fx1) if c.verb != "confer" and c.operands.get("to")]
    assert other, "control: some other verb forms with a `to`"
    assert all(CH.score_terms(p, c, fx1, CH.deliberation_memo(p, fx1))[2] == 0.0 for c in other)


def test_believed_capability_reads_the_latest_held_claim_and_none_otherwise():
    king = _vacancy_world().persons["p_king"]
    assert person_q.believed_capability(king, "p_low", "law") is None  # no claim on `main` carries another's skill

    def claim(i, subject, key, value, when, lap=0, confidence=100):
        return Claim(f"c_cap{i}", "p_king", subject, person_q.CAPABILITY_CLAIM + key, value, when, "told", confidence,
                     "own", lap)
    king.ledger.extend([claim(1, "p_low", "law", 2, when=0), claim(2, "p_low", "law", 5, when=1),
                        claim(3, "p_low", "law", 3, when=1, confidence=40),
                        claim(4, "p_low", "arms", 9, when=3), claim(5, "p_mid", "law", 7, when=3)])
    assert person_q.believed_capability(king, "p_low", "law") == 5   # the latest by (when, lap, confidence)
    assert person_q.believed_capability(king, "p_mid", "law") == 7
    assert person_q.believed_capability(king, "p_low", "arms") == 9
    assert person_q.believed_capability(king, "p_king", "law") is None


def test_believed_ability_counts_beside_liking_and_loyalty(monkeypatch):
    """ED-FA-0158: `p_king` likes `p_mid` and has nothing against `p_low`. Somebody believed able is chosen over one merely unobjectionable, a friend over somebody a little able, and the very able over the friend; the
    belief may be wrong; what the post does not ask for is not weighed; and what the king can do is what he can do, whatever he has heard."""
    monkeypatch.setitem(rosters._POST_SKILLS, "Reeve", ("law", ("argue", "arms")))
    monkeypatch.setitem(rosters.SEAT_ROW_BY_ID, _OFFICE, {"id": _OFFICE, "post": "Reeve"})

    def chosen(*skills, liked=4, own=None, weight=0.5):
        w = _vacancy_world()
        king = w.persons["p_king"]
        king.stance[:] = [("p_mid", liked, 2)] if liked else []
        king.capability = own or {}
        king.ledger.extend(Claim(f"c_cap{i}", "p_king", "p_low", person_q.CAPABILITY_CLAIM + k, v, 0, "told", 100, "own") for i, (k, v) in enumerate(skills))
        return _conferees(w, weight)[0]
    assert chosen(("law", 5), liked=0) == "p_low"
    assert chosen(("law", 2)) == "p_mid"
    assert chosen(("law", 7), ("argue", 7), ("arms", 7)) == "p_low"
    assert chosen(("healing", 7)) == "p_mid"
    assert chosen(own={"law": 7, "argue": 7, "arms": 7}) == "p_king"
    assert CH.able_at(_vacancy_world().persons["p_king"], "p_low", _OFFICE) == 0.0


def test_a_founding_value_outside_its_roster_is_refused(tmp_path, monkeypatch):
    """B04.23 -- what a computed founding declares (`offices.yaml: founding:`) is data, each value checked at load against
    its own roster: `keeps:` against `remit_acts`, `conferral:` against `conferral_bases`, `revocation:` against
    `revocation_bases`. The controls: the unchanged file loads and the module exports the shipped three values, so a loader that
    refused every file, or one that read nothing, cannot pass; a missing block is refused, not defaulted."""
    real = _real()
    assert len(_load_with(tmp_path, monkeypatch, real)["seats"]) == len(real["seats"]) + 3  # control: the unchanged file loads, plus SEA-3's three fragment seats
    assert rosters.FOUNDER_KEEPS == ("confer", "revoke")
    assert (rosters.FOUNDED_CONFERRAL, rosters.FOUNDED_REVOCATION) == ("appointed", "rung_above_in_holdings")
    assert set(rosters.FOUNDER_KEEPS) <= rosters.REMIT_ACTS
    assert rosters.FOUNDED_CONFERRAL in rosters.CONFERRAL_BASES and rosters.FOUNDED_REVOCATION in rosters.REVOCATION_BASES

    founding = real["founding"]
    bad = [("keeps", ["confer", "fabricate"]), ("keeps", "confer"), ("keeps", [7]), ("conferral", "crowned"),
           ("conferral", None), ("revocation", "by_acclaim"), ("revocation", ["rung_above_in_holdings"])]
    for key, value in bad:
        doc = dict(real, founding=dict(founding, **{key: value}))
        with pytest.raises(Unspecified) as red:
            _load_with(tmp_path, monkeypatch, doc)
        assert "founding" in str(red.value) and key in str(red.value), (key, value, str(red.value))

    for missing in (None, "keeps", "conferral", "revocation"):
        if missing is None:
            doc = {k: v for k, v in real.items() if k != "founding"}
        else:
            doc = dict(real, founding={k: v for k, v in founding.items() if k != missing})
        with pytest.raises(Unspecified) as red:
            _load_with(tmp_path, monkeypatch, doc)
        assert "founding" in str(red.value), (missing, str(red.value))

    # a different lawful value is read through the LOADER, not ignored: `_load_with`'s return follows the file. (The
    # module exports `FOUNDED_CONFERRAL` etc. are bound once at import from the shipped file; this does not reload them.)
    other = next(b for b in sorted(rosters.CONFERRAL_BASES) if b != founding["conferral"])
    loaded = _load_with(tmp_path, monkeypatch, dict(real, founding=dict(founding, conferral=other)))
    assert loaded["founding"]["conferral"] == other


def test_seating_oneself_scores_no_regard_for_oneself():
    """v17 CHOOSE/1 (change 10): liking oneself is no reason to confer a seat on oneself, and disliking oneself none against it. CONTROL: the same liking of another is scored."""
    w = _vacancy_world()
    p = w.persons["p_king"]
    fx = w.fixtures.sweep("confer_fit_weight", 1.0)

    def fit(to):
        return CH.fit_term(p, Candidate("confer", _OFFICE, {"to": to}), fx)

    for liking in (5, -5):
        p.stance[:] = [("p_king", liking, 5), ("p_mid", liking, 5)]
        assert fit("p_king") == 0.0, liking
        assert fit("p_mid") != 0.0, "control: liking another is read"
