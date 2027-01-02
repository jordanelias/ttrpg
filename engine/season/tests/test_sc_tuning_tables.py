"""B05.23 -- T13 COMMIT 2: THE TUNING TABLES AT THEIR CALIBRATED VALUES, READ ON PLANTED WORLDS (`proposals/13_SC_tuning_tables.md` "Gate",
T1, T2, T4; `13_SC_calibration.md` §3 steps 1 and 2).

THE CLAIMS, AND WHAT WOULD SHOW EACH WRONG:
  * THE PLANTED GRID MOVES (T13's restated `planted_grid.py`), read through `arrest` (B24p.99, B24.10: `interrogate`, `lie`, `speak` and `determine` proceed, so
    the single roll's grid is read on a verb still on it): it moves with the counterparty's skill score, by `opposition_rate` a point; it
    moves with his opposing attribute (A-137), by `opposition_rate` a point; and under a docketed matter it moves with the row's `standard:`
    (T2), the term being the level's size (`difficulty_ob`) and the composed obstacle distinct at each of the four levels the nine rows name.
    NO CELL'S OBSTACLE IS MOVED BY TEMPERAMENT (T13 "What is deliberately not a table": temperament is leverage, CHAR's): the
    counterparty's pursuits -- the axes a territory's temperament is projected onto (`data/pursuits.py::temperament_pursuits`; no person field
    is named temperament) -- swapped for an opposite set leave every cell's obstacle where it was. FALSIFIER (T13): a table whose key
    changes value at the calibrated arm and whose reading changes in no cell is decoration.
  * A BENCH SEAT'S MODIFIER IS ONE LEVEL FOR ITS OWN BENCH ONLY (T4, A-12; T13 edit 5): the shipped `offices.yaml` rows carrying `modifier:`
    are exactly the bench seats -- the rows whose holders `world_q.judging_set` counts as the bench of a rung (a live `hold` Tenure granting
    `state/gate.py::BENCH_BASIS`, the seat's `scope_rung` its ground) -- each `minor`; in the built realm a `determine` through such a seat, in a
    room its bench sits over, carries one `minor` level more than the same speaker through no seat, and through the same seat in a room it
    does not sit over, none. FALSIFIER (T4): the holder's level before his own bench equal to his level before a foreign one; a seat in the
    pool or the opposition.
"""
from __future__ import annotations

import functools

from engine.dice_engine.sigma_leverage import LEVEL_SIGMA
from engine.substrate.descriptors import PURSUITS

from ..data import arrangements as ARR
from ..data import verbs as V
from ..data.fixtures import DEFAULT_FIXTURES
from ..data.rosters import roster
from ..queries import world_q
from ..seam.wrappers import pool, sigma
from ..state.gate import BENCH_BASIS, sits_over
from . import test_obstacle_form as TOF
from . import test_sc02_reception as R
from .test_sc01_obstacle_ceiling import _module

#: T13 edit 2 (T2 "First values"), copied: one level per formal layer the row's `interposed:` names among `procedure`, `office`, `document`,
#: `ceremony` (`person`, an advocate, is help, not a layer).
T2_FIRST_VALUES = {"arbitration": "plain", "examination": "plain", "negotiation": "plain",
                   "parliamentary_debate": "routine", "council_of_state": "routine", "legal_trial": "routine",
                   "tribunal": "demanding", "excommunication_deliberation": "demanding", "inquisition_hearing": "hard"}
#: v12 B21c.02 (CR-35 step 4): the two seat-filling rows carry `council_of_state`'s level, the same one layer (`interposed: [procedure]`).
CR35_STANDARDS = {"election": "routine", "succession": "routine"}
#: T1 row values at commit 2 (T13 edit 7): `interrogate` `demanding`, `give` `plain` (B28.02), `challenge` `plain` (B28.06), every other rolled row (the inquiries with them) `routine`.
COMMIT_2_DIFFICULTY = {verb: ("demanding" if verb in ("interrogate", "establish", "sabotage", "found", "build", "riot") else "plain" if verb in ("give", "destroy_record", "arrest") else "routine") for verb in TOF.ROLLED}   # `establish`: B21.09; `sabotage`, `found`, `build`: B12c.08 and .21 (contested rows, `demanding`); `riot`: B38.84 (the same); `destroy_record` `plain`: B26.10 (R04.c7, PR #751)
#: Two opposite temperaments, as the pursuits a person holds (the realm's projection target).
TEMPERAMENTS = ({PURSUITS[1]: 1.0, PURSUITS[3]: 0.8}, {PURSUITS[4]: 1.0, PURSUITS[5]: 0.9})


