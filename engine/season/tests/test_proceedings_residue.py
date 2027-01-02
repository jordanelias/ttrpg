"""B27.01 -- A FAILED DETERMINATION IS COUNTED ON THE CASE FILE AND DISMISSES; ONE ASKING PER SITTING; NOTHING RE-OPENED WITHOUT SOMETHING NEW (ACQ edits 0-4, `U5c_SC_proceedings_residue` §4).

Each test is asked of a HAND-BUILT world (`probes.tiny_world`, the `test_u7_remit.py` fixture: the Duke `p_high` sits on `off_duke`, `p_mid` is the party) through the real effect, the real fold and the real typed
cell. A Failure margin is PLANTED where a test needs a count (the effect handed a resolution at `Failure`, as the fold hands it), and DRAWN (a sweep over act ids, the world rebuilt each time) where the
Event itself is the observation (`test_u7_remit.py` section 10). Nothing here asserts anything about the seed-0 realm: the before tree reads `matter.undetermined` 0 at seeds 0 and 1 at two seasons
(`reading @6a0af85`, `PYTHONHASHSEED=0`), so no realm arm of this item is reachable and the claim is the planted tests'.
"""

from __future__ import annotations

import copy
import dataclasses
from types import SimpleNamespace

import pytest
from engine.substrate.descriptors import PURSUITS


from ._gov_fixtures import sees_whom_they_know
from ..data import arrangements as A
from ..data import verbs as V
from ..data.matrix import WriteClass
from ..data.requires import binding_from_act, evaluate
from ..data.verbs import VERB_TABLE
from ..decision import assemble, choose as CH, opening_set
from ..loop import effects_information as EI
from ..loop.driver import mint_token, resolvable_verbs
from ..queries import person_q, world_q
from ..queries.inputs import is_dismissed, is_failed
from ..queries.world_q import WorldReader
from ..seam.wrappers import pool, sigma
from ..state.carriers import Act, Claim, Office, Question, Record, View, is_clock_stage
from ..state.ids import draw_factory
from .test_in10_record_operands import _resolve
from .test_in12_step9 import ARGUER, HEARER, _argue, _argue_world, _kinds as _argue_kinds
from .test_cr36_nomination import NOMINEE, PETITION, ROW as MOTION_ROW, _court, _determine as _motion
from .test_u7_remit import DUKE, JUDGE, PARTY, SEAT, _determine, _judge_with, _row_disposing, _fold, _kinds, _open, _ready, _wronged, _world as _world_ready          # noqa: F401  (the fixture and its acts)

pytestmark = [pytest.mark.flat_fold, pytest.mark.notice_off]

NEW = f"c_knows_{PARTY}"        # a claim the Duke holds in his own ledger (`test_u7_remit._world`), so a held item a re-opening may carry


def _failure(w, key, degree="Failure"):
    """`determine`'s effect handed a planted resolution at `degree` and applied, as the fold applies the Change it returns; the Change is returned for its receipt."""
    ch = EI._eff_determine(w, _determine(key), SimpleNamespace(degree=degree, result={}))
    ch.apply()
    return ch


def _file(w):
    return world_q.case_file_for(w, PARTY)


def _verdict(w, act):
    return evaluate(VERB_TABLE[act.verb].requires_typed, WorldReader(w, DUKE), binding_from_act(act))


def _at(monkeypatch, ballots):
    monkeypatch.setitem(A.ARRANGEMENTS, "arbitration", {**A.ARRANGEMENTS["arbitration"], "ballots": ballots})


def test_ballots_count_failures_to_dismissal(monkeypatch):
    """At the shipped `ballots` 1 a planted `Failure` leaves no docket item naming the party and one `dismissed` stage (and one `failed`); at 3, two planted failures leave the item and two `failed`
    stages, and the third dismisses. No Tenure opens at any of them, and each receipt names the case file and earns the kind its band declares for it. CONTROL: a planted `Success` on the same world
    still opens the disposal and earns `matter.determined`, writing no failed stage (the branch must not swallow the binding bands)."""
    undetermined, dismissed, _voided = VERB_TABLE["determine"].emits_at("Failure")
    w, d = _ready("determine", **JUDGE)
    tenures, case = len(w.tenures), _file(w)
    ch = _failure(w, "f1")
    assert world_q.docketed(w, PARTY) == [] and len(w.tenures) == tenures
    assert [st[1] for st in w.records[case].stages if is_failed(st) or is_dismissed(st)] == ["failed", "dismissed"]
    assert [(s.id, s.earns) for s in ch.subjects] == [(case, dismissed)]
    assert not any(is_clock_stage(st) for st in w.records[case].stages if is_failed(st) or is_dismissed(st))       # four cells: MATTER ripens none

    _at(monkeypatch, 3)
    w, d = _ready("determine", **JUDGE)
    case, checked = _file(w), 0
    for n in (1, 2):
        ch = _failure(w, f"f{n}")
        assert len(world_q.docketed(w, PARTY)) == 1, n                       # the matter survives a failure it has ballots to spare for
        stages = w.records[case].stages
        assert (sum(map(is_failed, stages)), sum(map(is_dismissed, stages))) == (n, 0), stages
        assert [(s.id, s.earns) for s in ch.subjects] == [(case, undetermined)]
        checked += 1
    ch = _failure(w, "f3")
    stages = w.records[case].stages
    assert (sum(map(is_failed, stages)), sum(map(is_dismissed, stages))) == (3, 1) and world_q.docketed(w, PARTY) == []
    assert [(s.id, s.earns) for s in ch.subjects] == [(case, dismissed)] and len(w.tenures) == tenures
    assert checked == 2

    w, d = _ready("determine", **JUDGE)                                      # the control: Success opens the disposal and writes no failure
    case = _file(w)
    ch = _failure(w, "s1", "Success")
    assert any(t.kind == "oblige" and t.subject == PARTY and t.live for t in w.tenures) and world_q.docketed(w, PARTY) == []
    assert not any(is_failed(st) or is_dismissed(st) for st in w.records[case].stages)
    assert "matter.determined" in {s.earns for s in ch.subjects}


