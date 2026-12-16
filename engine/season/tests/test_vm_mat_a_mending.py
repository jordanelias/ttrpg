"""B12c.04 -- THE FAMILY'S DRAW (`14_VERBS_MATERIAL_A` §2): the ladder is read by ONE reader, `effects_shared._scaled`, and `_fall` now reads it as `_rise` does.

WHAT IS ASKED, on `rosters.yaml: task_fraction` and a hand-built `Resolution` planted at a band:
  * at the CONTROL arm (`1 / 1 / 1 / 0`) a planted Success AND a planted Partial land the whole magnitude and a Failure none: `_scaled`, `_rise` and `_fall` reproduce today's;
  * with the shipped table (`1 / 1 / 0.5 / 0`) a planted Partial lands half of `full`, floored; `ceil=True` is the one keyword that rounds the half up, so a unit-sized
    `full` still moves one unit at a winning band (E-02's UNDECIDED, taken at its falsifier);
  * an act with no `Resolution` is the whole magnitude (the arm `off`), never a defect: the fold hands every flat act `res=None` and the hash rests on it.
"""

from __future__ import annotations

from fractions import Fraction

import pytest

from ..data import rosters
from ..loop.effects_economy import _fall, _rise
from ..loop.effects_shared import _scaled
from ..seam.contest import Resolution
from .test_in12_step9 import SITE, _world

WINNING = ("Overwhelming", "Success", "Partial")


def _control_arm(monkeypatch):
    """`task_fraction` at `1 / 1 / 1 / 0`: every winning band whole, Failure none."""
    for band in WINNING:
        monkeypatch.setitem(rosters.TASK_FRACTION, band, Fraction(1))
    monkeypatch.setitem(rosters.TASK_FRACTION, "Failure", Fraction(0))


def test_scaled_at_control_is_whole(monkeypatch):
    _control_arm(monkeypatch)
    w, _d = _world()
    site = w.sites[SITE]
    assert site.condition > 0
    whole_fall, whole_rise = _fall(w, site), _rise(w, site)
    assert whole_fall > 0
    checked = 0
    for band in WINNING:
        res = Resolution(band, {})
        assert _scaled(7, res) == 7 and _scaled(1, res) == 1, band
        assert _fall(w, site, res) == whole_fall and _rise(w, site, res) == whole_rise, band
        checked += 1
    assert checked == len(WINNING)
    assert _scaled(7, Resolution("Failure", {})) == 0 and _fall(w, site, Resolution("Failure", {})) == 0


def test_a_partial_moves_half_floored():
    partial, win, fail = Resolution("Partial", {}), Resolution("Success", {}), Resolution("Failure", {})
    assert [_scaled(n, partial) for n in (10, 11, 3)] == [5, 5, 1]
    assert [_scaled(n, win) for n in (10, 11, 3)] == [10, 11, 3] and _scaled(10, fail) == 0
    # the floor's falsifier: one unit of `full` at a winning band. The floor moves nothing at Partial (`train`'s one point, B07.02, keeps that);
    # `ceil=True` moves the one unit, and still moves nothing at Failure.
    assert _scaled(1, partial) == 0
    assert _scaled(1, partial, ceil=True) == 1 and _scaled(11, partial, ceil=True) == 6 and _scaled(1, win, ceil=True) == 1
    assert _scaled(1, fail, ceil=True) == 0 and _scaled(0, partial, ceil=True) == 0


def test_scaled_with_no_resolution_is_whole():
    # the plan's name for this test says "is a defect"; B07.02 landed `res=None` as the whole effect (the arm `off`), and the realm hash rests on it
    assert _scaled(7, None) == 7 and _scaled(1, None, ceil=True) == 1


def test_fall_reads_the_ladder_as_rise_does():
    w, _d = _world()
    site = w.sites[SITE]
    whole = _fall(w, site)
    assert whole > 1
    assert _fall(w, site, Resolution("Success", {})) == whole
    half = _fall(w, site, Resolution("Partial", {}))
    assert 0 < half < whole and half == whole // 2
    assert _fall(w, site, Resolution("Failure", {})) == 0


# ---------------------------------------------------------------------------------------------------------------------------------------------
# B12c.06 -- `tend` IS OFFERED TO A BELIEVER AND DRAWN (`14_VERBS_MATERIAL_A` §6, §8)
# ---------------------------------------------------------------------------------------------------------------------------------------------
# One wounded man (`p_mid`, at a quarter of the scale) and one tender (`p_low`, who believes him hurt), standing together: the tender's `questions_for` stamps the
# patient `Wounded`, `tend` forms on him, the act is drawn on `H(seed, tick, actor, "task:<act id>")` and the band lands its share of the headroom. The arm is
# the shipped one (`task_draw_arm` on).

from dataclasses import replace

from ..data.verbs import VERB_TABLE, WOUNDED_CLASS
from ..decision import assemble
from ..decision.options import opening_set
from ..loop import resolve as _resolve_mod
from ..queries import world_q
from ..data.matrix import WriteClass
from ..loop.driver import mint_token
from .test_cp_t03_08_tend_on_the_wounded import A as TENDER, B as PATIENT, _believe, _tends
from .test_in10_record_operands import _acts, _resolve


