"""ED-FA-0178: the Confessor names the cardinals, from the clergy; the cardinals choose the Confessor, by their voices, on a day in the season after the seat falls empty."""
import pytest

from ..boot.realm import build_realm
from ..data.matrix import WriteClass
from ..data.rosters import chosen_by
from ..state.gate import NotYours
from ..decision import choose as CH
from ..loop.calendar import _choosings
from ..loop.driver import SeasonDriver, mint_token
from ..queries import world_q as q
from ..state import gate as G
from ..state.carriers import Act, Candidate, Claim, Tenure, Underway

SEAT, CARDINAL = "off_confessor", "off_cardinal_prudence"
CONFESSOR, JUSTICE, PRUDENCE, FORTITUDE, TEMPERANCE = (f"p_npc_{n}" for n in ("021", "038", "013", "040", "039"))
LINDER, INQUISITOR, KING_MAN = "p_npc_034", "p_npc_004", "p_npc_071"
COLLEGE = (JUSTICE, PRUDENCE, FORTITUDE, TEMPERANCE)


def _end(w, pid, seat):
    for t in w.persons[pid].tenures:
        if t.kind == "hold" and t.object == seat:
            t.until = w.tick


def _called(stood=()):
    """A realm whose Confessor has laid the seat down, its cardinals called together, and `stood` of the clergy standing."""
    w = build_realm(0)
    d = SeasonDriver(w)
    _end(w, CONFESSOR, SEAT)
    for x in (*COLLEGE, LINDER, INQUISITOR, KING_MAN):
        w.persons[x].ledger.append(Claim(f"c_{x}", x, SEAT, "tenure.closed", 1, 0, "firsthand", 1.0, "own"))
    _fold(w, d, _choosings(d, mint_token(w, WriteClass.ACTS), 1)[1])
    day = q.choosings(w)[0]
    for x in COLLEGE:
        w.persons[x].ledger.append(Claim(f"c_day_{x}", x, day["id"], q.SCHEDULED_KIND, 1, 0, "firsthand", 1.0, "own"))
    for i, x in enumerate(stood):
        assert q.may_stand(w, x, SEAT)
        _resolve(w, d, [Act(f"a_{i}", x, "succeed", payload={"subject": SEAT}, day=2)])
    return w, d, day


def _resolve(w, d, acts):
    return d.resolve(mint_token(w, WriteClass.ACTS), acts, 3)


def _fold(w, d, scenes):
    return _resolve(w, d, [a for sc in scenes for a in sc.acts])


def _likes(w, who, whom, much=1.0):
    w.persons[who].stance = [r for r in w.persons[who].stance or [] if r[0] != whom] + [(whom, much, 5.0)]


def _keep_day(w, d, day):
    w.tick = day["due_at"]
    return _choosings(d, mint_token(w, WriteClass.ACTS), day["due_day"])


def _sits(w, seat=SEAT):
    return [t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object == seat]


def test_only_the_confessor_names_a_cardinal_and_only_from_the_clergy():
    w = build_realm(0)
    off = w.offices[CARDINAL]
    _end(w, PRUDENCE, CARDINAL)
    assert {(t.subject, t.object) for t in w.tenures if t.kind == "hold" and t.live and t.object in w.offices and G.may_fill(w, t.subject, t.object, off)} == {(CONFESSOR, SEAT)}
    clergy = {x for x, p in w.persons.items() if not p.is_cohort and q.may_hold(w, x, off)}
    assert {"p_npc_094", LINDER, INQUISITOR, PRUDENCE} <= clergy and KING_MAN not in clergy
    held = {x: {w.offices[t.object].faction for t in w.seat_holds(x)} for x in clergy}
    assert all(f <= {"Church of Solmund"} for f in held.values()), held
    stranger = f"{q.NEWCOMER_PREFIX}{CARDINAL}"
    assert q.demanded_person(w, Act("y", CONFESSOR, "confer", payload={"subject": CARDINAL, "to": stranger}, via=SEAT)) is None, "a stranger was sent for to be a cardinal"
    _end(w, CONFESSOR, SEAT)
    assert not any(G.may_fill(w, t.subject, t.object, off) for t in w.tenures if t.kind == "hold" and t.live and t.object in w.offices), "with no Confessor, somebody else named a cardinal"


def test_the_second_to_stand_is_chosen_where_the_cardinals_prefer_them():
    w, d, day = _called((LINDER, INQUISITOR))
    assert day["due_at"] == w.tick + 1 and day["standing"] == (LINDER, INQUISITOR) and not _sits(w)
    assert not q.may_stand(w, LINDER, SEAT) and not q.may_stand(w, KING_MAN, SEAT)
    stands = lambda: CH.score_terms(w.persons[TEMPERANCE], Candidate("succeed", SEAT, {}), w.fixtures, CH.deliberation_memo(w.persons[TEMPERANCE], w.fixtures))[1]
    _likes(w, TEMPERANCE, LINDER, -1.0)
    before = stands()
    w.persons[TEMPERANCE].ledger.append(Claim("c_stood", TEMPERANCE, LINDER, "succession.stood", True, 0, "firsthand", 1.0, "own"))
    assert stands() == before, "somebody they do not want there holds them back"
    _likes(w, TEMPERANCE, LINDER, 1.0)
    assert stands() < before, "they stand as readily against somebody they would sooner see there"
    for x in COLLEGE[:3]:
        _likes(w, x, INQUISITOR), _likes(w, x, LINDER, -1.0)
    _likes(w, TEMPERANCE, LINDER), _likes(w, TEMPERANCE, INQUISITOR, -1.0)
    _fold(w, d, _keep_day(w, d, day)[1])
    assert _sits(w) == [INQUISITOR] and not _sits(w, "off_senior_inquisitor")
    assert day["voices"] == {JUSTICE: INQUISITOR, PRUDENCE: INQUISITOR, FORTITUDE: INQUISITOR, TEMPERANCE: LINDER}
    assert day["reasons"][JUSTICE] == "feeling"
    against = lambda x: [r for r in w.persons[x].stance or [] if r[0] == INQUISITOR and r[1] < 0 and r[2] == w.fixtures.get("field_grudge_weight")]
    assert against(LINDER) and not against(TEMPERANCE), "who stood and lost holds it against the winner, and nobody else does"


