"""Plan position IN-12 step 9 (`workplans/valoria_master_workplan_v9_part5.md`, table row 9), #453 §10.4
step 9 -- `sabotage` (with `work`'s declared delta restricted to >= 0), `tend`, `argue`, `train` (with
`Person.capability` un-retired; `Person.pursuits`' `unproduced:` line already struck by SC-02 `22b` step 24).

⚠ A PROPERTY, NOT A REALM COUNT. Every falsifier drives its verb on a HAND-BUILT world through the real
fold (`SeasonDriver.resolve`, the gate, and for `argue` the social contest seam); `sabotage`, `tend` and
`train` are FORMED by the real `opening_set` and packed by the real `pack_scenes` first. NO TEST HERE
ASSERTS A REALM EXECUTION COUNT (v9 §0.5, RULED 2026-10-13 *"Relax exit rules"*).

The four EXIT clauses (#453 §10.4 step 9, verbatim), one block each:

  1. `sabotage` -- *"condition falls with a `sabotage` among its causes"*: a computed `sabotage` at a
     site the saboteur stands at lowers `Site.condition`, and the `site.damaged` Event cites the act.
     CONTROLS: a fabric at 0 is refused and unmoved; `work`'s declared delta < 0 is declined (K-09)
     while a declared delta > 0 still stages.
  2. `tend` -- *"`Person.body` rises"*: a computed `tend` of a wounded person who stands with the tender
     raises his body to the scale. CONTROLS: a whole body is refused; an absent patient is refused.
  3. `argue` -- *"`Person.pursuits` moves"*: a won argument moves the hearer's held pursuits toward the
     arguer's; a lost one moves not the hearer but the arguer (B27.07, `test_argue_failure_moves_the_arguer.py`). CONTROLS: `pursuit_shift` 0 moves nothing at any band; a subject
     that is no Proposition is refused.
  4. `train` -- *"`sigma.faculty` varies by person"* [under J-13 (iii): only where a case names a
     vocation]: in NPC-088's case world, Carin (`p_a`, `{copying: 3}`) forms `train` carrying `copying`,
     the fold raises it to 4, and `faculty` reads 4 for her and `pool_default` for the others. CONTROLS:
     a pupil holding none is refused at the effect and nothing is minted; a lesson is offered only in
     what the teacher has some rank in (ED-FA-0168, the one exception to #353 §9.2 and probe P11).

MUTATIONS, each run at the build 2026-10-21 (RED, then restored and GREEN):
  * sabotage: `loop/effects_economy.py::_fall` returning 0 -> block 1's falsifier RED (`sabotage.refused`,
    condition unchanged).
  * tend: `loop/effects_combat.py::_eff_tend` writing `p.body` back unchanged -> block 2's falsifier RED.
  * argue: `queries/person_q.py::argued_pursuits` moving AWAY from the arguer (`w - ...`) -> block 3's
    direction assertion RED; returning `None` -> the falsifier RED (`argument.refused`).
  * train: `rosters.yaml: vocation_sourced` emptied -> block 4's formation RED. And the write:
    `loop/effects_combat.py::_eff_train` raising by 0 -> block 4's falsifier RED (`train.refused`).
  * work (K-09): the `d < 0` decline in `loop/effects_economy.py::_eff_work` disabled -> block 1's
    `test_k09_works_declared_delta_is_restricted_to_non_negative` RED.
"""

from __future__ import annotations

import pytest

from ..data import verbs as VERBS
from ..data.matrix import WriteClass
from ..data.rosters import DEGREE_STEP, PURSUITS
from ..data.verbs import VERB_TABLE
from ..decision import assemble
from ..decision import options as OPT
from ..decision.options import opening_set
from ..gaps import Forbidden
from ..harness import probes as P
from ..loop import resolve as _resolve_mod
from ..loop.driver import SeasonDriver, mint_token
from ..data.goals import goal
from ..queries import person_q as PQ
from ..seam.wrappers import pool, sigma
from ..state.carriers import Act, Claim, Person, Proposition, Question, StateChange
from .test_in10_record_operands import _acts, _resolve

