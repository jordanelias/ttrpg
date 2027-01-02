"""v19 JOINING: a house is joined by asking somebody who may admit, face to face or by letter; the pledge to another house ends with it.

Falsifiers: a letter answered no lands; the person asked may not admit; a holder of another house's post joins; the old pledge stays.
"""
from __future__ import annotations

from copy import copy
from dataclasses import replace
from types import SimpleNamespace

from ..data.rosters import one_bench, NEWCOMER_PREFIX, SEEN_PREDICATE, faction_prop_id, is_stand_in
from ..boot.realm import build_realm
from ..data.days import MET, WROTE
from ..data.matrix import Step, WriteClass
from ..decision.choose import _sender_of, answer_request, asker_standing, deliberation_memo, fit_term, leaving_term
from ..epistemic import Seen, realm_news, told_of
from ..loop.deliberate import _settle_approaches
from ..loop.census import _individuate
from ..loop.driver import SeasonDriver, mint_token
from ..loop.matter import _die
from ..loop.predicates import _req_confer
from ..queries.person_q import house_named
from ..queries import person_q, world_q
from ..state.carriers import Act, Claim, Scene, Tenure
from ..state.gate import may_fill, may_revoke, seat_faction

GUILDS = "fac_guilds"


def _told(p, more):
    q = copy(p)
    q.ledger = [*p.ledger, *more]
    return q


def _joiner_and_admitter(w, faction):
    house = lambda p: {t.object for t in w.persons[p].tenures if t.kind == "commit" and t.live and t.object.startswith("fac_")}
    free = [p for p in sorted(w.persons) if not w.persons[p].is_cohort and not w.seat_holds(p) and faction not in house(p)]
    admitters = [a for a in world_q.members(w, faction)]
    return next((p, a) for p in free for a in admitters if not world_q.stand_together(w, p, a))


def _commit(w, who, faction, to, n, **said):
    w.step, w.frozen = Step.RESOLVE, False
    d = SeasonDriver(w)
    payload = {"subject": faction, **said} if to is None else {"subject": faction, "to": to, **said}
    out = d.resolve(mint_token(w, WriteClass.ACTS), [Act(id=f"join{n}", actor=who, verb="commit", payload=payload)],
                    contest_max_depth=w.fixtures.get("contest_max_depth"))
    return [e.kind for e in out]


