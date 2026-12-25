"""v11 CP-T03-07 -- A LASTING MARK: THE BODY CEILING (P32).

(i) `Person.body_ceiling: int`, built at `condition_scale`. (ii) A party who survives a fight at the engine's deepest
gate short of felling -- `wounds >= max_wounds` on his lifted tracker -- has his ceiling fall to one below the next
`band_floors["body"]` floor beneath it (`loop/effects_combat.py::marked_ceiling`: 1000 -> 799 -> 499 -> 99, as many
marks as the body has floors), and his written body is held under it. (iii) Every raiser of `body` heals toward
`body_ceiling`: `_eff_tend` at HEAD (the one raiser; CP-T10-04 is unbuilt). (iv) `body_mark_model in {none,
deepest_gate, drawn}`, SHIPPED `drawn` by B98.04 on REM-52's precedent (`body_step`) [ASSUMPTION; medium; Jordan to correct;
revert: deepest_gate].

  FALSIFIER: a survivor at `wounds == max_wounds` holds 799; `tend` on him at body 250 restores him to 799 where the
  same `tend` on an unmarked man restores 1000 (`_eff_tend` at HEAD restores the WHOLE headroom: there is no
  `tend_share` -- that term is CP-T10-04's, unbuilt, so the home's 524/625 arithmetic is not this item's; AM-C-06
  moved it to CP-T10-04's exit). His `budget` sits one below whole (799 is under the 800 floor).
  MUTATION (executed below): a `tend` that heals to `condition_scale` lifts him past 799 -- red.
  ASYMMETRY GUARD (`CLAUDE.md` §0.1 pt 1, `tests/valoria/test_morale_write_sweep.py`'s shape): every bare `body`
  write outside tests and harness is registered in `_BODY_WRITES` with how it stands to the ceiling; a RAISER's
  function must read `body_ceiling` and not `condition_scale`. A new write fails until it is registered.
  CONTROL: `body_mark_model: none` marks nobody. The field is a SCHEMA mover (every Person's canonical encoding).
  The realm hashes are `_realm_goldens.py`'s.
"""
from __future__ import annotations

import ast
import pathlib
import re

import pytest

from ..data.fixtures import DEFAULT_FIXTURES
from ..data.matrix import MATRIX, Step, WriteClass
from ..data.rosters import BODY_MARK_MODELS, WOUNDED
from ..data.verbs import VERB_TABLE
from ..decision.budget import body_band_penalty
from ..harness import probes as P
from ..loop import effects_combat as EC
from ..loop.driver import SeasonDriver, mint_token
from ..seam import Resolution, degree_of
from ..state.carriers import Act, Person
from ._scar_helpers import party_state
from .test_in12_step9 import _tend_acts, _world
from .test_in10_record_operands import _resolve

ACTOR, SUBJECT = "p_low", "p_mid"          # `tiny_world`: co-located, a `fight` between them is admitted
CEILING = "body_ceiling"


def _floors():
    return DEFAULT_FIXTURES.get("band_floors")["body"].values()


def _fight(w, subject_state, actor_state=None, aid="cp307"):
    """`ACTOR` fights `SUBJECT` through the real fold and gate at RESOLVE, the band minted by `degree_of`."""
    d = SeasonDriver(w)
    w.step = Step.RESOLVE
    w.frozen = False
    raw = {"wound_state": {SUBJECT: subject_state, ACTOR: actor_state or party_state()}}
    res = Resolution(degree_of(raw, SUBJECT, w.fixtures), raw)
    out = d._fold(w, mint_token(w, WriteClass.ACTS), Act(id=aid, actor=ACTOR, verb="fight",
                                                         payload={"subject": SUBJECT}), res)
    w.log.extend(out)
    return res, out


DEEPEST = dict(wounds=3, max_wounds=3, full=10, left=4)     # standing, at the deepest gate: body 1000 -> 400
SHALLOW = dict(wounds=2, max_wounds=3, full=10, left=4)     # standing, one gate short of it
#: The arm the deepest-gate tests name, planted: the shipped `drawn` marks once only where its keyed roll lands Partial.
GATE = DEFAULT_FIXTURES.sweep("body_mark_model", "deepest_gate")


# ---- (i) the field, the row, the cells --------------------------------------------------------------------------