pytestmark = pytest.mark.flat_fold

def _kinds(events):
    return [e.kind for e in events]


def _world(fixtures=None):
    w = P.tiny_world(fixtures) if fixtures is not None else P.tiny_world()
    d = SeasonDriver(w)
    d.matter(mint_token(w, WriteClass.MATTER), [])
    return w, d


def _formed(w, pid, verb, referent):
    """`pid`'s own option set on one question about `referent` -- the `verb` Candidates it forms."""
    p = w.persons[pid]
    # v11 CP-T03-08: a row declaring a `referent_class` forms only on a referent carried as that class (`tend`:
    # `Person`), so the hand-built question carries it as `_stamped` would; a row declaring none is unaffected.
    cls = VERB_TABLE[verb].referent_class
    q = Question(f"q:{verb}:{referent}", "claim_landed", (referent,), None,
                 ((referent, cls),) if cls else ())
    return [c for c in opening_set(p, assemble(p, q, 12), q, w.fixtures) if c.verb == verb]


# ======================================================================================
# 0 -- THE ROWS
# ======================================================================================

# ======================================================================================
# 1 -- SABOTAGE: CONDITION FALLS WITH A SABOTAGE AMONG ITS CAUSES
# ======================================================================================

SITE, SABOTEUR = "site_harbour", "p_high"           # the Duke stands at S, where the harbour is


def _plant_success(monkeypatch):
    """B12c.08: `sabotage` contests the prize `a task`, so its band is drawn (it was folded flat); a test whose question is the FOLD plants the band, never a seed."""
    monkeypatch.setattr(_resolve_mod, "degree_of", lambda *a, **k: "Success")


def _sabotage_acts(w):
    cands = [c for c in _formed(w, SABOTEUR, "sabotage", SITE) if c.operands.get("site") == SITE]
    assert cands, "no computed sabotage formed on the site the saboteur was asked about"
    return _acts(w, SABOTEUR, cands[:1])


def test_condition_falls_with_a_computed_sabotage_among_its_causes(monkeypatch):
    _plant_success(monkeypatch)
    w, d = _world()
    before = w.sites[SITE].condition
    assert before > 0
    (act,) = _sabotage_acts(w)
    assert act.verb == "sabotage"
    out = _resolve(w, d, act)
    assert _kinds(out) == ["site.damaged"], _kinds(out)
    after = w.sites[SITE].condition
    assert after < before, (before, after)
    (ev,) = out
    assert act.id in ev.causes, ev.causes


def test_control_a_fabric_at_zero_is_refused_and_unmoved(monkeypatch):
    _plant_success(monkeypatch)
    w, d = _world()
    w.sites[SITE].condition = 0
    (act,) = _sabotage_acts(w)
    assert _kinds(_resolve(w, d, act)) == ["sabotage.refused"]
    assert w.sites[SITE].condition == 0


def test_a_sabotage_a_restore_cancels_is_refused_after_the_fact(monkeypatch):
    """One formula, two signs, one accumulator (S27.3): at a fabric standing at half its scale, a `restore`
    stages +headroom and a `sabotage` -footroom, equal, by the same actor (the same share). The sum is 0,
    the clamp writes nothing, and BOTH are refused in place (`_refuse_after_the_fact`), the site unmoved.
    CONTROL: the `sabotage` alone lowers the same fabric."""
    _plant_success(monkeypatch)
    w, d = _world()
    half = w.fixtures.get("condition_scale") // 2
    w.sites[SITE].condition = half
    acts = [Act(id=k, actor=SABOTEUR, verb=v, payload={"site": SITE, "subject": SITE})
            for k, v in (("cx_r", "restore"), ("cx_s", "sabotage"))]
    out = _resolve(w, d, *acts)
    assert {e.causes[0]: e.kind for e in out} == {"cx_r": "restore.refused", "cx_s": "sabotage.refused"}, (
        [(e.causes[0], e.kind) for e in out])
    assert w.sites[SITE].condition == half
    w2, d2 = _world()
    w2.sites[SITE].condition = half
    assert _kinds(_resolve(w2, d2, acts[1])) == ["site.damaged"]
    assert w2.sites[SITE].condition < half


