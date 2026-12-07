"""v12 B25.04 (`14_VERBS_SOCIAL2_B_a_word_with_content` §4): A PERSON KNOWS THE SEATS OVER HIS HOME, AND SWEARING TO A SEAT IS DRAWN.

Lane: the season loop's governance acts (game-state: each test observes the acts a person forms and the Events and edges the fold leaves).

  * `test_oblige_forms_and_admission_is_drawn` -- the gate's §4 line, `build_realm(s)`, s = 0-2, two seasons: `oblige` is formed at every seed and attempted; the
    draw refuses some joiner (a graded loss: `duty.refused` at the Failure band) and the oaths that stand are `duty.taken` or `duty.probation`; planted at each
    band the fold opens the edge a Success band opens (full term), a Partial band opens (half the term, `duty.probation`) and a Failure opens none;
  * `test_no_seat_reaches_his_home_no_oblige` -- the falsifier §4: a person whose home no seat's purview reaches is told of seats and is offered no `oblige`.

The realm readings (the hash, the counts) are commit-body readings, never assertions here.
"""
from __future__ import annotations

from engine.season.boot.realm import build_realm
from engine.season.data.matrix import Step, WriteClass
from engine.season.decision import assemble
from engine.season.decision.options import opening_set
from engine.season.harness import aperture as A
from engine.season.loop.driver import SeasonDriver, mint_token, resolvable_verbs
from engine.season.queries import world_q
from engine.season.seam.contest import Resolution
from engine.season.state.carriers import Act

MAN = "p_npc_002"        # a Varfell man who holds no seat and no oath (`test_cp_t09_retain`'s man)


def _seat_of(w):
    """The first seat MAN is told of that reaches his home (`seats_named`): the seat his `oblige` is formed on."""
    return world_q.seats_named(w, w.persons[MAN])[0]


def _oaths(w, seat, man=MAN):
    return [t for t in w.tenures if t.kind == "oblige" and t.subject == man and t.object == seat and t.live]


def _planted(degree):
    """The realm at seed 0 with MAN's `oblige` to SEAT folded at a PLANTED band: the real fold and gate at RESOLVE, the Events as the barrier logs them."""
    w = build_realm(0)
    d = SeasonDriver(w)
    w.step, w.frozen = Step.RESOLVE, False
    seat = _seat_of(w)
    assert _oaths(w, seat) == [] and seat not in {t.object for t in w.persons[MAN].tenures if t.kind == "hold" and t.live}, "control failed -- the man is sworn already, or holds the seat"
    out = d._fold(w, mint_token(w, WriteClass.ACTS), Act(f"a_obl_{degree}", MAN, "oblige", payload={"subject": seat}), Resolution(degree, {}))
    w.log.extend(out)
    return w, seat, out


def test_oblige_forms_and_admission_is_drawn():
    lost = kept = 0
    for seed in range(3):
        m = A.measure_world(build_realm, seed, 2)
        c = A.verb_counts(m, ["oblige"], resolvable_verbs())["oblige"]
        assert c["formed"] > 0 and c["att"] >= 1, (seed, c)
        lost += c["graded"]
        kept += sum(m["kinds"]["counts"].get(k, {}).get("events", 0) for k in ("duty.taken", "duty.probation"))
    assert lost >= 1, "no joiner lost the draw at any seed: admission is still a fiat"
    assert kept >= 1, "no oath stood at any seed"
    # planted: the bands, on one man and one seat
    w_s, seat, out_s = _planted("Success")
    (edge_s,) = _oaths(w_s, seat)
    assert [e.kind for e in out_s] == ["duty.taken"] and MAN in world_q.establishment_of(w_s, seat) and edge_s.degree == "Success"
    w_p, seat, out_p = _planted("Partial")
    (edge_p,) = _oaths(w_p, seat)
    assert [e.kind for e in out_p] == ["duty.probation"] and 0 < edge_p.term.matures_at - w_p.tick < edge_s.term.matures_at - w_s.tick
    w_f, seat, out_f = _planted("Failure")
    assert [e.kind for e in out_f] == ["duty.refused"] and _oaths(w_f, seat) == [] and MAN not in world_q.establishment_of(w_f, seat), "a planted Failure opened an edge"


def _oblige_formed(w, pid):
    p = w.persons[pid]
    return [c for q in world_q.questions_for(w, p) for c in opening_set(p, assemble(p, q, 12), q, w.fixtures) if c.verb == "oblige"]


