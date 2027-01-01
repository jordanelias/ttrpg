"""CR-104, B11F2.02: HOW FAR AN OFFICE'S INSTITUTION REACHES -- `faction_q.influence_rung(w, office_id)`, its sibling `faction_q.owned_site_rungs(w, prop)`,
the extracted `world_q.lowest_covering(ancestry_of, places)` and the ordinal helper `world_q.rung_ordinal(kind)` that `flow_capacity` calls.

Every arm runs on a HAND-BUILT world (P9) whose ids pass through one rename function `n`, so the rename falsifier is the same builder with another `n`. The head seat of
a planted institution is the seat `HEAD_SEAT` names (patched, as `test_cr106_church_sites.py` patches `SITE_OWNER`); the ownership is `SITE_OWNER`'s cell (patched), read
through `faction_q.owner_of`. No office, faction or person of the shipped realm is named by a literal: arm (5) enumerates what `HEAD_SEAT` and `w.offices` hold.

  1. A head seat in a territory, its institution owning `worship`-analogue Sites in two territories of one duchy, reads that duchy; a Site in a third territory under
     another duchy lifts it to the realm.
  2. The Church-analogue with ONE seat and Sites in several duchies' territories reads the realm; remove every other seat and it still reads the realm. (MUTATION:
     drop the owned-site term and this arm reads the seat's territory.)
  3. A single-seat office with no owned Sites reads its seat's rung; a non-head office of the same wide institution reads its own seat's rung (the `[ASSUMPTION]`).
  4. The rename falsifier: every id and name renamed consistently changes no reading; moving one seat to another rung moves the reading with it.
  5. `build_realm(0)`: asserted by rung KIND over every office (never an id).
  6. CONTROL: null every `site_owner` cell and the reading falls back to holdings and seats alone.
  7. The two extractions: `lowest_covering` is the one covering rule and `rung_ordinal` is the one position-in-roster, `flow_capacity` counting from the top through it.
Each loop asserts that it asserted (`CLAUDE.md` §0.1 pt 2).
"""

from __future__ import annotations

import collections

from ..boot.realm import build_realm
from ..data import rosters as R
from ..queries import faction_q
from ..queries import world_q as W
from ..harness import probes as P
from ..state.carriers import Office, Person, Rung, Site, Tenure
from ..state.containment import ancestry

IDENT = lambda s: s                                  # noqa: E731 -- the builder's rename: identity, or a consistent prefix
CHURCH_NAME = "Church of Solmund"                    # a roster faction name: `Office.faction` is required to be one (H-99), and the planted head seat is its seat
SOME_KIND = "worship"                                # a `site_kinds` member whose `site_owner` cell is set (data, read through `owner_of`)
REAL_OWNER = dict(R.SITE_OWNER)                      # every `site_kinds` member keyed, as `owner_of` indexes it; the planted map is this with one kind owned


def _world(n=IDENT, seat_rung="TA1", sites=("TA1", "TA2"), extra_seats=(), seat_kind=None):
    """`R` realm > `DA`, `DB` duchies > territories `TA1`, `TA2` (under `DA`), `TB1` (under `DB`). One head seat, held by a member of the planted institution,
    standing at `seat_rung`; `extra_seats` are `(office suffix, rung)` held by members too; `sites` are the rungs carrying a Site of the owned kind.
    Returns `(w, head seat id, institution prop, {office suffix: office id})`. `HEAD_SEAT` and `SITE_OWNER` are patched by `_plant` below."""
    w = P.tiny_world()
    t = [0]

    def edge(sub, obj, kind):
        t[0] += 1
        w.add_tenure(Tenure(f"t_cr104_{t[0]}", sub, obj, kind, 0))
    for rid, kind, parent in (("R", "realm", None), ("DA", "duchy", "R"), ("DB", "duchy", "R"),
                              ("TA1", "territory", "DA"), ("TA2", "territory", "DA"), ("TB1", "territory", "DB")):
        w.rungs[n(rid)] = Rung(n(rid), kind)
        if parent:
            edge(n(rid), n(parent), "contain")
    prop = R.faction_prop_id(n(CHURCH_NAME))
    ids = {}
    seats = [("head", seat_rung)] + list(extra_seats)
    for i, (suffix, rung) in enumerate(seats):
        oid = n(f"off_{suffix}")
        w.offices[oid] = Office(oid, f"a post {suffix}", n(rung), ["issue"], faction=CHURCH_NAME)
        pid = n(f"p_{suffix}")
        w.persons[pid] = Person(pid, f"holder {suffix}")
        w.rungs[pid] = Rung(pid, "person")
        edge(pid, n("TA1"), "contain")
        edge(pid, prop, "commit")
        edge(pid, oid, "hold")
        ids[suffix] = oid
    for i, r in enumerate(sites):
        w.sites[n(f"site_{i}")] = Site(n(f"site_{i}"), n(r), n(SOME_KIND), condition=500)
    return w, ids["head"], prop, ids