def test_a_party_is_bound_at_most_once_per_sitting(monkeypatch):
    """`k` determinations in one fold bind the party at most once per sitting. At `ballots` 3 a bench that has failed the matter this tick is refused on `sitting` when asked again (`determine.refused`);
    the same act on a world with no failure this tick is not refused on it; and on a LATER tick (a later sitting) the bench may be asked again. The refusal is the cell's own conjunct, read off its verdict."""
    _at(monkeypatch, 3)
    w, d = _ready("determine", **JUDGE)
    again = _determine("again")
    assert _verdict(w, again).value is True
    assert "determine.refused" not in _kinds(_fold(w, d, _determine("first")))
    w, d = _ready("determine", **JUDGE)
    _failure(w, "f1")
    v = _verdict(w, again)
    assert v.value is False and v.failed == "sitting", v
    assert _kinds(_fold(w, d, again)) == ["determine.refused"]
    w.tick += 1
    assert _verdict(w, again).value is True                                  # a later sitting: asked again


def test_a_matter_is_not_reopened_without_something_new():
    """After a dismissal, `open_case` on the same party is refused on `fresh`, and the same act carrying one new held item in `new_items` is admitted onto a NEW case file. Each way of bringing nothing new
    is refused: the key absent, malformed (a string, empty), an item the actor does not hold, and an item the matter's earlier file already carries as `filed`. CONTROL: the admitted act's file is not the
    dismissed one, and its own count starts at nothing."""
    w, d = _ready("determine", **JUDGE)
    old = _file(w)
    _failure(w, "f1")
    assert world_q.docketed(w, PARTY) == []
    v = _verdict(w, _open("bare"))
    assert v.value is False and v.failed == "fresh", v
    nothing_new = (None, "abc", (), ("c_not_held",), (NEW, 7))
    refused = 0
    for n, bad in enumerate(nothing_new):
        kw = {} if bad is None else {"new_items": bad}
        assert _kinds(_fold(w, d, _open(f"bad{n}", **kw))) == ["case.refused"], bad
        refused += 1
    assert refused == len(nothing_new)
    spent = world_q.cited_said(next(c for c in w.persons[DUKE].ledger if c.id == NEW))
    kept = list(w.records[old].stages)
    w.records[old].stages = [*kept, (0, "filed", "plaintiff", "hearth", spent, 1.0, DUKE, "x1")]
    assert world_q.something_new(w, _open("spent", new_items=(NEW,))) is False       # already put to the bench on the dismissed file
    assert _kinds(_fold(w, d, _open("spent", new_items=(NEW,)))) == ["case.refused"]
    w.records[old].stages = kept
    assert _kinds(_fold(w, d, _open("good", new_items=(NEW,)))) == ["case.opened"]
    new = _file(w)
    assert new != old and not any(is_failed(st) or is_dismissed(st) for st in w.records[new].stages)


def test_a_lapsed_matter_is_not_reopened_without_something_new_until_the_window_passes():
    """A docket item held past `docket_lapse` seasons lapses at MATTER, and `open_case` on the party is refused on `fresh` for `docket_lapse` seasons after the lapse, admitted when it carries something new,
    and admitted bare once the window has passed. CONTROL: before the lapse the same act is refused on `docketed` (the matter is still before the room), not on `fresh`."""
    w, d = _ready("determine", **JUDGE)
    lapse = w.fixtures.get("docket_lapse")
    assert _kinds(_fold(w, d, _open("early"))) == ["case.refused"] and _verdict(w, _open("early")).failed is None
    w.tick = lapse + 1
    d.matter(mint_token(w, WriteClass.MATTER), [])                           # MATTER logs its own Events
    assert world_q.docketed(w, PARTY) == [] and [e.kind for e in w.log].count("matter.lapsed") == 1
    assert _verdict(w, _open("bare")).failed == "fresh"
    assert _kinds(_fold(w, d, _open("good", new_items=(NEW,)))) == ["case.opened"]
    w.tick += lapse + 1                                                      # past the window the lapse bars no more
    assert _verdict(w, _open("later")).failed != "fresh"


def test_the_lapse_pass_writes_no_record_stage():
    """A planted lapse leaves the case file's stages exactly as they were (`(Record, stages)` is a RES cell: a MATTER append would be refused), and `reopening_barred` reads the lapse (the one reader of `fresh`). CONTROL: the matter is not barred before the lapse, and a person no lapse cites is not barred after it."""
    w, d = _ready("determine", **JUDGE)
    case = _file(w)
    item, = world_q.docketed(w, PARTY)
    stages = list(w.records[case].stages)
    assert not world_q.reopening_barred(w, PARTY)
    w.tick = w.fixtures.get("docket_lapse") + 1
    d.matter(mint_token(w, WriteClass.MATTER), [])                           # MATTER logs its own Events
    assert [e for e in w.log if e.kind == "matter.lapsed"], "fixture: the item did not lapse"
    assert w.records[case].stages == stages
    assert world_q.reopening_barred(w, PARTY) and not world_q.reopening_barred(w, "no_such_matter")