def _work(w, delta, key):
    return Act(id=key, actor=SABOTEUR, verb="work", payload={"site": SITE, "subject": SITE},
               changes=[P.apparatus_receipt(w, SITE, "alter", "Act", "condition", delta)])


def test_k09_works_declared_delta_is_restricted_to_non_negative():
    """K-09: each verb owns one sign. A hand-built `work` declaring a NEGATIVE delta is declined
    (`work.unavailable`) and the site is unmoved; CONTROL, one change: the same act declaring a positive
    delta on a site below the scale still stages and raises it."""
    w, d = _world()
    before = w.sites[SITE].condition
    assert _kinds(_resolve(w, d, _work(w, -50, "wk_neg"))) == ["work.unavailable"]
    assert w.sites[SITE].condition == before
    assert _kinds(_resolve(w, d, _work(w, +50, "wk_pos"))) == ["site.worked"]
    assert w.sites[SITE].condition == before + 50


# ======================================================================================
# 2 -- TEND: PERSON.BODY RISES
# ======================================================================================

TENDER, PATIENT = "p_low", "p_mid"                  # both stand at the hearth Hh


def _tend_acts(w, patient=PATIENT):
    cands = [c for c in _formed(w, TENDER, "tend", patient) if c.subject == patient]
    assert cands, "no computed tend formed on the person the tender was asked about"
    return _acts(w, TENDER, cands[:1])


def test_person_body_rises_under_a_computed_tend():
    w, d = _world()
    w.fixtures = w.fixtures.sweep("tend_share", 1.0)      # R04.c2d B37p.04: the whole headroom is the control
    scale = w.fixtures.get("condition_scale")
    w.persons[PATIENT].body = scale * 2 // 5
    (act,) = _tend_acts(w)
    assert _kinds(_resolve(w, d, act)) == ["body.tended"]
    assert w.persons[PATIENT].body == scale


def test_control_a_whole_body_is_refused():
    w, d = _world()
    scale = w.fixtures.get("condition_scale")
    assert w.persons[PATIENT].body == scale
    (act,) = _tend_acts(w)
    assert _kinds(_resolve(w, d, act)) == ["tend.refused"]


def test_control_an_absent_patient_is_refused_and_unmoved():
    w, d = _world()
    absent = "p_king"                                  # at the realm, not at the hearth
    low = w.fixtures.get("condition_scale") // 2
    w.persons[absent].body = low
    (act,) = _tend_acts(w, absent)
    assert _kinds(_resolve(w, d, act)) == ["tend.refused"]
    assert w.persons[absent].body == low


# ======================================================================================
# 3 -- ARGUE: PERSON.PURSUITS MOVES
# ======================================================================================

ARGUER, HEARER = "p_low", "p_mid"


def _argue_world(shift=None):
    """An argument over an aim of the Crown's, which bears on the two cares the two of them weigh the other way about (`person_q.cares_at_issue`)."""
    fx = P.DEFAULT_FIXTURES if shift is None else P.DEFAULT_FIXTURES.sweep("pursuit_shift", shift)
    w, d = _world(fx)
    aim = "goal_crown_peninsular_sovereignty"
    a, b, *_ = sorted(PQ.cares_at_issue(aim, fx))
    w.persons[ARGUER].pursuits = {a: 0.9, b: 0.1}
    w.persons[HEARER].pursuits = {a: 0.1, b: 0.9}
    w.propositions[aim] = Proposition(aim, "OUGHT", ARGUER, "held_by", ARGUER, 0)
    return w, d, aim, (a, b)


