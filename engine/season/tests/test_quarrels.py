"""ED-FA-0171: the old quarrels among the rulers and the Church, four of which a world is dealt. The cards are read as the deck's loader resolves them, and seen in the heads of those who hold them."""
import pytest

from ..boot import realm
from ..boot.realm import build_realm, deal_quarrels
from ..data import tensions
from ..data.matrix import Step, WriteClass
from ..data.rosters import HEAD_SEAT, SEAT_ROW_BY_ID
from ..decision import assemble
from ..decision.choose import occasion_of
from ..decision.options import opening_set
from ..harness import chronicle
from ..harness.act_render import Words
from ..loop.driver import SeasonDriver, mint_token
from ..loop.witness import forget
from ..queries import world_q as Q
from ..queries.person_q import harms_known, held_longer, regard
from ..state.carriers import Act, Claim, Tenure

CARDS = {c.id: c for c in tensions.deck() if c.family == "quarrel"}
KING, DUCHESS, DUKE, CONFESSOR = RULERS = ("p_npc_020", "p_npc_050", "p_npc_052", "p_npc_021")
RIPE = {"card_granary", "card_uln_post", "card_salt_on_credit"}


def _pid(case: str) -> str:
    return "p_" + case.lower().replace("-", "_")


def _between(card) -> frozenset:
    return frozenset(_pid(h) for s in card.seeds for h in s.holders) & frozenset(RULERS)


def _dealt(monkeypatch, *ids):
    monkeypatch.setattr(realm, "deal_quarrels", lambda seed: tuple(CARDS[i] for i in ids))
    return build_realm(0)


def test_every_world_is_dealt_four_quarrels_that_touch_each_ruler_and_press_none_twice():
    hands = [deal_quarrels(seed) for seed in range(300)]
    for hand in hands:
        ids = {c.id for c in hand}
        between = [_between(c) for c in hand]
        assert len(ids) == 4 and {KING, DUCHESS, DUKE} <= frozenset().union(*between) and len(set(between)) > 1, ids
        assert ids & RIPE and not {"card_granary", "card_uln_post"} <= ids, ids
        assert sum(CONFESSOR in b and len(b) == 2 for b in between) <= 2, ids
    assert {c.id for hand in hands for c in hand} == set(CARDS) and len({frozenset(c.id for c in hand) for hand in hands}) > 100
    assert hands[:3] == [deal_quarrels(seed) for seed in range(3)]


def test_a_card_is_told_two_ways_and_has_one_aim_of_whoever_it_wronged():
    for cid, card in CARDS.items():
        told = [s for s in card.seeds if s.predicate == "quarrel:" + cid.removeprefix("card_")]
        (goal,) = card.goals
        owner, accused = SEAT_ROW_BY_ID[goal["org"]["seat"]]["holder"], goal["object"]["case"]
        assert goal["org"]["seat"] in HEAD_SEAT.values() and "stance" not in goal, cid
        assert owner in told[0].holders and any(accused in s.holders for s in told[1:]), cid
        assert len({s.value for s in told}) == len(told) > 1 and {s.subject for s in told} == {_pid(accused)}, cid
        assert all(s.told_to in ((), (accused,)) for s in told) and told[0].holders[0] == owner, cid
        assert all(owner in s.holders for s in card.seeds if s.seasons_ago), cid


@pytest.mark.parametrize("cid", sorted(CARDS))
def test_a_quarrel_dealt_is_held_by_those_who_know_of_it_and_by_nobody_else(cid, monkeypatch):
    card, quiet, w = CARDS[cid], _dealt(monkeypatch), _dealt(monkeypatch, cid)
    predicate = "quarrel:" + cid.removeprefix("card_")
    knows = {_pid(h) for s in card.seeds if s.predicate == predicate for h in (*s.holders, *s.told_to)}
    assert {p for p, x in w.persons.items() if any(c.predicate == predicate for c in x.ledger)} == knows
    assert not any(str(c.predicate).startswith("quarrel:") for x in quiet.persons.values() for c in x.ledger), "a card not dealt did not happen"
    wrongs = [s for s in card.seeds if s.seasons_ago]
    for s in wrongs:
        for holder in map(_pid, s.holders):
            held = [c for c in w.persons[holder].ledger if (c.subject, c.predicate, c.touched, c.when) == (s.subject, s.predicate, s.touched, -s.seasons_ago)]
            assert [c.value for c in held] == [True], "a deed somebody did, and not a fact merely said"
            assert not s.touched or held[0].id in {c.id for _doer, _kind, _to, c in harms_known(w.persons[holder])}
    asks = {p: Q.quarrels(w, w.persons[p])[0] for p in RULERS}
    assert asks == {p: (("fac_valorsmark",) if (cid, p) == ("card_uln_post", DUKE) else ()) for p in RULERS}, "one card alone is ripe on the first day"
    goal = card.goals[0]
    bound = {t.subject for t in w.tenures if t.kind == "commit" and t.live and t.object == goal["id"]}
    assert bound == {_pid(SEAT_ROW_BY_ID[goal["org"]["seat"]]["holder"])}
    for a in RULERS:
        for b in set(RULERS) - {a}:
            assert regard(w.persons[a], b, w.fixtures) > -2, (a, b)


