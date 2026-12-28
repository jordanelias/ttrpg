"""R08.in/1 (S-R08.02, S-R08.03, B51.17) -- WHAT A PERSON IS OFFERED, as occasion rows (`rosters.yaml: occasion_answers`).

Two behaviours the slate repair rests on, each read off the game and not off the roster:
  * `oblige` forms only on a seat of a faction he belongs to (the occasion `faction_seat`, `world_q.faction_seats`), not on every seat his ledger names (H-493);
  * a ruler told of a stocked larder in his purview carries the `larder` occasion, and his `requisition` on it answers it (B51.17).
"""
from __future__ import annotations

import pytest

from ._every_reason import every_reason
from ..decision import assemble as _assemble
from ..decision import options as _options
from ..decision import choose as CH
from ..decision.choose import occasion_of
from ..data.rosters import faction_prop_id
from ..harness import scarce as S
from ..harness import scenarios
from ..queries import world_q
from ..state.carriers import Claim, Office, Question, Tenure
from .test_fa_decree_binds import DEFY, DUKE as ISSUER, OTHER as ADDRESSEE, _construe_scene, _season
from ._seat_at_success import writ_at_success  # noqa: F401  (the fixture: these two tests are about what is offered, not the writ's draw)
from .test_in12_covenant import _world
from ..data.matrix import Step, WriteClass
from ..data.verbs import CHOICE_RANGES
from ..loop.driver import mint_token
from ..seam.contest import Resolution
from .test_larder_reach import _reeve_world, _tell
from .test_peace import OTHER, WAR, _commit, _peace_in_hand, _war
from .test_vm_mat_a_mending import DUKE, SITE, _worn_world
from .test_vm_s2_c_case import ASKED, ASKER, TOPIC, _asking_world, _interview_act


def _formed(w, p, verb):
    return {c.subject for q in world_q.questions_for(w, p) for c in _options.opening_set(p, _assemble(p, q, 12), q, w.fixtures) if c.verb == verb}


def test_oblige_forms_only_on_a_seat_of_a_faction_he_is_in():
    from ..boot.realm import build_realm
    w = build_realm(0, None)
    checked = narrowed = 0
    for p in w.persons.values():
        told = set(world_q.seats_named(w, p, world_q.ledger_names(p.ledger)))
        mine = {t.object for t in p.tenures if t.kind == "commit" and t.live}      # his factions, read off his own commits, not through the function under test
        own = {s for s in told if faction_prop_id(w.offices[s].faction) in mine}
        formed = _formed(w, p, "oblige")
        assert formed <= own, f"{p.id}: oblige formed on {sorted(formed - own)}, seats of no faction of his"
        checked += bool(formed)
        narrowed += bool(told - own)
    assert checked >= 10, f"only {checked} persons formed an oblige: the narrowing left the verb dead, or the observer reads nothing"
    assert narrowed >= 40, "the control: most persons were told of seats outside their faction, so the narrowing is what removed them"


def test_a_ruler_told_of_a_stocked_larder_carries_the_larder_occasion_on_requisition(monkeypatch):
    every_reason(monkeypatch)          # v19 SUPPLY: these worlds give nobody a reason to levy
    w = _reeve_world()
    p = w.persons[S.REEVE]
    _tell(w, S.GRANARY, 60)
    checked = 0
    for q in world_q.questions_for(w, p, since=(w.tick, 0)):
        if (S.GRANARY, "larder") not in q.occasions:
            continue
        for c in _options.opening_set(p, _assemble(p, q, 12), q, w.fixtures):
            if c.verb == "requisition" and c.subject == S.GRANARY:
                hit = occasion_of(p, c, q, w.fixtures)
                assert hit is not None and hit[1] == "larder"
                checked += 1
    assert checked >= 1, "no requisition on the told larder carried the `larder` occasion"
    unknown = _reeve_world()
    assert not any((S.GRANARY, "larder") in q.occasions for q in world_q.questions_for(unknown, unknown.persons[S.REEVE], since=(unknown.tick, 0))), "control: a larder he was not told of carries no occasion"