def test_no_seat_reaches_his_home_no_oblige():
    """The falsifier §4: a person the seat news never reached (his ledger names no seat, `seats_named` empty) is offered no `oblige`. The control: the same person with
    the news `seed_seat_news` gives him is offered one."""
    w = build_realm(0)
    d = SeasonDriver(w)
    d.matter(mint_token(w, WriteClass.MATTER), [])
    p = w.persons[MAN]
    assert world_q.seats_named(w, p) and _oblige_formed(w, MAN), "control failed -- the man, told of the seats over him, is offered no oblige"
    p.ledger[:] = [c for c in p.ledger if c.subject not in w.offices]
    assert world_q.seats_named(w, p) == (), "the seat news is held in a claim this test did not strip"
    assert _oblige_formed(w, MAN) == [], "a person whose home no seat reaches was offered an oblige"


# v12 B25.05 (S2B §3; v14 D-21): A PETITION GOES TO A SEAT-HOLDER; ITS TERMS ARE THE MATTER HE HOLDS A CLAIM OF. Hand-built worlds, one season each:
#   * the short town -- `scarce.governed` at `hunger_loss: per_head` (c_famine's `f2_handbuilt.py` shape), the realm's seat-news build step run on it
#     (`boot/realm.py::seed_seat_news`, as `build_realm` runs it), then one season on the real chooser, so the cohort holds the shortfall of its home;
#   * the crime -- `probes.tiny_world` at the flat fold: the clerk forges a sheet (a covert deed, `rosters.yaml: covert_kinds`) where the copyist stands, or (the
#     honest arm) draws up an honest record; the copyist holds no seat, and the Duke's seat reaches the hearth.
# The realm reading of the gate line (seeds 0-2, two seasons) is a commit-body reading, never an assertion here.


