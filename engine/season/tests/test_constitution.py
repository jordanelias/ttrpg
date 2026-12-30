"""B51.01: THE CONSTITUTION IN FORCE (`world_q.constitution_in_force`), one reader in two live branches, and the proceeding that reads it.

The law a proceeding is tried under follows who holds the realm's head seat: the authority of his faction selects the `arrangements.yaml:
context.constitutions` row that is its own (R-5); a seat held by nobody reads `Fixtures default_constitution` (R-26). The shipped realm's head
seat never changes hands, so there it reads `crown`; the stage shows in a realm built, or played, into another constitution."""
from __future__ import annotations

from dataclasses import replace

import pytest

from ..data import arrangements as A
from ..data import verbs as VERBS
from ..data.fixtures import CONSTITUTION_ARMS
from ..data.rosters import AUTHORITY_BY_FACTION, FACTION_BY_PROP, faction_prop_id
from ..data.matrix import WriteClass
from ..decision import assemble as _assemble
from ..decision import options as _options
from ..harness import scarce as S
from ..loop import resolve as _resolve
from ..loop.driver import SeasonDriver, mint_token
from ..queries import world_q
from ..state.carriers import Claim, Office, Tenure
from .test_larder_reach import _reeve_world, _tell
from .test_sc_proceeding_host import ROWS, _build, _world
from ._gov_fixtures import consent_waived  # noqa: F401  (a fixture the fold's own question asks for by name)

SEAT = "off_king"           # `rosters.yaml: factions.head_seat` for Valorsmark, the sovereign's faction: a roster id, never renamed below
POLITY, CHURCH = "Valorsmark", "Church of Solmund"
ROW = "parliamentary_debate"      # `theocracy`'s `unlawful` names it, `crown`'s names nothing


def _realm(pre="", **fx):
    """`_world()` with the head seat on the books and held by `p_king`, committed to the polity's faction. `pre` prefixes every id this builds that is
    not a roster's (the rename falsifier)."""
    w = _world(**fx)
    w.offices[SEAT] = Office(SEAT, "King", "R", ["issue"], faction=POLITY)
    w.add_tenure(Tenure(f"{pre}c_king", "p_king", faction_prop_id(POLITY), "commit", 0))
    w.add_tenure(Tenure(f"{pre}h_king", "p_king", SEAT, "hold", 0))
    return w


def _hand_over(w, to, faction, pre=""):
    """The seat's hold closes and `to`'s opens, `to` committed to `faction`."""
    for t in w.tenures:
        if t.kind == "hold" and t.object == SEAT and t.live:
            t.until = w.tick
    if faction is not None:
        w.add_tenure(Tenure(f"{pre}c_{to}", to, faction_prop_id(faction), "commit", 0))
    w.add_tenure(Tenure(f"{pre}h_{to}", to, SEAT, "hold", w.tick))


def _admitted(w):
    """Whether the `parliamentary_debate` row is tried: the host's card, or the refusal's key."""
    try:
        _build(w, row=ROWS[ROW])
    except ValueError as e:
        assert str(e).startswith("refused[unlawful]"), e
        return False
    return True


def test_the_law_in_force_follows_the_head_seat():
    """The seat held by a polity-faction holder reads `crown` and the request is tried; the hold moved to a Church-faction holder reads `theocracy`,
    whose `unlawful` names the row, and the same request is refused `unlawful`; moved back it is tried. Run again with every id not a roster's
    (the tenure ids) renamed: the same readings. A seat's holder decides whatever the default says. FALSIFIER: a `proceeding_input` that reads a
    constant, or a reader keyed on a faction's name, fails the second state."""
    assert ROW in A.CONTEXT["constitutions"]["theocracy"]["unlawful"] and not A.CONTEXT["constitutions"]["crown"]["unlawful"]
    checked = 0
    for pre in ("", "zz_"):
        w = _realm(pre)
        assert (world_q.constitution_in_force(w), _admitted(w)) == ("crown", True)
        _hand_over(w, "p_other", CHURCH, pre)
        assert (world_q.constitution_in_force(w), _admitted(w)) == ("theocracy", False)
        _hand_over(w, "p_king", None, pre)                   # p_king's own commit stands: the polity again
        assert (world_q.constitution_in_force(w), _admitted(w)) == ("crown", True)
        for default in CONSTITUTION_ARMS:
            assert world_q.constitution_in_force(_realm(pre, default_constitution=default)) == "crown", default
            checked += 1
        checked += 3
    assert checked >= 12