def _hurt_world(seed: int = 0):
    """`tiny_world` with the patient at a quarter of the scale and the tender holding the Observation of it (the newest `(patient, "body", v)` claim)."""
    w, d = _world()
    w.world_seed = seed
    scale = w.fixtures.get("condition_scale")
    w.persons[PATIENT].body = scale // 4
    _believe(w, TENDER, PATIENT, scale // 4)
    return w, d


def _tend_on_patient(w):
    cands = [c for c in _tends(w, TENDER) if c.subject == PATIENT]
    assert cands, "no computed tend formed on the patient the tender believes hurt"
    return _acts(w, TENDER, cands[:1])


def test_tend_is_offered_on_the_wounded_class_and_on_no_plain_person():
    assert VERB_TABLE["tend"].referent_class == WOUNDED_CLASS == "Wounded"
    w, _d = _hurt_world()
    p = w.persons[TENDER]
    q = world_q.questions_for(w, p)[0]
    assert (PATIENT, WOUNDED_CLASS) in q.classes, q.classes
    def forms(classes):         # the same question, the patient carried as `classes` says
        qq = replace(q, classes=classes)
        return [c for c in opening_set(p, assemble(p, qq, 12), qq, w.fixtures) if c.verb == "tend" and c.subject == PATIENT]
    assert forms(((PATIENT, WOUNDED_CLASS),)) and not forms(((PATIENT, "Person"),)), "tend forms on the Wounded stamp and on no plain Person"


def test_tend_spreads_over_seeds():
    """§8 `tend`: one wounded man, one tender, seeds 0 to 19: three or more distinct bodies after one act (a whole mending, a share of the headroom, a lost draw)."""
    bodies, kinds, checked = set(), set(), 0
    scale = None
    for seed in range(20):
        w, d = _hurt_world(seed)
        scale = w.fixtures.get("condition_scale")
        out = _resolve(w, d, *_tend_on_patient(w))
        kinds.update(e.kind for e in out)
        bodies.add(w.persons[PATIENT].body)
        checked += 1
    assert checked >= 20, checked
    assert len(bodies) >= 3, (sorted(bodies), kinds)
    assert {"body.tended", "tend.failed"} <= kinds, kinds
    assert scale in bodies and scale // 4 in bodies, (sorted(bodies), scale)       # a whole mending and a lost draw are both among them


def test_no_tend_after_a_whole_mending(monkeypatch):
    """§8 `tend`: after a whole mending nobody forms `tend` on him. The mending is planted whole (a Success); the tender's claim of the wound is superseded by the claim
    of the mended body that WITNESS deposits to him. CONTROL: before it, and with the deposit not made, he forms one."""
    w, d = _hurt_world()
    monkeypatch.setattr(_resolve_mod, "degree_of", lambda *a, **k: "Success")
    assert [c for c in _tends(w, TENDER) if c.subject == PATIENT], "control: the tender forms a tend on a man he believes hurt"
    out = _resolve(w, d, *_tend_on_patient(w))
    assert [e.kind for e in out] == ["body.tended"] and w.persons[PATIENT].body == w.fixtures.get("condition_scale")
    assert [c for c in _tends(w, TENDER) if c.subject == PATIENT], "control: until WITNESS deposits the mended body, his claim still says hurt"
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    assert not [c for c in _tends(w, TENDER) if c.subject == PATIENT]


def test_a_failed_tend_leaves_a_claim(monkeypatch):
    """A-81: a planted `Failure` on `tend` emits `tend.failed`, moves no body, and is not a silent act: at least one ledger holds a new claim of it. Count of failed
    acts with zero durable writes, expected 0."""
    silent = failed = 0
    monkeypatch.setattr(_resolve_mod, "degree_of", lambda *a, **k: "Failure")
    for seed in range(5):
        w, d = _hurt_world(seed)
        held_before = {pid: len(p.ledger) for pid, p in w.persons.items()}
        out = _resolve(w, d, *_tend_on_patient(w))
        assert [e.kind for e in out] == ["tend.failed"] and w.persons[PATIENT].body == w.fixtures.get("condition_scale") // 4
        d.witness(mint_token(w, WriteClass.INTERIOR), out)
        failed += 1
        silent += not any(len(p.ledger) > held_before[pid] for pid, p in w.persons.items())
    assert failed == 5 and silent == 0, (failed, silent)
    # an actor ALONE (`p_high`, at a rung nobody else stands at, tending himself): the deposit is his own firsthand `(self, tend.failed, True)`; `witness.py` already reaches him
    w, d = _world()
    alone = "p_high"
    assert [pid for pid in w.persons if world_q.place_of(w, pid) == world_q.place_of(w, alone)] == [alone]
    w.persons[alone].body = w.fixtures.get("condition_scale") // 4
    (cand,) = [c for c in _tends(w, alone) if c.subject == alone][:1]
    out = _resolve(w, d, *_acts(w, alone, [cand]))
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    assert [e.kind for e in out] == ["tend.failed"]
    assert [(c.subject, c.predicate, c.value, c.source) for c in w.persons[alone].ledger if c.predicate == "tend.failed"] == [(alone, "tend.failed", True, "firsthand")]


def test_wound_is_one_step_per_body_floor_above_the_patient():
    """The raw `wound` operand (OBS member 28): the count of `band_floors.body` floors above the patient's body, the patient's and not the tender's."""
    from ..data.fixtures import BAND_FLOORS
    from ..seam.wrappers.sigma import contest_input
    floors = sorted(BAND_FLOORS["body"].values())
    w, _d = _hurt_world()
    scale = w.fixtures.get("condition_scale")
    wound = lambda: dict((n, raw) for n, raw, _s in contest_input(w, [TENDER], verb="tend", subject=PATIENT, examined=PATIENT).obstacle_operands).get("wound", 0.0)     # a member that weighs nothing is not listed
    seen = {}
    for body in (scale, floors[-1], floors[-1] - 1, floors[0] - 1):
        w.persons[PATIENT].body = body
        seen[body] = wound()
    assert seen == {scale: 0.0, floors[-1]: 0.0, floors[-1] - 1: 1.0, floors[0] - 1: float(len(floors))}, seen
    # the tender's own wound is no part of it: a hurt tender, a whole patient
    w.persons[PATIENT].body = scale
    w.persons[TENDER].body = floors[0] - 1
    assert wound() == 0.0


# ---------------------------------------------------------------------------------------------------------------------------------------------
# B12c.07 -- `restore` IS OFFERED AT A FABRIC KNOWN WORN, AND DRAWN (`14_VERBS_MATERIAL_A` §3, §8)
# ---------------------------------------------------------------------------------------------------------------------------------------------
# One worn harbour (`site_harbour`, at the Duke's rung) and the Duke, standing at it. `restore` forms on the harbour only where the Duke's OWN ledger holds news that it fell
# (`fabric_known`): the Site's true condition is never read at formation (FI-01 R-03). The arm is the shipped one (`task_draw_arm` on).

from ..state.carriers import Claim
from ..data.verbs import WORN_CLASS
from .test_in12_step9 import SABOTEUR as DUKE

NEWS_KIND = "condition.worn"


def _worn_world(seed: int = 0, news: bool = True, kind: str = NEWS_KIND):
    """`tiny_world` with the harbour at a quarter of its scale (no Event made it so: the planted fall), and, with `news`, the Duke holding the claim `(harbour, kind, True)`."""
    w, d = _world()
    w.world_seed = seed
    w.sites[SITE].condition = w.fixtures.get("condition_scale") // 4
    if news:
        _hear(w, DUKE, SITE, kind)
    return w, d


def _hear(w, holder, site, kind, cid="c_news", when=0, lap=0):
    w.persons[holder].ledger.append(Claim(cid, holder, site, kind, True, when, "firsthand", 100, "own", lap=lap))


def _restores(w, pid):
    p = w.persons[pid]
    qs = world_q.questions_for(w, p)
    return [c for q in qs[:1] for c in opening_set(p, assemble(p, q, 12), q, w.fixtures) if c.verb == "restore"]


def _restore_on_harbour(w):
    cands = [c for c in _restores(w, DUKE) if c.operands.get("site") == SITE]
    assert cands, "no computed restore formed on the fabric the Duke has heard fell"
    return _acts(w, DUKE, cands[:1])


def test_restore_formed_only_on_a_fall_he_heard_of():
    """§8 `restore` falsifier: a `restore` formed on a Site whose fall no claim in the actor's ledger reports (plant: lower a Site with no Event) -- expected none. The Site is
    worn and he stands at it either way; only the news differs. Then the newest-claim rule: a later `raises` claim ends the offer, a later `lowers` claim restores it."""
    assert VERB_TABLE["restore"].referent_class == WORN_CLASS == "Worn"
    w, _d = _worn_world(news=False)
    assert w.sites[SITE].condition < w.fixtures.get("condition_scale") and w.sites[SITE].rung == world_q.place_of(w, DUKE)
    assert not [c for c in _restores(w, DUKE) if c.operands.get("site") == SITE], "restore formed on a fall no claim of his reports"
    assert (SITE, WORN_CLASS) not in world_q.fabric_known(w, w.persons[DUKE])
    _hear(w, DUKE, SITE, NEWS_KIND, cid="c_fell", when=1)
    assert world_q.fabric_known(w, w.persons[DUKE]) == ((SITE, WORN_CLASS),)
    assert _restore_on_harbour(w)
    _hear(w, DUKE, SITE, "site.restored", cid="c_rose", when=2)
    assert world_q.fabric_known(w, w.persons[DUKE]) == () and not [c for c in _restores(w, DUKE) if c.operands.get("site") == SITE]
    _hear(w, DUKE, SITE, "condition.band_crossed", cid="c_fell_again", when=3)
    assert world_q.fabric_known(w, w.persons[DUKE]) == ((SITE, WORN_CLASS),)
    _hear(w, DUKE, SITE, "site.built", cid="c_begun", when=4)
    assert world_q.fabric_known(w, w.persons[DUKE]) == ((SITE, "Unfinished"),)       # a begun works is the other class, and no `restore` forms on it
    assert not [c for c in _restores(w, DUKE) if c.operands.get("site") == SITE]


def test_fabric_news_lowers_empty_forms_nothing(monkeypatch):
    """CONTROL: with the claim held and `fabric_news.lowers` empty the Duke is told of no fall, so `restore` forms 0; with the shipped list it forms on the same world."""
    w, _d = _worn_world()
    assert [c for c in _restores(w, DUKE) if c.operands.get("site") == SITE], "control: the shipped list forms restore on the heard fall"
    monkeypatch.setitem(rosters.FABRIC_NEWS, "lowers", frozenset())
    assert world_q.fabric_known(w, w.persons[DUKE]) == () and not [c for c in _restores(w, DUKE) if c.operands.get("site") == SITE]


def test_a_failed_restore_leaves_a_claim(monkeypatch):
    """A-81: a planted `Failure` on `restore` emits `restore.failed`, raises nothing, and is not a silent act: at least one ledger holds a new claim of it. Count of failed acts
    with zero durable writes, expected 0."""
    silent = failed = 0
    monkeypatch.setattr(_resolve_mod, "degree_of", lambda *a, **k: "Failure")
    for seed in range(5):
        w, d = _worn_world(seed)
        before = w.sites[SITE].condition
        held_before = {pid: len(p.ledger) for pid, p in w.persons.items()}
        out = _resolve(w, d, *_restore_on_harbour(w))
        assert [e.kind for e in out] == ["restore.failed"] and w.sites[SITE].condition == before
        d.witness(mint_token(w, WriteClass.INTERIOR), out)
        failed += 1
        silent += not any(len(p.ledger) > held_before[pid] for pid, p in w.persons.items())
    assert failed == 5 and silent == 0, (failed, silent)


def test_restore_spreads_over_seeds():
    """§8 `restore`: seeds 0 to 19 on one worn harbour, one act: at least two distinct degrees among the conditions it ends at (a lost draw, a share of the headroom, the whole)."""
    after, kinds, checked = set(), set(), 0
    for seed in range(20):
        w, d = _worn_world(seed)
        out = _resolve(w, d, *_restore_on_harbour(w))
        kinds.update(e.kind for e in out)
        after.add(w.sites[SITE].condition)
        checked += 1
    assert checked == 20 and len(after) >= 2 and {"site.restored", "restore.failed"} & kinds, (sorted(after), kinds)
    assert max(after) <= w.fixtures.get("condition_scale") and max(after) > w.fixtures.get("condition_scale") // 4, sorted(after)


def test_ruin_is_one_step_per_floor_of_the_site_kind_above_its_condition():
    """The raw `ruin` operand (OBS member 27): the count of `band_floors[site.kind]` floors above the site's condition; 0 for a whole fabric and for a subject that is no Site."""
    from ..data.fixtures import BAND_FLOORS
    from ..seam.wrappers.sigma import contest_input
    w, _d = _worn_world()
    site = w.sites[SITE]
    floors = sorted(BAND_FLOORS[site.kind].values())
    scale = w.fixtures.get("condition_scale")
    ruin = lambda subject=SITE, verb="restore": dict((n, raw) for n, raw, _s in contest_input(w, [DUKE], verb=verb, subject=subject, examined=subject).obstacle_operands).get("ruin", 0.0)
    seen = {}
    for cond in (scale, floors[-1], floors[-1] - 1, floors[0] - 1):
        site.condition = cond
        seen[cond] = ruin()
    assert seen == {scale: 0.0, floors[-1]: 0.0, floors[-1] - 1: 1.0, floors[0] - 1: float(len(floors))}, seen
    assert ruin(subject=None) == 0.0 and ruin(subject=TENDER) == 0.0         # an empty cell, and a person: no fabric to be ruined
    assert ruin(verb="tend") == 0.0                                          # no other row reads it


# ---------------------------------------------------------------------------------------------------------------------------------------------
# B12c.08 -- `sabotage` AT THE WORKS OF A MAN RESENTED, CONTESTED (`14_VERBS_MATERIAL_A` §5, §8)
# ---------------------------------------------------------------------------------------------------------------------------------------------
# A town (`S`), its garrison (`site_wall`), a holder (the King, whom the Duke's OWN ledger names as holding `S`) and a man with a row against him (the Duke, `p_high`, who stands at `S`
# alone). `sabotage` forms on the garrison only where the Duke's ledger names the holder AND he resents him (`fabric_resented`); it is a contest of the prize `a task`, so a band
# decides what it writes. The arm is the shipped one; nobody else stands at the Site, so nothing here is co-located with the hand (B12c.09 decides whether a sabotage is seen).

from ..data.verbs import RESENTED_CLASS
from ..harness import probes as P
from ..harness.scenarios import step
from ..seam.wrappers.sigma import contest_input
from ..state.carriers import Act, Site, Tenure

HOLDER, WALL = "p_king", "site_wall"


def _resented_world(seed: int = 0, named: bool = True, grudge: bool = True):
    """`tiny_world` with a garrison at `S`; the Duke's ledger names `HOLDER` as the holder of `S` (`named`) and he holds a stance row against him (`grudge`)."""
    w, d = _world()
    w.world_seed = seed
    w.sites[WALL] = Site(WALL, "S", "garrison", condition=w.fixtures.get("condition_scale") * 9 // 10)
    if named:
        for subject in ("S", HOLDER):
            w.persons[DUKE].ledger.append(Claim(f"c_hold_{subject}", DUKE, subject, "tenure.opened", True, 0, "firsthand", 100, "own"))
    if grudge:
        w.persons[DUKE].stance = [(HOLDER, -20, 1)]
    return w, d


def _sabotages(w):
    p = w.persons[DUKE]
    return [c for q in world_q.questions_for(w, p)[:1] for c in opening_set(p, assemble(p, q, 12), q, w.fixtures) if c.verb == "sabotage"]


def _sabotage_on_wall(w):
    cands = [c for c in _sabotages(w) if c.operands.get("site") == WALL]
    assert cands, "no computed sabotage formed on the garrison of a holder the Duke's ledger names and he resents"
    return _acts(w, DUKE, cands[:1])


def test_sabotage_is_offered_only_at_the_works_of_a_holder_he_resents():
    """The falsifier: a `sabotage` formed on a Site whose holder the actor's ledger does not name -- expected none. CONTROLS, each the world with one thing removed: the Duke names
    no holder (the King holds `S` and he has not heard), the Duke holds no row against him; and the nearest rung above, and a row against another man."""
    assert VERB_TABLE["sabotage"].referent_class == RESENTED_CLASS == "Resented" and VERB_TABLE["sabotage"].contests == "a task"
    w, _d = _resented_world()
    resented = world_q.fabric_resented(w, w.persons[DUKE])
    assert (WALL, RESENTED_CLASS) in resented and {s for s, _c in resented} == {sid for sid, s in w.sites.items() if s.rung == "S"}
    assert _sabotage_on_wall(w)
    for kwargs in (dict(named=False), dict(grudge=False), dict(named=False, grudge=False)):
        w, _d = _resented_world(**kwargs)
        assert world_q.fabric_resented(w, w.persons[DUKE]) == () and not _sabotages(w), kwargs
    # the nearest rung above: the Duke's ledger names the King for `D`, not `S`
    w, _d = _resented_world(named=False)
    for subject in ("D", HOLDER):
        w.persons[DUKE].ledger.append(Claim(f"c_hold_{subject}", DUKE, subject, "tenure.opened", True, 0, "firsthand", 100, "own"))
    assert (WALL, RESENTED_CLASS) in world_q.fabric_resented(w, w.persons[DUKE])
    # a grudge against another man than the holder: nothing is offered
    w, _d = _resented_world()
    w.persons[DUKE].stance = [("p_other", -20, 1)]
    assert world_q.fabric_resented(w, w.persons[DUKE]) == ()


def test_sabotage_spreads_over_seeds():
    """§8 `sabotage`: seeds 0 to 19, one act: three or more distinct garrison conditions (the whole fabric, a share of it, none), and both bands' kinds among the Events."""
    after, kinds, checked = set(), set(), 0
    for seed in range(20):
        w, d = _resented_world(seed)
        out = _resolve(w, d, *_sabotage_on_wall(w))
        kinds.update(e.kind for e in out)
        after.add(w.sites[WALL].condition)
        checked += 1
    assert checked >= 20, checked
    assert len(after) >= 3, (sorted(after), kinds)
    assert {"site.damaged", "sabotage.seen"} <= kinds, kinds
    assert max(after) == w.fixtures.get("condition_scale") * 9 // 10 and min(after) < max(after), sorted(after)     # a lost draw leaves the wall whole


def test_an_examine_finds_the_hand(monkeypatch):
    """§8: at `Success` no OTHER person's ledger names him (nobody else stands at the Site; B12c.09 owns whether a co-located person sees), and a planted-`Success` `examine`
    by a man who was not there does: he holds `(saboteur, site.damaged, True)`. CONTROL: before the `examine` he holds nothing of it."""
    from .test_fi03_trail import HAND_BANDS
    assert "Success" in HAND_BANDS
    monkeypatch.setattr(_resolve_mod, "degree_of", lambda *a, **k: "Success")
    w, d = _resented_world()
    finder = "p_other"
    out = step(w, d, *_sabotage_on_wall(w))
    assert [e.kind for e in out] == ["site.damaged"] and w.sites[WALL].condition == 0
    assert {pid for pid, p in w.persons.items() if any(c.predicate == "site.damaged" for c in p.ledger)} == {DUKE}, "a ledger other than the saboteur's names the deed"
    assert not [c for c in w.persons[finder].ledger if c.predicate == "site.damaged"]
    w.tick += 1
    assert [e.kind for e in step(w, d, Act(id="fnd_mv", actor=finder, verb="move", payload={"to": "S"}))] == ["travel.moved"]
    step(w, d, Act(id="ex_wall", actor=finder, verb="examine", payload={"site": WALL, "subject": WALL}))
    assert {c.subject for c in w.persons[finder].ledger if c.predicate == "site.damaged" and c.value is True} >= {DUKE, WALL}
    # B12c.09, the co-located arm (`IS-B3-SE-05`): the same deed with a man standing at the Site, `notice_arm: on`. Over 200 world seeds he holds the attribution (a `site.damaged` claim
    # naming the saboteur) on some and not others, and less often at Overwhelming than at Success; the control is the arm `off`, where he holds it at every seed. He is a keen-eyed man
    # (`inquiry` 7: an untrained one holds it at no seed in 200, which would show nothing about the band).
    bystander = "p_other"

    def holds(seed: int, band: str, arm: str) -> bool:
        monkeypatch.setattr(_resolve_mod, "degree_of", lambda *a, **k: band)
        w, d = _resented_world(seed)
        w.fixtures = w.fixtures.sweep("notice_arm", arm)
        w.persons[bystander].capability["inquiry"] = 7
        assert [e.kind for e in step(w, d, Act(id="by_mv", actor=bystander, verb="move", payload={"to": "S"}))] == ["travel.moved"]
        out = step(w, d, *_sabotage_on_wall(w))
        assert [e.kind for e in out] == ["site.damaged"], [e.kind for e in out]
        return any(c.subject == DUKE and c.predicate == "site.damaged" for c in w.persons[bystander].ledger)

    seeds = range(200)
    off = [holds(s, "Success", "off") for s in seeds]
    success, overwhelming = ([holds(s, band, "on") for s in seeds] for band in ("Success", "Overwhelming"))
    checked = len(success)
    assert checked >= 200 and all(off), "at `notice_arm: off` the man at the Site did not hold the attribution at every seed"
    assert 0 < sum(overwhelming) < sum(success) < checked, (sum(overwhelming), sum(success), checked)


def test_a_sabotaged_town_is_weaker_to_a_march(monkeypatch):
    """§8: a `march` on the town reads lower `fortification_of` than the control. `fortification_of` is the reader the battle path hands the field as `fort_level`
    (`seam/wrappers/mass_battle.py::resolve`); the control is the same world, the same Duke, no act."""
    monkeypatch.setattr(_resolve_mod, "degree_of", lambda *a, **k: "Success")
    control, _d = _resented_world()
    w, d = _resented_world()
    step(w, d, *_sabotage_on_wall(w))
    assert world_q.fortification_of(control, "S") > 0
    assert world_q.fortification_of(w, "S") < world_q.fortification_of(control, "S")


def test_a_failed_sabotage_is_a_deed_seen(monkeypatch):
    """A-81: a planted `Failure` writes nothing and emits `sabotage.seen`, a deed naming him, deposited to those present: the saboteur's own ledger holds it, and so does the
    ledger of a man who stands at the Site, with the `seen` claim naming the saboteur. Count of failed acts with zero durable writes, expected 0."""
    monkeypatch.setattr(_resolve_mod, "degree_of", lambda *a, **k: "Failure")
    silent = failed = 0
    for seed in range(5):
        w, d = _resented_world(seed)
        before = w.sites[WALL].condition
        held_before = {pid: len(p.ledger) for pid, p in w.persons.items()}
        out = step(w, d, *_sabotage_on_wall(w))
        assert [e.kind for e in out] == ["sabotage.seen"] and w.sites[WALL].condition == before
        failed += 1
        silent += not any(len(p.ledger) > held_before[pid] for pid, p in w.persons.items())
    assert failed == 5 and silent == 0, (failed, silent)
    assert any(c.predicate == "sabotage.seen" for c in w.persons[DUKE].ledger)
    # and a man at the Site holds the deed naming him
    monkeypatch.undo()                                                           # his walk to `S` is a task row drawn on its own: the band is planted for the sabotage alone
    w, d = _resented_world()
    acts = _sabotage_on_wall(w)
    assert [e.kind for e in step(w, d, Act(id="by_mv", actor="p_other", verb="move", payload={"to": "S"}))] == ["travel.moved"]
    monkeypatch.setattr(_resolve_mod, "degree_of", lambda *a, **k: "Failure")
    step(w, d, *acts)
    seen = w.persons["p_other"].ledger
    assert any(c.predicate == "sabotage.seen" and c.subject == WALL for c in seen), "a man at the Site holds no claim of the deed"
    assert any(c.predicate == "seen" and getattr(c.value, "who", None) == DUKE for c in seen), "the claim he holds does not name the saboteur"


GRANARY = "site_granary"


def _store_sabotage(seed: int, stock: int = 100):
    """The Duke (a strong hand: both governing attributes at 6) sabotages the granary beside the garrison: the COMPUTED act on a `granary` Site at `S`, whose rung holds `stock` grain."""
    w, d = _resented_world(seed)
    w.persons[DUKE].attributes.update({"attr.body.agility": 6, "attr.mind.acuity": 6})
    w.sites[GRANARY] = Site(GRANARY, "S", "granary", condition=w.fixtures.get("condition_scale"))
    w.rungs["S"].stores = {"grain": stock}
    cands = [c for c in _sabotages(w) if c.operands.get("site") == GRANARY]
    assert cands, "no computed sabotage formed on the granary of a holder the Duke's ledger names and he resents"
    return w, d, _acts(w, DUKE, cands[:1])


def test_sabotage_of_a_store_reaches_every_band_and_leaves_a_trail_below_success(monkeypatch):
    """B39.20: a granary's store is burned by the band -- Overwhelming most (9/10), Success half, Partial a tenth, Failure nothing -- over seeds 0 to 19 on one hand-built world; the garrison and the
    granary stand whole (the act is the store's, not the fabric's); Partial and Failure leave `sabotage.seen`, a trail naming the hand. FALSIFIER: a store lost at Failure (a certain loss). CONTROL: a `sabotage` of the
    garrison (a Site of no store-holding kind) reads as before -- the fabric falls, the store stands, `site.damaged` and no `store.sabotaged`."""
    left = {"Overwhelming": 10, "Success": 50, "Partial": 90, "Failure": 100}
    seen_at, checked = {}, 0
    for seed in range(20):
        w, d, acts = _store_sabotage(seed)
        out = step(w, d, *acts)
        band = out[0].degree
        checked += 1
        seen_at.setdefault(band, set()).add((w.rungs["S"].stores["grain"], tuple(e.kind for e in out)))
        assert (w.sites[WALL].condition, w.sites[GRANARY].condition) == (w.fixtures.get("condition_scale") * 9 // 10, w.fixtures.get("condition_scale")), "a store's sabotage lowered a fabric"
        assert any(c.predicate == "sabotage.seen" for c in w.persons[DUKE].ledger) == (band in ("Partial", "Failure")), band
    assert checked >= 20 and set(seen_at) == set(left), (checked, sorted(seen_at))
    for band, rows in seen_at.items():
        stock = {r[0] for r in rows}
        assert stock == {left[band]}, (band, stock)
        kinds = {r[1] for r in rows}
        assert kinds == {{"Overwhelming": ("store.sabotaged",), "Success": ("store.sabotaged",), "Partial": ("store.sabotaged", "sabotage.seen"), "Failure": ("sabotage.seen",)}[band]}, (band, kinds)
    # the trail: below Success the deed's own claim names the saboteur at a man who stands there; at Success a finder's `examine` of the Site reads the burned store at its rung
    monkeypatch.setattr(_resolve_mod, "degree_of", lambda *a, **k: "Success")
    w, d, acts = _store_sabotage(0)
    finder = "p_other"
    assert not [c for c in w.persons[finder].ledger if c.predicate == "store.sabotaged"]
    assert [e.kind for e in step(w, d, *acts)] == ["store.sabotaged"] and w.rungs["S"].stores["grain"] == 50
    w.tick += 1
    assert [e.kind for e in step(w, d, Act(id="fnd_mv", actor=finder, verb="move", payload={"to": "S"}))] == ["travel.moved"]
    step(w, d, Act(id="ex_wall", actor=finder, verb="examine", payload={"site": GRANARY, "subject": GRANARY}))
    assert any(c.predicate == "store.sabotaged" and c.value is True for c in w.persons[finder].ledger), "the finder's examine did not read the burned store"
    # CONTROL: the same world, the same hand, a sabotage of the garrison (no store-holding kind): the fabric falls and the store stands
    w, d = _resented_world()
    w.persons[DUKE].attributes.update({"attr.body.agility": 6, "attr.mind.acuity": 6})
    w.rungs["S"].stores = {"grain": 100}
    assert [e.kind for e in step(w, d, *_sabotage_on_wall(w))] == ["site.damaged"]
    assert w.rungs["S"].stores == {"grain": 100} and w.sites[WALL].condition == 0


def test_watch_is_the_guard_weight_at_the_fabrics_rung():
    """The raw `watch` operand (OBS member 22): `world_q.guard_weight` of the site's rung, for the row offered to `Resented` and no other, listed once `watch_step` weighs it.
    CONTROL: at `watch_step` 0 (shipped) it is not listed, so the base difficulty reads as before; an unguarded rung weighs nothing even at a step that does."""
    raw = lambda w, verb="sabotage": dict((n, v) for n, v, _s in contest_input(w, [DUKE], verb=verb, subject=WALL).obstacle_operands).get("watch", 0.0)
    guard = lambda w: (P.plant_cohort(w, "c_guard", "S", weight=3), w.add_tenure(Tenure("t_guard_oath", "c_guard", "off_duke", "oblige", 0)))
    w, _d = _resented_world()
    w.fixtures = w.fixtures.sweep("watch_step", 1.0)
    assert world_q.guard_weight(w, "S") == 0 and raw(w) == 0.0
    guard(w)
    weight = world_q.guard_weight(w, "S")
    assert weight > 0 and raw(w) == float(weight)
    assert raw(w, verb="restore") == 0.0 and raw(w, verb="tend") == 0.0      # no other row reads it
    ctl, _d = _resented_world()
    guard(ctl)
    assert world_q.guard_weight(ctl, "S") == weight and raw(ctl) == 0.0       # `watch_step` 0.0 shipped: the term is not listed


def test_a_partial_on_one_unit_of_headroom_still_moves_it(monkeypatch):
    """Premise check: a winning band moves at least one unit of a non-zero headroom. A tend on a man one short of his ceiling, a restore on a fabric one short of its
    ceiling and a work on a built Site one short of its works' ceiling, at a planted Partial, land that unit (they read 'refused' when half of one floored to 0)."""
    monkeypatch.setattr(_resolve_mod, "degree_of", lambda *a, **k: "Partial")
    w, d = _hurt_world()
    scale = w.fixtures.get("condition_scale")
    w.persons[PATIENT].body = scale - 1
    out = _resolve(w, d, *_tend_on_patient(w))
    assert [e.kind for e in out] == ["body.tended"] and w.persons[PATIENT].body == scale
    w, d = _worn_world()
    w.sites[SITE].condition = scale - 1
    out = _resolve(w, d, *_restore_on_harbour(w))
    assert [e.kind for e in out] == ["site.restored"] and w.sites[SITE].condition == scale
    w, d, site, who = _built_world(ripen=3)                 # B12c.22: and a work on a built Site one short of a fully ripe works' ceiling, shared among three hands (it reads 'refused' floored)
    w.sites[site].condition = scale - 1
    out = _resolve(w, d, *_acts(w, who, _works_on(w, who, site)[:1]))
    assert [e.kind for e in out] == ["site.worked"] and w.sites[site].condition == scale


# ---------------------------------------------------------------------------------------------------------------------------------------------
# B12c.22 -- `work` RAISES A WORKS' FABRIC, DRAWN (`14_VERBS_MATERIAL_A` §4; `14_VERBS_MATERIAL_C` §4 step 5)
# ---------------------------------------------------------------------------------------------------------------------------------------------
# One dwelling works at the hearth `Hh` (three terms), its maker `p_low` standing there with two others, built by a planted `Success` and then ripened two terms (ceiling 666): the Site
# stands at condition 0. `work` is formed by the real `opening_set` on the `Unfinished` stamp `works_sites` gives, and drawn for real (`w.world_seed` the dice). A dwelling's `band_floors`
# cell is empty, so the `floor` stem's `default_cell` is what lets a Site at 0 be worked.

from ..data.verbs import UNFINISHED_CLASS


def _built_world(seed: int = 0, ripen: int = 2):
    """`tiny_world` with a dwelling works at `Hh` held by `p_low`, built at a planted `Success` (a Site at condition 0 at `Hh`), `ripen` of its three terms ripe. Returns `(w, d, site id, maker)`."""
    from .test_works_founding import ABSENT, HEARTH, _build, _declare, _fold, _ripen, _stock, _world as _wf_world, plant_band
    w, d = _wf_world()
    w.world_seed = seed
    _declare(w, d, "wb", "dwelling", HEARTH, terms=3)
    _stock(w, HEARTH, "dwelling")
    with pytest.MonkeyPatch.context() as m:
        plant_band(m, "Success")
        assert [e.kind for e in _fold(w, d, _build("b1", "wb"))] == ["site.built"]
    _ripen(w, d, ripen)
    (site,) = [s for s in w.sites.values() if s.rung == HEARTH and s.kind == "dwelling"]
    assert site.condition == 0
    return w, d, site.id, ABSENT


def _works_on(w, pid, site=None):
    """The computed `work` Candidates `pid` forms on the question he is first asked, on `site` when given."""
    p = w.persons[pid]
    qs = world_q.questions_for(w, p)
    return [c for q in qs[:1] for c in opening_set(p, assemble(p, q, 12), q, w.fixtures)
            if c.verb == "work" and (site is None or c.operands.get("site") == site)]


def test_work_raises_a_built_site_on_a_spread():
    """MAT_C §5 *"then `site.worked` on the built Site"*, seeds 0 to 19 on the one-works fixture: the maker is offered `work` on the Site his works names (class `Unfinished`, condition 0
    against a dwelling's `default_cell` floor), and the draw spreads what it raises -- at least three distinct conditions (a lost draw, a share, the whole), both `site.worked` and `work.failed`
    among the Events, and nothing above the works' ceiling."""
    assert VERB_TABLE["work"].referent_class == UNFINISHED_CLASS == "Unfinished"
    after, kinds, checked = set(), set(), 0
    for seed in range(20):
        w, d, site, who = _built_world(seed)
        assert site in world_q.works_sites(w, w.persons[who])
        cands = _works_on(w, who, site)
        assert cands, f"seed {seed}: no computed work formed on the built Site"
        out = _resolve(w, d, *_acts(w, who, cands[:1]))
        kinds.update(e.kind for e in out)
        after.add(w.sites[site].condition)
        assert w.sites[site].condition <= 2 * w.fixtures.get("condition_scale") // 3
        checked += 1
    assert checked >= 20 and len(after) >= 3 and {"site.worked", "work.failed"} <= kinds, (sorted(after), kinds)


def test_work_formed_only_on_an_unfinished_fabric():
    """`work` forms on a Site his works names and on one he has heard begun, and on no worn one: the Duke's harbour, known worn (`Worn`), is offered `restore` and not `work`; once he hears it was
    begun it is `Unfinished` and he is offered `work`."""
    w, d, site, who = _built_world()
    assert _works_on(w, who, site)
    w2, _d2 = _worn_world()
    assert not _works_on(w2, DUKE) and _restore_on_harbour(w2)
    _hear(w2, DUKE, SITE, "site.built", cid="c_begun", when=4)
    assert _works_on(w2, DUKE, SITE), "a fabric he has heard was begun is offered work"


def test_an_empty_floor_cell_reads_default(monkeypatch):
    """§4 step 1: a kind whose `band_floors` cell is empty (`dwelling`) reads the roster's own `default_cell` at the `floor` stem, not the typed `Unspecified`; a kind with a cell still reads its
    least floor. CONTROL: the value is the roster's (planting another `default_cell` moves it), and a kind absent from the table still raises."""
    from ..gaps import Unspecified
    w, d, site, who = _built_world()
    reader = world_q.WorldReader(w, who)
    floors = w.fixtures.get("band_floors")
    assert floors["dwelling"] == {} and reader.read(site, "floor") == 0
    assert reader.read(SITE, "floor") == min(floors["harbour"].values()) == 100
    monkeypatch.setitem(rosters._TABLES["band_floors"], "default_cell", 7)
    assert reader.read(site, "floor") == 7
    w.sites[site].kind = "no_such_kind"
    with pytest.raises(Unspecified):
        reader.read(site, "floor")


def test_a_failed_work_leaves_a_claim(monkeypatch):
    """A-81: a planted `Failure` on `work` emits `work.failed`, raises nothing, and is not a silent act: at least one ledger holds a new claim of it. Count of failed acts with zero durable
    writes, expected 0."""
    silent = failed = 0
    monkeypatch.setattr(_resolve_mod, "degree_of", lambda *a, **k: "Failure")
    for seed in range(5):
        w, d, site, who = _built_world(seed)
        held_before = {pid: len(p.ledger) for pid, p in w.persons.items()}
        out = _resolve(w, d, *_acts(w, who, _works_on(w, who, site)[:1]))
        assert [e.kind for e in out] == ["work.failed"] and w.sites[site].condition == 0
        d.witness(mint_token(w, WriteClass.INTERIOR), out)
        failed += 1
        silent += not any(len(p.ledger) > held_before[pid] for pid, p in w.persons.items())
    assert failed == 5 and silent == 0, (failed, silent)


def test_work_scales_its_rise_and_a_declared_delta_by_the_band(monkeypatch):
    """The draw's magnitude, at planted bands. With `task_fraction` shipped a `Success` raises the Site by the works' whole share of the headroom and a `Partial` by `ceil(half)` of it; with
    `task_fraction` at its CONTROL arm (1 / 1 / 1 / 0) a `Partial` reproduces the whole (today's `work` magnitude). A hand-declared delta is scaled the same way (+5 at `Partial` lands 3, +1 lands 1);
    a negative one is still declined."""
    from ..harness import probes as P
    from ..state.carriers import Act
    plant = lambda band: monkeypatch.setattr(_resolve_mod, "degree_of", lambda *a, **k: band)

    def worked(band, delta=None):
        plant(band)
        w, d, site, who = _built_world(ripen=2 if delta is None else 0)
        if delta is None:
            act = _acts(w, who, _works_on(w, who, site)[:1])
        else:
            w.records.pop("wb")             # no works names the Site: only the act's own delta moves it
            act = [Act(id=f"wd{delta}", actor=who, verb="work", payload={"site": site},
                       changes=[P.apparatus_receipt(w, site, "alter", "Act", "condition", delta)])]
        out = _resolve(w, d, *act)
        return [e.kind for e in out], w.sites[site].condition
    whole, half = worked("Success"), worked("Partial")
    assert whole[0] == half[0] == ["site.worked"] and whole[1] > 1 and half[1] == -(-whole[1] // 2), (whole, half)
    assert worked("Partial", 5) == (["site.worked"], 3) and worked("Partial", 1) == (["site.worked"], 1) and worked("Success", 5) == (["site.worked"], 5)
    assert worked("Partial", -2)[0] == ["work.unavailable"]
    _control_arm(monkeypatch)
    assert worked("Partial") == whole and worked("Partial", 5) == (["site.worked"], 5)