def _argue(pid, key, to=HEARER):
    return Act(id=key, actor=ARGUER, verb="argue", payload={"subject": pid, "to": to})


def _bands(shift=None, n=40):
    """`{band: [(kinds, hearer pursuits before, after)]}` over `n` act ids, each on a fresh world."""
    seen: dict = {}
    for i in range(n):
        w, d, pid, keys = _argue_world(shift)
        before = dict(w.persons[HEARER].pursuits)
        out = _resolve(w, d, _argue(pid, f"ar_{i}"))
        assert len({e.degree for e in out}) == 1, [(e.kind, e.degree) for e in out]
        seen.setdefault(out[0].degree, []).append((_kinds(out), before, dict(w.persons[HEARER].pursuits), keys))
    return seen


def test_person_pursuits_moves_under_a_won_argue_and_toward_the_arguer():
    seen = _bands()
    won = seen.get("Success", []) + seen.get("Overwhelming", [])
    assert won, f"no argue reached a moving band over 40 acts: {sorted(seen, key=str)}"
    checked = 0
    for kinds, before, after, (a, b) in won:
        assert kinds == ["argument.won", "pursuit.moved"], kinds
        assert after != before
        assert after[a] > before[a] and after[b] < before[b], (before, after)   # toward the arguer
        checked += 1
    for kinds, before, after, _ in seen.get("Failure", []) + seen.get("Partial", []):
        assert after == before, (kinds, before, after)      # the HEARER never moves below Success (B27.07 moves the arguer at Failure: its own file)
        assert kinds in (["argument.lost", "pursuit.moved"], ["argument.held"]), kinds
        checked += 1
    assert checked == 40


def test_control_at_pursuit_shift_zero_no_band_moves_a_pursuit():
    seen = _bands(shift=0, n=24)
    checked = 0
    for band, rows in seen.items():
        for kinds, before, after, _ in rows:
            assert after == before, (band, before, after)
            assert "pursuit.moved" not in kinds, (band, kinds)
            checked += 1
    assert checked == 24


def test_control_a_subject_that_is_no_proposition_is_refused():
    w, d, _pid, _ = _argue_world()
    before = dict(w.persons[HEARER].pursuits)
    assert _kinds(_resolve(w, d, _argue("p_other", "ar_np"))) == ["argument.refused"]
    assert w.persons[HEARER].pursuits == before


def test_an_argument_moves_only_the_cares_its_subject_bears_on():
    """ED-FA-0181. Through the fold: lost or won over an aim, the cares that aim serves move and the rest stand; over what somebody is said to have done, nobody cares for anything differently and the argument is won or lost all the same. A house's
    creed bears on what that house's aims serve. And nobody is argued out of a care by somebody who has nothing to say for it."""
    fx = P.DEFAULT_FIXTURES
    assert PQ.cares_at_issue("goal_crown_peninsular_sovereignty", fx) == set(goal("goal_crown_peninsular_sovereignty", fx).pursuits) <= PQ.cares_at_issue("fac_valorsmark", fx) and PQ.cares_at_issue("homage:a:b", fx) == frozenset()
    seen = set()
    for i in range(12):
        for topic in ("aim", "fact"):
            w, d, pid, (a, b) = _argue_world()
            if topic == "fact":
                pid = "prop:said"
                w.propositions[pid] = Proposition(pid, "HOLDS", ARGUER, "news.told", True, 0)
            for who in (ARGUER, HEARER):
                w.persons[who].pursuits["scholastics"] = 0.9 if who == HEARER else 0.1
            w.persons[HEARER].pursuits["stewardship"] = 0.5
            before = {who: dict(w.persons[who].pursuits) for who in (ARGUER, HEARER)}
            kind = _kinds(_resolve(w, d, _argue(pid, f"at_{i}")))[0]
            moved = {(who, e) for who in before for e in before[who] if before[who][e] != w.persons[who].pursuits[e]}
            loser = {"argument.won": HEARER, "argument.lost": ARGUER}.get(kind)
            assert moved == ({(loser, a), (loser, b)} if topic == "aim" and loser else set()), (topic, kind, moved)
            seen.add((topic, kind))
    assert {(t, k) for t in ("aim", "fact") for k in ("argument.won", "argument.lost")} <= seen, seen


