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
     a pupil holding none is refused at the effect and nothing is minted; the formation is the same
     whatever the actor's capability (#353 §9.2, probe P11) -- J-13 (iii)'s *"forms ... only where"*
     half is NOT built, because it would be a capability gate (the receipt names this).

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
from ..data.matrix import MATRIX, MATRIX_RETIRED, WriteClass
from ..data.rosters import DEGREE_STEP, PURSUIT_AXES, PURSUITS, table, table_meta
from ..data.verbs import KIND_VERB, VERB_TABLE
from ..decision import assemble
from ..decision import options as OPT
from ..decision.options import opening_set
from ..gaps import Forbidden
from ..harness import probes as P
from ..loop import resolve as _resolve_mod
from ..loop.driver import SeasonDriver, mint_token, resolvable_verbs
from ..queries import person_q as PQ
from ..seam.wrappers import pool, sigma
from ..state.carriers import Act, Person, Question, StateChange
from .test_in10_record_operands import _acts, _resolve

pytestmark = pytest.mark.flat_fold

NEW = ("argue", "sabotage", "tend", "train")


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

def test_the_four_rows_are_resolvable_and_argue_stays_uncelled():
    assert set(NEW) <= set(resolvable_verbs())
    cells, uncelled = table("alignment"), table_meta("alignment")["uncelled"]
    for v in NEW:
        if v in ("sabotage", "tend", "train"):      # B45.01 (R06.ch): celled, no longer declared uncelled
            assert not str(uncelled.get(v) or "").strip(), v
            assert [ax for ax in PURSUIT_AXES if v in cells[ax]], v
            continue
        assert str(uncelled.get(v) or "").strip(), v
        assert not [ax for ax in PURSUIT_AXES if v in cells[ax]], v
    assert VERB_TABLE["sabotage"].writes == ("Site.condition",) and not VERB_TABLE["sabotage"].counterparty
    assert VERB_TABLE["tend"].writes == ("Person.body",)
    assert VERB_TABLE["train"].writes == ("Person.capability",)
    assert VERB_TABLE["argue"].contests == "a proposition" and VERB_TABLE["argue"].counterparty == "to"


def test_capability_is_unretired_with_its_producer_and_pursuit_moved_is_a_shared_kind():
    assert ("Person", "capability") in MATRIX and ("Person", "capability") not in MATRIX_RETIRED
    assert not MATRIX[("Person", "capability")].unproduced
    assert not MATRIX[("Person", "pursuits")].unproduced, "SC-02 22b step 24 struck it; nothing left"
    emitters = sorted(v for v, r in VERB_TABLE.items() if "pursuit.moved" in set(r.emits))
    assert emitters == ["argue", "determine"], emitters
    assert "pursuit.moved" not in KIND_VERB, "a second emitter makes the kind shared"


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
    fx = P.DEFAULT_FIXTURES if shift is None else P.DEFAULT_FIXTURES.sweep("pursuit_shift", shift)
    w, d = _world(fx)
    a, b = sorted(PURSUITS)[:2]
    w.persons[ARGUER].pursuits = {a: 0.9, b: 0.1}
    w.persons[HEARER].pursuits = {a: 0.1, b: 0.9}
    from ._utter_helpers import utter_logged          # B25.06: `utter` is typed (`holds`) and drawn -- the act names its subject (the speaker, the effect's default), holds a claim on it, and folds at the undrawn band
    out = utter_logged(w, d, Act(id="ar_u", actor=ARGUER, verb="utter", payload={"subject": ARGUER}))
    assert _kinds(out) == ["proposition.uttered"]
    return w, d, "prop:ar_u", (a, b)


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