def test_a_joining_is_asked_of_somebody_who_may_admit_and_ends_the_old_pledge():
    w = build_realm(0)
    who, admitter = _joiner_and_admitter(w, GUILDS)
    assert not world_q.stand_together(w, who, admitter), "fixture: the asking goes by letter"
    stranger = next(p for p in sorted(w.persons) if p not in world_q.members(w, GUILDS) and p != who)
    before = {t.object for t in w.persons[who].tenures if t.kind == "commit" and t.live and t.object.startswith("fac_")}
    assert "commitment.made" not in _commit(w, who, GUILDS, stranger, 1), "somebody who may not admit admitted them"
    assert "commitment.made" not in _commit(w, who, GUILDS, admitter, 20, answered="no"), "a house that said no took them in"
    kinds = _commit(w, who, GUILDS, admitter, 2)          # no draw: whether they are taken is the admitter's to say
    assert "commitment.made" in kinds, kinds
    mine = {t.object for t in w.persons[who].tenures if t.kind == "commit" and t.live and t.object.startswith("fac_")}
    assert mine == {GUILDS}, (before, mine)
    assert world_q.head(w, GUILDS) != who, "the newest member heads the house"
    # THE LETTER IS ANSWERED BY THE ONE WRITTEN TO: a head who thinks ill of the asker says no, and the mark is on the act (`loop/deliberate.py::_settle_approaches`)
    other = next(p for p in sorted(w.persons) if p not in world_q.members(w, GUILDS) and not w.persons[p].is_cohort and p not in (who, admitter))
    for stance, mark in (([(other, -5, 5)], "no"), ([(other, 5, 5)], None)):
        w.persons[admitter].stance = stance
        a = Act(id=f"letter{mark}", actor=other, verb="commit", payload={"subject": GUILDS, "to": admitter})
        a.form = WROTE
        _settle_approaches(SimpleNamespace(w=w), {"s": Scene("s", other, [a])}, {}, set(), {}, {}, 0, None)
        assert a.payload.get("answered") == mark, (stance, a.payload)
    # nobody is approached in a scene that takes something by force, so the asking beside it is answered as a letter is
    w.persons[admitter].stance = [(other, -5, 5)]
    a, blow = (Act(id=f"beside_{v}", actor=other, verb=v, payload=p) for v, p in (("commit", {"subject": GUILDS, "to": admitter}), ("fight", {"subject": admitter})))
    a.form = blow.form = MET
    _settle_approaches(SimpleNamespace(w=w), {"s": Scene("s", other, [a, blow])}, {"s": ()}, set(), {}, {}, 0, None)
    assert a.payload.get("answered") == "no", a.payload


    # A GREAT OFFICER WHO LEAVES gives up the house's posts, and its land stays with it (ED-FA-0122): nothing is left nobody's
    w = build_realm(0)
    land = lambda p: [t.object for t in w.persons[p].tenures if t.kind == "hold" and t.live and t.object.startswith("terr_")]
    duke = next(t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object == "off_duke_varfell")
    had, posts = land(duke), [t.object for t in w.persons[duke].tenures if t.kind == "hold" and t.live and world_q.seat_faction(w, t.object) == "fac_varfell"]
    assert had and posts, "fixture"
    heirs = set()
    kinds = _commit(w, duke, GUILDS, next(a for a in world_q.members(w, GUILDS)), 30)
    assert {"commitment.ended", "tenure.closed", "rung.ceded"} <= set(kinds), kinds          # the post is heard empty; the land is handed, and its taker broke no word
    assert not land(duke) and not {t.object for t in w.persons[duke].tenures if t.kind == "hold" and t.live} & set(posts), land(duke)
    assert all(world_q.holder_faction_of(w, r) == "fac_varfell" for r in had), [world_q.holder_faction_of(w, r) for r in had]

    # A HEAD WHO TAKES UP A CAUSE keeps their seat, and the land they hold stays their house's: a king sworn to the Church does not hand it his towns
    w = build_realm(0)
    king, church = "p_npc_020", "fac_church_of_solmund"
    had = land(king)
    towns = lambda f: sum(world_q.holder_faction_of(w, r) == f for r in w.rungs if w.rungs[r].kind == "territory")
    before = towns("fac_valorsmark"), towns(church)
    home, votes = world_q.home_settlement(w, king), world_q.town_votes(w)
    assert king in world_q.mustered(w, home, "fac_valorsmark"), "premise"
    assert had and "commitment.made" in _commit(w, king, church, "p_npc_021", 40)
    assert {t.object for t in w.persons[king].tenures if t.kind == "commit" and t.live and t.object.startswith("fac_")} == {church}, "premise: sworn to the Church alone"
    assert land(king) == had and (towns("fac_valorsmark"), towns(church)) == before, (before, towns("fac_valorsmark"), towns(church))
    assert world_q.town_votes(w) == votes, "the house's votes went over with the oath"
    assert king in world_q.mustered(w, home, "fac_valorsmark") and king not in world_q.mustered(w, home, church), "the king is in arms for the Church, or for nobody"
    assert world_q.sworn_faction(w, king) == church, "and for the law he rules by, he is the Church's"
    next(t for t in w.persons[king].tenures if t.kind == "commit" and t.live and t.object == church).until = w.tick      # he gives that word up too, and is sworn to nobody
    w.discard_caches()
    assert (towns("fac_valorsmark"), towns(church)) == before, "a head sworn to nobody lost their house its land"


def test_an_empty_seat_filled_with_someone_of_the_place_raises_them():
    """C4: the refusal of a `confer` on someone not yet there calls them into being, at the seat's place, a friend of whoever raised them; then the same `confer` seats them."""
    w = build_realm(0)
    d = SeasonDriver(w)
    king = next(t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object == "off_king")
    seat = next(o for o in sorted(w.offices) if o.startswith("off_") and w.offices[o].conferral == "appointed" and world_q.may_fill(w, king, "off_king", w.offices[o]))
    w.step = Step.MATTER
    for t in w.tenures:
        if t.kind == "hold" and t.object == seat and t.live:
            t.until = w.tick
    w.discard_caches()
    newcomer = f"p_of_{seat}"
    act = lambda n: Act(id=f"raise{n}", actor=king, verb="confer", via="off_king", payload={"subject": seat, "to": newcomer})
    fold = lambda a: (setattr(w, "step", Step.RESOLVE), setattr(w, "frozen", False),
                      d.resolve(mint_token(w, WriteClass.ACTS), [a], contest_max_depth=w.fixtures.get("contest_max_depth")))[-1]
    out = fold(act(0))
    assert [e.kind for e in out] == ["person.demanded"], [e.kind for e in out]     # sent for, and no refusal beside it
    from ..harness import play_surface as PS
    assert PS._outcome(act(0), out[0])["refused"] is False      # nor does the screen call it one
    w.log.extend(out)
    d.census(mint_token(w, WriteClass.MATTER))
    p = w.persons[newcomer]
    assert not p.is_cohort and p.stance[0][0] == king, p.stance
    for n in range(1, 12):
        kinds = [e.kind for e in fold(act(n))]
        if kinds != ["appointment.resisted"]:
            break
    assert "tenure.opened" in kinds, kinds


