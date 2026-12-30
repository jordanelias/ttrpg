"""v12 B25.04 (`14_VERBS_SOCIAL2_B_a_word_with_content` §4): A PERSON KNOWS THE SEATS OVER HIS HOME, AND SWEARING TO A SEAT IS DRAWN.

Lane: the season loop's governance acts (game-state: each test observes the acts a person forms and the Events and edges the fold leaves).

  * `test_oblige_forms_and_admission_is_drawn` -- the gate's §4 line, `build_realm(s)`, s = 0-2, two seasons: `oblige` is formed at every seed and attempted; the
    draw refuses some joiner (a lost draw: `duty.declined` at the Failure band) and the oaths that stand are `duty.taken` or `duty.probation`; planted at each
    band the fold opens the edge a Success band opens (full term), a Partial band opens (half the term, `duty.probation`) and a Failure opens none;
  * `test_a_seats_crowd_raises_the_obstacle` (B25.25) -- a seat with ten men sworn draws a joiner's oath against a larger obstacle than an empty one at the shipped step, and
    an equal one at the control step 0;
  * `test_no_seat_reaches_his_home_no_oblige` -- the falsifier §4: a person whose home no seat's purview reaches is told of seats and is offered no `oblige`.

The realm readings (the hash, the counts) are commit-body readings, never assertions here.
"""
from __future__ import annotations

from collections import Counter

from engine.season.boot.realm import build_realm
from engine.season.data.matrix import Step, WriteClass
from engine.season.decision import assemble
from engine.season.decision.options import opening_set
from engine.season.harness import populated
from engine.season.harness.flat_fold import goods_arrive_at_once
from engine.season.loop.driver import SeasonDriver, mint_token, resolvable_verbs
from engine.season.data.fixtures import DEFAULT_FIXTURES
from engine.season.harness import probes as P
from engine.season.queries import world_q
from engine.season.seam.contest import Resolution
from engine.season.seam.wrappers import sigma
from engine.season.state.carriers import Act, Person, Tenure
from engine.season.tests.test_sc01_obstacle_ceiling import _module

import pytest

pytestmark = pytest.mark.notice_off      # R07.fi B98.18: `notice_arm` ships `on`; this file reads what a bystander deposits

MAN = "p_npc_002"        # a Varfell man who holds no seat and no oath (`test_cp_t09_retain`'s man)


@pytest.fixture(autouse=True)
def _no_road(monkeypatch):
    """A relief here is read for when it was made, not for the road it takes (v19 TRANSFER)."""
    goods_arrive_at_once(monkeypatch)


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