def test_argued_pursuits_moves_only_held_keys_and_needs_a_moving_band():
    """The reader alone, on planted persons: a pursuit the hearer does not hold is never minted; Partial
    and Failure move nothing; Overwhelming moves twice as far as Success (the one ladder)."""
    a, b, c = sorted(PURSUITS)[:3]
    h, r = Person("h", "h"), Person("r", "r")
    h.pursuits, r.pursuits = {a: 0.2, b: 0.0}, {a: 1.0, c: 1.0}
    s = PQ.argued_pursuits(h, r, DEGREE_STEP["Success"], 0.1)       # B27.05: the signature takes the steps, no band label
    o = PQ.argued_pursuits(h, r, DEGREE_STEP["Overwhelming"], 0.1)
    assert set(s) == {a, b} and s[b] == 0.0, s
    assert s[a] == pytest.approx(0.2 + 0.1 * 1 * 0.8) and o[a] == pytest.approx(0.2 + 0.1 * 2 * 0.8)
    assert PQ.argued_pursuits(h, r, DEGREE_STEP["Partial"], 0.1) is None
    assert PQ.argued_pursuits(h, r, DEGREE_STEP["Failure"], 0.1) is None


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
    before = sigma.faculty(w, carin, "utter")
    cands = [c for c in _formed(w, CARIN, "train", CARIN) if c.operands.get("kind") == "copying"]
    assert len(cands) == 1, [c.operands for c in cands]
    (act,) = _acts(w, CARIN, cands)
    assert act.payload["kind"] == "copying"
    assert _kinds(_resolve(w, d, act)) == ["capability.raised"]
    assert carin.capability == {"copying": 4}
    pools = {p.id: sigma.faculty(w, p, "utter") for p in [carin, *others]}
    # B05.99 re-pin (B05.25's pool, B05.23's base 6): Carin is governing 1.0 + rank 4 + 6, one die over her pool before the
    # training (was 4, the key alone); the persons without a key read their drawn sheets' means + 6: {p_b: 10.0, p_c: 9.0}
    # (was {3, 2}, the larger of attribute and key)
    assert pools[CARIN] == 11.0 == before + 1, (pools, before)
    # B06.99 re-pin (B06.04: the keyed mix draws the sheets; a stream change, not a balance change): {p_b: 11.5, p_c: 9.5}
    # (was {9.0, 10.0}). B24p.99: read on `carry` (charisma + grace; `tell`, which was acuity + attunement, proceeds and is no pool), the same
    # drawn sheets give {p_b: 10.5, p_c: 11.0}: a different verb reads a different mean of the same two persons' scores
    # B28.04 (#747) makes `carry` a petition carried by a draw, `capability: none`, so no rank enters its pool: read on `utter` (charisma, `capability: copying`)
    assert {pools[p.id] for p in others} == {10.0, 11.0}, pools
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


def test_capability_gates_no_train_the_formation_never_reads_the_actors_capability():
    """#353 §9.2 / probe P11: the option set does not move with the actor's capability -- none, a zeroed
    key, a high one. So J-13 (iii) is built as its WRITE half (the effect), never as a formation gate."""
    w, _d = _npc088()
    other = next(pid for pid, p in sorted(w.persons.items()) if pid != CARIN and not p.capability)
    seen = []
    for cap in ({}, {"copying": 0}, {"copying": 9}):
        w.persons[other].capability = dict(cap)
        seen.append(sorted((c.subject, c.operands.get("kind")) for c in _formed(w, other, "train", other)))
    assert seen[0] and seen[0] == seen[1] == seen[2], seen


# REM-30 (v10 B10-10) landed CP-T01-01's four deferred `verb_capability` rows: `argue: "argue"`, and `research`,
# `examine`, `surveil: "inquiry"`. They are VALUES of the table, so they ARE the vocation range
# (`VOCATIONS = frozenset(VERB_CAPABILITY.values())`); the one roster is the owner, there is no second list.

def test_the_four_verb_capability_rows_resolve_and_are_the_vocation_range():
    from ..data.verbs import VERB_CAPABILITY
    assert {v: VERB_CAPABILITY.get(v) for v in ("argue", "research", "examine", "surveil")} == {
        "argue": "argue", "research": "inquiry", "examine": "inquiry", "surveil": "inquiry"}
    # CR-20: the range is closed over the skill definition rows (B05.25 deleted the derived `VOCATION_ATTRIBUTE` map with the
    # rows' `base:` column, so the closure is read on the one definition, `descriptors.CAPABILITIES`; a literal set here is
    # flagged by `test_jordan_no_definition_is_hardcoded_in_a_body` (retired)).
    from engine.substrate import descriptors
    # v11 CP-T03-04: `arms` (`fight`/`accept`/`capture`) joins the range, three -> four.
    assert VERBS.VOCATIONS == set(VERB_CAPABILITY.values()) and VERBS.VOCATIONS <= set(descriptors.CAPABILITIES)
    assert len(VERBS.VOCATIONS) == 6    # B12c.06: + `healing` (`tend`'s skill); B22.31: + `command` (`raze`'s skill)


def _train_kinds(w, pid):
    return sorted(c.operands.get("kind") for c in _formed(w, pid, "train", pid))


def test_train_forms_one_candidate_per_vocation_including_argue_and_inquiry(monkeypatch):
    """THE FALSIFIER AND ITS CONTROL: Carin forms `train` carrying each vocation in the range, so the two
    keys the rows add are formed; with the `inquiry` rows removed (the planted failure) or the `argue` row
    removed, that kind is not formed and the others are."""
    w, _d = _npc088()
    assert _train_kinds(w, CARIN) == sorted(VERBS.VOCATIONS) and len(_train_kinds(w, CARIN)) == 6   # v11 CP-T03-04: + `arms`; B12c.06: + `healing`; B22.31: + `command`
    monkeypatch.setattr(OPT, "VOCATIONS", VERBS.VOCATIONS - {"inquiry"})
    assert _train_kinds(w, CARIN) == ["argue", "arms", "command", "copying", "healing"]
    monkeypatch.setattr(OPT, "VOCATIONS", VERBS.VOCATIONS - {"argue"})
    assert _train_kinds(w, CARIN) == ["arms", "command", "copying", "healing", "inquiry"]