def _short_town(seed: int = 0):
    from engine.season.boot.chooser import chooser
    from engine.season.boot.realm import seed_seat_news
    from engine.season.harness import scarce as S
    w = S.governed(seed, S.DEFAULT_FIXTURES.sweep("hunger_loss", "per_head"))
    w.persons[S.POPULACE].weight = 2
    seed_seat_news(w)
    d = SeasonDriver(w)
    d.season(chooser(w, verbs=resolvable_verbs()), question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    return w, d


def _petitions_formed(w, pid):
    p = w.persons[pid]
    return [c for q in world_q.questions_for(w, p) for c in opening_set(p, assemble(p, q, 12), q, w.fixtures) if c.verb == "petition"]


def _holds_terms(w, pid, rid) -> bool:
    """Does `pid`'s ledger hold what the petition `rid` says (its content claim)?"""
    return any(c.subject == rid and str(c.predicate).endswith(":petition") for c in w.persons[pid].ledger)


def _file(w, d, actor, subject, to, act_id="hand_petition"):
    from engine.season.harness.scenarios import step
    out = step(w, d, Act(act_id, actor, "petition", payload={"subject": subject, "to": to, "from": subject if subject in w.rungs else None}))
    assert [e.kind for e in out] == ["petition.filed"], [e.kind for e in out]
    (rid,) = [c.subject for c in out[0].changes if c.subject in w.records]
    return rid


def test_petition_goes_to_a_seat_holder():
    """The gate §3 line, on the short town after one season: every petition the cohort forms names a `to` that is not its `subject` and that holds a seat whose purview
    reaches the petition's `from`; and at least one is formed (else the line holds of nothing)."""
    from engine.season.harness import scarce as S
    from engine.season.state.gate import purview_reaches
    w, _d = _short_town()
    formed = _petitions_formed(w, S.POPULACE)
    assert formed, "the short cohort forms no petition at all"
    for c in formed:
        to, frm = c.operands["to"], c.operands["from"]
        assert to != c.subject, f"a petition addressed to its own terms: {c}"
        assert any(t.kind == "hold" and t.live and t.subject == to and t.object in w.offices and purview_reaches(w, w.offices[t.object], frm)
                   for t in w.tenures), f"{to} holds no seat reaching {frm}: {c}"


def test_no_seat_news_no_petition():
    """The falsifier §3: a petitioner with his seat news deleted (no `holders_named` entry for any seat) forms no petition. Control: with the news he forms one."""
    from engine.season.harness import scarce as S
    from engine.season.queries.person_q import holders_named
    w, _d = _short_town()
    p = w.persons[S.POPULACE]
    assert _petitions_formed(w, S.POPULACE), "control failed -- told who holds the seats over his home, the cohort forms no petition"
    p.ledger[:] = [c for c in p.ledger if c.subject not in w.offices and not any(t.subject == c.subject and t.kind == "hold" for t in w.tenures if t.object in w.offices)]
    assert all(holders_named(p.ledger, s) == () for s in w.offices), "the seat news is held in a claim this test did not strip"
    assert _petitions_formed(w, S.POPULACE) == [], "a petitioner who names no seat-holder formed a petition"


def test_a_short_cohort_petitions_its_lord_about_its_home():
    """c_famine BS-6: the populace files a petition to the reeve about the short town, and the reeve holds what it says; the far reeve, whose seat does not reach the
    town, is offered as no addressee and holds nothing of it (before this item the far reeve and the reeve were both petitioned only as their own terms)."""
    from engine.season.harness import scarce as S
    w, d = _short_town()
    pairs = {(c.subject, c.operands.get("to")) for c in _petitions_formed(w, S.POPULACE)}
    assert (S.HUNGRY, S.REEVE) in pairs, pairs
    assert not any(to == S.FAR_REEVE for _s, to in pairs), pairs
    rid = _file(w, d, S.POPULACE, S.HUNGRY, S.REEVE)
    assert _holds_terms(w, S.REEVE, rid), "the reeve was petitioned and holds nothing of what he is asked"
    assert not _holds_terms(w, S.FAR_REEVE, rid), "the far reeve holds a petition addressed to another man"


def _crime(crime: bool):
    from engine.season.boot.realm import seed_seat_news
    from engine.season.harness import probes as P
    from engine.season.harness.flat_fold import flat_fold
    from engine.season.harness.scenarios import FAC, hear, step
    from engine.season.state.carriers import Proposition
    w = flat_fold(P.tiny_world())
    w.propositions[FAC] = Proposition(FAC, "HOLDS", "Valorsmark", "is a faction of this world", True, 0)
    seed_seat_news(w)
    d = SeasonDriver(w)
    hear(w, "p_mid", FAC)
    verb, kind = ("forge", "record.forged") if crime else ("create_record", "record.created")
    assert [e.kind for e in step(w, d, Act("deed", "p_mid", verb, payload={"subject": FAC}))] == [kind]
    w.tick += 1
    return w, d


def test_a_witness_petitions_the_judge_against_the_accused():
    """c_justice BS-3: the copyist, who holds no seat and saw the clerk forge, forms a `petition` to the Duke (the holder of the seat over the hearth) with the clerk as its
    `subject`. Control: where the clerk drew up an honest record, the copyist forms no petition against him."""
    w, _d = _crime(True)
    assert not any(t.kind == "hold" and t.live for t in w.persons["p_low"].tenures), "control failed -- the witness holds a seat"
    pairs = {(c.subject, c.operands.get("to")) for c in _petitions_formed(w, "p_low")}
    assert ("p_mid", "p_high") in pairs, pairs
    w_h, _d = _crime(False)
    assert not any(c.subject == "p_mid" for c in _petitions_formed(w_h, "p_low")), "a petition against a man who did nothing covert"


def test_an_unanswered_petition_reads_as_ignored():
    """(e): the reeve holds the populace's petition and does nothing by the next season's MATTER; the petition's first stage matures, and the populace (its holder)
    holds `petition.ignored` with the reeve as its subject -- a deed of his. Control: where the reeve relieved the town through his seat before then (c_famine's
    `relief` arm), the populace holds none."""
    from engine.season.harness import scarce as S
    from engine.season.harness.flat_fold import flat_fold
    from engine.season.harness.scenarios import step
    for answered in (False, True):
        w, d = _short_town()
        rid = _file(w, d, S.POPULACE, S.HUNGRY, S.REEVE)
        assert _holds_terms(w, S.REEVE, rid)
        if answered:
            played, w.fixtures = w.fixtures, flat_fold(w).fixtures
            try:
                kinds = [e.kind for e in step(w, d, Act("hand_relief", S.REEVE, "transfer", via=S.REEVE_SEAT,
                                                        payload={"subject": S.HUNGRY, "from": S.MARCH, "to": S.HUNGRY, "kind": "grain", "amount": 20}))]
            finally:
                w.fixtures = played
            assert "transfer.made" in kinds, kinds
        w.tick += 1
        events = d.matter(mint_token(w, WriteClass.MATTER), [])
        assert any(e.kind == "term.matured" and any(c.subject == rid for c in e.changes) for e in events), "the petition's first stage did not mature at the next MATTER"
        d.witness(mint_token(w, WriteClass.INTERIOR), events)
        ignored = [c for c in w.persons[S.POPULACE].ledger if c.predicate == "petition.ignored"]
        if answered:
            assert ignored == [], "a petition the reeve answered reads as ignored"
        else:
            assert [(c.subject, c.value) for c in ignored] == [(S.REEVE, True)], ignored