def test_a_lost_pledge_is_not_formed_again_that_season(monkeypatch):
    """W2: a `oblige` lost to the dice is `duty.declined`, not the refusal's kind, so the driver records it as done: a chooser that
    offers it every lap draws it once. CONTROL: a precondition refusal keeps `duty.refused` / `duty.own_seat` (`test_in10a...`)."""
    from engine.season.harness.play_surface import dispatching_chooser
    from engine.season.loop import resolve as R
    from engine.season.state.carriers import Scene
    from .test_in10a_oblige_formable import SEAT, _of_its_faction, _oblige_formed, _payload_of, _told

    w = P.tiny_world(DEFAULT_FIXTURES.sweep("scene_budget", 5))
    d = SeasonDriver(w)
    _told(w, "p_low", SEAT)
    _of_its_faction(w, "p_low")
    payload = _payload_of(_oblige_formed(w, "p_low")[0])
    n = [0]

    def choose(p, v, s, ask_budget, auto):
        n[0] += 1
        return [Scene(f"sc_{n[0]}", p.id, [Act(id=f"ob_lost_{n[0]}", actor=p.id, verb="oblige", payload=payload)])]

    monkeypatch.setattr(R, "degree_of", lambda *a, **k: "Failure")
    d.season(dispatching_chooser(P.NOCHOOSE, {"p_low": choose}), question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    kinds = [e.kind for e in w.log if e.kind.startswith("duty.")]
    assert n[0] >= 2, "control failed -- the chooser was asked once, so a single draw shows nothing"
    assert kinds == ["duty.declined"], kinds


@pytest.mark.stretches(2)
def test_oblige_forms_and_admission_is_drawn():
    # ONE SEASON OF TWO STRETCHES, OF ONE REALM, PLAYED PLAIN: an `oblige` in the act store was formed by the chooser and attempted, some declined and some
    # standing. It was two seasons at three seeds through `aperture.measure_world`, which plays each world twice (its own control arm, which nothing here read).
    w = build_realm(0)
    populated.run(1, 0, w=w)
    tried = {a.id for a in w.acts if a.verb == "oblige"}
    came = Counter(e.kind for e in w.log if tried & set(e.causes))
    assert tried, "no person forms an oath"
    assert came["duty.declined"] >= 1, f"no joiner lost the draw: admission is still a fiat: {came}"
    assert came["duty.taken"] + came["duty.probation"] >= 1, f"no oath stood: {came}"
    # planted: the bands, on one man and one seat
    w_s, seat, out_s = _planted("Success")
    (edge_s,) = _oaths(w_s, seat)
    assert [e.kind for e in out_s] == ["duty.taken"] and MAN in world_q.establishment_of(w_s, seat) and edge_s.degree == "Success"
    w_p, seat, out_p = _planted("Partial")
    (edge_p,) = _oaths(w_p, seat)
    assert [e.kind for e in out_p] == ["duty.probation"] and 0 < edge_p.term.matures_at - w_p.tick < edge_s.term.matures_at - w_s.tick
    w_f, seat, out_f = _planted("Failure")
    assert [e.kind for e in out_f] == ["duty.declined"] and _oaths(w_f, seat) == [] and MAN not in world_q.establishment_of(w_f, seat), "a planted Failure opened an edge"


def _obstacle_to_join(step, sworn):
    """The obstacle `p_low`'s `oblige` to `off_duke` composes where `sworn` men are already sworn to it (live `oblige` edges), at `establishment_step` `step`."""
    w = P.tiny_world(DEFAULT_FIXTURES.sweep("establishment_step", step))
    SeasonDriver(w)                                                   # the registrar fills the module entries
    for i in range(sworn):
        w.persons[f"p_sw{i}"] = Person(f"p_sw{i}", f"a sworn man {i}")
        w.add_tenure(Tenure(f"t_sw{i}", f"p_sw{i}", "off_duke", "oblige", 0))
    assert len(world_q.establishment_of(w, "off_duke")) == sworn
    ob, terms = _module().obstacle(sigma.contest_input(w, ["p_low"], verb="oblige", subject="off_duke"))
    return ob, dict(terms)


def test_a_seats_crowd_raises_the_obstacle():
    """B25.25: the men already sworn to a seat weigh against a joiner's oath -- one step per five (`ESTABLISHMENT_PER`) at the shipped `establishment_step` -- and at the
    control step 0 the crowd weighs nothing. FALSIFIER: the step shipped at 0 (the parent), where the crowded seat reads equal to the empty one."""
    shipped = DEFAULT_FIXTURES.get("establishment_step")
    assert shipped > 0, "establishment_step ships at its control"
    ob_empty, t_empty = _obstacle_to_join(shipped, 0)
    ob_crowd, t_crowd = _obstacle_to_join(shipped, 2 * sigma.ESTABLISHMENT_PER)
    assert "establishment" not in t_empty and t_crowd["establishment"] == 2 * shipped
    assert ob_crowd > ob_empty
    assert _obstacle_to_join(0.0, 2 * sigma.ESTABLISHMENT_PER)[0] == _obstacle_to_join(0.0, 0)[0], "the control step weighs the crowd"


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


# v12 B25.05 (S2B §3; v14 D-21): A PETITION GOES TO A SEAT-HOLDER; ITS TERMS ARE THE MATTER HE HOLDS A CLAIM OF. Hand-built worlds, one season each:
#   * the short town -- `scarce.governed` at `hunger_loss: per_head` (c_famine's `f2_handbuilt.py` shape), the realm's seat-news build step run on it
#     (`boot/realm.py::seed_seat_news`, as `build_realm` runs it), then one season on the real chooser, so the cohort holds the shortfall of its home;
#   * the crime -- `probes.tiny_world` at the flat fold: the clerk forges a sheet (a covert deed, `rosters.yaml: covert_kinds`) where the copyist stands, or (the
#     honest arm) draws up an honest record; the copyist holds no seat, and the Duke's seat reaches the hearth.
# The realm reading of the gate line (seeds 0-2, two seasons) is a commit-body reading, never an assertion here.


def _short_town(seed: int = 0, petitioning: bool = False, withheld: frozenset = frozenset()):
    """The short town after one season on the real chooser. B25.24: the cohort that petitions in that season has filed what the dedup then withholds (a petition its
    lord holds is not offered again), so the readings of what it FORMS (and the hand filings below) are taken where the season withheld the verb (`petitioning` False);
    `test_a_cohort_that_petitioned_in_its_season_forms_no_second` is the season with it."""
    from engine.season.boot.chooser import chooser
    from engine.season.boot.realm import seed_seat_news
    from engine.season.harness import scarce as S
    w = S.governed(seed, S.DEFAULT_FIXTURES.sweep("hunger_loss", "per_head").sweep("larder_walk", "first"))   # S-R04.c6.03: `governed` takes the fixtures it is handed; this town is short at the old walk
    w.persons[S.POPULACE].weight = 2
    seed_seat_news(w)
    d = SeasonDriver(w)
    d.season(chooser(w, verbs=(resolvable_verbs() if petitioning else resolvable_verbs() - {"petition"}) - withheld), question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    return w, d


def _petitions_formed(w, pid):
    p = w.persons[pid]
    return [c for q in world_q.questions_for(w, p) for c in opening_set(p, assemble(p, q, 12), q, w.fixtures) if c.verb == "petition"]


def _holds_terms(w, pid, rid) -> bool:
    """Does `pid`'s ledger hold what the petition `rid` says (its content claim)?"""
    return any(c.subject == rid and str(c.predicate).endswith(":petition") for c in w.persons[pid].ledger)


def _file(w, d, actor, subject, to, act_id="hand_petition"):
    from engine.season.harness.scenarios import step
    out = step(w, d, Act(act_id, actor, "petition", payload={"subject": subject, "to": to, "from": subject if subject in w.rungs else None}))
    assert [e.kind for e in out] == ["petition.filed"], [e.kind for e in out]
    (rid,) = [c.subject for c in out[0].changes if c.subject in w.records]
    return rid


def test_petition_goes_to_a_seat_holder():
    """The gate §3 line, on the short town after one season: every petition the cohort forms names a `to` that is not its `subject` and that holds a seat whose purview
    reaches the petition's `from`; and at least one is formed (else the line holds of nothing)."""
    from engine.season.harness import scarce as S
    from engine.season.state.gate import purview_reaches
    w, _d = _short_town()
    formed = _petitions_formed(w, S.POPULACE)
    assert formed, "the short cohort forms no petition at all"
    for c in formed:
        to, frm = c.operands["to"], c.operands["from"]
        assert to != c.subject, f"a petition addressed to its own terms: {c}"
        assert any(t.kind == "hold" and t.live and t.subject == to and t.object in w.offices and purview_reaches(w, w.offices[t.object], frm)
                   for t in w.tenures), f"{to} holds no seat reaching {frm}: {c}"


def test_no_seat_news_no_petition():
    """The falsifier §3: a petitioner with his seat news deleted (no `holders_named` entry for any seat) forms no petition. Control: with the news he forms one."""
    from engine.season.harness import scarce as S
    from engine.season.queries.person_q import holders_named
    w, _d = _short_town()
    p = w.persons[S.POPULACE]
    assert _petitions_formed(w, S.POPULACE), "control failed -- told who holds the seats over his home, the cohort forms no petition"
    p.ledger[:] = [c for c in p.ledger if c.subject not in w.offices and not any(t.subject == c.subject and t.kind == "hold" for t in w.tenures if t.object in w.offices)]
    assert all(holders_named(p.ledger, s) == () for s in w.offices), "the seat news is held in a claim this test did not strip"
    assert _petitions_formed(w, S.POPULACE) == [], "a petitioner who names no seat-holder formed a petition"


def test_a_short_cohort_petitions_its_lord_about_its_home():
    """c_famine BS-6: the populace files a petition to the reeve about the short town, and the reeve holds what it says; the far reeve, whose seat does not reach the
    town, is offered as no addressee and holds nothing of it (before this item the far reeve and the reeve were both petitioned only as their own terms)."""
    from engine.season.harness import scarce as S
    w, d = _short_town()
    pairs = {(c.subject, c.operands.get("to")) for c in _petitions_formed(w, S.POPULACE)}
    assert (S.HUNGRY, S.REEVE) in pairs, pairs
    assert not any(to == S.FAR_REEVE for _s, to in pairs), pairs
    rid = _file(w, d, S.POPULACE, S.HUNGRY, S.REEVE)
    assert _holds_terms(w, S.REEVE, rid), "the reeve was petitioned and holds nothing of what he is asked"
    assert not _holds_terms(w, S.FAR_REEVE, rid), "the far reeve holds a petition addressed to another man"


def _crime(crime: bool, lords: bool = False):
    """`lords` (B25.24): beside the Duke (the seat over the duchy `D`) the hearth also lies under a reeve's seat at the settlement `S` (nearer), the King's seat at the
    realm `R` (farther), and a far reeve whose seat sits on `S2`, a sibling settlement the hearth does not lie under."""
    from engine.season.boot.realm import place_person, seed_seat_news
    from engine.season.harness import probes as P
    from engine.season.harness.flat_fold import flat_fold
    from engine.season.harness.scenarios import FAC, hear, step
    from engine.season.state.carriers import Office, Proposition, Rung, Tenure
    w = flat_fold(P.tiny_world())
    w.propositions[FAC] = Proposition(FAC, "HOLDS", "Valorsmark", "is a faction of this world", True, 0)
    if lords:
        w.rungs["S2"] = Rung("S2", "settlement")
        w.add_tenure(Tenure("t_in_s2", "S2", "D", "contain", 0))
        for pid, rung, seat in (("p_reeve", "S", "off_reeve"), ("p_far", "S2", "off_far"), ("p_crown", "R", "off_crown")):
            place_person(w, pid, f"the holder of {seat}", rung)
            w.offices[seat] = Office(seat, seat, rung, ["issue"], faction="Valorsmark")
            w.add_tenure(Tenure(f"t_{pid}_seat", pid, seat, "hold", 0))
    seed_seat_news(w)
    d = SeasonDriver(w)
    hear(w, "p_mid", FAC)
    verb, kind = ("forge", "record.forged") if crime else ("create_record", "record.created")
    payload = {"subject": FAC}
    if crime:       # v12 B26.09: `forge` copies a paper he holds -- a sheet planted in the clerk's hand
        from engine.season.state.carriers import Record
        w.records["rec:deed_seed"] = Record("rec:deed_seed", "Hh", "faction_sheet", subject_matter={"proposition": FAC, "members": [], "holdings": [], "seats": [], "head": None}, stages=[])
        w.add_tenure(Tenure("t_hold_deed_seed", "p_mid", "rec:deed_seed", "hold", since=0))
        payload = {"subject": "rec:deed_seed", "to": "p_mid"}
    assert [e.kind for e in step(w, d, Act("deed", "p_mid", verb, payload=payload))] == [kind]
    w.tick += 1
    return w, d


def test_a_witness_petitions_the_judge_against_the_accused():
    """c_justice BS-3: the copyist, who holds no seat and saw the clerk forge, forms a `petition` to the Duke (the holder of the seat over the hearth) with the clerk as its
    `subject`. Control: where the clerk drew up an honest record, the copyist forms no petition against him."""
    w, _d = _crime(True)
    assert not any(t.kind == "hold" and t.live for t in w.persons["p_low"].tenures), "control failed -- the witness holds a seat"
    pairs = {(c.subject, c.operands.get("to")) for c in _petitions_formed(w, "p_low")}
    assert ("p_mid", "p_high") in pairs, pairs
    w_h, _d = _crime(False)
    assert not any(c.subject == "p_mid" for c in _petitions_formed(w_h, "p_low")), "a petition against a man who did nothing covert"


def _addressees(w, pid, subject):
    return sorted({c.operands["to"] for c in _petitions_formed(w, pid) if c.subject == subject})


def test_an_accusation_reaches_the_one_lord_nearest_the_matter():
    """B25.24 step 1: the copyist saw the clerk forge, and the hearth lies under three seats (the reeve's at `S`, the Duke's at `D`, the King's at `R`); the far reeve's seat
    sits on a sibling settlement and does not reach it. His accusation is offered to the reeve alone -- the lowest seat whose purview reaches the hearth -- and not to the
    Duke, the King or the far reeve. Control: told nothing of the reeve's seat, the same man's accusation goes to the Duke (the next seat up), still one lord."""
    from engine.season.queries import world_q
    w, _d = _crime(True, lords=True)
    assert set(world_q.governors_named(w, w.persons["p_low"])) >= {"p_reeve", "p_high", "p_crown"}, "control failed -- fewer than three seats are named over the hearth"
    assert "p_far" not in world_q.governors_named(w, w.persons["p_low"]), "the far reeve's seat does not reach the hearth"
    assert _addressees(w, "p_low", "p_mid") == ["p_reeve"], _addressees(w, "p_low", "p_mid")
    p = w.persons["p_low"]
    p.ledger[:] = [c for c in p.ledger if c.subject != "off_reeve"]
    assert _addressees(w, "p_low", "p_mid") == ["p_high"], _addressees(w, "p_low", "p_mid")


def test_a_cohort_that_petitioned_in_its_season_forms_no_second():
    """B25.24 step 2 on the real loop: the short town's season, the populace filing to the reeve through the real chooser; the petition the reeve holds is not offered
    again the season after. Control: the same town where the season withheld the verb (nothing filed) offers it."""
    from engine.season.harness import scarce as S
    w, _d = _short_town(petitioning=True, withheld=frozenset({"transfer", "evade / defy", "issue"}))      # PLANTED: the reeve can neither grant nor refuse in the season it asks, so he holds the plea unanswered
    assert "petition.filed" in [e.kind for e in w.log], "control failed -- the populace filed nothing in its season"
    assert S.HUNGRY in world_q.petitions_held(w, w.persons[S.REEVE])
    assert [c for c in _petitions_formed(w, S.POPULACE) if c.subject == S.HUNGRY and c.operands["to"] == S.REEVE] == [], "a petition the reeve holds was offered again"
    w0, _d0 = _short_town()
    assert [c for c in _petitions_formed(w0, S.POPULACE) if c.subject == S.HUNGRY and c.operands["to"] == S.REEVE], "control failed -- the unfiled town offers no petition"


def test_a_petition_his_lord_holds_is_not_filed_again():
    """B25.24 step 2: the copyist files his accusation to the reeve; a season later (his claim of the forgery still held, the reeve still holding it unanswered) no
    petition against the clerk is offered to the reeve again. Control: before the filing it is offered; and a man who has filed nothing (the clerk's other
    witness, the stranger, who saw it too) is still offered it -- the dedup is the petitioner's own filing, not the terms alone."""
    w, d = _crime(True, lords=True)
    assert _addressees(w, "p_low", "p_mid") == ["p_reeve"], "control failed -- no petition is offered before the filing"
    rid = _file(w, d, "p_low", "p_mid", "p_reeve")
    assert _holds_terms(w, "p_reeve", rid) and "p_mid" in world_q.petitions_held(w, w.persons["p_reeve"])
    w.tick += 1
    assert _addressees(w, "p_low", "p_mid") == [], "a petition the reeve already holds for the same terms was offered to him again"
    assert _addressees(w, "p_other", "p_mid") == ["p_reeve"], _addressees(w, "p_other", "p_mid")


def test_a_relief_made_before_the_filing_is_not_its_answer():
    """B25.24 step 3: the reeve relieves the town in a season and the populace files its petition later in the same season (one tick); at the next MATTER the petition
    reads as ignored -- `petition.ignored`, the reeve its subject -- because the relief was made before the petition was filed. Control: the relief made after the
    filing answers it (nothing ignored), and the unanswered petition reads ignored as before."""
    from engine.season.harness import scarce as S
    assert _first_stage_matured(answered=True) == [], "control failed -- a relief after the filing did not answer it"
    ignored = _first_stage_matured(answered=True, relief_first=True)
    assert [(c.subject, c.value) for c in ignored] == [(S.REEVE, True)], ignored


def _first_stage_matured(answered: bool, relief_first: bool = False) -> list:
    """The short town with the populace's petition filed to the reeve, the reeve answering it (c_famine's `relief` arm: a `transfer` through his seat) or not,
    then the next season's MATTER and WITNESS on the real loop. Returns the `petition.ignored` claims the populace (the petition's holder) then holds.
    `relief_first` (B25.24): the relief is made BEFORE the petition is filed, in the same season (one tick)."""
    from engine.season.harness import scarce as S
    from engine.season.harness.flat_fold import flat_fold
    from engine.season.harness.scenarios import step

    def relief():
        played, w.fixtures = w.fixtures, flat_fold(w).fixtures
        try:
            kinds = [e.kind for e in step(w, d, Act("hand_relief", S.REEVE, "transfer", via=S.REEVE_SEAT,
                                                    payload={"subject": S.HUNGRY, "from": S.MARCH, "to": S.HUNGRY, "kind": "grain", "amount": 20}))]
        finally:
            w.fixtures = played
        assert "transfer.made" in kinds, kinds
    w, d = _short_town()
    if answered and relief_first:
        relief()
    rid = _file(w, d, S.POPULACE, S.HUNGRY, S.REEVE)
    assert _holds_terms(w, S.REEVE, rid)
    if answered and not relief_first:       # v19 PLEA: an answer names the paper; the written no is the reeve's plainest one (a relief names no plea)
        kinds = [e.kind for e in step(w, d, Act("hand_no", S.REEVE, "evade / defy", payload={"subject": rid, "plea": rid}))]
        assert kinds == ["terms.declined"], kinds
    w.tick += 1
    events = d.matter(mint_token(w, WriteClass.MATTER), [])
    assert any(e.kind == "term.matured" and any(c.subject == rid for c in e.changes) for e in events), "the petition's first stage did not mature at the next MATTER"
    d.witness(mint_token(w, WriteClass.INTERIOR), events)
    return [c for c in w.persons[S.POPULACE].ledger if c.predicate == "petition.ignored"]


def test_an_unanswered_petition_reads_as_ignored():
    """(e): the reeve holds the populace's petition and does nothing by the next season's MATTER; the petition's first stage matures, and the populace (its holder)
    holds `petition.ignored` with the reeve as its subject -- a deed of his. Control: where the reeve relieved the town through his seat before then (c_famine's
    `relief` arm), the populace holds none."""
    from engine.season.harness import scarce as S
    assert _first_stage_matured(answered=True) == [], "a petition the reeve answered reads as ignored"
    ignored = _first_stage_matured(answered=False)
    assert [(c.subject, c.value) for c in ignored] == [(S.REEVE, True)], ignored


# v12 B25.23: A PETITION IGNORED IS A DEED DONE TO THE ONE IGNORED. The cohort, the steward and the hierarchical noble each read the realm's examples.
COHORT, STEWARD, NOBLE, CONDEMNER = "cohort_set_s_001", "p_npc_009", "p_npc_080", "p_npc_088"
LORDS = ("p_npc_020", "p_npc_052")        # the holders of `off_king` and `off_duke_varfell` at `build_realm(0)`: the addressee is whichever is not the judge


def test_an_ignored_petition_never_raises_the_petitioners_regard_of_the_lord():
    """B25.23: the `petition.ignored` claim WITNESS deposits to the one ignored (read off the short town's real deposit, `_first_stage_matured`) is planted, as
    WITNESS gives it, in the ledger of each realm person at `build_realm(0)` (n = 86 at this tree; no season run), naming a lord who is not he. What it does to his
    `legitimacy` of the lord and to his `regard`'s `judged` half is read against the same person without it.

    Before B25.23 it was judged by his pursuits as any third party's deed, so neglect RAISED the regard of 48 of 86 (the premise-check's planted reading: the cohort
    +0.100, `cohort_set_s_004` +0.121, `p_npc_005` +0.023). Now the kind is a `rosters.yaml: done_to_holder` member and its untold claim is read through
    `_bond`'s self rule (`person_q._bond`, `counterparty == p.id`): an approval is CANCELLED, a condemnation DOUBLED. So no person reads above 0; the 35 whose pursuits
    condemn neglect read it doubled; and ⚠ THE COHORT, THE STEWARD AND THE HIERARCHICAL NOBLE, whose pursuits approve neglect, READ 0 -- NOT LOWERED: the self rule cancels
    an approval and does not invert it (a wrong read as -|lean| whatever his values is a separate design call, not built here).
    Falsifier of an over-wide fix: a TOLD copy of the same claim (a chain), held by the cohort, is somebody else's neglect and still reads by his values (+0.100).
    Control: the answered petition leaves no `petition.ignored` to hold (`_first_stage_matured(answered=True)`), so nothing is planted and nothing moves."""
    from dataclasses import replace
    from engine.season.queries import person_q as PQ
    assert _first_stage_matured(answered=True) == [], "control failed -- an answered petition left a `petition.ignored` claim"
    (deposit,) = _first_stage_matured(answered=False)
    assert deposit.chain == () and deposit.value is True
    w = build_realm(0)

    def reads(p, lord, claim):
        if claim is not None:
            p.ledger.append(claim)
        try:
            return PQ.legitimacy(p, lord, 1), PQ.regard_parts(p, lord, w.fixtures).judged
        finally:
            if claim is not None:
                p.ledger.pop()

    def planted(p, lord, **kw):
        newest = max(p.ledger, key=lambda c: c.when, default=None)
        return replace(deposit, id=f"b25_23_{p.id}", holder=p.id, subject=lord, when=newest.when if newest else deposit.when,
                       lap=newest.lap if newest else deposit.lap, **kw)

    delta, checked = {}, 0
    for pid, p in sorted(w.persons.items()):
        lord = next(x for x in LORDS if x != pid)
        (l0, j0), (l1, j1) = reads(p, lord, None), reads(p, lord, planted(p, lord))
        lean = PQ.deed_valence(PQ.projected_axes(p, 0.0), deposit)
        assert l1 - l0 <= 0.0 and j1 - j0 <= 0.0, f"{pid}: an ignored petition RAISED his regard of the lord (legitimacy {l1 - l0:+.4f}, judged {j1 - j0:+.4f})"
        expect = 2.0 * lean if lean < 0 else 0.0              # `_bond`'s self rule: a condemnation doubled, an approval cancelled
        assert abs((l1 - l0) - expect) < 1e-12, (pid, lean, l1 - l0)
        assert PQ.deed_steps(p, PQ.projected_axes(p, 0.0), planted(p, lord)) <= 0.0, pid      # the stance-step worth (`regard_unit: stance`, the grievance) reads it alike
        delta[pid] = l1 - l0
        checked += 1
    assert checked == len(w.persons) > 0
    assert sum(1 for v in delta.values() if v < 0) >= 1, "no realm person condemns being ignored: the sweep observed no wrong"
    assert all(PQ.deed_valence(PQ.projected_axes(w.persons[x], 0.0), deposit) > 0 and delta[x] == 0.0 for x in (COHORT, STEWARD, NOBLE)), \
        {x: delta[x] for x in (COHORT, STEWARD, NOBLE)}
    assert delta[CONDEMNER] < 0.0, delta[CONDEMNER]
    # the falsifier: a told copy is not a deed done to its holder, and reads by his pursuits as before
    cohort = w.persons[COHORT]
    lean = PQ.deed_valence(PQ.projected_axes(cohort, 0.0), deposit)
    (l0, _), (l1, _) = reads(cohort, LORDS[0], None), reads(cohort, LORDS[0], planted(cohort, LORDS[0], chain=("p_npc_002",)))
    assert lean > 0 and abs((l1 - l0) - lean) < 1e-12, (lean, l1 - l0)
    assert PQ.deed_steps(cohort, PQ.projected_axes(cohort, 0.0), planted(cohort, LORDS[0], chain=("p_npc_002",))) > 0.0


# v12 B25.06 (S2B §1): `utter` SAYS WHAT HE HOLDS, AND WHETHER HE IS BELIEVED IS DRAWN. Hand-built: `probes.tiny_world`, where the copyist (`p_low`) holds one claim
# on the seam (`SAID`) and the clerk (`p_mid`) stands with him at the hearth; the copyist's `utter` is formed by the real chooser on a question of each source and
# folded through the real fold and WITNESS. The realm readings of the gate's lines (seeds 0-2, two seasons) are commit-body readings, never assertions here.

SPEAKER, HEARER, TOPIC = "p_low", "p_mid", "site_seam"
SAID = ("condition", 12)                  # the one cell the copyist holds of the seam


def _speaker_world():
    from engine.season.harness import probes as P
    from engine.season.state.carriers import Claim
    w = P.tiny_world()
    w.persons[SPEAKER].ledger.append(Claim("c_seam", SPEAKER, TOPIC, SAID[0], SAID[1], 0, "seen", 80, "own"))
    return w, SeasonDriver(w)


def _utters(w, source="claim_landed"):
    from engine.season.state.carriers import Question
    p = w.persons[SPEAKER]
    q = Question(f"q:{source}:seam", source, (TOPIC,), "c_seam")
    return [c for c in opening_set(p, assemble(p, q, 12), q, w.fixtures) if c.verb == "utter"]


def _act(w, act_id="u_seam", source="claim_landed"):
    from engine.season.decision.choose import _payload_of
    (c,) = _utters(w, source)
    return Act(act_id, SPEAKER, "utter", payload=_payload_of(c))


def _fold_at(w, d, a, degree):
    """`a` folded at a PLANTED band through the real fold, then WITNESS over its Events (the driver's `act_of` filled as `resolve` fills it)."""
    w.step, w.frozen = Step.RESOLVE, False
    out = d._fold(w, mint_token(w, WriteClass.ACTS), a, Resolution(degree, {}))
    d.act_of.update({e.id: a for e in out})
    w.log.extend(out)
    w.step = Step.WITNESS
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    return [e.kind for e in out]


def _told(w, pid=HEARER):
    return [(c.predicate, c.value, c.chain) for c in w.persons[pid].ledger if c.subject == TOPIC and c.chain]


def test_utter_carries_what_he_holds():
    """Gate §1 on a hand-built world: the `utter` the chooser forms carries the claim he holds (`said`) and the mood of the question's source (`claim_landed` HOLDS,
    `need` OUGHT), and the fold mints a Proposition whose subject, predicate and value are that claim's, in that mood. Control: at `utter_content: off` the same act
    mints the old empty word (`OUGHT`, predicate `''`, value `None`)."""
    from engine.season.data.fixtures import UTTER_CONTENT_OFF
    for source, mood in (("claim_landed", "HOLDS"), ("need", "OUGHT")):
        w, d = _speaker_world()
        a = _act(w, source=source)
        assert (tuple(a.payload["said"][:3]), a.payload["mood"]) == ((TOPIC, *SAID), mood), a.payload
        _fold_at(w, d, a, "Partial")
        prop = w.propositions[f"prop:{a.id}"]
        assert (prop.mood, prop.subject, prop.predicate, prop.value) == (mood, TOPIC, *SAID), prop
        assert any((c.subject, c.predicate, c.value) == (prop.subject, prop.predicate, prop.value) for c in w.persons[SPEAKER].ledger), "minted a cell he did not hold"
    w, d = _speaker_world()
    w.fixtures = w.fixtures.sweep("utter_content", UTTER_CONTENT_OFF)
    a = _act(w)
    _fold_at(w, d, a, "Partial")
    prop = w.propositions[f"prop:{a.id}"]
    assert (prop.mood, prop.subject, prop.predicate, prop.value) == ("OUGHT", TOPIC, "", None), prop


def test_belief_is_drawn():
    """Gate §1, the draw: across act ids drawn on the real roll the room believes some utterances and not others (a fraction strictly between 0 and 1); planted, a
    Success emits `proposition.believed` and the clerk standing by holds the told copy with the copyist on its chain, while a Partial and a Failure each mint the
    Proposition and deposit no told copy (only the ordinary `proposition.uttered`)."""
    from engine.season.harness.scenarios import step
    believed = drawn = 0
    for i in range(40):
        w, d = _speaker_world()
        kinds = [e.kind for e in step(w, d, _act(w, act_id=f"u_draw{i}"))]
        assert "proposition.uttered" in kinds, kinds
        drawn += 1
        believed += "proposition.believed" in kinds
    assert drawn == 40 and 0 < believed < drawn, (believed, drawn)
    w, d = _speaker_world()
    assert _fold_at(w, d, _act(w), "Success") == ["proposition.uttered", "proposition.believed"]
    assert _told(w) == [(*SAID, (SPEAKER,))], _told(w)
    for degree in ("Partial", "Failure"):
        w, d = _speaker_world()
        a = _act(w)
        assert _fold_at(w, d, a, degree) == ["proposition.uttered"], degree
        assert f"prop:{a.id}" in w.propositions, f"a {degree} minted no Proposition"
        assert _told(w) == [], f"a {degree} deposited the told copy"


def test_an_evicted_said_refuses_utterance_empty():
    """The falsifier §1: an act whose `said` claim was evicted between formation and fold refuses `utterance.empty` and never mints the cell. Control: the same act with
    the claim still held mints it."""
    w, d = _speaker_world()
    assert _fold_at(w, d, _act(w), "Success")[0] == "proposition.uttered", "control failed -- the held word was not uttered"
    w, d = _speaker_world()
    a = _act(w)
    w.persons[SPEAKER].ledger[:] = [c for c in w.persons[SPEAKER].ledger if c.subject != TOPIC]
    assert _fold_at(w, d, a, "Success") == ["utterance.empty"]
    assert f"prop:{a.id}" not in w.propositions, "an evicted said minted the cell"


def test_a_source_with_no_mood_row_forms_no_utter(monkeypatch):
    """S2B §1: *a source with no row forms no `utter`*. With `utter_mood_by_source`'s `claim_landed` row taken out, the copyist forms no `utter` on a claim question and
    still forms one on a `need` question. Control: with the row, he forms one on each."""
    from engine.season.decision import options
    w, _d = _speaker_world()
    assert _utters(w, "claim_landed") and _utters(w, "need"), "control failed -- the copyist forms no utterance"
    monkeypatch.setattr(options, "UTTER_MOOD_BY_SOURCE", {k: v for k, v in options.UTTER_MOOD_BY_SOURCE.items() if k != "claim_landed"})
    assert _utters(w, "claim_landed") == [], "a source with no mood row formed an utterance"
    assert _utters(w, "need"), "the `need` row stopped forming"


# v12 B25.16 (S2B §2): `construe` IS A READING OF AN ORDER, DRAWN. Hand-built: `probes.tiny_world`, where the Duke (`p_high`) mints a writ through the real fold whose
# `terms` is a `HOLDS` Proposition on the seam's condition (`WRIT_VALUE`); the copyist (`p_low`) and the clerk (`p_mid`) each hold its content (the `own_ledger` conjunct),
# the copyist believing the seam otherwise (`OWN_VALUE`) and the clerk as the writ has it; the stranger (`p_other`) stands with them at the hearth. The realm readings
# (the hash, the construe counts) are commit-body readings, never assertions here.

ISSUER, CONSTRUER, AGREER, BYSTANDER = "p_high", "p_low", "p_mid", "p_other"
TERMS_ID, WRIT_ID = "prop:terms_seam", "rec:writ_seam"
TERMS_CELL = ("site_seam", "condition")
WRIT_VALUE, OWN_VALUE = 12, 3
DEFERENCE_ROW = (ISSUER, 3, 3)            # the copyist's own stance row toward the Duke: he holds him above himself (OBS member 25)


def _writ_world(seed: int = 1, fixtures=DEFAULT_FIXTURES):
    """The writ scene at a RESOLVE barrier, `world_seed` `seed` (the draw's seed). The writ is minted by the Duke's `create_record` through the real fold, so the Event
    that made it names him (`world_q.issuer_of`)."""
    from engine.season.loop.witness import content_value
    from engine.season.data.rosters import RECORD_CONTENT
    from engine.season.state.carriers import Claim, Proposition
    w = P.tiny_world(fixtures)
    w.world_seed = seed
    d = SeasonDriver(w)
    d.matter(mint_token(w, WriteClass.MATTER), [])
    w.step, w.frozen = Step.RESOLVE, False
    w.propositions[TERMS_ID] = Proposition(TERMS_ID, "HOLDS", *TERMS_CELL, WRIT_VALUE, 0)
    out = d._fold(w, mint_token(w, WriteClass.ACTS), Act("mk_writ", ISSUER, "create_record", payload={
        "record": WRIT_ID, "kind": "dispensation", "subject_matter": {"terms": TERMS_ID, "to": [CONSTRUER, AGREER], "at": None, "force": None}}))
    assert [e.kind for e in out] == ["record.created"], [e.kind for e in out]
    w.log.extend(out)
    for pid, value in ((CONSTRUER, OWN_VALUE), (AGREER, WRIT_VALUE)):
        p = w.persons[pid]
        p.ledger.append(Claim(f"c_writ_{pid}", pid, WRIT_ID, f"{RECORD_CONTENT['predicate']}:dispensation",
                              content_value(w.records[WRIT_ID].subject_matter), w.tick, "firsthand", 100, "own"))
        p.ledger.append(Claim(f"c_seam_{pid}", pid, *TERMS_CELL, value, w.tick, "seen", 80, "own"))
    w.persons[CONSTRUER].stance.append(DEFERENCE_ROW)
    return w, d


def _construe(actor, act_id="cn"):
    return Act(act_id, actor, "construe", payload={"subject": WRIT_ID})


def _readings(w):
    """WHAT EACH HOLDER TAKES THE TERMS TO BE: the value of the newest `HOLDS` Proposition on the terms' cell that he holds (a live `hold`) and that is not the terms
    themselves, else the writ's own value."""
    out = {}
    for pid in (CONSTRUER, AGREER):
        held = [w.propositions[t.object] for t in w.tenures if t.kind == "hold" and t.live and t.subject == pid and t.object in w.propositions]
        mine = [p for p in held if p.id != TERMS_ID and (p.mood, p.subject, p.predicate) == ("HOLDS", *TERMS_CELL)]
        out[pid] = max(mine, key=lambda p: p.when).value if mine else w.propositions[TERMS_ID].value
    return out


def _construe_draws(w, d, act):
    """The Events of one lap of `act` on the real roll and WITNESS, and the count of RNGs the lap derived (`loop/resolve.py`'s `draw_factory`): a contest's roll is one."""
    from unittest import mock

    from engine.season.harness.scenarios import step
    from engine.season.loop import resolve as R
    n = [0]
    real = R.draw_factory

    def spy(seed, tick):
        f = real(seed, tick)

        def g(*a):
            n[0] += 1
            return f(*a)
        return g
    with mock.patch.object(R, "draw_factory", spy):
        out = step(w, d, act)
    return [e.kind for e in out], n[0]


def _band_of(kinds):
    """The band a drawn `construe` reached, read off its Events (the row's band-keyed `emits:`)."""
    for band, mark in (("Overwhelming", "construal.credited"), ("Partial", "terms.distorted"), ("Failure", "construal.failed"), ("Success", "terms.construed")):
        if mark in kinds:
            return band
    return None


def test_construe_two_holders_two_readings():
    """Gate §2 (H-36's falsifier): at a planted Success the copyist holds his own reading of the writ's terms (a `HOLDS` Proposition on the terms' cell with his value)
    and the clerk the writ's, so the two holders of one writ hold different readings, and the writ's terms are unchanged; at a planted Partial the witnesses present hold
    `terms.distorted` of the reading; at a planted Failure no Proposition is minted (`construal.failed`); the clerk, who agrees with the terms, is refused
    `construal.impossible` with no draw. Over seeds 0-199 (amended from 0-9 at the build) at the shipped odds the copyist's real draw reaches all four bands. CONTROL: before any act both read the writ's
    value."""
    w, d = _writ_world()
    assert _readings(w) == {CONSTRUER: WRIT_VALUE, AGREER: WRIT_VALUE}, "control failed -- a holder held a reading before any act"
    assert _fold_at(w, d, _construe(CONSTRUER, "cn_s"), "Success") == ["terms.construed"]
    prop = w.propositions["prop:cn_s"]
    assert (prop.mood, prop.subject, prop.predicate, prop.value) == ("HOLDS", *TERMS_CELL, OWN_VALUE), prop
    assert _readings(w) == {CONSTRUER: OWN_VALUE, AGREER: WRIT_VALUE}, _readings(w)
    assert w.propositions[TERMS_ID].value == WRIT_VALUE and w.records[WRIT_ID].subject_matter["terms"] == TERMS_ID, "the writ changed"
    kinds, draws = _construe_draws(w, d, _construe(AGREER, "cn_agree"))
    assert kinds == ["construal.impossible"] and draws == 0, (kinds, draws)

    w, d = _writ_world()
    assert _fold_at(w, d, _construe(CONSTRUER, "cn_p"), "Partial") == ["terms.construed", "terms.distorted"]
    assert "prop:cn_p" in w.propositions, "a Partial minted no reading"
    checked = 0
    for pid in (AGREER, BYSTANDER):
        assert any(c.subject == "prop:cn_p" and c.predicate == "terms.distorted" for c in w.persons[pid].ledger), f"{pid} witnessed no distortion of the reading"
        checked += 1
    assert checked == 2

    w, d = _writ_world()
    before = set(w.propositions)
    assert _fold_at(w, d, _construe(CONSTRUER, "cn_f"), "Failure") == ["construal.failed"]
    assert set(w.propositions) == before, "a planted Failure minted a Proposition"

    # the draw's obstacle: nobody stands opposite a writ (the stand-in), and the plain terms and the copyist's deference to the Duke weigh at their shipped steps
    # (OBS members 24, 25); at both steps 0 (the control) neither is listed and the obstacle is lower
    def obstacle(fx):
        w, _d = _writ_world(1, fx)
        inp = sigma.contest_input(w, [CONSTRUER], verb="construe", subject=WRIT_ID)
        ob, terms = _module().obstacle(inp)
        return inp.opposition, ob, dict(terms)
    cs, ds = DEFAULT_FIXTURES.get("clarity_step"), DEFAULT_FIXTURES.get("deference_step")
    assert cs > 0 and ds > 0, "a B25.16 dial ships at its control"
    opp, ob, terms = obstacle(DEFAULT_FIXTURES)
    assert opp is None and terms["clarity"] == cs and abs(terms["deference"] - ds * DEFERENCE_ROW[1] * DEFERENCE_ROW[2] / sigma.STANCE_MAX) < 1e-9, terms
    _o, ob0, terms0 = obstacle(DEFAULT_FIXTURES.sweep("clarity_step", 0.0).sweep("deference_step", 0.0))
    assert "clarity" not in terms0 and "deference" not in terms0 and ob0 < ob, (ob0, ob, terms0)

    bands = set()
    # GATE §2 AMENDED at the build (B25.16, measured): "over seeds 0-9 all four bands occur" cannot hold at ANY dial value: the copyist's real draw (pool 8, obstacle 4) deals
    # Overwhelming about one time in twenty (10 of 200 seeds at both dials 0) and seeds 0-9 never deal one, so the degeneracy it guards (a band that NEVER occurs) is read over 200 seeds.
    for seed in range(200):
        w, d = _writ_world(seed)
        kinds, draws = _construe_draws(w, d, _construe(CONSTRUER, "cn_draw"))
        assert draws >= 1 and _band_of(kinds) is not None, (seed, kinds, draws)
        bands.add(_band_of(kinds))
    assert bands == {"Overwhelming", "Success", "Partial", "Failure"}, sorted(bands)


def test_a_construer_who_agrees_forms_none():
    """The falsifier §2: a construer whose value equals the terms forms no reading -- the clerk's `construe` is refused `construal.impossible` before the draw (0 RNGs), the
    `reads_otherwise` read False on the Event, and no Proposition is minted. CONTROL: the copyist, on the same writ, reaches the draw."""
    w, d = _writ_world()
    before = set(w.propositions)
    kinds, draws = _construe_draws(w, d, _construe(AGREER, "cn_agree"))
    assert kinds == ["construal.impossible"] and draws == 0, (kinds, draws)
    refusal = next(e for e in w.log if e.kind == "construal.impossible")
    assert next(o.value for o in refusal.observed if o.predicate.split(":")[0] == "reads_otherwise") is False, refusal.observed
    assert set(w.propositions) == before, "an agreeing construer minted a reading"
    w, d = _writ_world()
    kinds, draws = _construe_draws(w, d, _construe(CONSTRUER, "cn_ctrl"))
    assert draws >= 1 and "construal.impossible" not in kinds, ("control failed -- the copyist, who reads it otherwise, was refused", kinds, draws)


# v12 B25.17 (IS-B2-SC-07 step 1): A CONSTRUAL IS CITABLE BESIDE THE TERMS. A hand-built sitting on `build_hearing`: the accuser holds a writ (a `dispensation` whose terms are a
# `HOLDS` Proposition) and reads its terms otherwise; his `construe`, folded through the real fold at a planted Success, mints his reading `prop:<act id>`; a citing `speak`
# then cites the writ (the terms, as the Record that carries them) and the reading together. The realm readings (the hash) are commit-body readings, never assertions here.

def _sitting_with_a_construal(seed: int = 0, row=None, own=OWN_VALUE, construed=True):
    """`(world, driver, construal id)`: the hearing world at the `case_file` arm, the accuser holding the writ and a claim on the terms' cell that is not the terms' value, his
    `construe` folded at a planted Success (`construed` False: not yet), and the accused's docket item heard under the arrangement row `row` (`None`: no row, the computed case).
    `own` is the value his claim on the terms' cell holds."""
    from engine.season.harness import governance_spine as G
    from engine.season.data.rosters import RECORD_CONTENT
    from engine.season.loop.witness import content_value
    from engine.season.state.carriers import Claim, Proposition, Record
    from engine.season.tests.test_sc_hearing_admission import hearing
    w, d, _case = hearing(seed, "case_file")
    w.propositions[TERMS_ID] = Proposition(TERMS_ID, "HOLDS", *TERMS_CELL, WRIT_VALUE, 0)
    w.records[WRIT_ID] = Record(WRIT_ID, G.HEARING_VENUE, "dispensation", subject_matter={"terms": TERMS_ID, "to": [G.ACCUSER], "at": None, "force": None})
    w.add_tenure(Tenure("t_hold_writ", G.ACCUSER, WRIT_ID, "hold", 0))
    w.add_tenure(Tenure("t_hold_terms", G.ACCUSER, TERMS_ID, "hold", 0))
    w.persons[G.ACCUSER].ledger += [
        Claim("c_writ", G.ACCUSER, WRIT_ID, f"{RECORD_CONTENT['predicate']}:dispensation", content_value(w.records[WRIT_ID].subject_matter), w.tick, "firsthand", 100, "own"),
        Claim("c_seam", G.ACCUSER, *TERMS_CELL, own, w.tick, "seen", 80, "own")]
    world_q.docketed(w, G.ACCUSED)[0][world_q.DOCKET_ARRANGEMENT] = row
    if construed:
        assert _fold_at(w, d, Act("cn_cite", G.ACCUSER, "construe", payload={"subject": WRIT_ID}), "Success") == ["terms.construed"], "the construal was not minted"
    return w, d, "prop:cn_cite"


def _cite_act(ids, key="sp_cite"):
    from engine.season.harness import governance_spine as G
    return Act(key, G.ACCUSER, "speak", payload={"subject": G.ACCUSED, "cites": tuple(ids), "cited": {}})


def test_a_construal_proposition_is_citable_beside_the_terms():
    """IS-B2-SC-07 step (1): a party holding a construal cites it, beside the writ that carries the terms, and the filing `speak` files both at its band -- `Success` files the
    reading as a `filed` stage of kind `construal` (the `matters` member `Proposition:construe` names) and the writ as a `record`, on the accuser's side. It is admitted under the
    arrangement rows that admit the terms (`record`) and refused under one that admits neither (`examination`: testimony and confession). FALSIFIER: the cited construal refused at
    filing while the terms are admitted (red at the parent for that reason). CONTROLS: a held Proposition that is no construal (the terms themselves) is refused as before; the
    clerk who reads the terms as the writ has them forms no construal (`construal.impossible`, B25.16's `reads_otherwise`) so has none to cite."""
    from engine.season.harness import governance_spine as G
    from engine.season.queries.inputs import is_filed
    from engine.season.seam.wrappers import sigma
    w, d, pid = _sitting_with_a_construal()
    assert world_q.filings(w, _cite_act((WRIT_ID,))).refused is None, "control failed -- the terms, as the writ that carries them, are not admitted"
    assert world_q.filings(w, _cite_act((TERMS_ID,))).refused is not None, "a Proposition that is no construal was admitted"
    f = world_q.filings(w, _cite_act((WRIT_ID, pid)))
    assert f.refused is None, "a cited construal was refused at filing while the terms were admitted"
    assert [i.kind for i in f.items] == ["record", "construal"] and [i.ref for i in f.items] == [WRIT_ID, pid], f.items
    case = world_q.case_file_of(w, world_q.docketed(w, G.ACCUSED)[0])
    before = len(w.records[case].stages)
    assert _fold_at(w, d, _cite_act((WRIT_ID, pid)), "Success")[0] not in _verbs_refusal(), "the filing speak was refused"
    filed = [st for st in w.records[case].stages[before:] if is_filed(st)]
    assert [st[4] for st in filed] == [WRIT_ID, pid] and {st[2] for st in filed} == {"for"}, filed
    kinds = {i.about: i.kind for i in sigma._exhibits_of(w, case)}
    assert kinds[WRIT_ID] == "record" and kinds[pid] == "construal", kinds
    for row, admitted in (("tribunal", True), ("examination", False)):         # beside each row that admits the terms: `record` and `construal` together
        w2, _d2, pid2 = _sitting_with_a_construal(row=row)
        assert (world_q.filings(w2, _cite_act((pid2,))).refused is None) is admitted, row
    w3, d3, _pid3 = _sitting_with_a_construal(own=WRIT_VALUE, construed=False)
    kinds3, draws3 = _construe_draws(w3, d3, Act("cn_none", G.ACCUSER, "construe", payload={"subject": WRIT_ID}))
    assert kinds3 == ["construal.impossible"] and draws3 == 0, "the control: a construal equal to the terms forms no act"


def _verbs_refusal():
    from engine.season.data import verbs as _verbs
    return _verbs.VERB_TABLE["speak"].emits_on_refusal


def test_a_probationers_oath_is_read_as_commanded_beside_a_full_oath():
    """B25.04's Partial `oblige` opens a live edge at half term whose Event kind is `duty.probation`; `commands` counts it, so `commanded_read` (the men a seat may order) reads it
    too -- one edge, one reader of it (CLAUDE.md §0.1 pt 1). CONTROL: a refused oath (`duty.refused`) names nobody commanded."""
    from engine.season.queries.person_q import DUTY_OATHS, DUTY_PROBATION, DUTY_TAKEN, commanded_read
    from engine.season.state.carriers import Claim
    assert DUTY_OATHS == (DUTY_TAKEN, DUTY_PROBATION) and DUTY_TAKEN != DUTY_PROBATION
    w = P.tiny_world()
    p = w.persons["p_high"]
    for i, kind in enumerate((DUTY_TAKEN, DUTY_PROBATION, "duty.refused")):
        p.ledger.append(Claim(f"oa{i}", p.id, ("p_mid", "p_low", "p_other")[i], kind, True, 0, "firsthand", 100, "own"))
    assert commanded_read(p) == frozenset({"p_mid", "p_low"}), commanded_read(p)


def test_a_hearer_who_told_the_speaker_what_he_now_says_does_not_dissent():
    """`_dissenters_of` reads the contrary against WHAT THE ACT SAYS (`Act.payload["said"]`), not against any other claim the speaker holds on the cell: the speaker holds his own V1 and
    was told V2 by a hearer he knows. Saying V1, that hearer dissents (1); saying V2, the very value he told him, nobody does (0). CONTROL: with no `said` the old reading stands (1)."""
    from engine.season.state.carriers import Claim, Said
    w = P.tiny_world(DEFAULT_FIXTURES.sweep("telling_hearers", "known"))      # the arm that names whom he knows; `seen_since_move` (the shipped arm since B49) names those he saw after his last move
    w.tick = 2
    a, h = "p_low", "p_mid"
    p = w.persons[a]
    p.ledger.append(Claim("c_known", a, h, "seen", True, 1, "firsthand", 100, "own"))
    p.ledger.append(Claim("c_own", a, "Hh", "stores", 1, 1, "firsthand", 100, "own"))
    p.ledger.append(Claim("c_told", a, "Hh", "stores", 2, 2, "told", 100, "own", chain=(h,)))
    said = lambda v: Said("Hh", "stores", v, 100)
    assert sigma._dissenters_of(w, a, "Hh", "utter", said(1)) == 1
    assert sigma._dissenters_of(w, a, "Hh", "utter", said(2)) == 0
    assert sigma._dissenters_of(w, a, "Hh", "utter") == 1


def test_a_joiners_estimate_opposes_by_the_holder_his_ledger_names_as_the_dealt_roll_does():
    """B25.04's `oblige` on a seat is opposed by the live holder the joiner's ledger names (`_opposite_of`); the believer's estimate (`odds_of(believer=)`) read the seat as no person and
    composed the stand-in alone, so it disagreed with the roll dealt for the same act (.638 against .856 on this world before the edit). With the holder named in his ledger, the
    two both leave the stand-in's figure (the ordinary prior fills the holder's skill on both; the dealt roll also carries terms the believer is blind to, H-949). CONTROL: with no holder named the opposite is the seat itself, a stand-in on both."""
    from engine.season.state.carriers import Claim
    w = P.tiny_world()
    w.tick = 2
    SeasonDriver(w)
    p = w.persons["p_low"]
    act = Act("a_est", "p_low", "oblige", payload={"subject": "off_duke"})
    assert sigma._opposite_of(w, "p_low", "off_duke", "oblige") == "off_duke"
    stand_in = sigma.odds_of(w, act, believer=p)
    p.ledger.append(Claim("c_seat", "p_low", "off_duke", "tenure.opened", True, 1, "firsthand", 100, "own"))
    p.ledger.append(Claim("c_man", "p_low", "p_high", "tenure.opened", True, 1, "firsthand", 100, "own"))
    assert sigma._opposite_of(w, "p_low", "off_duke", "oblige") == "p_high"
    dealt, believed = sigma.odds_of(w, act), sigma.odds_of(w, act, believer=p)
    assert believed != stand_in and dealt != stand_in, (dealt, believed, stand_in)      # the holder's opposition is read on both rolls (they need not agree: the believer reads no `rank_gap`, which B49's rank reads put on the dealt roll)


def test_the_estimate_opposes_by_the_holder_he_believes_not_the_one_who_holds():
    """AX-2: a believer's estimate reads his ledger, not the world's tenures. His ledger names `p_high` as the seat's holder; the seat's live hold is `p_high`'s (the dealt roll opposes by
    him). Close the hold in the world and leave the ledger alone: the dealt roll falls back to the stand-in while his estimate still opposes by the man he believes holds it."""
    from engine.season.state.carriers import Claim
    w = P.tiny_world()
    w.tick = 2
    SeasonDriver(w)
    p = w.persons["p_low"]
    p.ledger.append(Claim("c_seat", "p_low", "off_duke", "tenure.opened", True, 1, "firsthand", 100, "own"))
    p.ledger.append(Claim("c_man", "p_low", "p_high", "tenure.opened", True, 1, "firsthand", 100, "own"))
    assert sigma._opposite_of(w, "p_low", "off_duke", "oblige") == "p_high"
    for t in w.persons["p_high"].tenures:
        if t.kind == "hold" and t.object == "off_duke":
            t.until = w.tick
    assert sigma._opposite_of(w, "p_low", "off_duke", "oblige") == "off_duke", "the dealt roll still found a live holder"
    assert sigma._opposite_of(w, "p_low", "off_duke", "oblige", believed=True) == "p_high", "his estimate read the world's tenures, not his ledger"


def test_an_utterance_cites_the_claims_that_hold_what_it_says():
    """H-947 (B25 close): the `utter` the chooser forms cites the claims of his OWN ledger that hold the cell it says (`c_seam`), and the Proposition the fold mints stores them as its
    `support` (`_held_cites` checks he holds each). CONTROL: a second claim of his on the same subject holding ANOTHER value is not cited."""
    from engine.season.state.carriers import Claim
    w, d = _speaker_world()
    w.persons[SPEAKER].ledger.append(Claim("c_other", SPEAKER, TOPIC, SAID[0], SAID[1] + 1, 0, "seen", 40, "own"))
    cands = _utters(w)
    said_here = [c for c in cands if tuple(c.operands["said"][:3]) == (TOPIC, *SAID)]
    assert said_here and all(c.operands.get("cites") == ("c_seam",) for c in said_here), [c.operands for c in cands]
    a = _act(w)
    assert a.payload["cites"] == ("c_seam",), a.payload
    _fold_at(w, d, a, "Partial")
    assert f"prop:{a.id}" in w.propositions, "the cited utterance mints"
    from engine.season.data.fixtures import UTTER_CONTENT_OFF
    w, d = _speaker_world()
    w.fixtures = w.fixtures.sweep("utter_content", UTTER_CONTENT_OFF)
    assert all("cites" not in c.operands for c in _utters(w)), "the control arm cites: its act ids are no longer the parent's"


def test_a_word_said_before_nobody_is_not_believed():
    """S-R04.c3.03 (H-954 (1)): the copyist utters at Success with the clerk standing by -- `proposition.believed` fires (the room took the word) -- and the same utterance with everyone else moved elsewhere,
    nobody in the room, mints the Proposition and says `proposition.uttered` alone, at the bands that would believe it. CONTROL: the Partial and the Failure bands are unchanged in both rooms."""
    checked = 0
    for band, believed in (("Success", True), ("Overwhelming", True), ("Partial", False)):
        w, d = _speaker_world()
        assert [k for k in _fold_at(w, d, _act(w), band)] == (["proposition.uttered", "proposition.believed"] if believed else ["proposition.uttered"]), band
        w, d = _speaker_world()
        a = _act(w)
        for t in w.tenures:
            if t.kind == "contain" and t.subject != SPEAKER:
                t.object = "D"                      # everyone leaves the speaker's rung: nobody stands where he does
        w.discard_caches()
        assert world_q.place_of(w, HEARER) != world_q.place_of(w, SPEAKER) and not [p for p in w.persons if p != SPEAKER and world_q.place_of(w, p) == world_q.place_of(w, SPEAKER)], "fixture: the room is not empty"
        assert _fold_at(w, d, a, band) == ["proposition.uttered"], band
        assert f"prop:{a.id}" in w.propositions
        checked += 1
    assert checked == 3
