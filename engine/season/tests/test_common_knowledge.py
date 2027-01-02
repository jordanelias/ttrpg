"""COMMON KNOWLEDGE (ED-IN-0655): what everybody of a town is taken to know of whose kin and of what house people are. It is what is believed there, never the world; a person's own memory overrules it; no secret is in it."""
import pytest

from ..boot.realm import build_realm
from ..data.matrix import WriteClass
from ..epistemic import announced, joins_openly, kept_close, told_of
from ..data.rosters import FACTION_BY_PROP, SECRET_SEATS
from ..harness import chronicle as CH
from ..harness.act_render import Words
from ..harness.known import who_they_are
from ..queries import world_q
from ..queries.person_q import JOINED_KIND, RELEASE_KIND, house_named, house_of, kin_known, thought_to_hold
from ..loop.driver import SeasonDriver, mint_token
from ..state.carriers import Act, Claim, Event, interior_of
from ..state.world import decode, encode

ULN, HANN, DUKE = "p_npc_002", "p_npc_041", "p_npc_052"
OVE, LISS, MIDWIFE = "p_npc_111", "p_npc_112", "p_npc_115"
COUPLES = ((HANN, ULN, set()), (OVE, LISS, {MIDWIFE}))


@pytest.fixture(scope="module")
def built():
    return build_realm(1)


@pytest.fixture
def w(built):
    """The opening world, each town's book and each ledger put back after the test."""
    books, ledgers, lent = {r: list(x.known) for r, x in built.rungs.items()}, {p.id: list(p.ledger) for p in built.persons.values()}, {p.id: p.common for p in built.persons.values()}
    yield built
    for r, x in books.items():
        built.rungs[r].known[:] = x
    for p, x in ledgers.items():
        built.persons[p].ledger[:] = x
        built.persons[p].common = lent[p]


def _named(w):
    return [p for p in w.persons.values() if not p.is_cohort]


def _learned_from_town(w):
    """`(reader, subject, house)` where the reader's own memory names no house and the town's book does."""
    for p in _named(w):
        for x in {c.subject for c in p.common if c.predicate == JOINED_KIND}:
            if x != p.id and not any(c.subject == x and c.predicate in (JOINED_KIND, RELEASE_KIND) for c in p.ledger) and (h := house_of(p, x)) is not None:
                kept, p.common = p.common, ()
                alone, p.common = house_of(p, x), kept
                if alone is None:
                    yield p, x, h


def test_neighbours_know_whose_kin_and_what_house_a_person_is(w):
    checked = 0
    for p in _named(w):
        town = world_q.home_town(w, p.id)
        for x in world_q.neighbours(w, p.id) if town else ():
            kin = {t.object: t.payload for t in w.persons[x].tenures if t.kind == "kin" and t.live}
            if any(x in pair[:2] for pair in COUPLES):
                continue
            assert kin_known(p, x) == kin
            checked += bool(kin)
    assert checked >= 20


def test_a_secret_marriage_and_a_secret_post_are_known_only_to_those_with_reason(w):
    for a, b, others in COUPLES:
        assert any(t.object == b and t.kind == "kin" for t in w.persons[a].tenures)
        assert {p.id for p in _named(w) if b in kin_known(p, a) or a in kin_known(p, b)} == {a, b} | others
    for seat in SECRET_SEATS:
        held = world_q.hold_force(w, seat).subject
        lords = {world_q.hold_force(w, t.object).subject for t in w.persons[held].tenures if t.kind == "oblige" and t.live}
        assert lords and {p.id for p in w.persons.values() if thought_to_hold(p, seat) == held} == {held, *lords}


def test_the_hidden_members_of_a_hidden_house_are_in_no_town_s_book(w):
    hidden = {p.id for p in _named(w) if any(t.kind == "commit" and t.live and t.object == "fac_restoration_movement" for t in p.tenures)} - {"p_npc_003", HANN}
    told = {c.subject for r in w.rungs.values() for c in r.known if c.touched == "fac_restoration_movement"}
    assert hidden and told and not told & hidden