def test_level_voices_are_given_again_for_others_and_then_the_longest_sitting_decides():
    w, _d, day = _called(COLLEGE)
    first = G.electors(w, SEAT)[0]
    assert w.persons[first].born == min(w.persons[x].born for x in COLLEGE)
    ring = dict(zip(COLLEGE, (*COLLEGE[1:], COLLEGE[0])))      # each is for themself; asked again, each is for the next, so it is level twice
    for x, y in ring.items():
        for z in COLLEGE:
            _likes(w, x, z, 1.0 if z == y else -1.0)
    chosen, voices, _why = q.the_choice(w, day["id"])
    assert voices == ring and chosen == ring[first], "the longest-sitting was not held to the voice they gave"


def test_no_claim_opens_the_seat_while_a_cardinal_lives_and_one_does_when_none_is_left():
    w, d, _day = _called()
    titles = {t.object for t in w.seat_holds(LINDER)}
    assert not G.may_claim(w, LINDER, w.offices[SEAT], titles)
    with pytest.raises(NotYours):
        w.write("x", mint_token(w, WriteClass.ACTS), None, record_kind="Tenure", fieldname="since", driver="Act", actor=LINDER,
                change=G.Change((), lambda: w.add_tenure(Tenure("t_x", LINDER, SEAT, "hold", w.tick))))
    for x in COLLEGE:
        for s in chosen_by(SEAT):
            _end(w, x, s)
    assert G.may_claim(w, LINDER, w.offices[SEAT], titles)


@pytest.mark.parametrize("nobody", [False, True])
def test_nobody_standing_leaves_the_cardinals_to_choose_among_themselves_and_a_day_nobody_keeps_is_called_again(nobody):
    w, d, day = _called()
    if nobody:
        for x in COLLEGE:
            w.persons[x].ledger = [c for c in w.persons[x].ledger if c.subject != day["id"]]
        w.add_tenure(Tenure("t_held", day["caller"], "off_king", "detain", w.tick))
    events, scenes = _keep_day(w, d, day)
    if nobody:
        assert not scenes and [e.kind for e in events] == ["motion.lapsed"] * 4 and day["closed"]
        assert q.choosings_owed(w) == [(SEAT, next(x for x in G.electors(w, SEAT) if x != day["caller"]))]
    else:
        _fold(w, d, scenes)
        assert set(_sits(w)) < set(COLLEGE) and len(_sits(w)) == 1


def test_one_chosen_on_the_road_takes_the_seat_when_they_come_in_and_one_who_cannot_take_it_is_chosen_over():
    w, d, day = _called((LINDER,))
    x = w.persons[LINDER]
    x.under_way = Underway(Act("a_r", LINDER, "move", payload={"subject": "set_s_001"}), None, "b_s_036_cathedral", (0, 2), (9, 1), to="set_s_001")
    scenes = _keep_day(w, d, day)[1]
    assert not scenes and day["chosen"] == LINDER and not _sits(w) and not q.may_stand(w, INQUISITOR, SEAT)
    x.under_way = None
    scenes = _choosings(d, mint_token(w, WriteClass.ACTS), day["due_day"] + 1)[1]
    _fold(w, d, scenes)
    assert _sits(w) == [LINDER] and day["closed"] and not q.choosings(w)
    w, d, day = _called((LINDER,))
    day.update(chosen=LINDER, voices={}, votes={}, reasons={})
    _end(w, LINDER, "off_archbishops_rep")
    events, scenes = _keep_day(w, d, day)
    assert not scenes and {e.kind for e in events} == {"motion.lapsed"} and q.choosings_owed(w), "a seat nobody could take was left with nobody called"


def test_a_confessor_held_prisoner_is_stood_in_for_and_not_chosen_over():
    w = build_realm(0)
    w.add_tenure(Tenure("t_held", CONFESSOR, "off_king", "detain", w.tick))
    for x in (*COLLEGE, LINDER):
        w.persons[x].ledger.append(Claim(f"c_{x}", x, SEAT, "tenure.closed", 1, 0, "firsthand", 1.0, "own"))
    keeper = G.stands_next(w, SEAT)
    assert not q.choosings_owed(w) and keeper is not None and G.may_claim(w, keeper, w.offices[SEAT], G.titles_held(w, keeper))
    assert not q.by_voices(w, Act("a", keeper, "succeed", payload={"subject": SEAT})), "to keep a prisoner's seat for them was taken for standing against them"


def test_through_whole_seasons_the_seat_is_filled_and_a_priest_made_cardinal_leaves_the_parish():
    w, d, day = _called((LINDER,))
    nobody_acts = lambda me, view, scenes, budget: []
    for _ in range(3):
        d.season(nobody_acts, None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    assert _sits(w) == [LINDER]
    _end(w, PRUDENCE, CARDINAL)
    priest = _sits(w, "off_priest_terr_T11")[0]
    _resolve(w, d, [Act("a_c", LINDER, "confer", payload={"subject": CARDINAL, "to": priest}, via=SEAT)])
    assert _sits(w, CARDINAL) == [priest] and not _sits(w, "off_priest_terr_T11")
