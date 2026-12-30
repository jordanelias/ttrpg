"""B36.08 -- `queries/person_q.py::journal`, a person's own account of the season, told only from what he holds (NM-W5). Every test here observes the
journal's lines over a person's own ledger; none reads a World, an act store or a log to decide what a line may say.

  * `test_journal_emits_no_field_its_seen_struct_lacks` -- over every person of a seeded realm, each term a line emits (`who`, `why`, `stratum`, `marks`)
    is one a `Seen` struct in HIS OWN ledger (or his own `doer` stamp) holds; the control is the instrument chronicle's count over the same persons;
  * `test_unseen_actor_prints_unattributed` -- a deed whose sighting carries `who=None` prints `unattributed` and never the actor;
  * `test_two_persons_sharing_a_reach_get_different_journals` -- two holders of one deed whose channels supplied different terms print different lines;
  * `test_a_journal_call_per_person_moves_no_hash` -- `build_realm(0)` over two seasons, with and without a journal call per person per season.
"""

from __future__ import annotations

import re
from types import SimpleNamespace as NS

import pytest

from ..boot.realm import build_realm
from ..data.verbs import DEED_KINDS
from ..epistemic import Seen
from ..harness import chronicle as CH
from ..harness import storybar as SB
from ..loop.driver import SeasonDriver
from ..queries.person_q import _seen_index, account, deed_doer, journal
from ..state.carriers import Act, Claim
from ._seat_at_success import war_at_will  # noqa: F401

SEED, SEASONS, CAP = 0, 2, 10
DEED = sorted(DEED_KINDS)[0]                                   # a kind `is_deed` reads; the one owner of the roster is `data/verbs.py`
TERM = re.compile(r" \| (who|why|stratum|marks)=([^|]*?)(?= \||$)")


@pytest.fixture(scope="module")
def driven():
    return SB.drive(SEED, SEASONS, "off", CAP)


def _held(pid="h", *claims):
    return NS(id=pid, ledger=list(claims), pursuits={}, conviction={}, scar={}, stance=[], tenures=[])


def _deed(cid, doer=None, source="firsthand", subject="x", when=0, chain=()):
    return Claim(cid, "h", subject, DEED, True, when, source, 5, "own", chain=chain, doer=doer)


def _sight(cid, seen, subject="x", when=0):
    return Claim(cid, "h", subject, "seen", seen, when, "firsthand", 5, "own")


def _terms(line: str) -> dict:
    return {k: v for k, v in TERM.findall(line)}


def _violations(p, lines) -> list:
    """The terms a line of `p`'s journal emits that no `Seen` in HIS ledger (nor his own `doer` stamp, nor a `Claim.value.who`) holds."""
    seen = [c.value for c in p.ledger if isinstance(c.value, Seen)]
    held = {"who": {s.who for s in seen if s.who is not None} | {c.doer for c in p.ledger if c.doer is not None},
            "why": {s.why for s in seen if s.why is not None},
            "stratum": {s.stratum for s in seen if s.stratum is not None},
            "marks": {str(s.marks) for s in seen if s.marks is not None}}
    held["who"] |= {d for c in p.ledger if (d := deed_doer(c, _seen_index(p.ledger))) is not None}
    return [(k, v) for ln in lines for k, v in _terms(ln).items() if v not in held[k]]


def test_journal_emits_no_field_its_seen_struct_lacks(driven):
    """W5 falsifier 1: 'Fields the journal emits that the focalizer's `seen` struct lacks: 0'. CONTROL (above 0): the instrument chronicle names the actor of
    every act a focalizer holds a claim of, and over the same persons it names actors his own ledger never named."""
    w, d, _ = driven
    emitted = leaked = instrument = 0
    for p in w.persons.values():
        lines = journal(p, (0, 0), k=10 ** 6)
        emitted += sum(len(_terms(ln)) for ln in lines)
        leaked += len(_violations(p, lines))
        named = {c.doer for c in p.ledger if c.doer} | {c.value.who for c in p.ledger if isinstance(c.value, Seen) and c.value.who}
        tags = CH.focus_tags(w.log, d.act_of, account(p, (0, 0)))
        by_id = {a.id: a for a in d.act_of.values()}
        instrument += sum(1 for aid in tags if by_id[aid].actor not in named)
    assert emitted >= 1, "no person's journal emitted a term: the check observed nothing"
    assert leaked == 0, f"{leaked} journal terms are in no Seen struct of the holder's ledger"
    appraisals = [(p, ln) for p in w.persons.values() for ln in journal(p, (0, 0), k=10 ** 6) if ln.startswith("judged")]
    assert all(ln.startswith(f"judged by {p.id} (his own appraisal) | ") for p, ln in appraisals), appraisals
    assert instrument > 0, "the control: the instrument names actors the focalizers' own ledgers never named, or this check could not fail"
    planted = _violations(NS(id="h", ledger=[], pursuits={}), [" | who=p_somebody_else"])
    assert planted == [("who", "p_somebody_else")], "the violation counter cannot see a planted actor"


