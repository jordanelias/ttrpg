"""v12 B26.12 (`14_VERBS_MATERIAL_E` §2): `research` TEACHES WHAT IT READ, ON A PAPER A MAN HAS HEARD OF THAT LIES WHERE HE STANDS.

`queries/world_q.py::papers_consulted` stamps the Records his own ledger names, that he does not hold and that are at his rung, as the bare `Record`, which `research` alone keeps;
the look the row's `observes:` takes (`loop/witness.py`) then deposits the paper's `content:<kind>` as its holder would hold it, WITHOUT the hold."""
from __future__ import annotations

import pytest

from ..harness import probes as P
from ..loop.driver import SeasonDriver
from ..queries import world_q
from ..state.carriers import Act, Claim, Said
from .test_playable_inquiry import _look

pytestmark = pytest.mark.notice_off      # R07.fi B98.18: `notice_arm` ships `on`; this file reads what a bystander deposits

WRITER, READER = "p_low", "p_mid"          # both stand at `Hh` in `tiny_world`; `p_high` stands at `S`
GRAIN = ("Hh", "stores:grain")


def _world_with_account():
    from .test_vm_mat_d_paper import _write, _writer_holds
    w = P.tiny_world()
    d = SeasonDriver(w)
    rec = _write(w, d, "Success", _writer_holds(w))
    return w, d, rec.id


def _forgets(w, pid, rid):
    """`pid` holds no claim about the paper (the writing was witnessed where he stood, so he heard of it as it was made)."""
    w.persons[pid].ledger[:] = [c for c in w.persons[pid].ledger if c.subject != rid]


def _researches(w, pid):
    from ..decision.options import opening_set
    from ..state.carriers import View
    p = w.persons[pid]
    return [c.operands.get("subject") for q in world_q.questions_for(w, p)
            for c in opening_set(p, View(p.id, [], w.fixtures.get("view_k")), q, w.fixtures) if c.verb == "research"]


def test_research_forms_on_papers_he_has_heard_of_where_he_stands_and_teaches_content_without_the_hold(monkeypatch):
    """The writer holds two accounts; the reader saw both written and stands at their rung. Through the real formation `research` forms on both; at `Success` the reader
    then holds the paper's `content:account` claim and no `hold`, at `Failure` he holds nothing of it. CONTROLS: with `papers_consulted` emptied the same reader is
    offered no `research` on either (the term is what forms it); the man who has heard of the paper but stands at another rung (`p_high`) is stamped none; and a reader
    holding no claim about a paper is stamped none."""
    from .test_vm_mat_d_paper import _write
    w, d, rid = _world_with_account()
    rid2 = _write(w, d, "Success", Said(*GRAIN, 41, 90, ()), key="acct2").id
    assert set(_researches(w, READER)) == {rid, rid2}
    assert world_q.papers_consulted(w, w.persons[READER]) == (rid, rid2)
    w.persons["p_high"].ledger.append(Claim("c_heard", "p_high", rid, "record.created", True, 0, "told_by", 60, "own", chain=(WRITER,)))
    assert world_q.papers_consulted(w, w.persons["p_high"]) == (), "control: the paper is at another rung"
    w.persons[READER].ledger[:] = [c for c in w.persons[READER].ledger if c.subject != rid2]
    assert world_q.papers_consulted(w, w.persons[READER]) == (rid,), "control: no claim, no stamp"
    w.persons[READER].ledger[:] = [c for c in w.persons[READER].ledger if c.subject != rid]
    assert world_q.papers_consulted(w, w.persons[READER]) == ()
    w.persons[READER].ledger.append(Claim("c_heard2", READER, rid, "record.created", True, 0, "told_by", 60, "own", chain=(WRITER,)))
    w.persons[READER].ledger.append(Claim("c_heard3", READER, rid2, "record.created", True, 0, "told_by", 60, "own", chain=(WRITER,)))
    monkeypatch.setattr(world_q, "papers_consulted", lambda w, p, homes=None: ())
    assert _researches(w, READER) == [], "control: the term is what forms it"
    monkeypatch.undo()
    checked = 0
    for band, taught in (("Success", True), ("Failure", False)):
        w2, d2, rid3 = _world_with_account()
        _look(w2, d2, Act(id="rs", actor=READER, verb="research", payload={"subject": rid3}), band)
        content = [c for c in w2.persons[READER].ledger if c.subject == rid3 and c.predicate == "content:account"]
        assert bool(content) == taught, (band, content)
        assert world_q.hold_force(w2, rid3).subject == WRITER, band
        assert not [t for t in w2.persons[READER].tenures if t.kind == "hold" and t.object == rid3], band
        checked += 1
    assert checked == 2