def _restore_rank(w, p):
    """`restore` on the harbour in `p`'s first question: `(rank from 0 by score, the occasion it answers, score)`, or `None` where none forms."""
    for q in world_q.questions_for(w, p)[:1]:
        fx, memo = w.fixtures, CH.deliberation_memo(p, w.fixtures)
        cands = _options.opening_set(p, _assemble(p, q, 12), q, fx)
        score = {id(c): CH.score_total(CH.score_terms(p, c, fx, memo, None, q)) for c in cands}
        for i, c in enumerate(sorted(cands, key=lambda c: -score[id(c)])):
            if c.verb == "restore" and c.operands.get("site") == SITE:
                hit = occasion_of(p, c, q, fx)
                return i, hit and hit[1], score[id(c)]
    return None


def test_a_fabric_heard_worn_gives_a_reason_to_restore_it(monkeypatch):
    """PROMPTS/1 (v17 part 3 §6): a man who has heard the harbour is worn ranks `restore` on it in his first three, seasons after the news landed."""
    checked = 0
    for seed in (0, 1, 2):
        w, _d = _worn_world(seed)
        w.tick += 2                         # the news is old: the standing reading still holds
        rank, name, worth = _restore_rank(w, w.persons[DUKE])
        assert rank < 3 and name == "fabric", (seed, rank, name)
        unheard, _d = _worn_world(seed, news=False)
        unheard.tick += 2
        assert _restore_rank(unheard, unheard.persons[DUKE]) is None, "control: a man with no news is offered no restore"
        checked += 1
    assert checked == 3
    monkeypatch.delitem(CH.OCCASION_ANSWERS, "fabric")
    w, _d = _worn_world()
    w.tick += 2
    _rank, name, bare = _restore_rank(w, w.persons[DUKE])          # a tie at 0 among the few candidates of this small world can place it anywhere, so the worth is read
    assert name is None and bare < worth, ("control: without the row nothing raises it", name, bare, worth)


def _answer_rank(w, p, q):
    """The best rank, by score, of a `tell`/`lie` of the topic to the asker among `q`'s candidates, with the occasion it answers and the act."""
    fx, memo = w.fixtures, CH.deliberation_memo(p, w.fixtures)
    cands = _options.opening_set(p, _assemble(p, q, 12), q, fx)
    score = {id(c): CH.score_total(CH.score_terms(p, c, fx, memo, None, q)) for c in cands}
    for i, c in enumerate(sorted(cands, key=lambda c: -score[id(c)])):
        if c.verb in ("tell", "lie") and c.subject == TOPIC and (c.operands or {}).get("to") == ASKER:
            hit = occasion_of(p, c, q, fx)
            return i, hit and hit[1], c
    return None