def test_a_vacant_head_seat_reads_the_authored_default():
    """The seat held by nobody reads `default_constitution`, for every arm, from the season it stands empty; a holder of a faction no row names reads
    the first row, never the default; the new holder's authority rules from the season he is seated. FALSIFIER: a reader that falls back to the last
    holder's, or to the default for a holder it cannot place, fails the second and third states."""
    checked = 0
    for default in CONSTITUTION_ARMS:
        w = _realm(default_constitution=default)
        _hand_over(w, "p_other", None)                              # seated, committed to no faction: no authority matches a row
        assert world_q.constitution_in_force(w) == CONSTITUTION_ARMS[0], default
        for t in w.tenures:
            if t.kind == "hold" and t.object == SEAT and t.live:
                t.until = w.tick                                     # vacant
        assert world_q.constitution_in_force(w) == default, default
        _hand_over(w, "p_mid", CHURCH)
        assert world_q.constitution_in_force(w) == "theocracy", default
        checked += 3
    assert FACTION_BY_PROP[faction_prop_id(CHURCH)] == CHURCH and AUTHORITY_BY_FACTION[CHURCH] == "church"
    assert checked == 3 * len(CONSTITUTION_ARMS) >= 9


# ======================================================================================================================================
# B51.02 (R-6; J-1, J-5) -- a proceeding's row is refused where the constitution in force names it unlawful. The verb-level list (formation decline) is not built: H-1147.
# ======================================================================================================================================
def _refused_unlawful(w, row):
    """Whether the host refuses `row` as `unlawful`; a row it passes that clause and refuses for the room's want of a seat is not refused as unlawful."""
    try:
        _build(w, row=row)
    except ValueError as e:
        return str(e).startswith("refused[unlawful]")
    return False


def test_a_proceeding_row_reads_the_same_owner(monkeypatch):
    """`proceeding_input` refuses a row `unlawful` exactly where `world_q.lawful` says the row is not lawful, under every constitution the realm can read (a vacant head seat reads
    each arm of the default), for every arrangement row. The shipped lists name no rite a row of the constitution's own authority carries, so a last case hands `crown` (the polity's)
    the rite `default`: the polity's rows of that rite are tried, every other authority's are refused. FALSIFIER: a refusal keyed on a second copy of the rule disagrees with `lawful` on some row."""
    checked = refused = excepted = 0
    for arm, named in [(a, None) for a in A.CONTEXT["constitutions"]] + [("crown", ("default",))]:
        if named is not None:
            monkeypatch.setitem(A.CONTEXT["constitutions"][arm], "unlawful", named)
        c = A.CONTEXT["constitutions"][arm]
        w = _realm(default_constitution=arm)
        for t in w.tenures:
            if t.kind == "hold" and t.object == SEAT and t.live:
                t.until = w.tick                                         # vacant: the arm is the law in force
        assert world_q.constitution_in_force(w) == arm
        for rid, row in ROWS.items():
            ok = world_q.lawful(w, row)
            assert ok == (not _refused_unlawful(w, row)), (arm, rid)
            checked += 1
            refused += not ok
            excepted += ok and row["rite"] in c["unlawful"]
    assert checked >= 9 and refused >= 2 and excepted >= 1, (checked, refused, excepted)


# ======================================================================================================================================
# B51.06 (J-3, R-8) -- the court reads the era's standing conditions. A war is planted by hand (a WAR Proposition and the declarer's commit, as `declare` writes them).
# ======================================================================================================================================