def test_a_pupil_whose_vocation_reads_argue_or_inquiry_is_trained_and_faculty_follows(monkeypatch):
    """Before the rows `train` on a pupil holding `argue` or `inquiry` was refused at the effect (the key was
    outside `VOCATIONS`); after, it raises it by one and `faculty` reads the raised key for the verbs that
    name it (`argue`; `research`, `examine`, `surveil`) while a verb of another key still reads the default."""
    from ..data.verbs import VERB_CAPABILITY
    from ..loop import effects_combat as EC
    w, d = _npc088()
    pupil = next(pid for pid, p in sorted(w.persons.items()) if pid != CARIN and not p.capability)
    w.persons[pupil].capability = {"argue": 2, "inquiry": 3}
    # B01a.99 (every person's attributes are drawn, a population change): the drawn pupil (p_b) reads acuity 5 and charisma 4,
    # above the keys raised here (4, 3), so `faculty`'s `max(attribute, key)` would hide the key this test observes (read:
    # inquiry verbs 5, `argue`/`determine` 4). The pupil is planted with no sheet, as the test's subject is the key.
    w.persons[pupil].attributes = {}
    default = w.fixtures.get("pool_default")
    with monkeypatch.context() as m:                    # the planted failure: the `inquiry` rows removed
        m.setattr(EC, "VOCATIONS", VERBS.VOCATIONS - {"inquiry"})
        refused = _resolve(w, d, Act(id="tr_inq0", actor=CARIN, verb="train",
                                      payload={"subject": pupil, "kind": "inquiry"}))
    assert _kinds(refused) == ["train.refused"] and w.persons[pupil].capability["inquiry"] == 3
    assert _kinds(_resolve(w, d, Act(id="tr_inq1", actor=CARIN, verb="train",
                                      payload={"subject": pupil, "kind": "inquiry"}))) == ["capability.raised"]
    assert _kinds(_resolve(w, d, Act(id="tr_arg1", actor=CARIN, verb="train",
                                      payload={"subject": pupil, "kind": "argue"}))) == ["capability.raised"]
    assert w.persons[pupil].capability == {"argue": 3, "inquiry": 4}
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
    assert {sigma.faculty(w, p, v) for v in inquiries} == {default + 4 + add}
    # B24.10 REPOINT: `determine` was the `argue` key's pooled roll (B24p.99: `argue` proceeds); it proceeds now, so no pooled verb names `argue`: the rank
    # reaches the dice through the proceeding's `Present.rank` (`sigma._rank_key`), and a pooled verb of another key (`arrest`, `arms`) reads the default
    # B25.16: `construe` (a reading of a writ, drawn against its plain terms) was the one pooled verb that names `argue`; B32.26: `pardon` (drawn, on `determine`'s skill) is the second;
    # B28.06: `challenge` (the issue, drawn) is the third
    assert sorted(v for v, k in VERB_CAPABILITY.items() if k == "argue" and not VERB_TABLE[v].proceeds) == ["challenge", "construe", "pardon"]
    assert sigma.faculty(w, p, "arrest") == default + add
    # a verb drawing on no vocation still rolls the untrained man's pool (B05.25: `conceal`, was `lie`; a brute verb like `transfer` rolls nothing)
    assert sigma.faculty(w, p, "conceal") == default + add, "a verb drawing on no vocation still rolls the default"


def test_the_three_train_candidates_on_one_subject_get_three_act_ids():
    """The vocation is part of `train`'s act id (`data/verbs.py::act_key`): the three Candidates formed on the same
    subject mint three ids, and all three fold in one deliberation; without it they share `(actor, verb,
    subject)` and `state/acts.py` refuses the second (the failure this test was written on, seed 0 season 1)."""
    w, d = _npc088()
    acts = _acts(w, CARIN, _formed(w, CARIN, "train", CARIN))
    assert len(acts) == 6 and len({a.id for a in acts}) == 6, [a.id for a in acts]   # v11 CP-T03-04: four with `arms`; B12c.06: five with `healing`; B22.31: six with `command`
    assert VERBS.act_key("train", CARIN, {"kind": "argue"}) != VERBS.act_key("train", CARIN, {"kind": "inquiry"})
    assert VERBS.act_key("tend", CARIN, {"kind": "argue"}) == CARIN, "another row's id is untouched"
    assert len(_resolve(w, d, *acts)) >= 3


def test_a_vocation_sourced_line_naming_no_capability_writer_is_refused_at_load():
    assert VERBS._load_vocation_sourced({"train": "kind"}) == VERBS.VOCATION_SOURCED == {"train": "kind"}
    for planted in ({"tend": "kind"}, {"train": "no_such_operand"}, {"no_such_verb": "kind"}):
        with pytest.raises(Forbidden, match="vocation_sourced"):
            VERBS._load_vocation_sourced(planted)