def test_a_question_put_to_him_is_a_reason_to_answer_it_until_he_has():
    """PROMPTS/2 (v17 part 3 §6): a man asked about something ranks telling or lying about it to the asker in his first three; a man who holds the same claim and was not asked
    does not; once he holds a claim of his own answer the question is not put again."""
    checked = answered = 0
    for i in range(10):
        w, d = _asking_world()
        if "interview.asked" not in [e.kind for e in scenarios.step(w, d, _interview_act(w, f"iv{i}"))]:
            continue
        p = w.persons[ASKED]
        qs = [q for q in world_q.questions_for(w, p) if q.source == "asked"]
        assert len(qs) == 1
        hit = _answer_rank(w, p, qs[0])
        assert hit is not None and hit[0] < 3 and hit[1] == "asked", (i, hit and hit[:2])
        key = world_q.attention_key(w, p)
        assert min(world_q.questions_for(w, p), key=key).source == "asked", "nothing but a sitting he must judge comes before it"
        later = w.tick
        w.tick = later + 1                  # a question put in a season's last lap is still heard the next
        assert [q for q in world_q.questions_for(w, p) if q.source == "asked"]
        w.tick = later + 2
        assert not [q for q in world_q.questions_for(w, p) if q.source == "asked"], "silence is allowed: it lapses"
        w.tick = later
        from ..state.carriers import Claim
        asker, still = qs[0].referents_for("Asker")[0], lambda: [q for q in world_q.questions_for(w, p) if q.source == "asked"]
        for cid, what, on, lap in (("c_away", "absent", asker, d.lap + 1), ("c_dead", "exists:Person", asker, d.lap + 1), ("c_left", "travel.moved", ASKED, d.lap + 1)):
            p.ledger.append(Claim(cid, ASKED, on, what, False if what == "exists:Person" else "S", w.tick, "firsthand", 100, "own", lap))
            assert not still(), (what, "a question outlived the man who put it being there to answer")
            p.ledger.pop()
        assert still(), "control failed -- with those claims gone it stands"
        checked += 1
        _rank, _name, c = hit
        d.lap, d.day = d.lap + 1, 19        # he answers in the next stretch, when he next chooses (v17 M.C)
        from ..decision.choose import _payload_of
        from ..state.carriers import Act
        if {"news.told", "news.untold"} & {e.kind for e in scenarios.step(w, d, Act(f"ans{i}", ASKED, c.verb, payload=_payload_of(c), day=19))}:     # a lost telling is still his answer
            assert not [q for q in world_q.questions_for(w, p) if q.source == "asked"], "he has answered, yet is asked again"
            answered += 1
    assert checked >= 1 and answered >= 1, (checked, answered)
    unasked, _d = _asking_world()          # control: the same man with the same claim, asked nothing: no answer to the asker is raised for him
    p = unasked.persons[ASKED]
    hit = _answer_rank(unasked, p, Question("q:claim:c_held", "claim_landed", (TOPIC,), "c_held"))
    assert hit is None, ("control: unasked, he is offered no telling to the asker at all", hit and hit[:2])


SEAT2 = "off_stw_unrostered"


def _best(w, p, verb, subject):
    """`verb` on `subject` in the first question `p` is offered it: `(rank from 0 by score, the occasion it answers, its score)`, or `None`."""
    for q in world_q.questions_for(w, p):
        fx, memo = w.fixtures, CH.deliberation_memo(p, w.fixtures)
        cands = _options.opening_set(p, _assemble(p, q, 12), q, fx)
        score = {id(c): CH.score_total(CH.score_terms(p, c, fx, memo, None, q)) for c in cands}
        for i, c in enumerate(sorted(cands, key=lambda c: -score[id(c)])):
            if c.verb == verb and c.subject == subject:
                hit = occasion_of(p, c, q, fx)
                return i, hit and hit[1], score[id(c)]
    return None


@pytest.mark.usefixtures("writ_at_success")
@pytest.mark.notice_off
def test_a_writ_that_reads_otherwise_is_a_reason_to_construe_it(monkeypatch):
    """PROMPTS/5 (v17 part 3 §6): the addressee of a writ ranks reading it in his first three, as he does answering it."""
    w, _d = _construe_scene()
    rank, name, worth = _best(w, w.persons[ADDRESSEE], "construe", "rec:fa_is")
    assert rank < 3 and name == "writ", (rank, name)
    monkeypatch.setitem(CH.OCCASION_ANSWERS, "writ", {**CH.OCCASION_ANSWERS["writ"], "answered_by": ["comply", "evade / defy"]})
    _rank, name, bare = _best(w, w.persons[ADDRESSEE], "construe", "rec:fa_is")
    assert name is None and bare < worth, ("control: without the row nothing raises it", name, bare, worth)