def test_no_case_is_opened_on_its_actor():
    """B27.09 (PRES §5 item 1): nobody opens a case on himself. PLANTED, not a realm arm (the realm arm, `build_realm(1)` at two seasons, asserted `selfs == []` over a realm that opens no case at all, with no
    floor, and cost 31 s): a judge whose only referent is himself is formed no `open_case` (the person-side self decline; `opening_set`), and the same judge on another person is (the control), and the fold refuses
    the hand-built self act (`case.refused`, opening nothing)."""
    w, d = _world_ready()
    duke = w.persons[DUKE]
    _wronged(w, DUKE, PARTY)                                       # v17 OFFER/2: and on a man only where he holds a wrong of him
    formed = {}
    for matter in (DUKE, PARTY):
        q = Question("q_self", "claim_landed", (matter,), matter, classes=((matter, VERB_TABLE["open_case"].referent_class),))
        formed[matter] = [c for c in opening_set(duke, View(DUKE, [], w.fixtures.get("view_k"), q), q, w.fixtures) if c.verb == "open_case"]
    assert formed[DUKE] == [] and [c.subject for c in formed[PARTY]] == [PARTY], formed
    before = len(w.docket)
    assert _kinds(_fold(w, d, _open("self", subject=DUKE))) == ["case.refused"] and len(w.docket) == before
    assert _kinds(_fold(w, d, _open("other"))) == ["case.opened"]


def test_no_argument_refused_at_degree_success():
    """B27.10 (PRES §7), ED-FA-0181: an argument that reached a band and changed nobody's cares is won or lost all the same, and not `argument.refused`. PLANTED, not a realm arm: the hearer stands exactly where
    the arguer does (the same pursuits), so the write declines at every band that writes -- a won argument has nobody to move (Success, Overwhelming) and a lost one has nobody to back toward (Failure) -- over 40
    act ids on fresh `_argue_world`s through the real fold and social contest seam. Every band the draw reaches is read: Success/Overwhelming leave `argument.won` alone at that degree, Failure `argument.lost`, Partial `argument.held`,
    and no Event is `argument.refused` at any degree; the seed-0 realm reads 0 refused at Success before this item, so a realm arm could not observe the failure (§0.1 pt 2). `checked` counts those seen."""
    checked, bands = 0, set()
    for i in range(40):
        w, d, pid, _ = _argue_world()
        w.persons[HEARER].pursuits = dict(w.persons[ARGUER].pursuits)
        out = _resolve(w, d, _argue(pid, f"mt_{i}"))
        kinds, band = _argue_kinds(out), {e.degree for e in out}
        assert len(band) == 1, [(e.kind, e.degree) for e in out]
        band = band.pop()
        assert "argument.refused" not in kinds, (band, kinds)
        assert kinds == {"Partial": ["argument.held"], "Failure": ["argument.lost"]}.get(band, ["argument.won"]), (band, kinds)
        bands.add(band)
        checked += band != "Partial"
    assert checked >= 5 and bands & {"Success", "Overwhelming"} and "Failure" in bands, (checked, bands)


def _served(seat_named: bool, disposes_to, monkeypatch):
    """A planted world where `PARTY` is docketed under an `arbitration` copy carrying `disposes_to` (`None`: the key absent) with a petition whose `terms` name the Office `off_named`
    (`seat_named`) or the party (no seat), then determined by the Duke's seat in the real fold. Returns the world and the Event kinds."""
    monkeypatch.setitem(A.ARRANGEMENTS, "served", {**A.ARRANGEMENTS["arbitration"], "id": "served", "disposes_to": disposes_to})
    w, d = _world_ready(**JUDGE)
    w.offices["off_named"] = Office("off_named", "Reeve", "S", [], faction="Valorsmark")
    w.records["pet"] = Record("pet", "Hh", "petition", subject_matter={"terms": "off_named" if seat_named else PARTY, "to": DUKE, "from": "Hh"})
    assert _kinds(_fold(w, d, _open("oc", arrangement="served", petition="pet"))) == ["case.opened"]
    out = _fold(w, d, _determine("dt"))
    return w, out