def test_the_field_is_built_at_condition_scale_and_has_one_row_and_three_writers():
    assert Person("x", "X").body_ceiling == DEFAULT_FIXTURES.get("condition_scale")
    row = MATRIX[("Person", CEILING)]
    assert Step.ENCOUNTER in row.steps and Step.RESOLVE in row.steps and not row.unproduced
    writers = sorted(v for v, r in VERB_TABLE.items() if f"Person.{CEILING}" in r.writes)
    assert writers == ["accept", "capture", "fight"]
    assert "deepest_gate" in BODY_MARK_MODELS                              # `deepest_gate` (CP-T03-07) is swept, one named value away
    assert DEFAULT_FIXTURES.get("body_mark_model") == "drawn", "the shipped arm (B98.04; REM-52's precedent)"


def test_marked_ceiling_walks_the_body_floors_and_stops_below_the_last():
    seen, c = [], DEFAULT_FIXTURES.get("condition_scale")
    for _ in range(len(list(_floors())) + 2):
        c = EC.marked_ceiling(c, _floors())
        seen.append(c)
    assert seen == [799, 499, 99, 99, 99]


# ---- (ii) the mark, written by the fight ------------------------------------------------------------------------

def test_a_survivor_at_the_deepest_gate_holds_799_and_a_shallower_one_is_unmarked():
    w = P.tiny_world(GATE)
    res, out = _fight(w, party_state(**DEEPEST))
    assert res.degree == WOUNDED and SUBJECT in w.persons
    p = w.persons[SUBJECT]
    assert (p.body_ceiling, p.body) == (799, 400)
    assert "body.changed" in [e.kind for e in out]
    assert w.persons[ACTOR].body_ceiling == DEFAULT_FIXTURES.get("condition_scale"), "the untouched party is unmarked"
    w2 = P.tiny_world(GATE)
    _fight(w2, party_state(**SHALLOW))
    assert (w2.persons[SUBJECT].body_ceiling, w2.persons[SUBJECT].body) == (1000, 400)


def _held_under_ceiling():
    """The 900-body fight held under 799: `(ceiling, body, [v of every (SUBJECT, "body", v) on body.changed])`."""
    w = P.tiny_world(GATE)
    _, out = _fight(w, party_state(wounds=3, max_wounds=3, full=10, left=9))     # 1000 * 9 // 10 = 900, above 799
    p = w.persons[SUBJECT]
    seen = [o.value for e in out if e.kind == "body.changed"
            for o in e.observed if (o.subject, o.predicate) == (SUBJECT, "body")]
    return p.body_ceiling, p.body, seen


def test_the_written_body_is_held_under_the_ceiling_and_the_observation_reports_it():
    assert _held_under_ceiling() == (799, 799, [799])


def test_a_felled_party_is_not_marked_and_the_marks_stop_at_the_last_floor():
    w = P.tiny_world(GATE)
    _fight(w, party_state(felled=True, wounds=4, max_wounds=3, full=10, left=0))
    assert SUBJECT not in w.persons
    w = P.tiny_world(GATE)
    for n, want in enumerate((799, 499, 99, 99)):
        _fight(w, party_state(**DEEPEST), aid=f"cp307-{n}")
        assert w.persons[SUBJECT].body_ceiling == want


def test_control_none_marks_nobody():
    w = P.tiny_world(DEFAULT_FIXTURES.sweep("body_mark_model", "none"))
    _fight(w, party_state(**DEEPEST))
    assert (w.persons[SUBJECT].body_ceiling, w.persons[SUBJECT].body) == (1000, 400)


def test_an_unregistered_model_refuses():
    w = P.tiny_world(DEFAULT_FIXTURES.sweep("body_mark_model", "no_such_model"))
    with pytest.raises(Exception, match="body-mark model"):
        EC._marks(w, {SUBJECT: 400}, {SUBJECT: party_state(**DEEPEST)})


# ---- (iii) the raiser heals toward the ceiling, and the falsifier -----------------------------------------------

def _tended(ceiling, body=250, share=None):
    """`tend` (computed, through the real resolve) on `SUBJECT` at `body`, his ceiling `ceiling`; `share` sweeps `tend_share` (None: the shipped one)."""
    w, d = _world()
    if share is not None:
        w.fixtures = w.fixtures.sweep("tend_share", share)
    p = w.persons["p_mid"]
    p.body_ceiling, p.body = ceiling, body
    (act,) = _tend_acts(w)
    _resolve(w, d, act)
    return w.persons["p_mid"]