@pytest.mark.usefixtures("writ_at_success")
@pytest.mark.notice_off
def test_three_defied_seasons_are_a_reason_to_revoke(monkeypatch):
    """PROMPTS/6 (V5): after three seasons of defied writs the issuer ranks stripping the defier's seat in his first three; after two he has no such reason."""
    monkeypatch.setitem(CHOICE_RANGES, "amount_share", ("1000",))      # v19 LEVY: one share, so the rank counts acts (the three shares of one levy are one opportunity)
    w, d = _world()                             # `_recall_scene` with a seat id no rostered row holds: `off_steward` is rostered with no revocation basis, so no `revoke` forms on it
    w.offices[SEAT2] = Office(SEAT2, "Steward", "S", ["issue"], faction="Valorsmark", revocation="rung_above_same_faction")
    w.add_tenure(Tenure("t_stw2", ADDRESSEE, SEAT2, "hold", since=w.tick))
    w.offices["off_duke_x"] = Office("off_duke_x", "Duke", "R", ["revoke", "issue"], faction="Valorsmark")           # his `off_duke` grants `issue` alone here
    w.add_tenure(Tenure("t_duke_x", ISSUER, "off_duke_x", "hold", since=w.tick))
    w.persons[ISSUER].ledger.append(Claim("c_stw_seat", ISSUER, SEAT2, "exists:Office", True, 0, "firsthand", 100, "own"))     # `revoke` forms only on a seat he can name
    for season in range(2):
        _season(w, d, season, DEFY)
    early = _best(w, w.persons[ISSUER], "revoke", SEAT2)
    assert early is None or early[1] is None, ("control: two seasons are under the bar", early)
    _season(w, d, 2, DEFY)
    rank, name, _worth = _best(w, w.persons[ISSUER], "revoke", SEAT2)
    assert rank < 3 and name == "recall", (rank, name)


@pytest.mark.notice_off
def test_a_peace_offered_is_a_reason_to_leave_the_war():
    """PROMPTS/8 (change 17): a man committed to a war who holds an offer of peace on it, or has heard one accepted, has a reason to `release` it; hearing one
    accepted it ranks in his first three.
    (A marshal with a field to march on still ranks the march above it: that row carries 6 steps, this one the common worth, unweighted per the card.)"""
    w, d = _world()
    _war(w, d)
    p = w.persons[ISSUER]
    assert world_q.peace_offered(w, p) == ()
    bare = _best(w, p, "release", WAR)
    _peace_in_hand(w, ISSUER, WAR)
    assert world_q.peace_offered(w, p) == (WAR,)
    rank, name, worth = _best(w, p, "release", WAR)
    assert name == "peace_offered", (rank, name)        # holding the paper, he weighs it against obeying or defying that same paper (`writ`, the same worth): 4th here
    assert bare is None or (bare[1] is None and bare[2] < worth), ("control: no offer, no reason", bare, worth)
    heard, d2 = _world()                       # the other side accepts, and the maker standing by hears it: a real fold and witness
    _war(heard, d2)
    _peace_in_hand(heard, OTHER, WAR)
    heard.step, heard.frozen = Step.RESOLVE, False
    out = d2._fold(heard, mint_token(heard, WriteClass.ACTS), _commit(OTHER, WAR, "c_peace"), Resolution("Success", {}))
    heard.log.extend(out)
    assert [e.kind for e in out] == ["peace.accepted"]
    d2.witness(mint_token(heard, WriteClass.INTERIOR), out)
    q = heard.persons[ISSUER]
    assert world_q.peace_offered(heard, q) == (WAR,), "an acceptance heard is an offer to him"
    with pytest.MonkeyPatch.context() as mp:
        mp.setattr(world_q, "side_in", lambda _w, _p, _war: "fac_a")
        assert world_q.peace_offered(heard, q) == (), "control: one of his own side accepting offers him nothing"
    rank, name, _worth = _best(heard, q, "release", WAR)
    assert rank < 3 and name == "peace_offered", (rank, name)


