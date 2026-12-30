"""Hand-built governance scaffolding the seat tests share (B21c: `test_cr32_ladders`, `test_cr34_declared_disposal`, `test_cr35_election`,
`test_cr36_nomination`, `test_cr37_deposition`). A helper, no tests: each function writes or reads the world exactly as the copies it
replaced did, so no assertion moves with it.
"""
from __future__ import annotations

import pytest

from engine.season.data.rosters import faction_prop_id
from engine.season.epistemic import SEEN_PREDICATE, Seen
from engine.season.queries import world_q
from engine.season.queries.person_q import known_persons
from engine.season.state.carriers import Claim, Office, Person, Proposition, Rung, Tenure


@pytest.fixture
def consent_waived(monkeypatch):
    """The world before v12 B24a.01 (CR-58): `rosters.yaml: consent_acts` lists no rung kind, so a cession or a requisition needs no council's count. A
    test whose question is the act's fold -- its clauses, its write, who hears it -- and not the count asks for it; the count's own tests are
    `test_sc_consent.py`'s and must NOT use it. Name the fixture at the site; the reason is here."""
    monkeypatch.setattr(world_q, "CONSENT_RUNG_KINDS", frozenset())


def seat(w, sid, post, rung, remit, holder, tenure=None, **office):
    """Build Office `sid` (scope `rung`; `office` its other fields) and, where `holder` is not `None`, his live `hold` on it (`tenure` its id,
    else `t_seat_<sid>`)."""
    off = Office(sid, post, rung, list(remit), **office)
    off.scope_rung = rung
    w.offices[sid] = off
    if holder is not None:
        w.add_tenure(Tenure(tenure or f"t_seat_{sid}", holder, sid, "hold", since=0))


def vacate(w, sid):
    """End every `hold` on `sid` at tick 0 (the tiny world's Duke's seat, cleared before a test builds its own seats)."""
    for t in list(w.tenures):
        if t.kind == "hold" and t.object == sid:
            t.until = 0


def church_land(w, rung):
    """REA-1: a Church court reaches an accused only on land that admits it (`rosters.yaml: church_reach`), and a hand-built world gives no faction any
    land. This gives the Church `rung`: a seatless churchman, committed to the Church, holds it."""
    fac = faction_prop_id("Church of Solmund")
    w.propositions.setdefault(fac, Proposition(fac, "OUGHT", fac, "creed", True, 0))
    if "p_abbot" not in w.persons:
        w.persons["p_abbot"] = Person("p_abbot", "an abbot")
        w.rungs["p_abbot"] = Rung("p_abbot", "person")
        commit(w, "p_abbot", fac)
    w.add_tenure(Tenure(f"t_church_land_{rung}", "p_abbot", rung, "hold", since=0))


def holders(w, obj):
    """The subjects of the live `hold`s on `obj`, in store order."""
    return [t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object == obj]


def give_by_hand(w, rid, to):
    """H-229's residue: the resolution's one live `hold` closes and the receiver's opens -- `give`'s two edges, written by hand."""
    held, = [t for t in w.tenures if t.kind == "hold" and t.live and t.object == rid]
    held.until = w.tick
    w.add_tenure(Tenure(f"t_given_{rid}_{to}", to, rid, "hold", since=w.tick))


def commit(w, who, obj, key=None, until=None):
    """`who`'s `commit` to `obj` from tick 0 (`key` its id, else `cm_<who>_<obj>`)."""
    w.add_tenure(Tenure(key or f"cm_{who}_{obj}", who, obj, "commit", since=0, until=until))


def ought(w, who, pid, subject, predicate, mood="OUGHT", until=None, key=None):
    """`who` commits to Proposition `pid` (minted as `mood` about `subject` naming `predicate`, true, if absent)."""
    if pid not in w.propositions:
        w.propositions[pid] = Proposition(pid, mood, subject, predicate, True, 0)
    commit(w, who, pid, key=key, until=until)


def see(w, who, whom, when=0):
    """WITNESS's deposit, planted: `who`'s own firsthand sighting of `whom`, dated `when`. The verbs below are offered on believed company
    (`person_q.present_persons`: a person he holds a firsthand `seen` claim of since his own newest movement), so a verb whose cell carries a `with` conjunct on `to`
    (`fight`, `give`, `argue`, `tell`, `lie`, `accept`) is offered only to a person he has seen; a hand-built world holds no sighting. A sighting alone forms nothing:
    `present_persons` is a subset of the persons he knows, so pair it with the `exists:Person` claim where the world does not already hold one."""
    w.persons[who].ledger.append(Claim(f"c_saw_{who}_{whom}", who, whom, SEEN_PREDICATE, Seen(stratum="speech", who=whom), when, "firsthand", 100, "own", 0))


def sees_whom_they_know(w):
    """Everybody is given a firsthand sighting of everyone they know: a hand-built world's way of having them all in one company, since a telling is offered only to those seen
    since the teller's own last move (`person_q.present_persons`)."""
    for p in list(w.persons.values()):
        for whom in known_persons(p.ledger, p.id):
            if not any(c.id == f"c_saw_{p.id}_{whom}" for c in p.ledger):
                see(w, p.id, whom, w.tick)