def _falsifier_failures() -> list:
    bad = []
    marked, whole = _tended(799, share=1.0), _tended(DEFAULT_FIXTURES.get("condition_scale"), share=1.0)
    if marked.body != 799:
        bad.append(f"the marked man was tended to {marked.body}, not his ceiling 799")
    if whole.body != 1000:
        bad.append(f"the unmarked man was tended to {whole.body}, not 1000")
    if body_band_penalty(marked, DEFAULT_FIXTURES) != 1 or body_band_penalty(whole, DEFAULT_FIXTURES) != 0:
        bad.append("the marked man's budget does not sit one below whole")
    return bad


# B12c.06: `tend` is drawn on the shipped arm (a share of the headroom at Partial, none at Failure; `test_vm_mat_a_mending.py`), so the two tests that pin the whole
# magnitude, the ceiling a tend heals to, read the flat fold: the band is not what they ask.
@pytest.mark.flat_fold
def test_falsifier_tend_heals_a_marked_man_to_799_and_an_unmarked_one_to_1000():
    assert _falsifier_failures() == []


@pytest.mark.flat_fold
def test_a_fight_then_tend_end_to_end():
    w, d = _world()
    w.fixtures = w.fixtures.sweep("tend_share", 1.0)       # R04.c2d B37p.04: the control, the whole headroom
    _fight(w, party_state(**DEEPEST))
    w.persons[SUBJECT].body = 250
    (act,) = _tend_acts(w)
    _resolve(w, d, act)
    assert w.persons[SUBJECT].body == 799


# ---- the asymmetry guard (CLAUDE.md §0.1 pt 1) ------------------------------------------------------------------

_SEASON = pathlib.Path(EC.__file__).resolve().parents[1]

#: Every bare write of `body` in the season package outside `tests/` and `harness/`, by its stripped text, with how
#: it stands to the ceiling. `lowers`: it never raises a body (a fall, a wound, a death), so the ceiling cannot bind
#: it. `raises`: it raises a body, and its function must heal to `body_ceiling` (checked below). `relays`: the write sets
#: the `after` its caller computed, and a caller raises through it, so EVERY module-level caller of its function must read
#: `body_ceiling` (checked below, one level up; the caller's `condition_scale` is not checked, since the relay's caller may
#: read it for another term). Anything else fails.
_BODY_WRITES = {
    # `_eff_kill`'s `_wound`: the body `_harm` left, already held under the mark's ceiling (`_marks`).
    "w.persons[pid].body = body": "lowers",
    # `_eff_march`: the losing side's casualties, `total` and `scaled_by_degree` arms.
    "p.body = 0": "lowers",
    # (B17.03: the loser's own part's share, an integer on `condition_scale` clamped to `0..scale` at the write, so it can only hold
    # or lower a body.)
    "p.body = max(1, int(p.body) * min(scale, max(0, body_share(loser_side, pid))) // scale)": "lowers",
    # `_eff_march` (CR-24, `field_winner_casualties: engine`): the winners' own casualties, `body` only; `win_share` is clamped
    # to `0..scale` at its one write (`min(scale, max(0, mine))`), so the write can only hold or lower a body.
    'p.body = 0 if model == "total" else max(1, int(p.body) * win_share[pid] // scale)': "lowers",
    # `_eff_tend`: a raiser; `whole` is `max(p.body, p.body_ceiling)`.
    "p.body = whole": "raises",
    # `loop/matter.py::_write_body`, the hunger pass's one body write (B12b.14), in the `setattr` form a `.body =` grep misses: it
    # sets the `after` `matter` handed it -- the subsistence fall (`fall.body_after`, a loss) and the fed body's mend (`body_mend`,
    # `min(max(body, body_ceiling), ...)`, a raise to the ceiling), so `matter` must read `body_ceiling`.
    'lambda: setattr(person, "body", after),': "relays",
    # `loop/matter.py`'s road fall (B12b.11, a Failure on the road): `max(0, was - road_step)`, a LOWERING write -- it can only hold
    # or lower a body.
    'lambda traveller=traveller, after=max(0, was - road_step): setattr(traveller, "body", after),': "lowers",
    # `loop/effects_economy.py::_eff_riot` (B38.84), a Failure: the rioter's own body lowered to the next `band_floors.body` floor BENEATH it
    # (`after = max(f for f in floors if f < p.body)`, no write where none lies beneath), so it can only lower a body.
    "p.body = after": "lowers",
    # `loop/matter.py::_card_body_step` (v17 DRW-2), a sickness card: `max(1, was - spell_step)`, a LOWERING write -- it can only hold or lower a body.
    'w.write("body", token, lambda person=person, lowered=max(1, was - step): setattr(person, "body", lowered),': "lowers",
}