def test_without_its_row_the_larder_carries_no_occasion_on_requisition(monkeypatch):
    """The control the larder row needs: the term and its producer pre-date the row, so a told larder is named either way; what the ROW adds is that `requisition` answers it."""
    every_reason(monkeypatch)          # v19 SUPPLY: these worlds give nobody a reason to levy
    w = _reeve_world()
    p = w.persons[S.REEVE]
    _tell(w, S.GRANARY, 60)
    monkeypatch.delitem(CH.OCCASION_ANSWERS, "larder")
    hits = 0
    for q in world_q.questions_for(w, p, since=(w.tick, 0)):
        for c in _options.opening_set(p, _assemble(p, q, 12), q, w.fixtures):
            if c.verb == "requisition" and c.subject == S.GRANARY:
                assert occasion_of(p, c, q, w.fixtures) is None
                hits += 1
    assert hits >= 1, "no requisition formed on the told larder: the control observed nothing"

def test_a_population_is_not_offered_a_seat():
    """ORDERS/2(a). A vacancy names the persons who may sit (`may_sit`), and `confer`'s conferee is one of them. FALSIFIER: a seat offered on a
    group. CONTROL: an individual he knows is offered it, and so is one who has died since: he has not been told, and the fold refuses it."""
    from ..state.carriers import Claim
    from .test_in53_vacancy_need import _heard_world, _know
    from ..data.matrix import Step, WriteClass
    from ..loop.driver import mint_token
    from ..loop.matter import _die
    w, d = _heard_world()
    _know(w, "p_king", "p_mid", "p_low")
    w.persons["p_low"].weight = 50
    assert w.persons["p_low"].is_cohort
    p = w.persons["p_king"]
    qs = world_q.questions_for(w, p)
    named = {i for q in qs for i, n in q.occasions if n == "vacancy"}
    assert "p_mid" in named and "p_low" not in named, named
    tos = {c.operands.get("to") for q in qs for c in _options.opening_set(p, _assemble(p, q, 12), q, w.fixtures) if c.verb == "confer"}
    assert "p_mid" in tos and "p_low" not in tos, tos
    w.step, w._emitted_by_write = Step.MATTER, []
    _die(w, mint_token(w, WriteClass.MATTER), "p_mid")
    assert "p_mid" in {i for q in world_q.questions_for(w, p) for i, n in q.occasions if n == "vacancy"}, "the list of sitters told him of a death"
    p.ledger.append(Claim("c_gone", "p_king", "p_mid", "exists:Person", 0, w.tick + 1, "told_by", 100, "own"))
    assert "p_mid" not in {i for q in world_q.questions_for(w, p) for i, n in q.occasions if n == "vacancy"}, "he has heard of the death, and is offered the dead man"


def test_an_empty_seat_does_not_resist_a_conferral():
    """ORDERS/2(b). `confer` on a seat nobody holds meets no opposition. FALSIFIER: the stand-in opposing it (`opposition` None). CONTROL: the same
    seat held is opposed."""
    from ..seam.wrappers import sigma
    from .test_g3_not_yours import _gov_world
    w, _ = _gov_world()
    read = lambda: sigma.contest_input(w, ["p_king"], verb="confer", seat="off_reeve", via="off_crown")
    assert read().opposition == 0.0
    w.add_tenure(Tenure("t_reeve", "p_mid", "off_reeve", "hold", since=0))
    assert sigma.contest_input(w, ["p_king", "p_mid"], verb="confer", subject="p_mid", seat="off_reeve", via="off_crown").opposition > 0      # as `sides_of` hands a held seat over


def test_the_parity_arms_leave_the_answer_offered_to_the_asker():
    """`harness/arms.py::occasion_row` edits the `asked` row in play: what the occasion is worth moves, whom the answer goes to does not."""
    from ..harness.arms import occasion_row
    w, d = _asking_world()
    q = Question("q:asked:x", "asked", (TOPIC,), None, classes=((ASKER, "Asker"),))
    p = w.persons[ASKED]
    to = lambda: {(c.operands or {}).get("to") for c in _options.opening_set(p, _assemble(p, q, 12), q, w.fixtures) if c.verb in ("tell", "lie")}
    shipped = to()
    assert shipped == {ASKER}
    for mode in ("absent", "placebo"):
        with occasion_row("asked", mode):
            assert to() == shipped, mode