def test_argued_pursuits_moves_only_held_keys_and_needs_a_moving_band():
    """The reader alone, on planted persons: a pursuit the hearer does not hold is never minted; Partial
    and Failure move nothing; Overwhelming moves twice as far as Success (the one ladder)."""
    a, b, c = sorted(PURSUITS)[:3]
    h, r, over = Person("h", "h"), Person("r", "r"), frozenset((a, b, c))
    h.pursuits, r.pursuits = {a: 0.2, b: 0.0}, {a: 1.0, c: 1.0}
    s = PQ.argued_pursuits(h, r, DEGREE_STEP["Success"], 0.1, over)       # B27.05: the signature takes the steps, no band label
    o = PQ.argued_pursuits(h, r, DEGREE_STEP["Overwhelming"], 0.1, over)
    assert set(s) == {a, b} and s[b] == 0.0, s
    assert s[a] == pytest.approx(0.2 + 0.1 * 1 * 0.8) and o[a] == pytest.approx(0.2 + 0.1 * 2 * 0.8)
    assert PQ.argued_pursuits(h, r, DEGREE_STEP["Partial"], 0.1, over) is None
    assert PQ.argued_pursuits(h, r, DEGREE_STEP["Failure"], 0.1, over) is None


# ======================================================================================
# 4 -- TRAIN: SIGMA._POOL_OF VARIES BY PERSON, WHERE A CASE NAMES A VOCATION (NPC-088)
# ======================================================================================

def _npc088():
    from ..harness import corpus_run as C
    from ..harness import run_cases as R
    npc = {c["id"]: c for c in R.load_cases("NPC")}
    w = C.build_at(npc["NPC-088"], seed=0)
    d = SeasonDriver(w)
    d.matter(mint_token(w, WriteClass.MATTER), [])
    return w, d


CARIN = "p_a"


def test_faculty_varies_by_person_once_train_raises_carins_vocation():
    w, d = _npc088()
    fx = w.fixtures
    carin = w.persons[CARIN]
    # B01a: the corpus seats a drawn sheet; Carin's sheet is fixed low here, key by key, so her pool is her rank over a known
    # governing score (B05.25: the pool is the governing attributes' mean PLUS the rank); the others keep theirs.
    carin.attributes = {k: 1 for k in carin.attributes}
    assert carin.capability == {"copying": 3}, carin.capability
    others = [p for pid, p in sorted(w.persons.items()) if pid != CARIN and not p.capability]
    assert others, "no person without a capability to compare against"
    assert not _formed(w, CARIN, "train", CARIN)          # ED-FA-0158: nobody teaches themselves
    teacher = others[0]
    teacher.capability = {"copying": 5}                    # ED-FA-0168: who offers a skill has some of it
    cands = [c for c in _formed(w, teacher.id, "train", CARIN) if c.operands.get("kind") == "copying"]
    assert len(cands) == 1, [c.operands for c in cands]
    teacher.capability, carin.capability = {"copying": 5}, {"copying": 2}
    before = sigma.faculty(w, carin, "forge")
    assert _kinds(_resolve(w, d, Act(id="tr_c", actor=teacher.id, verb="train", payload={"subject": CARIN, "kind": "copying"}))) == ["capability.raised"]
    teacher.capability = {}
    assert carin.capability == {"copying": 3}
    pools = {p.id: sigma.faculty(w, p, "forge") for p in [carin, *others]}
    assert pools[CARIN] == before + 1, (pools, before)
    assert len(set(pools.values())) > 1, pools