def test_a_post_left_empty_is_told_to_whoever_may_fill_it():
    w = build_realm(0)
    ten = w.tenures
    fills = lambda o: {t.subject for t in ten if t.kind == "hold" and t.live and "confer" in t.granted_acts and world_q.may_fill(w, t.subject, t.object, w.offices[o])}
    seat, holder = next((t.object, t.subject) for t in ten if t.kind == "hold" and t.live and t.object in w.offices and fills(t.object) - {t.subject})
    w.step, w.frozen = Step.RESOLVE, False
    d = SeasonDriver(w)
    out = d.resolve(mint_token(w, WriteClass.ACTS), [Act(id="lay", actor=holder, verb="release", payload={"subject": seat})], contest_max_depth=w.fixtures.get("contest_max_depth"))
    left = next(e for e in out if e.kind == "tenure.closed")
    assert fills(seat) - {holder} <= told_of(w, left), "whoever may fill it is not owed the news"
    # a death's closure names the seat and not the hold (`state/gate.py`, `Subject.seat`)
    assert fills(seat) - {holder} <= told_of(w, SimpleNamespace(kind="tenure.closed", changes=[SimpleNamespace(subject=seat)])), "a post a death emptied is told to nobody"
    # and when somebody has the post again, as when another lord filled it while they were away; a post nobody sits in is not "filled"
    filled = SimpleNamespace(kind="tenure.opened", changes=[SimpleNamespace(subject=seat)])
    assert not told_of(w, filled), "CONTROL: nobody sits in it"
    w.add_tenure(Tenure("t_new", next(p for p in sorted(w.persons) if not w.persons[p].is_cohort and not w.seat_holds(p)), seat, "hold", w.tick))
    w.discard_caches()
    assert fills(seat) - {holder} <= told_of(w, filled), "whoever may fill it never hears who has it"
    assert not realm_news("rung.ceded"), "a private gift of land rides to every town"


def test_a_pledge_to_the_lord_your_house_serves_is_no_joining():
    w = build_realm(0)
    master = next(t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object == "off_grand_master")
    before = {(t.kind, t.object) for t in w.persons[master].tenures if t.live}
    king = next(t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object == "off_king")
    assert "commitment.made" not in _commit(w, master, "fac_valorsmark", king, 40)
    assert {(t.kind, t.object) for t in w.persons[master].tenures if t.live} == before, "the Order's head lost something for serving the Crown"


def test_what_a_person_has_weighs_against_an_offer_and_a_second_post_loses_to_a_stranger():
    w = build_realm(0)
    fx = w.fixtures
    knight = next(t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object == "off_riskbreaker_covert")
    p, memo = w.persons[knight], deliberation_memo(w.persons[knight], fx)
    ask = lambda house: leaving_term(p, SimpleNamespace(verb="commit", subject=house), fx, memo)
    assert ask(GUILDS) < 0.0, "a sworn knight with no quarrel weighs nothing against another house"
    assert leaving_term(p, SimpleNamespace(verb="release", subject="fac_löwenritter"), fx, memo) == ask(GUILDS)
    # a second post ranks below somebody raised for this one
    king = next(t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object == "off_king")
    p = w.persons[king]
    fit = lambda to: fit_term(p, SimpleNamespace(verb="confer", subject="off_spymaster", operands={"to": to}), fx, deliberation_memo(p, fx))
    assert fit(king) < fit("p_of_off_spymaster"), "who holds a post already beats a stranger to a second"
    # and among themselves by liking and ability, as anybody is (ED-FA-0158)
    p.capability, by_rank = dict(p.capability), []
    for rank in (0, 2, 6):
        p.capability["deceit"] = p.capability["inquiry"] = rank
        by_rank.append(fit(king))
    assert by_rank == sorted(set(by_rank)) and by_rank[-1] < fit("p_of_off_spymaster"), by_rank


def test_no_post_crosses_to_a_rivals_man_and_no_oath_goes_downward():
    """ED-FA-0117 holds for an appointment as for a joining; and a great lord swears to nobody their own seat stands over."""
    w = build_realm(0)
    SeasonDriver(w)
    holder = lambda o: world_q.hold_force(w, o).subject
    duke = holder("off_duke_varfell")
    crown_post = w.offices["off_guard_captain"]
    assert world_q.of_a_rival_house(w, duke, crown_post)                 # a Varfell post, and a Crown one asked
    assert not world_q.of_a_rival_house(w, duke, w.offices["off_lord_terr_T4"])      # two posts of one house may stand
    # ED-IN-0652: nor to somebody sworn to another house who holds no post; a house that serves this one is no other
    of = lambda house: next(p for p, q in sorted(w.persons.items()) if not q.is_cohort and not w.seat_holds(p) and faction_prop_id(house) in {t.object for t in q.tenures if t.kind == "commit" and t.live})
    guildsman, knight, noble = of("Guilds"), of("Löwenritter"), of("Hafenmark")
    inquiry = w.offices["off_investigator"]
    assert world_q.of_a_rival_house(w, guildsman, inquiry) and world_q.of_a_rival_house(w, guildsman, w.offices["off_cardinal_justice"])
    assert not world_q.of_a_rival_house(w, knight, crown_post) and not world_q.of_a_rival_house(w, guildsman, w.offices["off_guild_leader"])
    assert not world_q.of_a_rival_house(w, noble, w.offices["off_lord_treasurer"]) and world_q.of_a_rival_house(w, noble, crown_post), "the Treasurer's is the Duchess's share of the realm's posts"
    assert not world_q.of_a_rival_house(w, holder("off_lord_treasurer"), w.offices["off_lord_terr_T11"])
    give = Act("a", holder("off_king"), "confer", via="off_king", payload={"subject": crown_post.id, "to": guildsman})
    assert not _req_confer(w, give).ok and _req_confer(w, give).clause == "self_across_chains", _req_confer(w, give)
    raised = f"{NEWCOMER_PREFIX}off_knight_of_the_peace"
    _individuate(w, raised, world_q.place_of(w, holder("off_king")), holder("off_king"))
    assert {t.object for t in w.persons[raised].tenures if t.kind == "commit"} == {"fac_löwenritter"}, "somebody raised for a house's post is not of that house"
    under = next(w.offices[o] for o in sorted(w.offices) if o.startswith("off_lord_terr_") and w.offices[o].faction == "Varfell")
    assert world_q.stands_over(w, duke, under)
    assert not world_q.stands_over(w, holder(under.id), w.offices["off_duke_varfell"])