def _ob(w, parties, verb, subject, **kw):
    """`(ob, terms, opposition)` of one act's record, through the host builder and the module's own `obstacle`."""
    inp = sigma.contest_input(w, list(parties), verb=verb, subject=subject, **kw)
    ob, terms = _module().obstacle(inp)
    return ob, dict(terms), inp.opposition


def test_planted_grid_moves_the_single_rolls_cells():
    sizes = DEFAULT_FIXTURES.get("difficulty_ob")
    rate = float(DEFAULT_FIXTURES.get("opposition_rate"))
    assert {verb: V.VERB_TABLE[verb].difficulty for verb in TOF.ROLLED} == COMMIT_2_DIFFICULTY
    checked = 0

    # B24p.99: `interrogate`, `lie` and `speak` proceed now (their dice and their room are the proceeding's, `social_contest.proceeding`), so the
    # single roll's grid is read through `arrest` (B24.10: `determine` proceeds too), a verb still on it: it names a skill (`arms`) and an opposing attribute (strength), which the
    # two retired cells (`interrogate`'s skill, `lie`'s attribute) each read one half of. `lie`'s "a held skill moves nothing on a verb that
    # names none" died with it: no verb left on the single roll names an opposing attribute and no skill.
    # arrest (a verb still on the single roll): the counterparty's skill score, from the untrained score up
    w = TOF._world()
    key = V.VERB_CAPABILITY["arrest"]
    assert key is not None
    floor = pool.untrained(w.fixtures)
    read = []
    for rank in (floor, floor + 1, floor + 3):
        w.persons["p_other"].capability = {key: rank}
        ob, terms, _opp = _ob(w, ["p_low"], "arrest","p_other")
        assert terms["difficulty"] == sizes["plain"], terms          # v19 ARREST: `arrest` is `plain`
        assert "ceiling" not in terms, (rank, terms)                            # the cap does not swallow the move
        read.append((rank, ob, terms["opposition"]))
        checked += 1
    for (r0, ob0, o0), (r1, ob1, o1) in zip(read, read[1:]):
        assert ob1 > ob0 and abs((o1 - o0) - rate * (r1 - r0)) < 1e-9, read

    # arrest: the counterparty's opposing attribute (his skill score held at the untrained one)
    assert V.VERB_TABLE["arrest"].opposed_attribute
    attr = V.VERB_TABLE["arrest"].opposed_attribute
    w = TOF._world()
    read = []
    for held in (2, 4, 6):
        w.persons["p_other"].attributes = {attr: held}
        ob, terms, opposition = _ob(w, ["p_low"], "arrest","p_other")
        assert opposition == held + floor and "ceiling" not in terms, (held, opposition, terms)
        read.append((held, ob, terms["opposition"]))
        checked += 1
    for (a0, ob0, o0), (a1, ob1, o1) in zip(read, read[1:]):
        assert ob1 > ob0 and abs((o1 - o0) - rate * (a1 - a0)) < 1e-9, read

    # arrest, B24p.99 (was `speak`; the roll is read through `arrest`, still on the single roll): under each of the nine rows, docketed; T2's standard is the row's level's size, and the four levels compose four obstacles
    assert {row: r["standard"] for row, r in ARR.ARRANGEMENTS.items()} == {**{row: "plain" for row in ARR.ARRANGEMENTS}, **T2_FIRST_VALUES, **CR35_STANDARDS}   # B24p.03: the four new rows are `plain` and not T2's
    by_level: dict = {}
    for row, level in T2_FIRST_VALUES.items():
        h, _d = R._judging_world()
        TOF._docket(h, R.PARTY, row)
        ob, terms, _opp = _ob(h, [R.SPEAKER, R.PARTY], "arrest",R.PARTY, room=world_q.place_of(h, R.SPEAKER))
        assert terms.get("standard", 0) == sizes[level], (row, level, terms)
        assert (level == "plain") == ("standard" not in terms), (row, terms)
        by_level.setdefault(level, set()).add(ob)
        checked += 1
    assert all(len(obs) == 1 for obs in by_level.values()), by_level              # one level, one obstacle: the row adds nothing else
    ladder = [by_level[lv].pop() for lv in roster("difficulty_levels", ordered=True)]
    assert ladder == sorted(set(ladder)), ladder                                  # four levels, four distinct obstacles, in order

    # temperament: the counterparty's pursuits move no cell's obstacle
    def cells(pursuits):
        w = TOF._world()
        w.persons["p_other"].pursuits = dict(pursuits)
        w.persons["p_other"].capability = {key: floor + 1}
        h, _d = R._judging_world()
        TOF._docket(h, R.PARTY, "tribunal")
        h.persons[R.PARTY].pursuits = dict(pursuits)
        return (_ob(w, ["p_low"], "arrest","p_other")[0],
                _ob(h, [R.SPEAKER, R.PARTY], "arrest",R.PARTY, room=world_q.place_of(h, R.SPEAKER))[0])
    assert cells(TEMPERAMENTS[0]) == cells(TEMPERAMENTS[1])
    checked += 1
    assert checked == 3 + 3 + 9 + 1, checked


