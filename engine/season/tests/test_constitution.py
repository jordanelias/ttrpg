"""B51.01: THE CONSTITUTION IN FORCE (`world_q.constitution_in_force`), one reader in two live branches, and the proceeding that reads it.

The law a proceeding is tried under follows who holds the realm's head seat: the authority of his faction selects the `arrangements.yaml:
context.constitutions` row that is its own (R-5); a seat held by nobody reads `Fixtures default_constitution` (R-26). The shipped realm's head
seat never changes hands, so there it reads `crown`; the stage shows in a realm built, or played, into another constitution."""
from __future__ import annotations

from ..data import arrangements as A
from ..data.fixtures import CONSTITUTION_ARMS
from ..data.rosters import AUTHORITY_BY_FACTION, FACTION_BY_PROP, faction_prop_id
from ..queries import world_q
from ..state.carriers import Office, Tenure
from .test_sc_proceeding_host import ROWS, _build, _world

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