def test_a_post_empty_a_season_is_kept_by_a_stand_in_who_gives_way():
    """ED-FA-0126: after a whole empty season a stand-in of the place holds the post; its filler is not told it is filled, seats somebody over them with no right to unseat, and they leave play."""
    w = build_realm(0)
    d = SeasonDriver(w)
    king = next(t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object == "off_king")
    seat = next(o for o in sorted(w.offices) if o.startswith("off_lord_terr_") and world_q.may_fill(w, king, "off_king", w.offices[o]))
    w.step = Step.CENSUS
    for t in w.tenures:
        if t.kind == "hold" and t.object == seat and t.live:
            t.until = w.tick
    w.discard_caches()
    holds = lambda: [t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object == seat]
    d.census(mint_token(w, WriteClass.MATTER))
    assert holds() == [], "a post emptied this season was filled at once"
    w.tick += 1
    w.step = Step.CENSUS
    d.census(mint_token(w, WriteClass.MATTER))
    [standing] = holds()
    assert is_stand_in(standing) and w.persons[standing].name.startswith("the acting "), w.persons[standing].name
    assert "tenure.opened" not in [e.kind for e in w.log]      # nobody is told the post is filled
    named = next(p for p in sorted(world_q.members(w, "fac_valorsmark")) if p != king and not world_q.holds_a_town(w, p) and not w.persons[p].is_cohort
                 and not world_q.of_a_rival_house(w, p, w.offices[seat]) and not any(one_bench(t.object, seat) for t in w.seat_holds(p)))      # nor whoever judges there already
    w.step, w.frozen = Step.RESOLVE, False
    for n in range(12):
        kinds = [e.kind for e in d.resolve(mint_token(w, WriteClass.ACTS), [Act(id=f"give{n}", actor=king, verb="confer", via="off_king", payload={"subject": seat, "to": named})],
                                           contest_max_depth=w.fixtures.get("contest_max_depth"))]
        if kinds != ["appointment.resisted"]:
            break
        w.step, w.frozen = Step.RESOLVE, False
    assert holds() == [named], (kinds, holds())
    w.step = Step.CENSUS
    d.census(mint_token(w, WriteClass.MATTER))
    assert standing not in w.persons


def test_a_head_counts_their_own_house_when_asked_to_leave_it():
    """A head pays for their house though sworn elsewhere since, and pays the oath, not the posts, for taking up a cause."""
    w = build_realm(0)
    SeasonDriver(w)
    duke = world_q.hold_force(w, "off_duke_varfell").subject
    p = w.persons[duke]
    cost = lambda to: leaving_term(p, SimpleNamespace(verb="commit", subject=to), w.fixtures, {})
    cause, house = cost("fac_church_of_solmund"), cost("fac_valorsmark")
    assert house < cause < 0, (cause, house)
    for t in p.tenures:
        if t.kind == "commit" and t.object == "fac_varfell":
            t.until = w.tick
    w.discard_caches()
    assert cost("fac_valorsmark") == house, "a head no longer sworn to their house paid nothing to leave it"