def _plant(monkeypatch, n=IDENT, head="off_head"):
    """The planted institution: `HEAD_SEAT` names the head seat and `SITE_OWNER` gives its site kind's cell, in both the roster module and `faction_q`'s copy."""
    seat = {n(CHURCH_NAME): n(head)}
    owner = {**{k: None for k in REAL_OWNER}, n(SOME_KIND): R.faction_prop_id(n(CHURCH_NAME))}
    for mod in (R, faction_q):
        monkeypatch.setattr(mod, "HEAD_SEAT", seat)
    monkeypatch.setattr(R, "SITE_OWNER", owner)
    monkeypatch.setattr(faction_q, "SITE_OWNER", owner)


def _read(w, oid):
    return faction_q.influence_rung(w, oid)


def test_cr104_arm_1_owned_sites_widen_the_head_seat_to_the_duchy_then_the_realm(monkeypatch):
    _plant(monkeypatch)
    w, head, prop, _ = _world(seat_rung="TA1", sites=("TA1", "TA2"))
    assert faction_q.owned_site_rungs(w, prop) == ["TA1", "TA2"]
    assert _read(w, head) == "DA"                                    # two territories of one duchy
    w3, head3, _, _ = _world(seat_rung="TA1", sites=("TA1", "TA2", "TB1"))
    assert _read(w3, head3) == "R"                                   # a third, under the other duchy
    assert w3.rungs[_read(w3, head3)].kind == "realm" and w.rungs[_read(w, head)].kind == "duchy"


def test_cr104_arm_2_the_one_seat_church_analogue_reads_the_realm_from_its_sites(monkeypatch):
    _plant(monkeypatch)
    w, head, prop, ids = _world(seat_rung="TA1", sites=("TA1", "TB1"), extra_seats=(("b", "TB1"), ("c", "TA2")))
    assert _read(w, head) == "R"
    alone, head1, _, _ = _world(seat_rung="TA1", sites=("TA1", "TB1"))        # every seat but the head removed
    assert set(faction_q.resolve(alone, prop).seats) == {head1}
    assert _read(alone, head1) == "R"                                # the owned Sites carry it
    no_sites, head0, _, _ = _world(seat_rung="TA1", sites=())        # the control: the same seat with no Site reads its own rung
    assert _read(no_sites, head0) == "TA1"


def test_cr104_arm_3_a_lone_seat_reads_its_rung_and_a_non_head_office_reads_its_own(monkeypatch):
    _plant(monkeypatch)
    w, head, prop, ids = _world(seat_rung="TA2", sites=(), extra_seats=(("b", "TB1"),))
    # the head of a two-seat institution with no Site and no holding reads the rung covering its seats: the head exercises the institution's reach
    assert _read(w, head) == "R"
    lone, head1, _, _ = _world(seat_rung="TA2", sites=())
    assert _read(lone, head1) == "TA2"                               # a single-seat office with no owned Sites reads its seat's rung
    # the [ASSUMPTION]: a non-head office of that wide institution reads its OWN seat's rung, not the institution's
    assert _read(w, ids["b"]) == "TB1"
    seen = 0
    for oid, o in w.offices.items():                                 # an office the institution does not head reads its own rung, the rung or none
        if oid != head and oid not in R.HEAD_SEAT.values():
            assert _read(w, oid) == o.rung
            seen += 1
    assert seen >= 2


