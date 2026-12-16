"""B11.74 (`19_LACUNA_conclusion_is_a_committed_assertion.md` R-19-03; FRES §7 (3)): A CITE THE UTTERER DOES NOT HOLD IS REFUSED.

`utter` commits a conclusion (a `concluded:<kind>` cell, B11.73's deposit to its maker) and the act carries `cites`, the claim ids and
Record ids the utterer cited; a cite he does not hold is refused before anything is written. `HOLDS` is the mood a conclusion is uttered in. No computed act forms `utter` with a cite (typed `utter` is B25's), so these plant
the act and fold it through the real driver.
"""
from __future__ import annotations

from ..data.verbs import VERB_TABLE, WRITE_CLAUSE

from ..data.matrix import Step, WriteClass
from ..decision.choose import make_ranker
from ..decision.options import opening_set
from ..epistemic import Seen
from ..harness import probes as P
from ..loop.driver import SeasonDriver, mint_token
from ..queries import person_q
from ..state.carriers import Act, Claim, Question, Record, Tenure, View
from ..state.ids import draw_factory

UTTERER, OTHER = "p_low", "p_mid"
SUSPECT, VICTIM = "p_other", "p_king"
CELL = "concluded:person.died"
_CONTENT = {"terms": "prop_x", "to": (OTHER,), "from": UTTERER}


def _world():
    """A utterer who holds one claim of his own and one Record on a live `hold`; a second person holds a claim and a Record he does not."""
    w = P.tiny_world()
    w.persons[UTTERER].ledger.append(Claim("c_mine", UTTERER, VICTIM, "person.died", True, 0, "firsthand", 100, "own"))
    w.persons[OTHER].ledger.append(Claim("c_his", OTHER, VICTIM, "person.died", True, 0, "firsthand", 100, "own"))
    w.records["r_mine"] = Record("r_mine", "Hh", "petition", subject_matter=_CONTENT)
    w.records["r_his"] = Record("r_his", "Hh", "petition", subject_matter=_CONTENT)
    w.add_tenure(Tenure("t_hold_mine", UTTERER, "r_mine", "hold", since=0))
    w.add_tenure(Tenure("t_hold_his", OTHER, "r_his", "hold", since=0))
    return w


def _utter(w, aid: str, cites):
    """Fold one planted `utter` of the conclusion `(VICTIM, CELL, SUSPECT)` carrying `cites`; the Events the act caused."""
    d = SeasonDriver(w)
    w.step = Step.RESOLVE
    payload = {"proposition": f"prop_{aid}", "mood": "HOLDS", "subject": VICTIM, "predicate": CELL, "value": SUSPECT}
    if cites is not None:
        payload["cites"] = cites
    evs = d.resolve(mint_token(w, WriteClass.ACTS), [Act(id=aid, actor=UTTERER, verb="utter", payload=payload)],
                    contest_max_depth=w.fixtures.get("contest_max_depth"))     # B25.06: `utter` is drawn (`contests: "a standing"`), and a contest takes the caller's depth cap
    return [e.kind for e in evs if e.causes and e.causes[0] == aid]


def test_a_conclusion_is_uttered_with_held_cites():
    """A planted `utter` of the `concluded:` cell citing a claim and a Record he holds mints the Proposition; with no `cites` it mints too (the
    control: a cite-less act is not refused)."""
    w = _world()
    kinds = _utter(w, "u_held", ["c_mine", "r_mine"])
    assert "proposition.uttered" in kinds, kinds
    prop = w.propositions["prop_u_held"]
    assert (prop.predicate, prop.value) == (CELL, SUSPECT)
    assert _utter(w, "u_bare", None) and "prop_u_bare" in w.propositions