def _plant_war(w, pid, a, b, tick=1):
    """A WAR Proposition between factions `a` and `b`, the declarer's commit edge and the Event, as `declare` writes them: `civil_war` where both are domestic, else `foreign_war`."""
    from ..state.carriers import Act, Event, Proposition
    from ..harness import probes as P
    w.propositions[pid] = Proposition(pid, world_q.WAR_MOOD, a, "war", b, 0)
    w.add_tenure(Tenure(f"t_{pid}", "p_king", pid, "commit", tick))
    w.acts.append(Act(id=f"a_{pid}", actor="p_king", verb="declare", payload={"subject": a, "value": b}))
    w.log.append(Event(f"e_{pid}", "war.declared", [P.apparatus_receipt(w, pid, "set", "Event", "exists"), P.apparatus_receipt(w, f"t_{pid}", "set", "Event", "exists")], [f"a_{pid}"], tick))


def _sitting(w):
    """The strife cells a proceeding is built under: `(turns, unrest, gravity)` of the sitting's rite, at an effort the row's turn range does not clamp."""
    rite = _build(w, row=ROWS[ROW], effort=2)[0].rite
    return rite.turns, rite.unrest, rite.gravity


def _standing(*kinds):
    """`world_q.troubles` rows still open, one per kind: the reading handed to `strife_in_force` for a kind with no emitter yet."""
    return [world_q.Trouble(k, None, (), f"e_{k}", 0, None, None, True) for k in kinds]


def test_a_court_in_a_realm_at_war_reads_the_war_row(monkeypatch):
    """A realm with a `civil_war` or `foreign_war` standing is tried under the `war` row with `court_reads_strife` on and under `peace` off; one with no condition mapped reads `peace` on;
    a `dearth` reads its own row; two conditions read the row of the higher `unrest`. FALSIFIER: the map read with the switch off reddens the off arm (a mutation run once)."""
    from ..data.rosters import FOREIGN_FACTION_IDS, faction_prop_id
    cells = A.CONTEXT["strife"]
    peace = _sitting(_realm(court_reads_strife=False))
    assert peace[0] + cells["war"]["turns"] >= 1                           # the clamp leaves room for the war row's turn
    war = tuple(p + cells["war"][k] - cells["peace"][k] for p, k in zip(peace, ("turns", "unrest", "gravity")))
    assert war != peace
    checked = 0
    for on in (False, True):
        w = _realm(court_reads_strife=on)
        assert world_q.strife_in_force(w) is None and _sitting(w) == peace, on                          # no condition mapped: `peace`, either arm
        checked += 1
    for cond, b in (("civil_war", faction_prop_id("Hafenmark")), ("foreign_war", sorted(FOREIGN_FACTION_IDS)[0])):
        for on in (False, True):
            w = _realm(court_reads_strife=on)
            _plant_war(w, "war_x", faction_prop_id(POLITY), b)
            assert world_q.open_era(world_q.flows_in(w)).conditions[-1] == cond, cond
            assert _sitting(w) == (war if on else peace), (cond, on)
            p = w.persons["p_bench"] if "p_bench" in w.persons else next(q for i, q in sorted(w.persons.items()) if i != "p_king")
            with pytest.MonkeyPatch.context() as m:
                m.setattr(world_q, "_war_waged", lambda _w, _p: True)          # this planted war has nobody seated to wage it
                assert world_q.strife_heard(w, p) is None, "ED-WR-0124: the odds they believe read no war they have heard nothing of"
                p.ledger.append(Claim("c_war", p.id, "war_x", "war.declared", True, w.tick, "told_by", 100, "own"))
                assert world_q.strife_heard(w, p) == "war"
            checked += 1
    monkeypatch.setattr(world_q, "_trouble_rows", lambda w, only=None: _standing("dearth"))          # the reader is handed the condition, so no hunger need be staged
    assert world_q.strife_in_force(_realm()) == "famine"
    monkeypatch.setattr(world_q, "_trouble_rows", lambda w, only=None: _standing("civil_war", "dearth"))
    assert world_q.strife_in_force(_realm()) == "famine"                                               # `famine` has the higher `unrest` of the two rows
    monkeypatch.setitem(A.CONTEXT["strife_of"], "dearth", "peace")
    assert world_q.strife_in_force(_realm()) == "war"                                                  # the highest of what is left
    assert checked >= 4