def test_a_believer_is_held_back_from_an_enemy_creed_and_one_who_has_turned_is_drawn_to_it():
    """One measure both ways: what a joining costs is how much further the house joined stands from their faith than the house left. The record says faith where it was faith.
    FALSIFIERS: the old faith's believer and the same person with no faith at all pay alike; one whose faith has turned from their house is not drawn away by it; a lord who only shares a creed is."""
    from ..decision.choose import felt_for, leaving_steps
    w = build_realm(0)
    church, old = "fac_church_of_solmund", "fac_restoration_movement"
    joins = lambda to: SimpleNamespace(verb="commit", subject=to, operands={})
    steps = lambda p, to: leaving_steps(p, joins(to), w.fixtures, {})
    for house, other, own_faith, their_faith in ((old, church, "einhir_restoration", "solmund_orthodoxy"), (church, old, "solmund_orthodoxy", "einhir_restoration")):
        p = next(w.persons[x] for x in sorted(world_q.members(w, house)) if not w.persons[x].is_cohort and not any(t.kind == "kin" for t in w.persons[x].tenures))
        p.conviction = {own_faith: 5}
        believing = steps(p, other)
        p.conviction = {}
        faithless = steps(p, other)
        assert believing["faith"] < 0 == faithless["faith"] and believing["sworn_lord"] == faithless["sworn_lord"], (house, believing, faithless)
        p.conviction = {their_faith: 5}
        assert steps(p, other)["faith"] > 0 and felt_for(p, joins(other), w.fixtures, {}) == "faith", (house, steps(p, other))
    p.conviction = {"solmund_orthodoxy": 5}      # a churchman still: a house of no creed is a step away from what he believes, and no more than that
    assert steps(p, old)["faith"] <= steps(p, "fac_guilds")["faith"] < 0
    duke = w.persons[world_q.hold_force(w, "off_duke_varfell").subject]
    assert steps(duke, old)["faith"] == 0, "a lord left their own house for a movement because they share its faith"


def test_a_letter_of_homage_asks_for_a_yes_that_leaves_them_in_their_own_house():
    """ED-FA-0144. A Cardinal's offer of homage, put in the hand of a leader of the Restoration: he may say yes or no whatever he thinks of the Church, and a yes leaves him in the Restoration. CONTROL: nothing in the letter asks him to
    join the Church."""
    from .test_in10_record_operands import _resolve
    from ..data.instruments import tie_of
    church, who, cardinal = "fac_church_of_solmund", "p_npc_041", "p_npc_013"
    w = build_realm(1)
    w.step, w.frozen = Step.RESOLVE, False
    d, p = SeasonDriver(w), w.persons[who]
    offer = Act(id="letter", actor=cardinal, verb="covenant", via="off_cardinal_prudence", payload={"subject": church, "to": who, "form": "homage"}, form=WROTE)
    assert "covenant.offered" in [e.kind for e in _resolve(w, d, offer)]
    held = next(t for t in w.tenures if t.kind == "hold" and t.object == "rec:letter" and t.live)
    held.until = w.tick
    w.add_tenure(type(held)("t_letter", who, "rec:letter", "hold", w.tick))
    w.discard_caches()
    d.witness(mint_token(w, WriteClass.INTERIOR), [e for e in w.log if e.kind == "covenant.offered"])
    tie = tie_of("homage", cardinal, who)
    assert set(world_q.terms_in_hand(w, p)) == {tie, "rec:letter"}
    house = world_q.faction_of(w, who)
    assert "commitment.made" in [e.kind for e in _resolve(w, d, Act(id="yes", actor=who, verb="commit", payload={"subject": tie}))]
    w.discard_caches()
    assert world_q.faction_of(w, who) == house != church