def test_a_petition_naming_a_seat_disposes_to_that_seat(monkeypatch):
    """B27.11 (PRES §8 part 1, SC_C item 4): a row `disposes_to: petition` whose determined case came from a petition naming a seat leaves an `oblige` whose object is THAT seat, not the seat exercised.
    CONTROLS (each one clause away, the same world and act ids): the row without the key, and the row with the key whose petition names no seat, open the `oblige` on the seat exercised; a `detain` row
    under the key keeps the bench's seat (custody is the court's to end). The realm hash is not read here: no seeded row carries the key."""
    w, out = _served(True, "petition", monkeypatch)
    assert _kinds(out) == ["matter.determined"] and out[0].degree in ("Overwhelming", "Success"), [(e.kind, e.degree) for e in out]
    assert [t.object for t in w.tenures if t.kind == "oblige" and t.subject == PARTY] == ["off_named"]

    for named, key in ((True, None), (False, "petition")):
        w, out = _served(named, key, monkeypatch)
        assert _kinds(out) == ["matter.determined"], (named, key, _kinds(out))
        assert [t.object for t in w.tenures if t.kind == "oblige" and t.subject == PARTY] == [SEAT], (named, key)

    kept = _row_disposing("detain")
    monkeypatch.setitem(A.ARRANGEMENTS, "served_detain", {**A.ARRANGEMENTS[kept], "id": "served_detain", "disposes_to": "petition"})
    w, d = _world_ready(**JUDGE)
    w.offices["off_named"] = Office("off_named", "Reeve", "S", [], faction="Valorsmark")
    w.records["pet"] = Record("pet", "Hh", "petition", subject_matter={"terms": "off_named", "to": DUKE, "from": "Hh"})
    assert _kinds(_fold(w, d, _open("oc", arrangement="served_detain", petition="pet"))) == ["case.opened"]
    _judge_with(w)                                                        # v19 SENTENCE: custody is on a man the judge is with
    out = _fold(w, d, _determine("dt"))
    assert _kinds(out) == ["matter.determined"], _kinds(out)
    assert [t.object for t in w.tenures if t.kind == "detain" and t.subject == PARTY] == [SEAT]


# --- B27.21: P-4 and V-4, each read on the base before anything was built -------------------------------------------------------------------

def test_a_carried_and_vetoed_motion_persists_as_a_citable_record():
    """B27.21 P-4 (EXIT: "a carried-and-vetoed motion persists as a citable record"). The motion is `test_cr36_nomination._court`'s petition `pet_clerk`, docketed under `parliamentary_debate`; its
    determination is handed the `Failure` the item says a veto folds at, and applied as the fold applies it. THE TREE HAS NO VETO to plant: `sigma.py`'s `declared` close is the quorum-th best seat's
    margin with 'no veto' (`test_sc_proceeding_host.py::test_declared_reads_the_quorum_th_best_seat_and_sets_no_veto`), so the item's "votes carry and the result is vetoed" is read as its stated
    fold, the band. After it: the matter is off the docket, the motion's own Record carries the `failed` stage (B27.01), no `resolution` was minted (the motion did not carry), and a later `speak` by the
    Record's holder that cites it is not refused and files it as a `record` item. CONTROLS: before the determination the Record carries no `failed` stage and the matter is docketed under the row; a
    speaker who holds no such Record citing the same id is refused (the cite check can fail)."""
    w, d = _court(**JUDGE)
    assert [i[world_q.DOCKET_ARRANGEMENT] for i in world_q.docketed(w, NOMINEE)] == [MOTION_ROW] and not any(is_failed(st) for st in w.records[PETITION].stages)
    cite = Act(id="sp_later", actor=NOMINEE, verb="speak", payload={"subject": NOMINEE, world_q.CITES_KEY: [PETITION]})
    stranger = Act(id="sp_other", actor="p_king", verb="speak", payload={"subject": NOMINEE, world_q.CITES_KEY: [PETITION]})
    assert world_q.filings(w, stranger).refused is not None, "control: a speaker holding no such Record is refused"

    ch = EI._eff_determine(w, _motion("vetoed"), SimpleNamespace(degree="Failure", result={}))
    ch.apply()
    assert world_q.docketed(w, NOMINEE) == []
    assert any(is_failed(st) for st in w.records[PETITION].stages), w.records[PETITION].stages
    assert not [r for r in w.records.values() if r.kind == "resolution"]
    filed = world_q.filings(w, cite)
    assert filed.refused is None and [(i.ref, i.kind) for i in filed.items] == [(PETITION, "record")], filed


def _twins(skill):
    """`_argue_world`'s arguer and a deep copy of him under another id, the pair identical in every number (pursuits set to one vector on both, the arguer's ledger carrying the hearer as a known
    person so `argue` forms: `telling_hearers` `known`), the twin alone holding `skill` in the `argue` skill when it is not `None`. Returns the world and the proposition."""
    w, _d, pid, _ = _argue_world()
    sees_whom_they_know(w)
    a = w.persons[ARGUER]
    a.pursuits = {n: 1.0 for n in PURSUITS}                  # roster-exempt: TEST FIXTURE pursuits, one vector, so only the skill score can part the pair
    a.ledger.append(Claim(f"c_k_{HEARER}", a.id, HEARER, "exists:Person", 1, 0, "firsthand", 100, "own"))
    twin = copy.deepcopy(a)
    twin.id = twin.name = "p_twin"
    twin.ledger = [dataclasses.replace(c, holder=twin.id) for c in a.ledger]
    if skill is not None:
        twin.capability = {"argue": skill}
    w.persons[twin.id] = twin
    return w, pid