def test_a_spy_s_house_is_known_to_the_one_she_serves_alone(w):
    assert {p.id for p in _named(w) if p.id != ULN and house_of(p, ULN) is not None} == {DUKE}


def test_somebody_far_off_goes_by_the_old_until_word_comes(w):
    """The realm's truth changes and no word has come: what is believed in the town stands. Word comes, and the town has the new."""
    reader, x, house = next((p, x, h) for p, x, h in _learned_from_town(w) if world_q.home_town(w, x) != world_q.home_town(w, p.id))
    oath = next(t for t in w.persons[x].tenures if t.kind == "commit" and t.live and t.object == house)
    oath.until = 0
    try:
        world_q.lend_common(w)
        assert house_of(reader, x) == house == house_of(interior_of(reader, w.tick, 0), x)
        town = w.rungs[world_q.home_town(w, reader.id)]
        town.known.append(Claim("c_word", "", x, RELEASE_KIND, True, 0, "told_by", 100, "own", 5, touched=house))
        assert house_of(reader, x) is None
        elsewhere = next(p for p in _named(w) if p.common is not reader.common and any(q is p and y == x for q, y, _ in _learned_from_town(w)))
        assert house_of(elsewhere, x) == house
    finally:
        oath.until = None


def test_one_s_own_memory_overrules_the_town(w):
    reader, x, house = next(_learned_from_town(w))
    reader.ledger.append(Claim("c_heard", reader.id, x, RELEASE_KIND, True, 0, "told_by", 100, "own", 5, touched=house))
    assert house_of(reader, x) is None
    other = "fac_guilds" if house != "fac_guilds" else "fac_varfell"
    reader.ledger.append(Claim("c_misled", reader.id, x, JOINED_KIND, 1, 1, "told_by", 100, "own", 5, touched=other))
    assert house_of(reader, x) == other


def test_a_neighbour_s_family_is_not_one_s_own_and_the_page_says_whose_it_is(w):
    from ..queries.person_q import own_by
    p, x, y, role = next((p, x, y, role) for p in _named(w) for x in world_q.neighbours(w, p.id) for y, role in kin_known(p, x).items()
                         if y != p.id and not any(t.kind == "kin" and t.object in (x, y) for t in p.tenures))
    assert own_by(p, y)[0] != "kin"
    assert w.persons[y].name + ", their " + role in who_they_are(p, x, Words(w, CH.telling(), {}, p))["who"]


def test_a_saved_world_keeps_its_books(w):
    again = decode(encode(w), w.fixtures).world
    assert {r: x.known for r, x in again.rungs.items()} == {r: x.known for r, x in w.rungs.items()} and any(x.known for x in again.rungs.values())


def _done(w, d, *acts):
    """The acts through the fold, the log and WITNESS."""
    out = d.resolve(mint_token(w, WriteClass.ACTS), list(acts), contest_max_depth=w.fixtures.get("contest_max_depth"))
    w.log.extend(out)
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    return out


@pytest.mark.parametrize("seat, secret", [("off_riskbreaker_covert", True), ("off_riskbreaker_doctrine", False)])
def test_a_secret_post_given_up_in_play_is_cried_in_no_town(seat, secret):
    """The holder lays the post down, and every rider there is rides. CONTROL: its sister post, no secret, is known to the realm."""
    w = build_realm(1)
    d, w.tick = SeasonDriver(w), 1
    holder = world_q.hold_force(w, seat).subject
    lords = {world_q.hold_force(w, t.object).subject for t in w.persons[holder].tenures if t.kind == "oblige" and t.live}
    closed = next(e for e in _done(w, d, Act("a_down", holder, "release", payload={"subject": seat})) if e.kind == "tenure.closed")
    by_name = told_of(w, closed)        # whoever may fill it again
    for w.tick in (2, 3):
        _done(w, d)
    knows = {p.id for p in w.persons.values() if any(c.when >= 1 and c.subject == seat and c.source == "told_by" and not c.chain for c in p.ledger)}
    assert knows <= {holder, *lords, *by_name} and len(by_name) < 5 if secret else len(knows) > 40, (len(knows), sorted(knows)[:5])