# ======================================================================================
# v12 B26.13 (`14_VERBS_MATERIAL_E` §3): `reconstruct` CONCLUDES. It forms only where his own ledger names a doer of a deed done to the subject (`person_q.conclusion_cites`, the value
# space; a subject with none is declined at formation), it is drawn `demanding` with one `proofs` level per independent root beyond the first among the claims it cites, and at a winning
# band WITNESS deposits the conclusion to its maker. A hand-built world, so the deed, its witness and the liar are placed (a forging concludes since S-R04.c7.05, `test_conclusion.py`).
# ======================================================================================
VICTIM, KILLER, NAMED_WRONG, LIAR = "p_king", "p_other", "p_high", "p_mid"
DEED = "person.died"


def _concluder(seed):
    """`tiny_world` at `seed`: `p_low` saw `p_other` do the death of `p_king` (the deed's actor, firsthand) and was told by `p_mid` that `p_high` did it (a told death and a told sighting
    naming the wrong hand, so his ledger names two doers and the suspect is his choice)."""
    from ..epistemic import Seen
    from ..queries import person_q
    w = P.tiny_world()
    w.world_seed = seed
    stratum = next(iter(person_q._KIND_STRATA[DEED]))
    led = w.persons[WRITER].ledger
    led.append(Claim("c_death_own", WRITER, VICTIM, DEED, True, 0, "firsthand", 100, "own"))
    led.append(Claim("c_seen_own", WRITER, VICTIM, "seen", Seen(stratum=stratum, who=KILLER), 0, "firsthand", 100, "own"))
    led.append(Claim("c_death_told", WRITER, VICTIM, DEED, True, 1, "told_by", 100, "own", chain=(LIAR,)))
    led.append(Claim("c_seen_told", WRITER, VICTIM, "seen", Seen(stratum=stratum, who=NAMED_WRONG), 1, "told_by", 100, "own", chain=(LIAR,)))
    return w


def _reconstructs_on(w, subject):
    from ..decision.options import opening_set
    from ..state.carriers import Question, View
    p = w.persons[WRITER]
    q = Question("q_b2613", "claim_landed", (subject,), "")
    return [c for c in opening_set(p, View(p.id, [], w.fixtures.get("view_k"), q), q, w.fixtures) if c.verb == "reconstruct"]