def _argue_share(w, pid, who, seeds=200):
    """`(deliberations in which `argue` was formed, those in which it heads the sampled order)` for `who` over `seeds` seeds of the real ranker (`make_ranker`: the formed set from `opening_set`, his
    believed odds from `sigma.believed_odds_query`, the draw `draw_factory(seed, tick)`), on one question about the proposition."""
    p = w.persons[who]
    q = Question(f"q:argue:{pid}", "claim_landed", (pid,), None, ((pid, VERB_TABLE["argue"].referent_class),))
    formed = headed = 0
    for seed in range(seeds):
        v = assemble(p, q, w.fixtures.get("view_k"))
        v.odds = sigma.believed_odds_query(w, p)
        order = CH.make_ranker(w.fixtures, resolvable_verbs(), draw_factory(seed, lambda: w.tick))(p, v)
        formed += any(c.verb == "argue" for c in order) and len(order) > 1
        headed += order[0].verb == "argue"
    return formed, headed


@pytest.mark.xfail(strict=True, raises=AssertionError, reason="BLOCKED (CHAR: the chooser does not price a skill score)")
def test_two_persons_differing_only_in_a_skill_score_choose_differently(monkeypatch):
    """B27.21 V-4 (EXIT: "two persons differing only in an acquired technique choose differently in one situation"). The situation: the planted arguer's real formed set on one proposition, `argue` among
    others, the shipped table carrying no `argue` alignment cell (`test_cr17_odds_weighting`'s seam), so one is planted at 0.5 on `grandiose_humble`: at 0.1 to 0.3 `argue` heads no order, at 1.0 every
    order, at 0.5 about one in five [ASSUMPTION: the cell's value -- basis: the first value at which the share is interior, so a difference in either direction can show]. Over 200 seeds the share of
    deliberations `argue` heads is read for the two persons, equal in every number but one holding the skill at 8 (the other the untrained score), and must part by more than three standard errors of
    the difference. CONTROL, asserted first: the same pair with equal skill scores parts by no more than that spread, and `argue` was formed in all 200 deliberations of each (`checked`)."""
    table = {ax: dict(row) for ax, row in V.ALIGNMENT.items()}
    table.setdefault("grandiose_humble", {})["argue"] = 0.5
    monkeypatch.setattr(V, "ALIGNMENT", table)

    def spread(a, b, n=200):
        p = (a + b) / (2 * n)
        return 3 * (2 * p * (1 - p) / n) ** 0.5 * n + 1          # three standard errors of the difference, in counts, and one for the count's grain

    w, pid = _twins(None)
    (fa, ha), (fb, hb) = _argue_share(w, pid, ARGUER), _argue_share(w, pid, "p_twin")
    checked = min(fa, fb)
    assert checked >= 200 and 0 < ha < 200 and 0 < hb < 200, (fa, fb, ha, hb)
    assert abs(ha - hb) <= spread(ha, hb), f"control: equal skill scores part by {abs(ha - hb)} of 200 (spread {spread(ha, hb):.1f})"

    w, pid = _twins(8)
    assert pool.score(w, w.persons["p_twin"], "argue") != pool.score(w, w.persons[ARGUER], "argue"), "the pair's skill scores do not differ"
    (fa, ha), (fb, hb) = _argue_share(w, pid, ARGUER), _argue_share(w, pid, "p_twin")
    checked = min(fa, fb)
    assert checked >= 200, (fa, fb)
    assert abs(ha - hb) > spread(ha, hb), f"skill scores 2 and 8 part the share by {abs(ha - hb)} of 200 (spread {spread(ha, hb):.1f}): the chooser reads no skill score"


# --- B27.30: A MAN WHO HOLDS A CRIME OF ANOTHER IS OFFERED THE CASE AGAINST HIM -------------------------------------------------------------------------------------------------

_CJ_DUKE, _CJ_KING, _CJ_WATCH, _CJ_CLERK, _CJ_COPYIST = "p_high", "p_king", "p_other", "p_mid", "p_low"


def _justice_world(crime):
    """C-JUSTICE `walk.py` W3's world, hand-built: `probes.tiny_world`'s Duke (`off_duke`: `determine`), a King's seat and a Watch seat, the Crown's faction Proposition, every person given the same pursuits so deed-judging can
    act. The clerk forges a sheet on the Crown at hearth Hh (`crime=True`) or makes an honest record (`crime=False`), the Duke having moved to Hh first, so he is a firsthand witness and a judge; the premise acts are
    folded with the task draw off (`flat_fold_fixtures`)."""
    from ..data.fixtures import DEFAULT_FIXTURES
    from ..data.matrix import WriteClass
    from ..harness import probes
    from ..harness.flat_fold import flat_fold_fixtures
    from ..harness.scenarios import FAC, hear, step, walk
    from ..loop.driver import SeasonDriver
    from ..state.carriers import Proposition, Tenure
    w = probes.tiny_world(DEFAULT_FIXTURES)
    w.offices["off_watch"] = Office("off_watch", "Watch", "S", ["dispatch"], faction="Valorsmark")
    w.add_tenure(Tenure("t_watch", _CJ_WATCH, "off_watch", "hold", since=0))
    w.offices["off_king"] = Office("off_king", "King", "R", ["issue", "determine", "dispatch", "confer", "convene"], faction="Valorsmark")
    w.add_tenure(Tenure("t_king", _CJ_KING, "off_king", "hold", since=0))
    for holder in (_CJ_KING, _CJ_DUKE, _CJ_WATCH):
        for i, who in enumerate((_CJ_DUKE, _CJ_CLERK, _CJ_KING, _CJ_WATCH, _CJ_COPYIST)):
            if who != holder:
                w.persons[holder].ledger.append(Claim(f"k_{holder}_{i}", holder, who, "exists:Person", 1, 0, "firsthand", 100, "own"))
    d = SeasonDriver(w)
    d.matter(mint_token(w, WriteClass.MATTER), [])
    w.propositions[FAC] = Proposition(FAC, "HOLDS", "Valorsmark", "is a faction of this world", True, 0)
    for p in w.persons.values():
        p.pursuits = {k: (1.0 if k == "justice" else 0.5) for k in PURSUITS}
    hear(w, _CJ_CLERK, FAC)
    played, w.fixtures = w.fixtures, flat_fold_fixtures(w.fixtures)
    try:
        assert [e.kind for e in walk(w, d, Act(id="dk_mv", actor=_CJ_DUKE, verb="move", payload={"to": "Hh"}))] == ["travel.moved"]
        from ..state.carriers import Record
        w.records["rec:crime_seed"] = Record("rec:crime_seed", "Hh", "faction_sheet", subject_matter={"proposition": FAC, "members": [], "holdings": [], "seats": [], "head": None}, stages=[])
        w.add_tenure(Tenure("t_hold_crime_seed", _CJ_CLERK, "rec:crime_seed", "hold", since=0))      # v12 B26.09: `forge` copies a paper he holds -- a sheet planted in the clerk's hand
        kinds = [e.kind for e in step(w, d, Act(id="crime", actor=_CJ_CLERK, verb="forge" if crime else "create_record",
                                                payload={"subject": "rec:crime_seed", "to": _CJ_CLERK} if crime else {"subject": FAC}))]
        assert kinds == (["record.forged"] if crime else ["record.created"]), kinds
    finally:
        w.fixtures = played
    w.tick += 1
    return w


