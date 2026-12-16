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
from ..state.carriers import Office, Tenure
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
# B51.02 (R-6; J-1, J-5) -- an unlawful act is not offered, and is refused if formed. `unlawful_verbs: []` ships on every row (content, Jordan's), so each test lists a verb by hand.
# ======================================================================================================================================
def _list_verb(monkeypatch, verb="requisition", constitution="crown"):
    """A constitution lists `verb` unlawful, and the verb table and the log's roster are what the LOADER builds under that list (`_load_verb_table`, `derive_event_kinds`: the
    keyed `lawful` clause and its kind), swapped in for one test. Returns the kinds the roster gains."""
    monkeypatch.setitem(A.CONTEXT["constitutions"][constitution], "unlawful_verbs", (verb,))
    monkeypatch.setattr(VERBS, "UNLAWFUL_VERBS", frozenset({verb}))
    table = VERBS._load_verb_table()
    kinds = VERBS.derive_event_kinds(table, VERBS.MATRIX, VERBS.FOLD_KINDS, VERBS.LOGGED_KINDS)
    monkeypatch.setitem(VERBS.VERB_TABLE, verb, table[verb])
    monkeypatch.setattr(_resolve, "EVENT_KINDS", kinds)
    return kinds - VERBS.EVENT_KINDS


def _offered(w, who=S.REEVE):
    """The verbs `who` forms on the question he answers first, through the real `questions_for` and the real `opening_set`."""
    p = w.persons[who]
    qs = world_q.questions_for(w, p, since=(w.tick, 0))
    assert qs, "the reeve is asked nothing"
    return qs[0], {c.verb for c in _options.opening_set(p, _assemble(p, qs[0], 12), qs[0], w.fixtures)}


def test_an_unlawful_verb_is_not_offered(monkeypatch):
    """The reeve, told of the granary's stock, forms `requisition`; the constitution in force (`crown`, the seat of nobody's the default) listing it unlawful, his question carries the
    list and he forms no `requisition`, and every other verb he formed he forms still. A list that names a verb he does not hold changes nothing. FALSIFIER: the slot unread
    (`opening_set` dropping its test of `Question.unlawful`) leaves `requisition` offered and fails the second state."""
    w = _reeve_world()
    _tell(w, S.GRANARY, 60)
    q, before = _offered(w)
    assert "requisition" in before and q.unlawful == () and len(before) >= 2
    checked = 0
    for listed, gone in (("requisition", {"requisition"}), ("tell", set())):
        monkeypatch.setitem(A.CONTEXT["constitutions"]["crown"], "unlawful_verbs", (listed,))
        q, after = _offered(w)
        assert q.unlawful == (listed,) and after == before - gone and ("requisition" in after) == (listed != "requisition"), (listed, sorted(after))
        checked += 1
    monkeypatch.setitem(A.CONTEXT["constitutions"]["crown"], "unlawful_verbs", ())
    assert _offered(w)[1] == before
    assert checked >= 2


def test_an_unlawful_act_formed_anyway_is_refused_at_the_fold(monkeypatch, consent_waived):
    """The act is formed while the list is empty, the list then names `requisition`, and the fold refuses it `requisition.unlawful` -- a kind the loader derived into the roster, before
    the licence is read (the count is waived here, so the act stands licensed and is still refused) -- and it moves no grain; the same act under the empty list passes every clause (it is taken or its draw is lost). FALSIFIER: a
    fold that does not ask `lawful` (the clause dropped from `_admits`) does not refuse the act in the second state."""
    def fold(listed):
        w = _reeve_world()
        _tell(w, S.GRANARY, 60)
        p = w.persons[S.REEVE]
        qs = world_q.questions_for(w, p, since=(w.tick, 0))
        from ..decision.choose import pack_scenes
        from ..state.ids import H
        cands = [c for c in _options.opening_set(p, _assemble(p, qs[0], 12), qs[0], w.fixtures) if c.verb == "requisition"]
        acts = [a for sc in pack_scenes(p, cands, 99, w.fixtures, lambda who, verb, subj: H(w.world_seed, w.tick, who, f"act:{verb}:{subj}")) for a in sc.acts
                if a.payload.get("subject") == S.GRANARY]
        assert acts, "no requisition was formed to refuse"
        gained = _list_verb(monkeypatch) if listed else set()
        if listed:
            w.log._kinds = _resolve.EVENT_KINDS        # the log's own roster is the one the loader derived
        out = SeasonDriver(w).resolve(mint_token(w, WriteClass.ACTS), acts, contest_max_depth=w.fixtures.get("contest_max_depth"))
        return w, {e.kind for e in out}, gained
    w0, kinds0, _ = fold(False)
    assert kinds0 and kinds0 <= {"requisition.taken", "requisition.resisted"}, kinds0         # past every clause: taken, or its draw lost (the Failure band's own kind)
    w1, kinds1, gained = fold(True)
    assert gained == {"requisition.unlawful"} and "requisition.unlawful" in kinds1 and "requisition.taken" not in kinds1, (kinds1, gained)
    assert w1.rungs[S.GRANARY].stores["grain"] == 60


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
            ok = world_q.lawful(w, "argue", row)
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


def test_a_court_in_a_realm_at_war_reads_the_war_row(monkeypatch):
    """A realm with a `civil_war` or `foreign_war` standing is tried under the `war` row with `court_reads_strife` on and under `peace` off; one with no condition mapped reads `peace` on;
    a `dearth` and a `schism` read their own rows; two conditions read the row of the higher `unrest`. FALSIFIER: the map read with the switch off reddens the off arm (a mutation run once)."""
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
            checked += 1
    for cond, row in (("dearth", "famine"), ("schism", "schism")):                                    # no emitter yet: the reader is handed the conditions
        monkeypatch.setattr(world_q, "open_era", lambda fl, c=cond: type("E", (), {"conditions": (c,)})())
        assert world_q.strife_in_force(_realm()) == row, cond
        checked += 1
    monkeypatch.setattr(world_q, "open_era", lambda fl: type("E", (), {"conditions": ("civil_war", "dearth", "schism")})())
    assert world_q.strife_in_force(_realm()) == "famine"                                               # `famine` has the highest `unrest` of the three rows
    monkeypatch.setitem(A.CONTEXT["strife_of"], "dearth", "peace")
    assert world_q.strife_in_force(_realm()) == "war"                                                  # the highest of what is left
    assert checked >= 4