_ASSIGN = re.compile(r'^\s*(?:if [^:]+:\s*)?(?:[^;#]*;\s*)*([A-Za-z_][\w.\[\]]*\.body\s*(?:=|-=|\+=)[^=].*?)\s*(?:#.*)?$')
_SETATTR = re.compile(r'setattr\([^,]+,\s*["\']body["\']')


def _scan(text: str) -> list:
    out = []
    for n, line in enumerate(text.splitlines(), 1):
        if line.lstrip().startswith("#"):
            continue
        m = _ASSIGN.match(line)
        if m:
            out.append((n, m.group(1).strip()))
        elif _SETATTR.search(line):
            out.append((n, line.strip()))
    return out


def _season_sources():
    for f in sorted(_SEASON.rglob("*.py")):
        rel = f.relative_to(_SEASON).parts
        if rel[0] in ("tests", "harness"):
            continue
        yield f


def _check_source(text: str, rel: str, found: list, offenders: list) -> int:
    """One source through the guard: appends every scanned write to `found` and every unregistered write or unbounded
    raiser to `offenders`; returns how many registered raisers it checked."""
    tree, raisers = None, 0
    for n, line in _scan(text):
        found.append(line)
        role = _BODY_WRITES.get(line)
        if role is None:
            offenders.append(f"{rel}:{n}: {line}")
            continue
        if role == "raises":
            raisers += 1
            tree = tree or ast.parse(text)
            # the MODULE-LEVEL function holding the write (the effect, not its `perform` closure)
            fn = next(node for node in tree.body
                      if isinstance(node, ast.FunctionDef) and node.lineno <= n <= node.end_lineno)
            nodes = list(ast.walk(fn))
            if not any(isinstance(x, ast.Attribute) and x.attr == CEILING for x in nodes):
                offenders.append(f"{rel}:{n}: raiser `{fn.name}` does not read {CEILING}")
            if any(isinstance(x, ast.Constant) and x.value == "condition_scale" for x in nodes):
                offenders.append(f"{rel}:{n}: raiser `{fn.name}` reads condition_scale")
        elif role == "relays":
            raisers += 1
            tree = tree or ast.parse(text)
            relay = next(node for node in tree.body
                         if isinstance(node, ast.FunctionDef) and node.lineno <= n <= node.end_lineno)
            callers = [node for node in tree.body if isinstance(node, ast.FunctionDef) and node is not relay
                       and any(isinstance(x, ast.Call) and isinstance(x.func, ast.Name) and x.func.id == relay.name for x in ast.walk(node))]
            if not callers:
                offenders.append(f"{rel}:{n}: relay `{relay.name}` has no caller in its module: register what it is")
            for fn in callers:
                if not any(isinstance(x, ast.Attribute) and x.attr == CEILING for x in ast.walk(fn)):
                    offenders.append(f"{rel}:{n}: `{fn.name}` raises through relay `{relay.name}` and does not read {CEILING}")
    return raisers


def test_every_bare_body_write_is_registered_and_every_raiser_heals_to_the_ceiling():
    found, offenders, raisers = [], [], 0
    for f in _season_sources():
        raisers += _check_source(f.read_text(encoding="utf-8"), str(f.relative_to(_SEASON)), found, offenders)
    assert raisers >= 1 and len(found) >= len(_BODY_WRITES), (found, "the guard observed nothing")
    assert sorted(set(found)) == sorted(_BODY_WRITES), ("a registered write is gone; delete its entry", found)
    assert not offenders, ("an unregistered or unbounded `body` write -- register it in _BODY_WRITES with its role, "
                           "and a raiser heals to `body_ceiling`:\n  " + "\n  ".join(offenders))