def test_whoever_is_asked_to_take_somebody_in_weighs_whose_they_are():
    """FALSIFIERS: the Confessor, thinking neither well nor ill of them, takes in one he knows for the Restoration's as he would a stranger of no house; being of an enemy's house bars one he likes very
    well; whose they are is weighed where he does not know it; one of a house that serves the one asked is held back."""
    w = build_realm(0)
    church, confessor, king = "fac_church_of_solmund", w.persons["p_npc_021"], w.persons["p_npc_020"]
    word = next(c for c in confessor.ledger if c.subject == "p_npc_041" and c.predicate == "commitment.made")
    nobody = next(p for p in sorted(w.persons) if not w.persons[p].is_cohort and house_named(confessor.ledger, p) is None and house_named(king.ledger, p) is None)

    def says(who, liked, house=None, head=confessor, prop=church):
        asked = _told(head, [replace(word, id="c_whose", subject=nobody, touched=house)] if house else [])
        asked.stance = [(who, liked, 1)]
        return answer_request(asked, None, Act(id="ask", actor=who, verb="commit", payload={"subject": prop, "to": head.id}), w.fixtures)
    assert says(nobody, 0) == "yes", "control: a stranger of no house is taken in"
    assert says("p_npc_041", 0) == says(nobody, 0, "fac_restoration_movement") == says(nobody, 0, "fac_varfell") == "no"
    assert says(nobody, 3, "fac_varfell") == "yes", "a house not at odds with it is no bar to one he likes"
    assert says(nobody, 3, "fac_restoration_movement") == "no" and says(nobody, 9, "fac_restoration_movement") == "yes", "an enemy's own takes more liking, and is not barred"
    asker = lambda head, more, prop, who=nobody: asker_standing(_told(head, more), who, prop, w.fixtures)
    of = lambda house: replace(word, id="c_whose", subject=nobody, touched=house)
    war = replace(word, id="c_war", subject=nobody, predicate="war.declared", value=True, touched=church, when=1)
    assert asker(confessor, [of("fac_varfell")], church) == -2 and asker(confessor, [of("fac_varfell"), war], church) == asker(confessor, [war], church) == -6, "one in arms against it is weighed as any stranger"
    master = w.persons[world_q.hold_force(w, "off_guild_leader").subject]      # the Guilds' aim is against the Crown's treasurer, not the Crown
    treasurer = [replace(word, id=f"c_sits_{x}", subject=x, predicate="tenure.opened", value=True, touched=None, when=1) for x in (nobody, "off_lord_treasurer")]
    assert asker(master, [of("fac_valorsmark")], "fac_guilds") == -2 and asker(master, treasurer, "fac_guilds") == -6
    # the same answer where it is a post they would be offered; it is a weight there too, and a post of another house's hides no joining
    from ..decision.budget import Allowance
    from ..decision.choose import Ranked, house_standing, pack_scenes
    from ..state.carriers import Candidate
    assert house_standing(confessor, "p_npc_041", w.fixtures) == -6 and house_standing(_told(confessor, [of("fac_varfell")]), nobody, w.fixtures) == -2
    assert house_standing(_told(confessor, [of("fac_restoration_movement")]), nobody, w.fixtures) == -6
    duke = world_q.hold_force(w, "off_duke_varfell").subject
    assert house_standing(confessor, duke, w.fixtures) == -2
    assert house_standing(_told(confessor, [replace(word, id="c_cause", subject=duke)]), duke, w.fixtures) == -6, "a lord known to have joined the movement was weighed by his own seat alone"
    first = next(p for p in sorted(w.persons) if p not in (nobody, confessor.id) and not w.persons[p].is_cohort and not w.seat_holds(p) and house_named(confessor.ledger, p) is None)      # on no bench
    give = lambda to: Candidate("confer", "off_cardinal_prudence", {"to": to})

    def given(*cands, met, confessor=confessor):
        offers = Ranked(cands)
        offers.leans = lambda c: True
        packed = pack_scenes(confessor, offers, Allowance(met, wrote=5, day=1, last=90, end=90), w.fixtures, lambda *a: ":".join(map(str, a)))
        return [a.payload["to"] for sc in packed for a in sc.acts if a.verb == "confer"]
    assert given(give("p_npc_041"), give(first), met=5) == ["p_npc_041"], "one he has reason enough to put first was barred for whose he is"
    sitting = lambda who: Candidate("argue", who, {"to": who})
    assert given(sitting("p_npc_041"), give(first), give("p_npc_041"), met=1) == [], "an enemy was given the post for being in the room, before the one put first was asked"
    assert given(sitting(nobody), give(first), give(nobody), met=1) == [nobody], "control: anybody else may be"
    raised = f"{NEWCOMER_PREFIX}off_cardinal_prudence"      # nor does one in the room keep somebody from being sent for
    for who, liked, to in (("p_npc_041", 0, raised), (nobody, 0, raised), (nobody, 5, nobody)):      # unless they think enough of them to make up for the house (ED-FA-0158)
        here = _told(confessor, [Claim(f"c_here_{who}", confessor.id, "r_valoria", SEEN_PREDICATE, Seen(who=who), 2, "firsthand", 100, "own", 1)])
        here.stance = [(who, liked, 5)]
        assert who in person_q.present_persons(here.ledger, here.id), "fixture"
        assert given(give(raised), give(who), met=5, confessor=here) == [to], who
    assert says(nobody, 1, "fac_löwenritter", king, "fac_valorsmark") == "yes" and says(nobody, 1, "fac_varfell", king, "fac_valorsmark") == "no"


def test_whoever_leads_a_house_openly_is_known_for_it_on_the_first_day_and_its_other_people_are_not():
    """FALSIFIERS: the Confessor, an inquisitor, the head of a house or a neighbour cannot say whose the Restoration's leaders are; the realm at large can, unheard; somebody of the movement who leads nothing is known."""
    from ..boot.realm import _settlement_of
    from ..data.rosters import HEAD_SEAT
    w = build_realm(0)
    movement, leaders = "fac_restoration_movement", {"p_npc_003", "p_npc_041"}
    knows = lambda who: {p for p in w.persons if p != who and house_named(w.persons[p].ledger, who) == movement}
    homes = world_q.home_of(w)
    sitting = {t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object in {*HEAD_SEAT.values(), "off_cardinal_justice", "off_senior_inquisitor"}}
    for who in leaders:
        town = _settlement_of(w, homes.get(who))
        neighbours = {p for p in w.persons if _settlement_of(w, homes.get(p)) == town}
        assert town is not None and len(sitting) >= 8 and sitting | neighbours <= knows(who) | {who}, (who, (sitting | neighbours) - knows(who))
    assert len(knows("p_npc_041")) < len(w.persons) / 2, "he holds no post, and everybody knew him"
    quiet = set(world_q.members(w, movement)) - leaders
    assert quiet and not any(knows(who) for who in quiet), {who: knows(who) for who in quiet}