def test_cr104_arm_4_renaming_every_id_changes_no_reading_and_moving_a_seat_moves_it(monkeypatch):
    def rename(s):
        return f"zz_{s}"
    readings = {}
    for tag, n in (("plain", IDENT), ("renamed", rename)):
        _plant(monkeypatch, n)
        got = []
        for sites in ((), ("TA1",), ("TA1", "TA2"), ("TA1", "TA2", "TB1")):
            w, head, _, _ = _world(n, seat_rung="TA1", sites=sites, extra_seats=(("b", "TB1"),) if not sites else ())
            got.append(_read(w, head))
        readings[tag] = got
    assert readings["renamed"] == [rename(r) for r in readings["plain"]]
    assert len(set(readings["plain"])) >= 3                          # the readings differ across the arms, so equality above is a reading
    # structure: move the one seat to another rung and the reading follows the seat
    _plant(monkeypatch)
    here, head, _, _ = _world(seat_rung="TA1", sites=())
    there, head2, _, _ = _world(seat_rung="TB1", sites=())
    assert (_read(here, head), _read(there, head2)) == ("TA1", "TB1")
    here.offices[head].rung = "TA2"                                  # the seat's own rung, moved in place
    assert _read(here, head) == "TA2"


def test_cr104_arm_5_the_shipped_realm_reads_head_seats_by_rung_kind():
    w = build_realm(0)
    heads = list(dict.fromkeys(R.HEAD_SEAT.values()))
    kinds = collections.Counter()
    checked = 0
    for oid, o in w.offices.items():
        got = _read(w, oid)
        own = o.rung
        if oid in heads:
            if got is None:
                # B11F1.02: the Church owns a chapel in Schoenland, whose root (`terr_T16`) is in no realm, so the places it reaches share no ancestor and
                # no rung covers them. Derived by a second route (the roots of the places' ancestries), never named: a head seat may read `None` ONLY so.
                names = [n for n, seat in faction_q.HEAD_SEAT.items() if seat == oid]
                places = [own] + [p for n in names for p in (*faction_q.resolve(w, faction_q.faction_prop_id(n)).holdings,
                                                             *faction_q.owned_site_rungs(w, faction_q.faction_prop_id(n)))]
                assert len({ancestry(w, p)[-1] for p in places if p is not None}) > 1, (oid, "reads no rung though its places share a root")
                kinds[None] += 1
                checked += 1
                continue
            kinds[w.rungs[got].kind] += 1
            if own is not None:                                      # covering a seat never lowers it
                assert R.RUNG_KINDS.index(w.rungs[got].kind) >= R.RUNG_KINDS.index(w.rungs[own].kind), oid
        else:
            assert got == own, oid                                   # an office heading nothing reads its own seat's rung
        checked += 1
    assert checked == len(w.offices) >= len(heads) > 0
    # the crown reads the realm; the Church read the realm until it owned a Site outside it (B11F1.02: Schoenland's chapel), when its places share no
    # root and it reads `None` ([ASSUMPTION; medium; Jordan to correct]: the structural answer, not a realm clipped to the seat's own root); the two duchies' heads
    # read a duchy until v19 PARLIAMENT gave each of their houses a post of the realm at the capital (`off_lord_treasurer`, `off_lord_steward`): both read the realm
    assert kinds["realm"] >= 1 and kinds["realm"] + kinds[None] >= 2 and kinds["realm"] + kinds["duchy"] >= 3, kinds


def test_cr104_arm_6_null_every_owner_cell_and_the_reading_falls_back_to_holdings_and_seats(monkeypatch):
    _plant(monkeypatch)
    w, head, prop, _ = _world(seat_rung="TA1", sites=("TA1", "TB1"))
    assert _read(w, head) == "R"                                     # with the cells set
    nulled = {k: None for k in REAL_OWNER} | {SOME_KIND: None}
    monkeypatch.setattr(R, "SITE_OWNER", nulled)
    monkeypatch.setattr(faction_q, "SITE_OWNER", nulled)
    assert faction_q.owned_site_rungs(w, prop) == []                 # nobody holds those rungs, so no Site is the institution's
    f = faction_q.resolve(w, prop)
    expect = W.lowest_covering(lambda r: ancestry(w, r), [w.offices[head].rung, *f.holdings, *(w.offices[s].rung for s in f.seats)])
    assert _read(w, head) == expect == "TA1"