def _case_offers(w, pid, verb="open_case"):
    """Every `verb` Candidate (`open_case` unless asked) the real formation path forms for `pid` (`questions_for` -> `opening_set`), as `(subject, question referents)`."""
    p = w.persons[pid]
    return [(c.subject, q.referents) for q in world_q.questions_for(w, p)
            for c in opening_set(p, assemble(p, q, w.fixtures.get("view_k")), q, w.fixtures) if c.verb == verb]


def test_a_witness_judge_is_offered_the_case_on_the_doer():
    """B27.30 (c_justice BS-1, link J3): a judge who holds a dispute with a man his question does not name is offered `open_case` on him. `walk.py` W3's world, the crime arm: the Duke witnessed the clerk's
    forgery, holds a dispute with him (`person_q.holds_dispute`), sits `determine`, and the formation path offered him no `open_case` on the clerk before the stamp (his question names the forged record, not the man).
    CONTROLS, each asserted with its count: the King, who holds nothing of the crime, is offered no case on the clerk, nor are the two witnesses who sit no seat; no case is offered on the judge himself, nor on a
    man he holds no dispute with. THE HONEST-RECORD ARM, no wrong in any ledger: the Duke holds no dispute with the clerk and is offered none of the stamp's cases, so the class adds no formation where no wrong is
    held. [The parent commit offered the Duke a case on the clerk there and the King one on the Duke (`reading @148e822`), each only because the question named him: the formations the class replaces, the item's
    declared mover.]"""
    w = _justice_world(True)
    duke_offers = _case_offers(w, _CJ_DUKE)
    assert [s for s, _ in duke_offers] == [_CJ_CLERK], f"the Duke is offered no case on the doer he holds a dispute with: {duke_offers}"
    checked = 0
    for pid in (_CJ_DUKE, _CJ_KING, _CJ_WATCH, _CJ_COPYIST):
        p = w.persons[pid]
        for subject, _referents in _case_offers(w, pid):
            checked += 1
            assert subject != pid, f"{pid} is offered a case on himself"
            assert person_q.holds_dispute(p, subject, w.fixtures.get("scar_weight_shift"), w.fixtures.get("sworn_bond"),
                                          w.fixtures.get("scar_hold"), w.fixtures.get("scar_primary_mass"), w.fixtures.get("kin_bond")), f"{pid} is offered a case on {subject}, whom he holds no dispute with"
    assert checked >= 1
    for pid in (_CJ_KING, _CJ_WATCH, _CJ_COPYIST):
        assert [s for s, _ in _case_offers(w, pid) if s == _CJ_CLERK] == [], pid     # no dispute, or no seat: no case on the clerk (the stamp widens nobody's seat)

    honest = _justice_world(False)
    assert world_q.accusables_held(honest, honest.persons[_CJ_DUKE]) == (), "fixture: the honest record left the Duke a dispute"
    offers = {pid: [s for s, _ in _case_offers(honest, pid)] for pid in (_CJ_DUKE, _CJ_KING, _CJ_WATCH, _CJ_COPYIST)}
    assert offers == {_CJ_DUKE: [], _CJ_KING: [], _CJ_WATCH: [], _CJ_COPYIST: []}, offers


# --- B27.31, HEAR/2: `determine` FORMS ONLY ON A MATTER BEFORE THE JUDGE -----------------------------------------------------------------------------------------------------------