def test_unseen_actor_prints_unattributed():
    """The carry-forward's planted failure: a deed reaching the focalizer with `seen.who = None` prints `unattributed`; the actor's id appears nowhere."""
    hidden = _held("h", _deed("c1"), _sight("s1", Seen(stratum="movement", who=None)))
    line = next(ln for ln in journal(hidden, (0, 0)) if "c1" in ln)
    assert "unattributed" in line and "who=" not in line, line
    named = _held("h", _deed("c1"), _sight("s1", Seen(stratum="movement", who="p_actor")))
    line = next(ln for ln in journal(named, (0, 0)) if "c1" in ln)
    assert "who=p_actor" in line and "unattributed" not in line, line                     # control: the same deed with the term supplied names him
    # a reason is told only for his own act: the same sighting carrying a `why` prints it on a deed he did and on no one else's
    reasoned = _held("h", _deed("c1", doer="h"), _sight("s1", Seen(stratum="movement", why="c0")),
                     _deed("c2", subject="y"), _sight("s2", Seen(stratum="movement", who="p_actor", why="c0"), subject="y"))
    own, other = (next(ln for ln in journal(reasoned, (0, 0)) if cid in ln) for cid in ("c1", "c2"))
    assert "why=c0" in own and "who=h" in own and "why=" not in other and "who=p_actor" in other, (own, other)


def test_two_persons_sharing_a_reach_get_different_journals(war_at_will):
    """W5 falsifier 3: two holders of ONE deed (same subject and kind, deposited from one Event) whose channels supplied different `who` print different lines for it. The Event, not the day, names the deed:
    far news is dated by the day it arrives (NEWS, v19)."""
    w = build_realm(SEED)
    # HAND-BUILT: the King is made to declare war on Hafenmark, a deed those in the room see him do and the realm hears of as news; who saw, who only heard and what each holds are WITNESS's and the post's own.
    declared: list = []

    def choose(p, v, s, ask):
        ask()
        if p.id == "p_npc_020" and not declared:
            declared.append(p.id)
            return [Act(id="journal:war", actor=p.id, verb="declare", via="off_king", payload={"subject": "fac_hafenmark"})]
        return []
    SeasonDriver(w).season(choose, None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    assert [e.kind for e in w.log if "journal:war" in e.causes and e.kind == "war.declared"] == ["war.declared"]
    deed_of = {c.subject: e.causes[0] for e in w.log if e.kind == "claim.deposited" for c in e.changes}
    cells: dict = {}
    for p in w.persons.values():
        seen: dict = {}
        for c in p.ledger:
            if isinstance(c.value, Seen) and not c.chain:
                seen.setdefault((c.subject, c.when, c.lap), []).append(c.value)
        sight = {k: v[0] for k, v in seen.items() if len(v) == 1}               # one sighting on the key: with two, which of them is the deed's is what this test cannot say
        for c in p.ledger:
            if c.predicate in DEED_KINDS and c.value is True and not c.chain:     # no sighting at all is a channel that supplied no `who`: word that came by rider
                cells.setdefault((c.subject, c.predicate, deed_of.get(c.id)), []).append((p, c, sight.get((c.subject, c.when, c.lap))))
    checked = 0
    for holders in cells.values():
        withwho = [h for h in holders if h[2] is not None and h[2].who is not None and h[1].doer is None]
        without = [h for h in holders if (h[2] is None or h[2].who is None) and h[1].doer is None]
        if withwho and without:
            (pa, ca, _), (pb, cb, _) = withwho[0], without[0]
            la = next(ln for ln in journal(pa, (0, 0), k=10 ** 6) if ca.id in ln)
            lb = next(ln for ln in journal(pb, (0, 0), k=10 ** 6) if cb.id in ln)
            assert "who=" in la and "unattributed" in lb and "who=" not in lb, (la, lb)
            checked += 1
    assert checked >= 1, "no deed in the realm is held by one person who saw who did it and one who did not"


def test_a_journal_call_per_person_moves_no_hash(driven):
    """HASH EQUAL: `content_hash()` of `build_realm(0)` over two seasons is equal with and without a journal call per person per season."""
    plain, _, _ = driven                                                                # the fixture is the same `drive(SEED, SEASONS, "off", CAP)`, read only by its other tests
    called = []

    def journals(w, _summary, _n):
        called.append(sum(len(journal(p, (0, 0))) for p in w.persons.values()))

    with_calls, _, _ = SB.drive(SEED, SEASONS, "off", CAP, on_season=journals)
    assert len(called) == SEASONS and max(called) > 0, called                          # the calls ran and told something
    assert with_calls.content_hash() == plain.content_hash()