def test_a_planted_addend_registered_through_faculty_is_read_by_the_roll_and_the_odds(monkeypatch):
    """CP-T01-01's falsifier: the registry is what `faculty` sums, so a rename that ignored it would
    not see this addend. It is read by the dealt record (`contest_input`) and by the person's own odds
    (`odds_of` mode (b)), the two ways the pool is read; and it moves nobody who is not its subject."""
    w, _d = _npc088()
    carin = w.persons[CARIN]
    other = next(p for pid, p in sorted(w.persons.items()) if pid != CARIN and not p.capability)
    base = {p.id: sigma.faculty(w, p, "carry") for p in (carin, other)}
    arrest = sigma.faculty(w, carin, "arrest")                           # B24.10: `arrest` for `determine`, which proceeds and is never pooled
    monkeypatch.setattr(pool, "POOL_ADDENDS", list(pool.POOL_ADDENDS))
    sigma.register_pool_addend(lambda w_, p, verb: 2 if (p.id == CARIN and verb == "carry") else 0)
    assert sigma.faculty(w, carin, "carry") == base[CARIN] + 2
    assert sigma.faculty(w, other, "carry") == base[other.id]            # keyed by the person it names
    # the addend names a verb: her `arrest` pool is unmoved (B05.99: it reads her drawn sheet since B05.25, no longer
    # `pool_default`, so it is compared with itself before the addend)
    assert sigma.faculty(w, carin, "arrest") == arrest
    inp = sigma.contest_input(w, [CARIN], verb="carry", subject=other.id, room=None, examined=None)
    assert inp.pool == base[CARIN] + 2, inp.pool


def test_a_person_offers_to_teach_what_they_know_and_not_to_a_pupil_they_believe_their_equal():
    """ED-FA-0168. Nobody offers a skill they have no rank in; any rank will do; one who believes the pupil has as much, or has all that lessons teach, offers no lesson in it; and one who knows nothing of the
    pupil's skill, or takes it for less, does."""
    w, _d = _npc088()
    other = next(pid for pid, p in sorted(w.persons.items()) if pid != CARIN and not p.capability)
    p = w.persons[other]

    def offers(cap, believed=None):
        p.capability = dict(cap)
        p.ledger = [c for c in p.ledger if c.id != "c_skill"]
        if believed is not None:
            p.ledger.append(Claim("c_skill", other, CARIN, PQ.CAPABILITY_CLAIM + "copying", believed, w.tick, "told_by", 90, "own"))
        return {c.operands.get("kind") for c in _formed(w, other, "train", CARIN)}
    assert offers({}) == offers({"copying": 0}) == set()
    assert offers({"copying": 1}) == {"copying"}
    assert offers({"copying": 9, "argue": 1}, believed=None) == {"copying", "argue"}
    assert offers({"copying": 2, "argue": 1}, believed=1) == {"copying", "argue"}
    assert offers({"copying": 2, "argue": 1}, believed=2) == {"argue"}
    assert offers({"copying": 9}, believed=w.fixtures.get("lesson_ceiling")) == set()


def test_p11_still_fails_where_any_other_act_is_closed_to_the_unskilled(monkeypatch):
    """ED-FA-0168's exception is teaching's alone: the probe passes as the game stands, and fails once one more act asks for a rank, or teaching stops asking."""
    from ..harness import probes as PR
    real = PR.decision.opening_set
    assert "but `train`" in PR.p11()

    def planted(extra, teach=True, rank=1):
        def opening(p, v, q, fx):
            skilled = max(p.capability.values()) >= rank
            kept = [c for c in real(p, v, q, fx) if skilled or c.verb != extra]
            if not teach and not skilled:
                p.capability = {k: 1 for k in p.capability}
                kept = real(p, v, q, fx)
            return kept
        return opening
    some = next(c.verb for c in _formed_any(PR) if c.verb != "train")
    for plant in (planted(some), planted(some, rank=2), planted(None, teach=False)):
        monkeypatch.setattr(PR.decision, "opening_set", plant)
        with pytest.raises(AssertionError, match="beyond teaching"):
            PR.p11()