def test_word_of_whose_somebody_is_passes_on_and_the_last_heard_stands_where_no_post_says():
    """One told of a joining knows the house by it. FALSIFIERS: a telling drops the house; one since heard to leave a house, or to join another, is still taken for its own; a promise to something that is
    no house reads as one; a lord heard to take up a cause is no longer known for the house whose seat they sit in."""
    from ..queries.person_q import said_of
    from ..state.carriers import Event
    from ..state.ids import H
    w = build_realm(0)
    who, church, movement, teller = "p_npc_041", "fac_church_of_solmund", "fac_restoration_movement", "p_npc_020"      # the King, whose town has not heard
    w.persons[teller].ledger = [c for c in w.persons[teller].ledger if c.subject == who and c.predicate == "commitment.made"]      # all he has to say of him
    act = Act(id="a_tell", actor=teller, verb="tell", payload={"subject": who, "said": said_of(w.persons[teller].ledger, who, w.fixtures)})
    w.acts.append(act)
    ev = Event(H(w.world_seed, w.tick, teller, "ev:news.told:a_tell"), "news.told", [], [act.id], w.tick, "Success", ())
    w.log.append(ev)
    d = SeasonDriver(w)
    d.act_of[ev.id] = act
    unheard = {p for p in w.persons if house_named(w.persons[p].ledger, who) is None}
    d.witness(mint_token(w, WriteClass.INTERIOR), [ev])
    told = [(p, c) for p in sorted(unheard) for c in w.persons[p].ledger if c.subject == who and c.predicate == "commitment.made" and c.chain == (teller,)]
    assert told and all(house_named(w.persons[p].ledger, who) == movement for p, _ in told), told

    hearer, word = told[0]
    said = lambda kind, house, when, whom=who: replace(word, id=f"c_{kind}_{when}", subject=whom, predicate=kind, touched=house, when=when)
    read = lambda *claims, whom=who: house_named([*w.persons[hearer].ledger, *claims], whom)
    assert read(said("commitment.ended", movement, 2)) is None
    assert read(said("commitment.made", movement, 2), said("commitment.ended", movement, 2)) is None
    assert read(said("commitment.ended", movement, 2), said("commitment.made", church, 2)) == church
    assert read(said("commitment.made", "prop_npc_041", 2)) == movement
    duke = world_q.hold_force(w, "off_duke_varfell").subject
    assert read(whom=duke) == read(said("commitment.made", church, 2, duke), whom=duke) == "fac_varfell"
    # what a ruling says of the one it was given on: the judge's seat is not theirs
    bench = "off_cardinal_justice"
    ruled = [replace(word, id=f"c_ruled_{x}", subject=x, predicate="matter.determined", value=True, touched=None, when=3) for x in (bench, who)]
    assert read(*ruled) == movement and who not in person_q.holders_named([*w.persons[hearer].ledger, *ruled], bench), "the condemned was taken for the judge"
    judge, closed = "p_npc_038", replace(word, id="c_left", subject=bench, predicate="tenure.closed", value=True, touched=None, when=2)
    asked = _told(w.persons[hearer], [replace(word, id="c_sits", subject=bench, predicate="held_by", value=judge, touched=None), *ruled])
    assert _sender_of(asked, bench, w.fixtures, None) == judge, "a ruling was heard as the post changing hands"
    assert who not in person_q._sat(asked, bench), "the condemned sat in judgment, as others count what was done to whom"
    assert person_q.vacant_named([closed], bench) and person_q.vacant_named([closed, *ruled], bench), "a ruling from an empty post filled it"
    seated = [replace(c, predicate="tenure.opened") for c in ruled]
    assert not person_q.vacant_named([closed, *seated], bench), "control: an appointment does"
    assert read(*seated) == church, "control: a seat given names its house"
    # and it is not the first thing forgotten, as the rest of what was known on the first day is
    q = w.persons[hearer]
    q.ledger = [*q.ledger, replace(word, id="c_old", predicate="calamity_blamed_on", touched=None, when=-2), replace(word, id="c_first", when=-2)]
    rank = person_q.held_longer(q, frozenset(), 9)
    newest = [c for c in q.ledger if c.subject == who and c.predicate == "commitment.made"]
    assert {c.id: rank(c) for c in newest}[word.id] == 2 > rank(next(c for c in q.ledger if c.id == "c_first")) == rank(next(c for c in q.ledger if c.id == "c_old"))


def test_a_known_house_is_forgotten_when_word_comes_that_the_member_left_it():
    """What a reader makes of a ledger is kept between asks. Word of a LEAVING must drop the house kept from word of the joining: asked again, they answer as they would if asked for the first time."""
    def heard(claim_id, kind, lap):
        return Claim(claim_id, "p_hearer", "p_member", kind, True, 1, "firsthand", 100, "own", lap, touched=GUILDS)

    ledger = [heard("c_joined", person_q.JOINED_KIND, 0)]
    assert person_q.house_named(ledger, "p_member") == GUILDS
    ledger.append(heard("c_left", person_q.RELEASE_KIND, 1))
    assert person_q.house_named(ledger, "p_member") is None


