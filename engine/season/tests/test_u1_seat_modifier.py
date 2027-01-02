"""B05.20 (U1 §11 Batch U1-D; D-U1-01, D-U1-01a) -- a seat's `modifier:` is ONE LEVEL for acts through that seat.

`offices.yaml` rows may carry `modifier: <a `sigma_leverage.LEVEL_SIGMA` name>` (absent = none); `state/carriers.py::Office.modifier`
holds it; `seam/wrappers/sigma.py::ADVANTAGE_SOURCES["office"]` reads it for an act exercised `via` that seat, where the act's prize
row says `heard_by: bench` and the seat sits over the room (`state/gate.py::sits_over`, the bench's own containment test). It is
FOR the roller only (OBS §3: the defender column is struck), and is neither a die in the pool nor a term of the opposition.

THE FALSIFIER (U1-D): *a pool or an `opposition` value that moves with a seat.* Each assertion below observes it. No shipped row
authors `modifier:` (the bench seats' first values land with B05.23), so the shipped world is the control.

The hand-built world is `test_u7_remit._world`: `off_duke` (a Duke at `D`) sits over `Hh`; the speaker `p_low` lives in `Hh`.
"""

from __future__ import annotations

import random
from engine.dice_engine import draw

import pytest
import yaml

from engine.dice_engine.sigma_leverage import LEVEL_SIGMA, levels_to_net_sigma

from ..data import files, rosters
from ..gaps import Unspecified
from ..queries import world_q
from ..seam.wrappers import sigma
from ..state.carriers import Office
from .test_u7_remit import _world

SPEAKER, PARTY = "p_low", "p_mid"
SEAT = "off_duke"                 # the tiny world's Duke: scope `D`, which contains `Hh`
#: The seven bench seats B05.23 authors `modifier: minor` on (its commit body names them: the holders of a live hold Tenure
#: granting `determine` on a seat with a `scope_rung` in build_realm 0, 1, 2). A test pin, read off `offices.yaml` at B05.99.
BENCH_SEATS = frozenset({"off_king", "off_widow_regent", "off_confessor", "off_cardinal_justice", "off_senior_inquisitor",
                         "off_senior_jarl_west", "off_skald_chief",
                         "off_cardinal_fortitude", "off_cardinal_prudence", "off_cardinal_temperance", "off_military_jarl", "off_jarl_southern_farms",
                         "off_justice_crown", "off_justice_varfell", "off_legal_advisor_hm"}   # SEA-2: electors; ED-WR-0130: the fourth jarl; ED-SC-0110: the three justices
                        | {f"off_lord_terr_T{n}" for n in (1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 12, 13, 14, 17)})   # v19 OFFICIALS
PRIZE = "a matter"


def _plant(w, level, seat=SEAT):
    """The seat's `modifier`, set on the carrier the world holds (the loader's job in a built realm; a test's here)."""
    w.offices[seat].modifier = level
    return w


def _roll(w, via, room="Hh"):
    """`(pool, opposition, ob, leverage, levels)` of one `determine` roll (B24p.99: was `speak`, which proceeds) the way the fold's provider call reaches it."""
    out = sigma.resolve(w, [SPEAKER, PARTY], ["root"], PRIZE, verb="arrest", subject=PARTY,
                        rng=draw.seeded(draw.H2("test_u1_seat_modifier", 0)), rung=room, via=via)
    assert out["status"] == "RESOLVED", out
    inp = sigma.contest_input(w, [SPEAKER, PARTY], verb="arrest", subject=PARTY, room=room, via=via)
    return out["pool"], inp.opposition, out["ob"], out["leverage"], dict((n, (f, a)) for n, f, a in out["levels"])


def test_a_seat_modifier_reaches_only_acts_through_that_seat():
    w, _d = _world()
    assert world_q.place_of(w, SPEAKER) == "Hh"
    base = _roll(w, via=None)                                  # the control: nobody authors `modifier:`
    assert base[3] == 0.0 and base[4]["office"] == (0, 0), base
    assert _roll(w, via=SEAT) == base                          # a seat declaring none behaves as today (D-U1-01a)

    _plant(w, "minor")
    checked = 0
    # (1) through the seat, in the room its bench sits over: one level FOR the roller, and nothing else moves
    got = _roll(w, via=SEAT)
    assert got[4]["office"] == (1, 0), got
    assert got[3] == pytest.approx(levels_to_net_sigma(["minor"], [])) == pytest.approx(LEVEL_SIGMA["minor"])
    assert got[:3] == base[:3], (got, base)
    checked += 1
    # (2) the same speaker through no seat is the control: the modifier is for ACTS THROUGH THE SEAT, not for the seat's holder
    assert _roll(w, via=None) == base
    checked += 1
    # (3) through a seat of the same world that declares none, and that is another seat altogether
    assert _roll(w, via="off_dicastery") == base
    checked += 1
    # (4) U1-D "Check": the modifier moves THAT BENCH's rolls only -- the same seat in a room it does not sit over reads none
    outside = _roll(w, via=SEAT, room="R")                     # `R` is above `D`: the Duke's bench does not sit over it
    assert outside[4]["office"] == (0, 0) and outside[3] == 0.0, outside
    checked += 1
    # (5) a prize no bench hears reads no room, so no seat sits over it: `heard` is `None`, the source is silent
    out = sigma.resolve(w, [SPEAKER, PARTY], ["root"], PRIZE, verb="arrest", subject=PARTY,
                        rng=draw.seeded(draw.H2("test_u1_seat_modifier", 0)), rung=None, via=SEAT)
    assert dict((n, (f, a)) for n, f, a in out["levels"])["office"] == (0, 0) and out["leverage"] == 0.0
    checked += 1
    assert checked == 5