@functools.lru_cache(maxsize=None)
def _realm():
    from ..boot.realm import build_realm
    return build_realm(0)


def _bench_seats(w) -> set:
    """The seats whose holders `world_q.judging_set` counts as the bench of a rung: a live `hold` Tenure granting `BENCH_BASIS`, on an Office
    with a ground (`scope_rung`) -- `sits_over` answers nothing for a seat without one."""
    return {t.object for t in w.tenures if t.kind == "hold" and t.live and BENCH_BASIS in t.granted_acts
            and w.offices[t.object].scope_rung is not None}


def test_a_bench_seat_modifier_is_one_level_for_its_own_bench_only():
    from ..data import rosters
    w = _realm()
    authored = {sid: row.get("modifier") for sid, row in rosters.SEAT_ROW_BY_ID.items() if row.get("modifier") is not None}
    benches = _bench_seats(w)
    # B21 left two departures from the rule, named so the pin stays exact: the three ducal seats gained `determine` (B21.53) and so sit a
    # bench with no `modifier:` authored, and the widow regent's remit was emptied (B21.16) so her `modifier:` names no bench. Authoring or
    # removing either moves the realm's content hash (an office's modifier is in it), so neither is done here.
    ducal = {"off_duke_valorsmark", "off_duchess_hafenmark", "off_duke_varfell"}
    assert benches and set(authored) == ((benches & set(rosters.SEAT_ROW_BY_ID)) - ducal) | {"off_widow_regent", "off_lord_terr_T11"}, (sorted(authored), sorted(benches))
    # ED-SE-0119: and Halvardshelm's lord's post is a bench nobody sits on when the game begins
    assert ducal <= benches and not {"off_widow_regent", "off_lord_terr_T11"} & benches, "a named departure ended: author or remove the modifier and drop it from this pin"
    assert set(authored.values()) == {"minor"}, authored
    assert all(w.offices[s].modifier == "minor" for s in authored)
    rungs = sorted({o.scope_rung for o in w.offices.values() if o.scope_rung} | {o.rung for o in w.offices.values() if o.rung})
    holder = {t.object: t.subject for t in w.tenures if t.kind == "hold" and t.live}
    checked = foreign = 0
    assert set(authored) - set(holder) == {"off_lord_terr_T11"}
    for seat in sorted(set(authored) & set(holder)):
        speaker = holder[seat]
        party = next(p for p in sorted(w.persons) if p != speaker)
        own = w.offices[seat].scope_rung
        assert sits_over(w, w.offices[seat], own)
        here = sigma.contest_input(w, [speaker, party], verb="arrest",subject=party, room=own, via=seat)
        bare = sigma.contest_input(w, [speaker, party], verb="arrest",subject=party, room=own)
        assert abs((here.leverage - bare.leverage) - LEVEL_SIGMA["minor"]) < 1e-9, (seat, here.leverage, bare.leverage)
        assert (here.pool, here.opposition, here.obstacle_operands) == (bare.pool, bare.opposition, bare.obstacle_operands), seat
        checked += 1
        away = next((r for r in rungs if not sits_over(w, w.offices[seat], r)), None)
        if away is not None:                                                      # the realm's root seats sit over every rung it holds
            there = sigma.contest_input(w, [speaker, party], verb="arrest",subject=party, room=away, via=seat)
            bare_there = sigma.contest_input(w, [speaker, party], verb="arrest",subject=party, room=away)
            assert there.leverage == bare_there.leverage, (seat, away, there.leverage, bare_there.leverage)
            foreign += 1
    assert checked == len(set(authored) & set(holder)) == 28 and foreign >= 5, (checked, foreign)   # ED-SC-0110: the three justices. ED-FA-0164: the jarl of the southern farms. ED-SE-0119: 28 of the 29, nobody being in Halvardshelm's yet. SEA-2 adds the four electors' seats; v19 OFFICIALS the 14 lord seats
    other = next(s for s in sorted(rosters.SEAT_ROW_BY_ID) if s not in benches and s in holder)     # a seat that is no bench brings nothing
    speaker = holder[other]
    party = next(p for p in sorted(w.persons) if p != speaker)
    room = w.offices[other].scope_rung or w.offices[other].rung
    assert (sigma.contest_input(w, [speaker, party], verb="arrest",subject=party, room=room, via=other).leverage
            == sigma.contest_input(w, [speaker, party], verb="arrest",subject=party, room=room).leverage)