def _takes(w, who, rung):
    if (held := world_q.hold_force(w, rung)) is not None:
        held.until = w.tick
    w.add_tenure(Tenure(f"t_taken_{rung}_{who}", who, rung, "hold", w.tick))
    w.discard_caches()


def test_a_lords_post_goes_with_the_land():
    """ED-IN-0652. FALSIFIERS: a town taken by the Duke still has the King's post on it; whoever he sends for to keep it is sworn to the King; it goes back to the King when the Duke dies; a ruler sworn to another house
    names no lord of her own."""
    w = build_realm(0)
    king, duke, duchess = (world_q.hold_force(w, s).subject for s in ("off_king", "off_duke_varfell", "off_duchess_hafenmark"))
    post, hers = w.offices["off_lord_terr_T5"], w.offices["off_lord_terr_T11"]
    may = lambda who, seat: (may_fill(w, who, seat, post), may_revoke(w, who, seat, post))
    assert seat_faction(w, post.id) == "fac_valorsmark" and may(king, "off_duke_valorsmark") == (True, True) and may(duke, "off_duke_varfell") == (False, False)
    assert not may_fill(w, king, "off_king", hers) and may_fill(w, duchess, "off_duchess_hafenmark", hers)
    lord = world_q.hold_force(w, post.id).subject
    assert not world_q.of_a_rival_house(w, lord, post)
    _takes(w, duke, post.rung)
    assert seat_faction(w, post.id) == "fac_varfell" and may(king, "off_duke_valorsmark") == (False, False) and may(duke, "off_duke_varfell") == (True, True)
    assert world_q.of_a_rival_house(w, lord, post), "the old lord's people are still the town's"
    w.tick += 1
    raised = f"{NEWCOMER_PREFIX}{post.id}"
    _individuate(w, raised, world_q.place_of(w, duke), duke)
    assert not world_q.of_a_rival_house(w, raised, post), "whoever he sent for is not his"
    w.add_tenure(Tenure("t_elsewhere", duchess, "fac_varfell", "commit", w.tick))      # she heads her house whatever else she is sworn to
    for t in w.persons[duchess].tenures:
        if t.kind == "commit" and t.object == "fac_hafenmark":
            t.until = w.tick
    w.discard_caches()
    assert seat_faction(w, hers.id) == "fac_hafenmark" and may_fill(w, duchess, "off_duchess_hafenmark", hers) and not may_fill(w, duke, "off_duke_varfell", hers)
    w.step, w._emitted_by_write = Step.MATTER, []
    _die(w, mint_token(w, WriteClass.MATTER), duke)
    w.discard_caches()
    assert seat_faction(w, post.id) == "fac_varfell" and not may_revoke(w, king, "off_duke_valorsmark", post), "a dead conqueror's town went back to the King"      # he may fill it while nobody heads that house


def test_a_post_of_the_realm_is_the_house_s_whose_share_it_is():
    """ED-IN-0608, ED-IN-0612, ED-IN-0652. FALSIFIERS: the Treasurer's post is the Crown's to fill; the gate reads it as the Crown's once somebody of no house is seated in it; whoever is sent for to fill it is the Crown's."""
    w = build_realm(0)
    d = SeasonDriver(w)
    king, duchess = (world_q.hold_force(w, s).subject for s in ("off_king", "off_duchess_hafenmark"))
    assert {o: seat_faction(w, o) for o in w.offices if w.offices[o].revocation == "parliament"} == {
        "off_royal_marshal": "fac_valorsmark", "off_parliamentary_clerk": "fac_valorsmark", "off_lord_treasurer": "fac_hafenmark", "off_lord_steward": "fac_varfell"}
    world_q.hold_force(w, "off_lord_treasurer").until = w.tick
    w.discard_caches()
    treasury = w.offices["off_lord_treasurer"]
    assert seat_faction(w, treasury.id) == "fac_hafenmark" and may_fill(w, duchess, "off_duchess_hafenmark", treasury) and not may_fill(w, king, "off_king", treasury)
    raised = f"{NEWCOMER_PREFIX}{treasury.id}"
    _individuate(w, raised, world_q.place_of(w, duchess), duchess)
    assert not world_q.of_a_rival_house(w, raised, treasury)
    for t in w.persons[raised].tenures:      # somebody sworn to nobody may be named too, and the write stands
        if t.kind == "commit":
            t.until = w.tick
    w.step = Step.RESOLVE
    act = (Act("a_names", duchess, "confer", via="off_duchess_hafenmark", payload={"subject": treasury.id, "to": raised}))
    d.resolve(mint_token(w, WriteClass.ACTS), [act], contest_max_depth=w.fixtures.get("contest_max_depth"))
    assert world_q.hold_force(w, treasury.id).subject == raised and seat_faction(w, treasury.id) == "fac_hafenmark"