def test_a_seat_is_never_in_the_pool_or_the_opposition():
    """THE FALSIFIER: a pool or an `opposition` value that moves with a seat. Every level of the ladder, through the seat and
    in its room, with the pool, the opposition and the composed obstacle read against the no-modifier control."""
    w, _d = _world()
    base = _roll(w, via=SEAT)
    moved = checked = 0
    for level in LEVEL_SIGMA:
        _plant(w, level)
        pool, opposition, ob, leverage, levels = _roll(w, via=SEAT)
        assert (pool, opposition, ob) == base[:3], (level, (pool, opposition, ob), base[:3])
        assert levels["office"] == (1, 0), (level, levels)             # FOR the roller, never against him (the defender column is struck)
        assert leverage == pytest.approx(LEVEL_SIGMA[level])
        moved += leverage != base[3]
        checked += 1
    assert checked == len(LEVEL_SIGMA) and moved == checked
    # the SEAT'S read is `contest_input`'s: `via=SEAT` raises the leverage and leaves the pool, opposition and operands equal to the seatless input
    # (`believed_input`'s `office=` plumbing is not asserted in this file)
    _plant(w, "strong")
    inp = sigma.contest_input(w, [SPEAKER, PARTY], verb="arrest", subject=PARTY, room="Hh", via=SEAT)
    plain = sigma.contest_input(w, [SPEAKER, PARTY], verb="arrest", subject=PARTY, room="Hh")
    assert (inp.pool, inp.opposition, inp.obstacle_operands) == (plain.pool, plain.opposition, plain.obstacle_operands)
    assert inp.leverage > plain.leverage == 0.0


def test_an_unknown_level_name_is_refused(tmp_path, monkeypatch):
    real = rosters.load_yaml(files.OFFICES_YAML.read_text(encoding="utf-8"))

    def load(doc):
        path = tmp_path / "offices.yaml"
        path.write_text(yaml.safe_dump(doc), encoding="utf-8")
        monkeypatch.setattr(rosters, "OFFICES_YAML", path)
        return rosters._load_offices()

    assert len(load(real)["seats"]) == len(real["seats"]) + 3            # control: the unchanged file loads, plus SEA-3's three fragment seats
    # B05.99 re-pin (B05.23 authors `modifier: minor` on the seven bench seats; was "no shipped row authors one at landing"):
    # the planted row is the first seat that authors none, so each planted value is the only thing that differs
    assert {r["id"] for r in real["seats"] if r.get("modifier")} == BENCH_SEATS
    assert all(r["modifier"] == "minor" for r in real["seats"] if r.get("modifier"))
    i = next(n for n, r in enumerate(real["seats"]) if "modifier" not in r)
    row = real["seats"][i]
    seats = lambda planted: [*real["seats"][:i], planted, *real["seats"][i + 1:]]
    checked = 0
    for ok in (*LEVEL_SIGMA, None):                                      # a level name or `null` (= none) loads, so a loader refusing all cannot pass
        assert load(dict(real, seats=seats(dict(row, modifier=ok))))["seats"][i]["modifier"] == ok
        checked += 1
    for bad in ("bench die", "Minor", "", 1, ["minor"]):
        with pytest.raises(Unspecified) as red:
            load(dict(real, seats=seats(dict(row, modifier=bad))))
        assert row["id"] in str(red.value) and "modifier" in str(red.value), str(red.value)
        checked += 1
    if real.get("foreign_seats"):                                        # the same refusal over `foreign_seats:`, which shares the row shape
        frow = real["foreign_seats"][0]
        with pytest.raises(Unspecified) as red:
            load(dict(real, foreign_seats=[dict(frow, modifier="bench die"), *real["foreign_seats"][1:]]))
        assert frow["id"] in str(red.value)
        checked += 1
    assert checked >= len(LEVEL_SIGMA) + 6


def test_the_carrier_holds_the_row_value_and_defaults_to_none(monkeypatch):
    from ..boot.realm import build_realm
    assert Office("o", "Duke", "D", [], faction="Valorsmark").modifier is None
    realm = build_realm(0)
    # B05.99 re-pin (B05.23: the seven bench seats author `minor`; was "nobody authors one at landing"): the control is the shipped set
    assert {o.id: o.modifier for o in realm.offices.values() if o.modifier is not None} == {s: "minor" for s in BENCH_SEATS}
    seat = next(s for s in rosters.SEAT_ROW_BY_ID if s not in BENCH_SEATS and s in realm.offices)
    monkeypatch.setitem(rosters.SEAT_ROW_BY_ID[seat], "modifier", "major")
    planted = build_realm(0)
    assert planted.offices[seat].modifier == "major"
    assert sorted(o.id for o in planted.offices.values() if o.modifier is not None) == sorted({seat, *BENCH_SEATS})
