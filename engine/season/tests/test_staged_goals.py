"""B10.71 -- a goal's LAST stage can open a MANDATORY question, and the question decides nothing.

THE BUILD: `goals.yaml`'s `goal_stages` row carries `opens: mandatory | ordinary` (default `ordinary`); `world_q.questions_for`
marks the `need` question of an ambition whose row says `mandatory` and whose person stands on the row's LAST stage
(`Question.mandatory`) and sorts the marked question first, ahead of `attention_key`. It forms no act: which act he takes
is still the chooser's draw. No stage row is authored in `goals.yaml` (B10.73 authors the first), so the rows here are
planted through the one seam the B2/B3 tests use (`goals.rows_replaced(goals.parse(doc))`).

  (a) THE LAST STAGE OPENS IT, AND IT DECIDES NOTHING: the planted holder has passed the first stage and not the last; his
      `need` question sorts first and is `mandatory`; the same world with `opens: ordinary` (the control) sorts it second and
      unmarked; and the acts he takes across seeds are not one set of verbs. PLANTED FAILURE: `mandatory` never set reddens
      the first assertion; a mark that fixed his act would collapse the last.
  (b) THE LOADER REFUSES AN `opens` VALUE OUTSIDE THE TWO, naming the row.
"""
from __future__ import annotations

import copy

import pytest

from ..data import goals
from ..decision import make_chooser
from ..gaps import Forbidden
from ..boot.realm import build_realm
from ..harness.probes import tiny_world
from ..loop.driver import SeasonDriver, resolvable_verbs
from ..queries import world_q
from ..state.carriers import Claim, Proposition, Tenure
from ..state.ids import H, draw_factory
from .test_fi_referents import hears_of
from .test_motion import _move, _wronged

SEAT = "off_king"
THRONE = "g_throne"
FIRST = {"form": "existence", "of": "subject", "kind": "Person"}
LAST = {"form": "relation", "of": "subject", "relation": "held_by"}
EHRENWALL = "p_npc_070"          # Ehrenwall, the Loewenritter committed to the shipped throne-security goal (B10.73)
GOAL47 = "goal_lowenritter_throne_security"
KING, MOVER = "p_npc_020", "p_npc_052"


def _doc(opens=None) -> dict:
    stages = [{"id": sid, "term": term, "predicate": copy.deepcopy(cell), "pursuits": {"honour": 1}}
              for sid, term, cell in (("s1", "short", FIRST), ("s2", "long", LAST))]
    row = {"id": "gs_throne", "for": [THRONE], "stages": stages}
    if opens is not None:
        row["opens"] = opens
    return {"goals": [{"id": THRONE, "org": {"faction": "Valorsmark"}, "text": f"{THRONE}, as a predicate",
                       "object": {"kind": "seat_holders", "seats": [SEAT]}, "pursuits": {"stability": 1},
                       "source": "test_staged_goals", "stance": 1}],
            "goal_stages": [row]}


def _world(seed: int):
    """`p_high` is committed to the throne goal, which names whoever holds `off_king` (`p_king`); his own ledger holds the
    first stage's claim and not the last's, so the last stage is the one he stands on. A claim about the king is also
    landed on him, and the king is as dear to him as can be, so the ordinary order puts that claim question ahead of his `need` question (ED-IN-0654)."""
    w = tiny_world()
    w.world_seed = seed
    w.propositions[THRONE] = Proposition(THRONE, "OUGHT", "subj_" + THRONE, f"{THRONE} ought", True, 0)
    w.add_tenure(Tenure("t_king_seat", "p_king", SEAT, "hold", 0))
    w.add_tenure(Tenure("t_commit", "p_high", THRONE, "commit", 0))
    w.persons["p_high"].ledger = [Claim("c_first", "p_high", "p_king", "exists:Person", True, 0, "firsthand", 100, "own")]
    w.persons["p_high"].stance = [("p_king", 1, 5)]
    hears_of(w.persons["p_high"], SEAT, "p_king", when=-2)      # v12 B11.08: who holds the throne is the claims he holds of it, long known
    return w


def _slate(opens):
    w = _world(0)
    with goals.rows_replaced(goals.parse(_doc(opens))):
        return world_q.questions_for(w, w.persons["p_high"])