def test_reconstruct_deposits_a_conclusion_and_sometimes_a_wrong_name():
    """FI-03's §3 gate over 20 seeds: the shipped chooser picks his suspect (a draw weighted by support, `choose.settle_conclusions`), the act is drawn through the real fold at its row's
    difficulty, and WITNESS deposits `(p_king, concluded:person.died, doer)` to its maker. Over the seeds a conclusion is deposited in more than zero acts and the suspect he concludes
    on is the man who did it in some runs and the man his ledger was lied to about in others; every deposit is the act's own suspect at Success and Overwhelming, the deed alone
    (`True`) at Partial, nothing at Failure, so no deposit names a man his ledger does not name and a wrong suspect is deposited whenever his draw wins. Whether a WRONG NAME IS
    DEPOSITED at these 20 seeds is the row's reading (printed, read once), not asserted. CONTROLS: `reconstruct` is not withheld; a subject his ledger names no doer for forms none
    (`p_mid`, of whom he holds nothing), and with every sighting gone the victim forms none either."""
    from ..data.matrix import WriteClass
    from ..decision.choose import make_ranker
    from ..loop.driver import mint_token
    from ..state.carriers import Question, View
    from ..state.ids import draw_factory
    assert "reconstruct" not in P.tiny_world().fixtures.get("withheld_verbs")
    w0 = _concluder(0)
    assert _reconstructs_on(w0, LIAR) == [], "control: no deed done to him in his ledger, no reconstruct"
    w0.persons[WRITER].ledger[:] = [c for c in w0.persons[WRITER].ledger if c.predicate != "seen"]
    assert _reconstructs_on(w0, VICTIM) == [], "control: his ledger names no doer, no reconstruct"
    table, checked = [], 0
    for seed in range(20):
        w = _concluder(seed)
        p = w.persons[WRITER]
        v = View(p.id, [], w.fixtures.get("view_k"), Question("q_b2613", "claim_landed", (VICTIM,), ""))
        (c,) = make_ranker(w.fixtures, verbs=frozenset({"reconstruct"}), draw=draw_factory(seed, lambda: 0))(p, v)
        act = Act(id=f"rc{seed}", actor=p.id, verb="reconstruct", payload={"subject": VICTIM, **c.operands})
        d = SeasonDriver(w)
        from ..data.matrix import Step
        w.step = Step.RESOLVE
        w.acts.append(act)
        evs = d.resolve(mint_token(w, WriteClass.ACTS), [act], contest_max_depth=w.fixtures.get("contest_max_depth"))
        mine = [e for e in evs if e.causes and e.causes[0] == act.id]
        w.log.extend(e for e in evs if e not in w.log)
        w.step = Step.WITNESS
        d.witness(mint_token(w, WriteClass.INTERIOR), mine)
        named = [x.value for x in p.ledger if x.predicate == f"concluded:{DEED}"]
        chosen, (band,) = c.operands["concluded"][2], [e.degree for e in mine]
        table.append((seed, chosen, band, named))
        assert named == {"Overwhelming": [chosen], "Success": [chosen], "Partial": [True], "Failure": []}[band], (seed, chosen, band, named)
        checked += 1
    assert checked >= 20
    print("\nseed, chosen, band, deposited:", *table, sep="\n")
    assert [n for *_x, n in table if n], table
    assert {KILLER, NAMED_WRONG} == {chosen for _s, chosen, *_x in table}, table


def test_two_roots_win_more_often_than_one_at_the_same_pool():
    """The `proofs` source: one level per independent root beyond the first among the claims a conclusion cites (`person_q.claim_origin`), so the same act at the same pool carries more
    leverage when two tellers name the doer than when one does, and the roll's odds of a winning band rise. CONTROL: one root brings no level (zero leverage from it)."""
    from ..seam.wrappers import sigma
    w = _concluder(0)
    act1 = Act(id="rc_one", actor=WRITER, verb="reconstruct",
               payload={"subject": VICTIM, "concluded": (VICTIM, DEED, KILLER), "cites": ("c_death_own",)})
    act2 = Act(id="rc_two", actor=WRITER, verb="reconstruct",
               payload={"subject": VICTIM, "concluded": (VICTIM, DEED, KILLER), "cites": ("c_death_own", "c_death_told")})
    one = sigma.contest_input(w, [WRITER], verb="reconstruct", subject=VICTIM, examined=VICTIM, act=act1)
    two = sigma.contest_input(w, [WRITER], verb="reconstruct", subject=VICTIM, examined=VICTIM, act=act2)
    assert (one.proofs, two.proofs) == (0.0, 1.0), (one.proofs, two.proofs)
    assert one.pool == two.pool and two.leverage > one.leverage, (one, two)
    # THE BELIEVED ODDS RISE TOO (R04.c7): the writer's own estimate (`odds_of` mode (b)) reads the same corroboration off his own ledger (`sigma._corroboration`), so
    # his believed odds are the dealt ones, and the share at Success or better is larger with two roots.
    believed = [sigma.odds_of(w, a, believer=w.persons[WRITER]) for a in (act1, act2)]
    assert believed == [sigma.odds_of(w, a) for a in (act1, act2)], believed
    assert sum(believed[1][2:]) > sum(believed[0][2:]), believed