def _formed_any(PR):
    w = PR.tiny_world()
    q = PR.Question("q:any", "need", ("rec_writ",))
    return PR.decision.opening_set(w.persons["p_low"], PR.View("p_low", [], w.fixtures.get("view_k"), q), q, w.fixtures)


# REM-30 (v10 B10-10) landed CP-T01-01's four deferred `verb_capability` rows: `argue: "argue"`, and `research`,
# `examine`, `surveil: "inquiry"`. They are VALUES of the table, so they ARE the vocation range
# (`VOCATIONS = frozenset(VERB_CAPABILITY.values())`); the one roster is the owner, there is no second list.

def _train_kinds(w, pid):
    return sorted(c.operands.get("kind") for c in _formed(w, pid, "train", next(x for x in sorted(w.persons) if x != pid)))


def test_train_forms_one_candidate_per_vocation_including_argue_and_inquiry(monkeypatch):
    """THE FALSIFIER AND ITS CONTROL: Carin forms `train` carrying each vocation in the range, so the two
    keys the rows add are formed; with the `inquiry` rows removed (the planted failure) or the `argue` row
    removed, that kind is not formed and the others are."""
    w, _d = _npc088()
    w.persons[CARIN].capability = {k: 1 for k in VERBS.VOCATIONS}        # one who knows a little of everything (ED-FA-0168)
    assert _train_kinds(w, CARIN) == sorted(VERBS.VOCATIONS) and len(VERBS.VOCATIONS) > 2
    monkeypatch.setattr(OPT, "VOCATIONS", VERBS.VOCATIONS - {"inquiry"})
    assert _train_kinds(w, CARIN) == sorted(VERBS.VOCATIONS - {"inquiry"})
    monkeypatch.setattr(OPT, "VOCATIONS", VERBS.VOCATIONS - {"argue"})
    assert _train_kinds(w, CARIN) == sorted(VERBS.VOCATIONS - {"argue"})