def test_a_letter_already_sent_tells_the_other_side_what_the_writer_holds(monkeypatch):
    w = _dealt(monkeypatch, "card_ford_toll", "card_books")
    king = w.persons[KING]
    own, told = sorted((c for c in king.ledger if c.predicate == "quarrel:ford_toll"), key=lambda c: len(c.chain))
    assert (own.chain, told.chain) == ((), (DUKE,))
    words = Words(w, chronicle.telling(), {}, king)
    assert words.claim(told.subject, told.predicate, told.value) == "the toll at Goldenfurt was for the use of the money, and the King now keeps both the toll and the loan"
    assert not any(c.chain for c in w.persons[CONFESSOR].ledger if c.predicate == "quarrel:books"), "of a cold quarrel nobody has written"


def test_two_wrongs_by_one_ruler_on_two_cards_add_up(monkeypatch):
    w = _dealt(monkeypatch, "card_grain_count", "card_town_roll")
    assert Q.built_up(w, Q.harms_between(w, w.persons[DUKE], "fac_varfell", "fac_hafenmark"))
    assert not any(Q.quarrels(x, x.persons[DUKE])[0] for x in (_dealt(monkeypatch, c) for c in ("card_grain_count", "card_town_roll")))


@pytest.mark.parametrize("who,cid,kinds", [(KING, "card_ford_toll", {"quarrel:ford_toll"}), (DUKE, "card_bread_for_the_north", {"quarrel:bread_for_the_north", "petition.ignored"})])
def test_an_old_quarrel_is_not_crowded_out_of_memory(who, cid, kinds, monkeypatch):
    w = _dealt(monkeypatch, cid)
    p = w.persons[who]
    held = {c.id for c in p.ledger if c.predicate in kinds}
    w.tick, w.step = 20, Step.WITNESS
    never = held_longer(p, held, w.tick)
    room = sum(never(c) == 2 for c in p.ledger)      # for what is never crowded out, and nothing more
    forget(w, mint_token(w, WriteClass.INTERIOR), p, room, frozenset())
    assert len(held) == 2 and held <= {c.id for c in p.ledger} and len(p.ledger) == room


def _puts(w, who: str, of: str, to: str) -> Act:
    """What `who` is offered to say of an old quarrel to `to`, on the question that carries it."""
    p = w.persons[who]
    q = next(q for q in Q.questions_for(w, p) if (of, "old_quarrel") in q.occasions)
    told = [c for c in opening_set(p, assemble(p, q, w.fixtures.get("view_k")), q, w.fixtures)
            if c.verb == "tell" and c.subject == of and c.operands["to"] == to and occasion_of(p, c, q, w.fixtures)[1] == "old_quarrel"]
    assert told and all(c.operands["said"].predicate.startswith("quarrel:") for c in told)
    return Act(f"a_{who}_{w.tick}", who, "tell", payload=dict(told[0].operands))


def _may(w) -> dict:
    w.discard_caches()
    return {p: sorted(to for _of, to in raised) for p in RULERS if (raised := Q.quarrels_to_raise(w, w.persons[p]))}


def _spoken(monkeypatch):
    """`card_books`, put to the Confessor by the Duke and answered."""
    w = _dealt(monkeypatch, "card_books")
    plan, d = {}, SeasonDriver(w)
    season = lambda: d.season(lambda p, v, s, ask: plan.get((w.tick, d.lap, p.id), []), None, contest_max_depth=1)
    assert _may(w) == {DUKE: [CONFESSOR]}, "the one wronged speaks first; the King, who only sealed it, has no quarrel to raise"
    plan[0, 0, DUKE] = [_puts(w, DUKE, CONFESSOR, CONFESSOR)]
    season()
    assert _may(w) == {CONFESSOR: [DUKE]}, "it has been put to the Confessor, who may answer for their own side"
    plan[1, 0, CONFESSOR] = [_puts(w, CONFESSOR, CONFESSOR, DUKE)]
    season()
    return w