def test_a_cite_the_utterer_does_not_hold_refuses_the_act():
    """A cite another person holds, and a cite nobody holds, each refuse the whole act at the fold: no Proposition, no `proposition.uttered`,
    no hold Tenure for the maker. The held-cite control in the same world is admitted, so the refusal observes the failure it excludes."""
    w = _world()
    for aid, cites in (("u_his_claim", ["c_mine", "c_his"]), ("u_his_record", ["r_his"]), ("u_nothing", ["c_nowhere"])):
        kinds = _utter(w, aid, cites)
        assert all(k in kinds for k in VERB_TABLE["utter"].refusal_for(WRITE_CLAUSE)) and "proposition.uttered" not in kinds, (aid, kinds)     # B21.16: `utter` refuses with its own kind; B25.06: keyed, a cite he does not hold is the effect's decline (`write`)
        assert f"prop_{aid}" not in w.propositions, aid
        assert not [t for t in w.persons[UTTERER].tenures if t.object == f"prop_{aid}"], aid
    assert "proposition.uttered" in _utter(w, "u_control", ["c_mine"])
    assert "prop_u_control" in w.propositions


# ======================================================================================
# B11.75 (`19_LACUNA_conclusion_is_a_committed_assertion.md` R-19-04): THE SUSPECT IS A CHOICE.
# ======================================================================================
CONCLUDER, DEED, STRONG, WEAK = "p_low", "person.died", "p_other", "p_high"


def _two_suspects(strong_conf=90, weak_conf=30):
    """`tiny_world` where `p_low` holds two deaths of `p_king` (two seasons, so each sighting pairs with its own), the first seen to be done by `p_other` at
    `strong_conf`, the second by `p_high` at `weak_conf`: under `weigh_confidence` a claim weighs `confidence / confidence_default`, so the two suspects stand at
    support 0.9 and 0.3."""
    w = P.tiny_world()
    p = w.persons[CONCLUDER]
    stratum = next(iter(person_q._KIND_STRATA[DEED]))
    for n, (who, conf) in enumerate(((STRONG, strong_conf), (WEAK, weak_conf))):
        p.ledger.append(Claim(f"c_death{n}", p.id, VICTIM, DEED, True, n, "firsthand", conf, "own"))
        p.ledger.append(Claim(f"c_seen{n}", p.id, VICTIM, "seen", Seen(stratum=stratum, who=who), n, "firsthand", 100, "own"))
    return w, p


def _view(w, p):
    return View(p.id, [], w.fixtures.get("view_k"), Question("q_b1175", "claim_landed", (VICTIM,), ""))


def _reconstructs(w, p):
    v = _view(w, p)
    return [c for c in opening_set(p, v, v.question, w.fixtures) if c.verb == "reconstruct"]


def test_an_npc_names_the_weaker_suspect_in_a_share_strictly_between_0_and_half():
    """With a planted ledger naming two doers at support 0.9 and 0.3, an NPC concluder (the shipped chooser, a draw per seed) names the weaker in a share
    strictly between 0 and 1/2 over 200 seeds: the choice is a draw weighted by support (`choose.settle_conclusions`), so the less-supported suspect is
    sometimes named and never as often as the better supported. Each variant carries the claims that name him (`cites`). CONTROL in the same test: one
    suspect forms one Candidate carrying no rank (B11.73's act, unrenamed). FALSIFIER: a chooser that always takes the best-supported reads 0 weaker; one
    that ignores support reads about 1/2."""
    w, p = _two_suspects()
    cands = _reconstructs(w, p)
    assert {c.operands["concluded"][2]: c.operands["cites"] for c in cands} == {STRONG: ("c_death0",), WEAK: ("c_death1",)}, [c.operands for c in cands]
    solo, solo_p = _two_suspects()
    solo_p.ledger[:] = [c for c in solo_p.ledger if c.id in ("c_death0", "c_seen0")]
    (only,) = _reconstructs(solo, solo_p)
    assert only.operands["concluded"] == (VICTIM, DEED, STRONG) and "concluded_rank" not in only.operands, only.operands
    weaker = checked = 0
    for seed in range(200):
        rank = make_ranker(w.fixtures, verbs=frozenset({"reconstruct"}), draw=draw_factory(seed, lambda: 0))
        named = [c.operands["concluded"][2] for c in rank(p, _view(w, p))]
        assert len(named) == 1, (seed, named)      # one opportunity, one suspect: the other variant does not ride beside him
        checked += 1
        weaker += named[0] == WEAK
    assert checked >= 200 and 0 < weaker < checked / 2, (weaker, checked)