def test_a_secret_post_nobody_would_give_up_is_no_news_either():
    """A failed try at it writes nothing and is about the post by its act alone."""
    w = build_realm(1)
    lord = world_q.hold_force(w, "off_king").subject
    act = Act("a_try", lord, "revoke", payload={"subject": "off_riskbreaker_covert"})
    e = Event("e_held", "revocation.resisted", [], [act.id], 1)
    may = kept_close(w, e, act)
    assert lord in may and len(may) == 3 and kept_close(w, e, Act("a_else", lord, "revoke", payload={"subject": "off_riskbreaker_doctrine"})) is None


def test_public_word_that_somebody_left_their_house_corrects_the_towns_it_comes_to():
    """Through the fold and WITNESS: a great lord gives up their house. Every town the realm's news comes to has it in its book, once, and nobody there holds them of it still. CONTROL: where
    everybody hears it from home is the same as where they stand; somebody who hears it away from home corrects the town they are in and not their own."""
    w = build_realm(1)
    x, house = next((c.subject, c.touched) for c in w.rungs["set_s_001"].known if c.predicate == JOINED_KIND
                    and all(any(k.subject == c.subject for k in r.known) for r in w.rungs.values() if r.known))
    d = SeasonDriver(w)
    w.tick = 1
    act = Act("a_leave", x, "release", payload={"subject": house})
    assert RELEASE_KIND in {e.kind for e in _done(w, d, act)}
    books = {r.id: [c for c in r.known if c.subject == x and c.predicate == RELEASE_KIND] for r in w.rungs.values() if r.known}
    heard = {world_q.settlement_at(w, world_q.place_of(w, p.id)) for p in w.persons.values() for c in p.ledger if c.subject == x and c.predicate == RELEASE_KIND and c.touched and c.source == "told_by" and not c.chain}
    assert {t for t, cs in books.items() if cs} == heard & set(books) != set()
    assert all(len(cs) <= 1 for cs in books.values())
    assert not any(house_named(r.known, x) for r in w.rungs.values())


@pytest.mark.parametrize("house, hidden", [("fac_guilds", False), ("fac_restoration_movement", True)])
def test_joining_a_house_is_public_unless_the_house_is_hidden(house, hidden):
    """Somebody leaves their house for another. Every town the news comes to has them of the new one. CONTROL: the hidden house, whose new member no town's talk names; they are only known to have left.
    And a word given to an aim is nobody's news."""
    w = build_realm(1)
    d, w.tick = SeasonDriver(w), 1
    x, host = "p_npc_083", world_q.members(w, house)[0]
    old = next(t.object for t in w.persons[x].tenures if t.kind == "commit" and t.live and t.object in FACTION_BY_PROP)
    out = _done(w, d, Act("a_join", x, "commit", payload={"subject": house, "to": host}))
    assert any(t.kind == "commit" and t.live and t.object == house for t in w.persons[x].tenures) and JOINED_KIND in {e.kind for e in out}
    told = {p.id for p in w.persons.values() if any(c.subject == x and c.predicate == JOINED_KIND and c.touched == house and c.when == 1 and c.source == "told_by" and not c.chain for c in p.ledger)}
    books = {house_named(r.known, x) for r in w.rungs.values() if any(c.subject == x for c in r.known)}
    assert old != house and books
    if hidden:
        assert not told and house not in books
    else:
        assert len(told) > 40 and books == {house}
    aim = next(e for e in _done(w, d, Act("a_aim", x, "commit", payload={"subject": "prop_npc_002"})) if e.kind == JOINED_KIND)
    assert not joins_openly(w, aim) and not announced(w, aim)