def _hears(w, who: str, subject: str, predicate: str, **more) -> None:
    w.persons[who].ledger.append(Claim(f"c_{who}_{subject}_{predicate}_{w.tick}", who, subject, predicate, True, w.tick, "told_by", 100, "own", **more))


def test_each_side_says_a_quarrel_to_the_other_once_and_remembers_it(monkeypatch):
    w = _spoken(monkeypatch)
    duke = w.persons[DUKE]
    assert {c.value for c in duke.ledger if c.predicate == "quarrel:books" and c.chain} == {"the books of Grauwald draw people away from the Church, and are kept from doing harm"}
    words = Q.quarrel_words(w, duke)
    w.tick, w.step = 9, Step.WITNESS
    never = held_longer(duke, frozenset(c.id for c in duke.ledger if c.predicate.startswith("quarrel:") and c.when < 0) | Q.harms_kept(w, duke), w.tick)
    forget(w, mint_token(w, WriteClass.INTERIOR), duke, sum(c.id in words or never(c) == 2 for c in duke.ledger), frozenset())      # room for what is never crowded out, and nothing more
    assert words and Q.quarrel_words(w, duke) == words, "nobody forgets that they have said it, more than a year on"
    assert _may(w) == {}, "said and answered: neither repeats it, however long after"


def test_a_fresh_wrong_opens_an_old_quarrel_again(monkeypatch):
    w = _dealt(monkeypatch, "card_ford_toll")
    w.tick = 9
    assert _may(w) == {KING: [DUKE]}
    _hears(w, DUKE, KING, "requisition.taken", touched="set_s_033")
    assert _may(w) == {KING: [DUKE], DUKE: [KING]}, "the Duke has heard that the King took from a town of theirs"


@pytest.mark.parametrize("who,other", [(DUKE, KING), (KING, DUKE)])
def test_a_quarrel_forgiven_or_with_the_dead_is_not_raised(who, other, monkeypatch):
    for settle in ("forgiven", "dead"):
        w = _dealt(monkeypatch, "card_bread_for_the_north" if who == DUKE else "card_ford_toll")
        assert _may(w).get(who) == [other], "control"
        if settle == "forgiven":
            w.persons[who].stance = (*w.persons[who].stance, (other, 0.0, 0.0, w.tick, 0.5, 0))
        else:
            _hears(w, who, other, "person.died")
        assert who not in _may(w), settle


def test_a_quarrel_the_accused_has_come_round_on_is_not_raised(monkeypatch):
    w, aim = _dealt(monkeypatch, "card_bread_for_the_north"), "goal_quarrel_bread_for_the_north"
    w.add_tenure(Tenure("t_yield", KING, aim, "commit", since=0))
    assert _may(w) == {DUKE: [KING]}, "the Duke has not heard of it"
    _hears(w, DUKE, "t_yield", "commitment.made")
    assert _may(w) == {}


def test_whoever_has_let_their_aim_go_is_silent(monkeypatch):
    w, aim = _dealt(monkeypatch, "card_bread_for_the_north"), "goal_quarrel_bread_for_the_north"
    assert _may(w) == {DUKE: [KING]}, "control"
    next(t for t in w.persons[DUKE].tenures if t.kind == "commit" and t.object == aim).until = w.tick
    assert _may(w) == {}


def test_a_letter_already_sent_is_remembered_by_whoever_wrote_it(monkeypatch):
    for cid, card in CARDS.items():
        if (told := next((s for s in card.seeds if s.told_to), None)) is not None:
            writer, reader = _pid(told.holders[0]), _pid(told.told_to[0])
            assert _may(_dealt(monkeypatch, cid)) == {reader: [writer]}, cid      # whatever was done, and however lately: the letter was about it
    w = _dealt(monkeypatch, "card_ford_toll")
    assert _may(w) == {KING: [DUKE]}, "the next word is the King's"
    (wrote,) = Q.quarrel_words(w, w.persons[DUKE])
    w.persons[KING].ledger = [c for c in w.persons[KING].ledger if not c.chain]      # what the other remembers is nothing to the writer
    assert _may(w) == {}
    w.persons[DUKE].ledger = [c for c in w.persons[DUKE].ledger if c.id != wrote]
    assert _may(w) == {DUKE: [KING]}


def test_each_hearer_is_told_of_the_quarrel_with_them(monkeypatch):
    w = _dealt(monkeypatch, "card_granary", "card_ford_toll")
    assert {to: _puts(w, KING, KING, to).payload["said"].predicate for to in (DUCHESS, DUKE)} == {DUCHESS: "quarrel:granary", DUKE: "quarrel:ford_toll"}