def test_determine_forms_only_on_a_matter_the_judge_holds_docketed():
    """B27.31 (c_justice BS-2b, `walk.py` W3): `determine` is formed only on a man before the judge's bench at a fired sitting (the `Party` stamp; B27.31's own read of a docketing
    claim is deleted, HEAR/2). W3's world, the crime arm, nothing docketed: no seat-holder or witness is offered `determine` on anybody (before the read the Duke was offered it on the clerk, the King, the watch, the copyist and
    the forged record, each only because a question named them; CONTROL, so the loop observes formation: the Duke is still offered the case on the clerk). THEN THE DUKE OPENS THE CASE through the real fold (the
    docket names the clerk): the item is dateless, so B32.24's `Party` class offers `determine` to nobody (it offered the Duke the clerk before); the
    King is offered none."""
    from ..harness.flat_fold import flat_fold_fixtures
    from ..harness.scenarios import step
    from ..loop.driver import SeasonDriver
    w = _justice_world(True)
    people = (_CJ_DUKE, _CJ_KING, _CJ_WATCH, _CJ_CLERK, _CJ_COPYIST)
    assert [s for s, _ in _case_offers(w, _CJ_DUKE)] == [_CJ_CLERK], "fixture: the Duke is offered the case on the doer"
    assert w.docket == []
    undocketed = {pid: _case_offers(w, pid, "determine") for pid in people}
    assert undocketed == {pid: [] for pid in people}, f"`determine` formed with nothing docketed: {undocketed}"

    d, played = SeasonDriver(w), w.fixtures
    w.fixtures = flat_fold_fixtures(played)
    try:
        assert [e.kind for e in step(w, d, Act(id="oc", actor=_CJ_DUKE, verb="open_case", via="off_duke", payload={"subject": _CJ_CLERK}))] == ["case.opened"]
    finally:
        w.fixtures = played
    assert [i["matter"] for i in w.docket] == [_CJ_CLERK]
    # B32.24: `determine` forms only on a `Party` -- a person on the docket of a FIRED sitting before the asker's bench -- and the clerk's item is dateless (no sitting convened), so the docketing the Duke holds
    # a claim of no longer offers the determination (it did, on the `Matter` class, before B32.24); the sitting's own formation is `test_vb_b_sittings.py::test_b2_determine_forms_only_on_a_party`.
    assert world_q.docketed(w, _CJ_CLERK) and world_q.parties_before(w, w.persons[_CJ_DUKE]) == ()
    assert all(_case_offers(w, pid, "determine") == [] for pid in people), "a dateless item is no sitting: no determination is offered on it"
    held = {pid: [c.predicate for c in w.persons[pid].ledger if c.predicate in world_q.DOCKETING_KINDS] for pid in people}
    assert not held[_CJ_KING] and _case_offers(w, _CJ_KING, "determine") == [], held


# --- B27.33, B27.34, S-R04.c3.04: A CASE OPENED BY A WITNESS RESTS ON HIS CITES; THE RECORD LINKS THE VERDICT TO THE CRIME --------------------------------------------------------

def _open_on_clerk(w, key="oc"):
    """The Duke opens the case on the clerk through the real fold, task draw off as the premise acts were (`flat_fold_fixtures`)."""
    from ..harness.flat_fold import flat_fold_fixtures
    from ..harness.scenarios import step
    played, w.fixtures = w.fixtures, flat_fold_fixtures(w.fixtures)
    try:
        return step(w, __import__("engine.season.loop.driver", fromlist=["SeasonDriver"]).SeasonDriver(w),
                    Act(id=key, actor=_CJ_DUKE, verb="open_case", via="off_duke", payload={"subject": _CJ_CLERK}))
    finally:
        w.fixtures = played


def test_a_case_opened_by_a_witness_carries_his_cited_claims():
    """B27.33 (c_justice BS-6 (b), `walk2.py`'s world): the Duke witnessed the forgery and opens the case on the clerk: the case file holds `filed` stages, one for the forgery claim he holds, each citing a claim in
    HIS ledger and entered on the accused's matter by the one filer (`world_q.filings`). CONTROL: an opener who holds no cite of the accused (the honest record) files none. B27.04 (c3.04): the file records its accuser."""
    w = _justice_world(True)
    held = person_q.held_cites(w.persons[_CJ_DUKE].ledger, _CJ_CLERK)
    assert held, "fixture: the Duke holds no cite of the clerk"
    assert [e.kind for e in _open_on_clerk(w)] == ["case.opened"]
    case = world_q.case_file_for(w, _CJ_CLERK)
    filed = [st for st in w.records[case].stages if st[1] == "filed"]
    held_pairs = {(c.subject, c.predicate) for c in held}
    assert filed and len(filed) <= len(held)
    assert all((st[4].subject, st[4].predicate) in held_pairs and st[2] == "for" for st in filed), filed       # each cites a claim the opener holds, on the accuser's side
    assert w.records[case].subject_matter["accuser"] == _CJ_DUKE
    bare = _justice_world(True)           # CONTROL: the same world, the Duke's claims on the clerk struck but the acquaintance (no cite held)
    bare.persons[_CJ_DUKE].ledger[:] = [c for c in bare.persons[_CJ_DUKE].ledger if c.subject != _CJ_CLERK or c.predicate == "exists:Person"]
    assert not person_q.held_cites(bare.persons[_CJ_DUKE].ledger, _CJ_CLERK), "fixture: a cite is still held"
    assert [e.kind for e in _open_on_clerk(bare)] == ["case.opened"]
    case = world_q.case_file_for(bare, _CJ_CLERK)
    assert not [st for st in bare.records[case].stages if st[1] == "filed"]