def _first_acts(seed: int) -> frozenset:
    """The verbs `p_high` attempts in one season of the planted world, the chooser drawing under `seed`."""
    w = _world(seed)
    mint = lambda pid, verb, subj: H(w.world_seed, w.tick, pid, f"act:{verb}:{subj}")
    ch = make_chooser(w.fixtures, mint, verbs=resolvable_verbs(), draw=draw_factory(w.world_seed, lambda: w.tick))
    with goals.rows_replaced(goals.parse(_doc("mandatory"))):
        SeasonDriver(w).season(ch, None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    return frozenset(a.verb for a in w.acts if a.actor == "p_high")


def test_the_last_stage_opens_a_mandatory_question_and_decides_nothing():
    ordinary = _slate("ordinary")
    assert [q.source for q in ordinary] == ["claim_landed", "need"] and not any(q.mandatory for q in ordinary), \
        "the control: with `opens: ordinary` the claim question sorts first and nothing is marked"
    assert [q.source for q in _slate(None)] == ["claim_landed", "need"], "and `ordinary` is the default"
    marked = _slate("mandatory")
    assert [q.source for q in marked] == ["need", "claim_landed"], "the last stage's question sorts first"
    assert [q.mandatory for q in marked] == [True, False], "and only it is marked"
    acts = {_first_acts(seed) for seed in range(4)}
    assert len(acts) > 1, f"the mark fixed his act: the same verbs at every seed, {sorted(next(iter(acts)))}"


def test_arc47_her_duty_to_the_throne_wakes_when_she_hears_of_a_motion_against_the_king():
    """B39.37 -- ARC-47 ON THE REALM (`cases/exercises/ARC-47.yaml`, `goals.yaml: stages_lowenritter_throne_security`). Worlds only: nothing is played but the motion. Per seed 0-2, Ehrenwall:
      * NO NEWS: stands on `watch`, and nothing is marked;
      * NO DANGER TO HIM: the same, where the motion is against somebody else, where it is her own, where the king sets a day for his own court (the same kind of news, naming nobody), and once the word of one has faded;
      * THE NEWS: a member of Parliament the king wronged moves against him, and word of it reaches her: she stands on `resolve`, her `need` question first and the one marked `mandatory`;
      * A LIE: told of a motion nobody moved, she stands where the news puts her -- a step reads a belief, true or not.
    Where she has not heard who holds `off_king` (the `seed_seat_news` draw, H-758) the goal has no referent and nothing is marked on any arm.
    WHAT THIS DOES NOT ASSERT: the act she then takes (H-1204)."""
    armed = 0
    for seed in range(3):
        def reading(*claims, moved=False, by=MOVER, ago=0):
            w = build_realm(seed)
            w.tick += ago
            if moved:
                mover = next(p for p in world_q.members_of(w) if p not in (KING, EHRENWALL))
                _wronged(w, mover, KING)
                _, out = _move(w, mover, KING)
                assert [e.kind for e in out] == ["date.scheduled"], out
                assert [c.touched for c in w.persons[EHRENWALL].ledger if c.subject == mover and c.predicate == "date.scheduled"] == [KING], "word of it reaches her and says against whom"
            p = w.persons[EHRENWALL]
            p.ledger.extend(Claim(f"c_{n}", p.id, by, "date.scheduled", True, w.tick - ago, "told_by", 90, "own", 0, chain=("p_npc_031",), touched=whom) for n, whom in enumerate(claims))
            qs = world_q.questions_for(w, p)
            return {k: s.id for k, s in (world_q.current_stage(w, p, GOAL47) or {}).items()}, [q for q in qs if q.mandatory], qs
        quiet, moved, lied = [reading()], reading(moved=True), reading(KING)
        quiet += [reading("p_npc_050"), reading(KING, by=EHRENWALL), reading(None, by=KING), reading(KING, ago=99)]
        if not quiet[0][0]:
            assert not any(stages or marked for stages, marked, _ in (*quiet, moved, lied)), seed
            continue
        armed += 1
        for stages, marked, qs in quiet:
            assert stages == {KING: "watch"} and marked == [], seed
        for stages, marked, qs in (moved, lied):
            assert stages == {KING: "resolve"}, (seed, stages)
            assert (qs[0].source, qs[0].mandatory) == ("need", True) and len(marked) == 1, f"seed {seed}: the need question first, the one mark"
    assert armed >= 2, armed
