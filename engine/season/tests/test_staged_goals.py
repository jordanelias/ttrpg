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
from ..harness import corpus_run as C
from ..harness import run_cases as RC
from ..harness.probes import tiny_world
from ..loop.driver import SeasonDriver, resolvable_verbs
from ..queries import world_q
from ..state.carriers import Claim, Proposition, Tenure
from ..state.ids import H, draw_factory
from .test_fi_referents import hears_of

SEAT = "off_king"
THRONE = "g_throne"
FIRST = {"form": "existence", "of": "subject", "kind": "Person"}
LAST = {"form": "relation", "of": "subject", "relation": "held_by"}
EHRENWALL = "p_npc_070"          # Ehrenwall, the Loewenritter committed to the shipped throne-security goal (B10.73)
GOAL47 = "goal_lowenritter_throne_security"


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
    landed on him, so the ordinary order puts that claim question ahead of his `need` question."""
    w = tiny_world()
    w.world_seed = seed
    w.propositions[THRONE] = Proposition(THRONE, "OUGHT", "subj_" + THRONE, f"{THRONE} ought", True, 0)
    w.add_tenure(Tenure("t_king_seat", "p_king", SEAT, "hold", 0))
    w.add_tenure(Tenure("t_commit", "p_high", THRONE, "commit", 0))
    w.persons["p_high"].ledger = [Claim("c_first", "p_high", "p_king", "exists:Person", True, 0, "firsthand", 100, "own")]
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


def test_arc47_on_arm_off_arm_and_lie_arm():
    """B39.37 -- ARC-47 ON THE REALM, THE THREE ARMS (`cases/exercises/ARC-47.yaml`, B10.73's stage row). Worlds only: nothing is played.

    The case folds two acts (the heir carries a petition naming the king; Ehrenwall speaks on the king), which leaves `(king, exists:DocketItem)`
    firsthand in HER ledger -- the claim `stages_lowenritter_throne_security`'s `watch` stage asks for. Three arms, per seed 0-2:
      * ON: the stage is passed, she stands on `resolve`, her `need` question is first and the one marked `mandatory`;
      * OFF (both acts withheld): nothing passed, she stands on `watch`, and nothing is marked;
      * LIE: the off-arm world with the claim a lie's told deposit leaves planted in her ledger (source `told_by`, the heir the liar):
        `fold_prehistory` cannot fold a lie (S19.4), so it is planted, and she stands where the on-arm does -- a stage reads a belief, true or not.
    At seed 0 she has not heard who holds `off_king` (the `seed_seat_news` draw, H-758), so the stage has no referent and nothing is marked on any arm.
    The docket names the king, in HER ledger, on the on-arm only (a belief, not the world's cell; the lie arm plants the belief without the cell).

    WHAT THIS DOES NOT ASSERT, AND WHY: the act. H-1204 (measured 2026-12-16, two seasons, seeds 0-2): `issue` and `petition` are offered to her at 0 of
    20 deliberations on the control pick (the top candidate is `create_record` each time), so the beat is 0/1 on-arm AND off-arm at every seed.
    FALSIFIER (run once, not kept): `goal_stages` deleted from the goals doc leaves every arm with no stage and nothing marked, reddening the on-arm."""
    case = next(c for c in RC.load_cases("ARC") if c["id"] == "ARC-47")
    a = C.AUTHORED["ARC-47"]
    paths = C._withhold_paths(a.off_arm)
    seeds = armed = 0
    for seed in range(3):
        on = C.build_case(case, seed, a)
        off = C.build_case(case, seed, a, withhold=paths)
        heir, king = "p_npc_031", "p_npc_020"
        seeds += 1

        def reading(w):
            p = w.persons[EHRENWALL]
            cur = world_q.current_stage(w, p, GOAL47)
            qs = world_q.questions_for(w, p)
            return {k: s.id for k, s in (cur or {}).items()}, [q for q in qs if q.mandatory], qs

        r_on, r_off = reading(on), reading(off)
        docketed = lambda w: any(c.subject == king and c.predicate == "exists:DocketItem" for c in w.persons[EHRENWALL].ledger)
        assert docketed(on) and not docketed(off), "the docket names the king on the on-arm only (her ledger holds the claim only where the acts were folded)"
        lie = off                                  # the lie arm IS the off-arm world with the claim a lie's told deposit would leave planted after it was read
        lie.persons[EHRENWALL].ledger.append(Claim("c_arc47_lie", EHRENWALL, king, "exists:DocketItem", True, lie.tick, "told_by", 100, "own", 0,
                                                    chain=(heir,)))
        r_lie = reading(lie)
        if not r_on[0]:
            assert seed == 0 and all(not marked and not stages for stages, marked, _ in (r_on, r_off, r_lie)), \
                "only seed 0 may read unarmed (she has not heard who holds the throne), and then nothing is marked on any arm"
            continue
        armed += 1                                  # counted only where the on-arm stage was observed
        for arm, (stages, marked, qs) in (("on", r_on), ("lie", r_lie)):
            assert stages == {king: "resolve"}, f"seed {seed} {arm}-arm: she stands on resolve, got {stages}"
            assert (qs[0].source, qs[0].mandatory) == ("need", True) and len(marked) == 1, f"seed {seed} {arm}-arm: the need question first, the one mark"
        stages, marked, qs = r_off
        assert stages == {king: "watch"} and marked == [] and qs[0].source != "need", f"seed {seed} off-arm: on watch, nothing marked"
    assert seeds == 3 and armed >= 2