# ======================================================================================
# v16 S-R04.c7.05 (H-497's second arm): A FORGING IS CONCLUDABLE -- `person_q._concluded` files an unpaired deed of a non-Person class under the thing it was
# done to, the one his own sightings show the doer acting on that the deed's own claims also name.
# ======================================================================================
FORGED, FORGER, FORGERY = "r_forged", "p_other", "record.forged"


def _forging_witness(*, saw_the_paper=True):
    """`p_low` saw `p_other` forge `r_forged` at the hearth `Hh`: the two claims a witness of a forging holds (`(forger, record.forged)`, the anchor, and
    `(paper, record.forged)`), the sighting of the forger at the hearth he stood in, at the forging's stratum, and (unless `saw_the_paper` is off) the
    sighting of him at work on the paper."""
    w = P.tiny_world()
    p = w.persons[CONCLUDER]
    stratum = next(r.stratum for r in VERB_TABLE.values() if FORGERY in r.emits)      # the stratum of the row that emits it, read off the table
    p.ledger.append(Claim("c_forger", p.id, FORGER, FORGERY, True, 0, "firsthand", 100, "own"))
    p.ledger.append(Claim("c_paper", p.id, FORGED, FORGERY, True, 0, "firsthand", 100, "own"))
    p.ledger.append(Claim("c_seen_hh", p.id, "Hh", "seen", Seen(stratum=stratum, who=FORGER), 0, "firsthand", 100, "own"))
    if saw_the_paper:
        p.ledger.append(Claim("c_seen_paper", p.id, FORGED, "seen", Seen(stratum=stratum, who=FORGER), 0, "firsthand", 100, "own"))
    return w, p


def test_a_witnessed_forging_is_concluded_of_the_forged_paper():
    """A witness of a forging concludes the forger of the forged paper: `conclusion_cites` holds `(r_forged, record.forged, p_other)` citing the anchor claim,
    and a `reconstruct` on a question about the paper forms through the real formation carrying that conclusion. The sighting at the hearth he stood in is no
    second thing done to (the deed's own claims do not name `Hh`), and the paper's own claim names no doer. CONTROL: the same witness without the sighting of
    the paper concludes nothing and is offered no `reconstruct` on it (B26.13's decline). FALSIFIER: the parent's `_concluded`, which skipped every unpaired
    kind but a Person-subject one, reads `{}` and forms nothing on the first two asserts."""
    w, p = _forging_witness()
    assert person_q.conclusion_cites(p.ledger, p.id, frozenset({FORGERY})) == {(FORGED, FORGERY, FORGER): ("c_forger",)}
    v = View(p.id, [], w.fixtures.get("view_k"), Question("q_c705", "claim_landed", (FORGED,), ""))
    formed = [c.operands.get("concluded") for c in opening_set(p, v, v.question, w.fixtures) if c.verb == "reconstruct"]
    assert formed == [(FORGED, FORGERY, FORGER)], formed
    blind, bp = _forging_witness(saw_the_paper=False)
    assert person_q.conclusion_cites(bp.ledger, bp.id, frozenset({FORGERY})) == {}
    bv = View(bp.id, [], blind.fixtures.get("view_k"), Question("q_c705b", "claim_landed", (FORGED,), ""))
    assert not [c for c in opening_set(bp, bv, bv.question, blind.fixtures) if c.verb == "reconstruct"]