def test_a_pupil_whose_vocation_reads_argue_or_inquiry_is_trained_and_faculty_follows(monkeypatch):
    """Before the rows `train` on a pupil holding `argue` or `inquiry` was refused at the effect (the key was
    outside `VOCATIONS`); after, it raises it by one and `faculty` reads the raised key for the verbs that
    name it (`argue`; `research`, `examine`, `surveil`) while a verb of another key still reads the default."""
    from ..data.verbs import VERB_CAPABILITY
    from ..loop import effects_combat as EC
    w, d = _npc088()
    pupil = next(pid for pid, p in sorted(w.persons.items()) if pid != CARIN and not p.capability)
    w.persons[pupil].capability = {"argue": 1, "inquiry": 2}
    w.persons[CARIN].capability = {"argue": 5, "inquiry": 5}        # a lesson needs a better teacher (ED-FA-0158)
    # B01a.99 (every person's attributes are drawn, a population change): the drawn pupil (p_b) reads acuity 5 and charisma 4,
    # above the keys raised here (4, 3), so `faculty`'s `max(attribute, key)` would hide the key this test observes (read:
    # inquiry verbs 5, `argue`/`determine` 4). The pupil is planted with no sheet, as the test's subject is the key.
    w.persons[pupil].attributes = {}
    default = w.fixtures.get("pool_default")
    with monkeypatch.context() as m:                    # the planted failure: the `inquiry` rows removed
        m.setattr(EC, "VOCATIONS", VERBS.VOCATIONS - {"inquiry"})
        refused = _resolve(w, d, Act(id="tr_inq0", actor=CARIN, verb="train",
                                      payload={"subject": pupil, "kind": "inquiry"}))
    assert _kinds(refused) == ["train.refused"] and w.persons[pupil].capability["inquiry"] == 2
    assert _kinds(_resolve(w, d, Act(id="tr_inq1", actor=CARIN, verb="train",
                                      payload={"subject": pupil, "kind": "inquiry"}))) == ["capability.raised"]
    assert _kinds(_resolve(w, d, Act(id="tr_arg1", actor=CARIN, verb="train",
                                      payload={"subject": pupil, "kind": "argue"}))) == ["capability.raised"]
    assert w.persons[pupil].capability == {"argue": 2, "inquiry": 3}
    p = w.persons[pupil]
    inquiries = [v for v, k in VERB_CAPABILITY.items() if k == "inquiry"]
    # B11 lane A: `interrogate` drew on `inquiry` (3 -> 4 verbs; it proceeds since B24p.19 and is no pool) and `determine` on `argue` (it rolled `pool_default`)
    # B05.99 re-pin (B05.25, B05.23): the pool is the governing score (the untrained score: no sheet) + the rank + the base 6;
    # was the key alone ({4}; 3)
    add = w.fixtures.get("pool_add")
    # B07.01 (UNDECIDED (11) (iv)): `survey` and `reconstruct` now name `inquiry` too (4 -> 6 verbs); the pinned
    # SET, not a count, so a verb leaving or joining the skill is a named change here
    # B25.14: `interview` is drawn (a contest on `inquiry`, `contest_owed` left), so it names the skill too (6 -> 7 verbs)
    assert set(inquiries) == {"examine", "interrogate", "interview", "research", "surveil", "survey", "reconstruct"}     # the key's verbs, the proceeding's `interrogate` among them
    inquiries = [v for v in inquiries if not VERB_TABLE[v].proceeds]                                     # B24p.99: the pool is read where the verb rolls the single roll
    assert {sigma.faculty(w, p, v) for v in inquiries} == {default + 3 + add}
    assert sigma.faculty(w, p, "confer") == default + 2 + add            # ED-FA-0158: winning somebody over for a post draws on `argue`
    assert sigma.faculty(w, p, "arrest") == default + add
    # a verb drawing on no vocation still rolls the untrained pool
    assert sigma.faculty(w, p, "move") == default + add, "a verb drawing on no vocation still rolls the default"


def test_the_three_train_candidates_on_one_subject_get_three_act_ids():
    """The vocation is part of `train`'s act id (`data/verbs.py::act_key`): the three Candidates formed on the same
    subject mint three ids, and all three fold in one deliberation; without it they share `(actor, verb,
    subject)` and `state/acts.py` refuses the second (the failure this test was written on, seed 0 season 1)."""
    w, d = _npc088()
    w.persons[CARIN].capability = {k: 1 for k in VERBS.VOCATIONS}        # one who knows a little of everything (ED-FA-0168)
    acts = _acts(w, CARIN, _formed(w, CARIN, "train", next(x for x in sorted(w.persons) if x != CARIN)))
    assert len(acts) == len({a.id for a in acts}) == len(VERBS.VOCATIONS), [a.id for a in acts]
    assert VERBS.act_key("train", CARIN, {"kind": "argue"}) != VERBS.act_key("train", CARIN, {"kind": "inquiry"})
    assert VERBS.act_key("tend", CARIN, {"kind": "argue"}) == CARIN, "another row's id is untouched"
    assert len(_resolve(w, d, *acts)) >= 3


def test_a_vocation_sourced_line_naming_no_capability_writer_is_refused_at_load():
    assert VERBS._load_vocation_sourced({"train": "kind"}) == VERBS.VOCATION_SOURCED == {"train": "kind"}
    for planted in ({"tend": "kind"}, {"train": "no_such_operand"}, {"no_such_verb": "kind"}):
        with pytest.raises(Forbidden, match="vocation_sourced"):
            VERBS._load_vocation_sourced(planted)