def test_a_restraint_weighs_by_the_kind_it_opens_at_the_shipped_sizes():
    """v16 R04.c3 B98.02 (T4's falsifier; CAL §3 step 2): at the shipped `stakes_ob`, an act on the single roll that opens a `ban` (`revoke`) composes a larger
    obstacle than one that opens a `detain` (`arrest`), and that a larger one than an act opening an `oblige` (`oblige`, sized 0); and the term is no decoration --
    each sized kind's obstacle and Failure share differ from the same act's at the control table, at the calibration grid's two lowest pools (ranks 0 and 2).
    Composed through the host's one composer (`sigma.obstacle_operands`) and the module's `obstacle`, odds in closed form (`record_odds`)."""
    from engine.dice_engine.sigma_leverage import pool_of, record_odds
    from ..queries.inputs import SocialContestInput
    from .test_sc_calibration_targets import ATTRIBUTE

    from .test_sc01_obstacle_ceiling import STAKES_CONTROL
    control = DEFAULT_FIXTURES.sweep("stakes_ob", STAKES_CONTROL)          # the stakes control arm's one home

    def cell(fx, verb, rank):
        add, floor = pool.pool_pair(fx)
        p = pool_of(ATTRIBUTE + rank, 0, add, floor)
        facts = {"verb": verb, "opposition": rank + ATTRIBUTE, "circumstance": (), "reception": 0.0, "docketed": None, "heard": False, "regard": None}
        lev = sigma.advantage_sigma(fx, {sigma.EFFORT: 0, sigma.EDGE: (), "proofs": 0.0, "reception": 0.0, sigma.OFFICE: None, "regard": None})
        inp = SocialContestInput(pool=p, obstacle_ceiling=fx.get("obstacle_ceiling"), ceiling_per_pool=fx.get("ceiling_per_pool"), ceiling_form=fx.get("ceiling_form"),
                                 obstacle_refusal_multiple=fx.get("obstacle_refusal_multiple"), leverage=lev, difficulty=float(fx.get("difficulty_ob")["routine"]),
                                 reception=0.0, reception_gain=fx.get("reception_gain"), **{k: v for k, v in sigma.obstacle_operands(fx, facts).items() if k != "difficulty"})
        ob, _terms = _module().obstacle(inp)
        return ob, record_odds(inp.pool, ob, inp.leverage)[0]

    kinds = {verb: sigma._stakes_kind(DEFAULT_FIXTURES, verb, None) for verb in ("oblige", "arrest", "revoke")}
    assert kinds == {"oblige": "oblige", "arrest": "detain", "revoke": "ban"}, kinds
    checked = 0
    for rank in (0, 2):
        ob = {verb: cell(DEFAULT_FIXTURES, verb, rank)[0] for verb in kinds}
        assert ob["revoke"] > ob["oblige"], (rank, ob)          # v19 ARREST: `arrest`, done by force, takes no stake
        assert cell(DEFAULT_FIXTURES, "arrest", rank) == cell(control, "arrest", rank), rank
        for verb in ("revoke",):
            shipped, held = cell(DEFAULT_FIXTURES, verb, rank), cell(control, verb, rank)
            assert shipped[0] > held[0] and shipped[1] > held[1], (rank, verb, shipped, held)
            checked += 1
        assert cell(DEFAULT_FIXTURES, "oblige", rank) == cell(control, "oblige", rank)
    assert checked == 2