def test_a_verdicts_chain_reaches_the_crime():
    """B27.34 (c_justice BS-9, `walk3.py` (e)): `case.opened`'s causes name the Events that occasioned the claims its file cites, so the chain from it reaches `record.forged`. CONTROL: a case opened on no filed claim
    cites its own act only."""
    w = _justice_world(True)
    out = _open_on_clerk(w)
    opened = next(e for e in out if e.kind == "case.opened")
    forged = next(e for e in w.log if e.kind == "record.forged")
    assert forged.id in opened.causes, opened.causes
    ch = EI._eff_determine(w, Act(id="dt", actor=_CJ_DUKE, verb="determine", via="off_duke", payload={"subject": _CJ_CLERK}), SimpleNamespace(**{"degree": "Success", "result": {}}))
    assert ch.causes == (opened.id,), ch.causes             # `matter.determined` cites the opening, whose causes reach the crime: the chain runs verdict -> case -> forgery
    bare = _justice_world(True)           # CONTROL: no cite held, so the case cites its own act only
    bare.persons[_CJ_DUKE].ledger[:] = [c for c in bare.persons[_CJ_DUKE].ledger if c.subject != _CJ_CLERK or c.predicate == "exists:Person"]
    opened = next(e for e in _open_on_clerk(bare) if e.kind == "case.opened")
    assert list(opened.causes) == ["oc"], opened.causes


# --- B27.32, S-R04.c3.02: A DOCKETED ACCUSED IS AN OCCASION FOR A WARRANT -------------------------------------------------------------------------------------------------------

def test_after_the_case_the_bench_is_offered_a_warrant_on_the_accused():
    """B27.32 (`walk3.py` (c)): once the Duke has opened the case on the clerk (the item docketed, his ledger holding its docketing), the real formation path offers him `warrant` naming the clerk, and no one else
    on that docket; with nothing docketed he is offered none. CONTROLS, each counted: the King, whose ledger holds no docketing, is offered none; nobody is offered a warrant on a man no live docket item names
    (the Duke himself, the watch, the copyist); and the clerk's own formation holds only his own warrants' subjects."""
    w = _justice_world(True)
    from ..state.carriers import Tenure
    w.persons[_CJ_DUKE].ledger.append(Claim("oath_watch", _CJ_DUKE, _CJ_WATCH, "duty.taken", True, 0, "firsthand", 100, "own"))      # a man sworn to his seat: the executor a writ is addressed to (`commanded_read`)
    w.add_tenure(Tenure("t_oath", _CJ_WATCH, "off_duke", "oblige", since=0))                                                         # and the oath itself, which the fold's `commands` reads
    # ARREST: a warrant goes to someone who can arrest, so the watch also sits a rostered seat that grants `dispatch`, and the Duke knows it
    w.offices["off_guard_captain"] = Office("off_guard_captain", "Captain", "S", ["dispatch"], faction="Valorsmark")
    w.add_tenure(Tenure("t_captain", _CJ_WATCH, "off_guard_captain", "hold", since=0))
    w.persons[_CJ_DUKE].ledger.append(Claim("held_captain", _CJ_DUKE, "off_guard_captain", "hold", _CJ_WATCH, 0, "firsthand", 100, "own"))
    people = (_CJ_DUKE, _CJ_KING, _CJ_WATCH, _CJ_COPYIST)
    assert {pid: _case_offers(w, pid, "warrant") for pid in people} == {pid: [] for pid in people}, "a warrant was offered with nothing docketed"
    assert [e.kind for e in _open_on_clerk(w)] == ["case.opened"]
    assert [i["matter"] for i in w.docket] == [_CJ_CLERK]
    checked = 0
    for pid in people + (_CJ_CLERK,):
        for subject, _referents in _case_offers(w, pid, "warrant"):
            checked += 1
            assert pid == _CJ_DUKE and subject == _CJ_CLERK, f"{pid} is offered a warrant on {subject}"
    assert checked >= 1, "the Duke was offered no warrant on the accused"
    assert world_q.accused_before(w, w.persons[_CJ_KING]) == ()
    # THE WARRANT THE OFFER FORMS, FOLDED: its `terms` is the accused, so `arrest`'s reader (`warrants_for`) finds it for the man it is addressed to; a man it names nobody in does not.
    from ..harness.flat_fold import flat_fold_fixtures
    from ..harness.scenarios import step
    from ..loop.driver import SeasonDriver
    played, w.fixtures = w.fixtures, flat_fold_fixtures(w.fixtures)
    try:
        kinds = [e.kind for e in step(w, SeasonDriver(w), Act(id="wr", actor=_CJ_DUKE, verb="warrant", via="off_duke", payload={"subject": _CJ_CLERK, "to": _CJ_WATCH}))]
    finally:
        w.fixtures = played
    assert kinds[0] in ("warrant.issued", "warrant.ignored"), kinds
    assert world_q.warrants_for(w, _CJ_WATCH, _CJ_CLERK) == ("rec:wr",) and world_q.warrants_for(w, _CJ_WATCH, _CJ_COPYIST) == ()
    # v17 NOTICE/2: AN ERRAND IS NO WARRANT. The same man named in the same place by an unmarked `dispensation` (an order) licenses nothing.
    assert w.records["rec:wr"].subject_matter.pop("warrant") is True
    assert world_q.warrants_for(w, _CJ_WATCH, _CJ_CLERK) == ()
