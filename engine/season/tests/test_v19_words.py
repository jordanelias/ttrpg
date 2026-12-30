"""v19 WORDS -- the chronicle is told in sentences, and a warrant or an errand is prompted by what opened it.

What each observes: the telling of a played season names places and people and never an id or a blank (WLD-003, WLD-013); an `arrest` made on a warrant
cites the writing of that warrant, not the arrested man's last change (WLD-021)."""
from __future__ import annotations

import re
from types import SimpleNamespace as NS

import pytest

from ..boot.realm import build_realm
from ..data.matrix import WriteClass
from ..data.rosters import OCCASION_ANSWERS
from ..decision import assemble
from ..decision.choose import occasion_of, make_ranker
from ..decision.options import Candidate, opening_set
from ..decision.choose import pack_scenes
from ..harness import probes as P
from ..loop.driver import SeasonDriver, mint_token
from ..queries import world_q as Q
from ..queries.world_q import questions_for
from ..queries.person_q import said_of
from ..state.carriers import Act, Claim, Event, Proposition
from ..state.gate import seat_faction
from ..state.ids import draw_factory
from ..boot.realm import seed_seat_news
from ..harness import chronicle as CH
from ..harness import storybar as SB
from ..loop import resolve as R
from ..state.carriers import Office, Question, Tenure, Term
from .test_sc_consent import DUKE as COUNT_DUKE, OWNER, PETITION, RECEIVER, _witnessed as _count_witnessed, _world as _count_world
from .test_u7_remit import JUDGE
from .test_in12_arrest import DUKE, PRISONER, WATCH, WATCHMAN, _act, _fold, _fold_at, _warrant_to_watchman, _world
from ._gov_fixtures import see
from .test_cp_t09_conspire import MAN, OTHER, PLOTTER, TARGET as MARK, _bring, _conspire, _laid
from .test_cp_t09_declare import OWN, TARGET, _declare, _declarer
from .test_in10_record_operands import _hold_document
from .test_instruments import _pay, _rented
from ._seat_at_success import give_at_success, writ_at_success  # noqa: F401  (the fixtures)

CARD_NAMES = ("two_oaths", "ordered_against", "secret_of_ours", "kin_held", "two_offers", "plot_asked", "plot_heard", "word_due", "last_order")

#: An id as the world writes one: a minted hex id, or a kind prefix and an underscore.
ID = re.compile(r"[0-9a-f]{12,}|\brec:|\b(?:p|set|b|q|off|terr|fac|prop|cohort|army|rec|t)_[a-z0-9_]+")


def test_a_played_season_is_told_in_sentences_that_name_no_id_and_leave_no_blank():
    w, d, _bounds = SB.drive(0, 1, "off", 40)
    lines = CH.story(w, d.act_of)
    said = [x for x in lines if x.startswith("  ") and not x.startswith("      ")]
    assert len(said) >= 5, lines                                                      # the season has something to tell, so the checks below see it
    assert any(x.startswith("      because ") or x.startswith("      Chance") for x in lines), lines                  # and why someone chose
    for x in lines:
        assert not ID.search(x), x
        assert "  " not in x.strip() and " ," not in x and "{" not in x, x            # no blank where a name should be


def test_an_arrest_is_prompted_by_the_writing_of_its_warrant(writ_at_success):
    w, d = _world()
    rid = _warrant_to_watchman(w, d)
    wrote = next(e.id for e in w.log if e.kind == "dispensation.issued")
    act = _act("a1", "arrest", WATCHMAN, WATCH, subject=PRISONER)
    occ = Question("q1", "claim_landed", (PRISONER,), about=rid, occasions=((PRISONER, "warrant"),))
    assert R._opening_of(w, act, occ, PRISONER) == [wrote]


def test_a_claim_and_an_act_name_the_right_doer():
    w, _d = _world()
    words = CH.Words(w, CH.telling(), {DUKE: "Ada", PRISONER: "Bo", WATCHMAN: "Cy"})
    assert words.claim(DUKE, "war.declared", True) == "Ada declared war on someone"          # an unpaired deed's claim is about who did it
    assert words.claim(PRISONER, "person.died", True) == "Bo died"                            # a paired one is about who it befell
    assert words.claim(PRISONER, "body.changed", True, DUKE) == "Ada wounded Bo"
    assert words.claim(PRISONER, "exists:Person", 0) == "Bo no longer exists"
    fight = _act("f1", "fight", WATCHMAN, None, subject=PRISONER)
    assert words.act(fight, "body.changed", WATCHMAN) == "Bo wounded Cy"                       # the attacker hurt: the other party did it
    assert words.act(fight, "body.changed", PRISONER) == "Cy wounded Bo"


def test_a_battle_names_no_man_of_the_marchers_own_side():
    """A battle's changes hold the host that marched as well as those it met: a man sworn to the marching seat is no foe, whatever faction he commits to."""
    w, _d = _world()
    for who, faction in ((WATCHMAN, "fac_valorsmark"), (PRISONER, "fac_hafenmark"), (DUKE, "fac_hafenmark")):
        w.add_tenure(Tenure(f"t_c_{who}", who, faction, "commit", since=0))
    w.add_tenure(Tenure("t_sworn", PRISONER, WATCH, "oblige", since=0))
    words = CH.Words(w, CH.telling(), {DUKE: "Ada", PRISONER: "Bo", WATCHMAN: "Cy"})
    march = _act("m1", "march", WATCHMAN, WATCH, subject="S")
    hurt = lambda *who: NS(changes=[NS(subject=x) for x in who])
    assert words.foe(march, hurt(PRISONER)) == ""                  # the sworn man of another faction marched with him
    assert words.foe(march, hurt(PRISONER, DUKE)) == "Ada"


# --- v19 PRIVATE CARDS (workplan v19 part 13): each card is called for the person it is theirs, not a bystander, not with the tie cut, and at least two answers form -----------------


def _told(w, pid):
    """The private cards named on the question `pid` answers, and the question."""
    qs = questions_for(w, w.persons[pid])
    return ({n for _i, n in qs[0].occasions if n in CARD_NAMES} if qs else set()), (qs[0] if qs else None)


def _hears(w, pid, other):
    w.persons[pid].ledger.append(Claim(f"k_{pid}_{other}", pid, other, "exists:Person", 1, 0, "firsthand", 100, "own"))
    see(w, pid, other, w.tick)


def _offer(w, rid, maker, to, terms):
    """An offer of homage `maker` drew by an act, saying `terms` to `to`, in `to`'s hand and read by him."""
    _hold_document(w, w.persons[to], "dispensation", {"terms": terms, "to": [to], "at": None, "force": None, "form": "homage"}, rec_id=rid)
    w.acts.append(Act(id=f"made_{rid}", actor=maker, verb="covenant", payload={"subject": terms, "to": to}))
    w.log.append(Event(f"ev_{rid}", "covenant.offered", [P.apparatus_receipt(w, rid, "set", "Record")], [f"made_{rid}"], w.tick))


def _war_world():
    w = build_realm(0)
    d = SeasonDriver(w)
    out = _declare(w, d, _declarer(w))
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    return w, Q.war_between(w, OWN, TARGET)


def _two_oaths():
    w, war = _war_world()
    man, other = [m for m in sorted(w.persons) if not w.seat_holds(m) and not w.persons[m].is_cohort][:2]
    seats = [next(s for s in sorted(w.offices) if seat_faction(w, s) == f and Q.hold_force(w, s)) for f in (OWN, TARGET)]
    for n, s in enumerate(seats):
        w.add_tenure(Tenure(f"t_sworn{n}", man, s, "oblige", since=0))
    w.persons[man].ledger.append(Claim("c_war", man, war.id, "war.declared", True, w.tick, "firsthand", 100, "own"))
    _hears(w, man, other)
    cut = lambda: setattr(next(t for t in w.persons[man].tenures if t.id == "t_sworn1"), "until", 0)
    return w, man, other, cut


def _ordered_against():
    w, d = _order_world()
    w.add_tenure(Tenure("t_kin", "p_mid", "p_low", "kin", since=0))
    _order(w, d, "warrant")                                  # an order to take her kinsman, handed to her
    Q.hold_force(w, "rec:o1").until = w.tick
    w.add_tenure(Tenure("t_paper", "p_mid", "rec:o1", "hold", since=w.tick))
    _hears(w, "p_mid", "p_low")
    return w, "p_mid", "p_other", lambda: setattr(next(t for t in w.persons["p_mid"].tenures if t.id == "t_kin"), "until", 0)


def _order_world():
    w, d = _world()
    w.persons[DUKE].ledger.append(Claim("c_low", DUKE, "p_low", "exists:Person", 1, 0, "firsthand", 100, "own"))
    return w, d


def _order(w, d, verb="issue", **more):
    out = _fold(w, d, _act("o1", verb, DUKE, "off_duke", subject="p_low", to="p_mid", **more))
    assert out[0].kind.endswith((".issued", ".given", ".ignored")), [e.kind for e in out]
    d.witness(mint_token(w, WriteClass.INTERIOR), out)


def _secret_of_ours():
    w, _d = _world()
    w.add_tenure(Tenure("t_kin", "p_mid", "p_low", "kin", since=0))
    w.persons["p_mid"].ledger.append(Claim("c_forged", "p_mid", "p_low", "record.forged", True, 0, "firsthand", 100, "own"))
    _hears(w, "p_mid", "p_low")
    _hears(w, "p_mid", "p_other")
    return w, "p_mid", "p_other", lambda: setattr(next(t for t in w.persons["p_mid"].tenures if t.id == "t_kin"), "until", 0)


def _taken():
    w, d = _world()
    _warrant_to_watchman(w, d, names="p_mid")
    out = _fold_at(w, d, "Success", _act("arr", "arrest", WATCHMAN, WATCH, subject="p_mid"))
    assert "arrest.made" in [e.kind for e in out], [e.kind for e in out]
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    w.add_tenure(Tenure("t_kin", "p_low", "p_mid", "kin", since=0))
    w.add_tenure(Tenure("t_kin2", "p_mid", "p_low", "kin", since=0))
    w.persons["p_low"].stance.append((WATCHMAN, -3, 3))     # against the man she saw take her kinsman
    w.persons["p_low"].ledger += [Claim("c_held", "p_low", "off_duke", "tenure.opened", True, 0, "firsthand", 100, "own"),      # whom she may petition
                                  Claim("c_held_by", "p_low", DUKE, "tenure.opened", True, 0, "firsthand", 100, "own")]
    _hears(w, "p_low", "p_other")
    _hears(w, "p_low", DUKE)
    return w, d


def _kin_held():
    w, _d = _taken()
    return w, "p_low", "p_king", lambda: [setattr(t, "until", 0) for t in w.persons["p_low"].tenures if t.object == "p_mid"]      # kin and the old tie both


def _two_offers():
    w, war = _war_world()
    man = next(m for m in Q.members(w, "fac_varfell") if not w.seat_holds(m))
    a, b = next(m for m in Q.members(w, OWN) if m != man), Q.members(w, TARGET)[0]
    for n, maker in enumerate((a, b)):
        w.propositions[f"prop:offer{n}"] = Proposition(f"prop:offer{n}", "OUGHT", maker, "a bond", True, 0)
        _offer(w, f"rec_offer{n}", maker, man, f"prop:offer{n}")
        _hears(w, man, maker)
    w.persons[man].ledger.append(Claim("c_war", man, war.id, "war.declared", True, w.tick, "firsthand", 100, "own"))
    return w, man, a, lambda: setattr(next(t for t in w.persons[man].tenures if t.object == "rec_offer1"), "until", 0)


def _plot(asked):
    def build():
        for n in range(40):
            w = _laid()
            _bring(w, "p_npc_008", PLOTTER)      # a third man in the room, for the asked man to tell
            d, out = _conspire(w, f"a_rec_{n}")
            if out[0].kind == "plot.declined":
                break
        d.witness(mint_token(w, WriteClass.INTERIOR), out)
        who = MAN
        if not asked:
            who = "p_npc_008"
            _hears(w, MAN, who)
            # the word as it reaches a third by telling: `tell` picks which of the teller's claims travels, so the told copy is planted
            w.persons[who].ledger.append(Claim("c_told_plot", who, PLOTTER, "plot.declined", True, w.tick, "told", 80, "own", chain=(MAN,)))
        _hears(w, who, PLOTTER)
        _hears(w, who, MARK)      # somebody to tell
        stranger = next(x for x, p in sorted(w.persons.items()) if not any(c.predicate.startswith("plot.") for c in p.ledger) and x != MARK)
        return w, who, stranger, lambda: [setattr(t, "until", 0) for t in w.persons[PLOTTER].tenures if t.kind == "commit"]
    return build


def _word_due(monkeypatch):
    def build():
        w, _ = _rented(monkeypatch)
        w.rungs["R"].stores = {"grain": 10}
        w.persons["p_king"].ledger.append(Claim("c_stores", "p_king", "R", "stores:grain", 10, 0, "firsthand", 100, "own"))
        w.persons["p_king"].ledger.append(Claim("c_short", "p_king", "R", "shortfall:grain", True, 0, "firsthand", 100, "own"))
        _hears(w, "p_king", DUKE)
        return w, "p_king", "p_low", lambda: _pay(w, "a_paid", 0)
    return build


def _last_order():
    w, d = _order_world()
    _order(w, d)
    dead = Claim("c_dead", "p_mid", DUKE, "exists:Person", 0, w.tick, "firsthand", 100, "own")
    w.persons["p_mid"].ledger.append(dead)
    _hears(w, "p_mid", "p_other")
    return w, "p_mid", "p_other", lambda: w.persons["p_mid"].ledger.remove(dead)


@pytest.mark.parametrize("card", CARD_NAMES)
def test_a_private_card_is_told_to_its_own_and_answered_two_ways(card, monkeypatch, writ_at_success):
    builds = {"two_oaths": _two_oaths, "ordered_against": _ordered_against, "secret_of_ours": _secret_of_ours, "kin_held": _kin_held,
              "two_offers": _two_offers, "plot_asked": _plot(True), "plot_heard": _plot(False), "word_due": _word_due(monkeypatch), "last_order": _last_order}
    w, who, stranger, cut = builds[card]()
    names, q = _told(w, who)
    assert names == {card}, (names, who)
    assert card not in _told(w, stranger)[0], stranger
    p = w.persons[who]
    formed = opening_set(p, assemble(p, q, 12), q, w.fixtures)
    hits = {c.verb for c in formed if (h := occasion_of(p, c, q, w.fixtures)) and h[1] == card}
    assert len(hits) >= 2, (card, hits, sorted({c.verb for c in formed}))
    assert card != "kin_held" or "petition" in hits, hits
    cut()
    assert card not in _told(w, who)[0], "called with the tie cut"


def test_a_private_card_is_not_called_by_what_does_not_make_it(writ_at_success):
    # C02: an errand, and a bare order naming a kinsman, are not orders against them
    for verb in ("issue", "dispatch"):
        w, d = _order_world()
        w.add_tenure(Tenure("t_kin", "p_mid", "p_low", "kin", since=0))
        _order(w, d, verb, **({"dest": "Hh"} if verb == "dispatch" else {}))
        assert "ordered_against" not in _told(w, "p_mid")[0], verb
    # C16: word of a death older than the order, and word that the giver took another man, do not remove the giver
    w, d = _order_world()
    w.tick = 2
    _order(w, d)
    w.persons["p_mid"].ledger.append(Claim("c_old", "p_mid", DUKE, "exists:Person", 0, 1, "firsthand", 100, "own"))
    assert "last_order" not in _told(w, "p_mid")[0]
    w, d = _order_world()
    _order(w, d)
    _warrant_to_watchman(w, d, names="p_low", key="w9")
    out = _fold_at(w, d, "Success", _act("arr", "arrest", WATCHMAN, WATCH, subject="p_low"))
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    assert any(c.predicate == "arrest.made" for c in w.persons["p_mid"].ledger)
    assert "last_order" not in _told(w, "p_mid")[0]
    # C03: an old deed, or one already answered, is not told
    for when, answered in ((-2, False), (0, True)):
        w, who, _s, _cut = _secret_of_ours()
        ledger = w.persons[who].ledger
        ledger[:] = [c for c in ledger if c.id != "c_forged"]
        ledger.append(Claim("c_forged", who, "p_low", "record.forged", True, when, "firsthand", 100, "own"))
        if answered:
            ledger.append(Claim("c_told", who, "p_low", "news.told", True, 0, "firsthand", 100, "own", 1, doer=who))
        assert "secret_of_ours" not in _told(w, who)[0], (when, answered)
    # C03: a later deed by somebody else does not reopen an answered one
    w, who, _s, _cut = _secret_of_ours()
    w.persons[who].ledger += [Claim("c_told", who, "p_low", "news.told", True, 0, "firsthand", 100, "own", 1, doer=who),
                              Claim("c_other_deed", who, "p_king", "record.forged", True, 0, "firsthand", 100, "own", 2)]
    assert "secret_of_ours" not in _told(w, who)[0]
    # C12: a man who only heard of a plot was not told whom it is aimed at
    w, who, _s, _cut = _plot(False)()
    assert Q.private_card(w, w.persons[who], (), (), ())[:2] == ("plot_heard", (PLOTTER,))
    # C09: a paper no drafting verb made speaks for nobody
    w, who, _a, _cut = _two_offers()
    for act in [a for a in w.acts if a.id.startswith("made_rec_offer")]:
        object.__setattr__(act, "verb", "forge")
    assert "two_offers" not in _told(w, who)[0]


def test_word_of_a_prisoner_taken_off_a_field_or_told_at_second_hand_still_counts():
    """v19 PRIVATE CARDS: a man held is heard taken however the word came; let go, he is not."""
    from ..queries import world_q as Q
    w, _d = _world()
    p = w.persons["p_mid"]
    p.ledger.append(Claim("c_t", "p_mid", "p_low", "person.taken", True, 0, "told_by", 100, "own", 1, chain=("p_x",)))
    assert Q._heard_taken(w, p, "p_low") is None
    w.add_tenure(Tenure("t_det", "p_low", WATCH, "detain", since=0))
    assert Q._heard_taken(w, p, "p_low") == (None,)
    assert Q._heard_taken(w, p, "p_low", since=(1, 0)) is None


def test_a_close_friend_held_is_one_s_own_and_a_lord_is_not(writ_at_success):
    """v19 PRIVATE CARDS: the prisoner card is for kin or one tied to, never a mere sworn lord."""
    w, _d = _taken()
    mine = [t for t in w.persons["p_low"].tenures if t.object == "p_mid"]
    next(t for t in mine if t.id == "t_kin").until = 0
    assert _told(w, "p_low")[0] == {"kin_held"}      # still tied to them
    for t in mine:
        t.until = 0
    assert "kin_held" not in _told(w, "p_low")[0]


# --- v19 OFFICE CARDS (workplan v19 part 13): each card is called by the post held now, not to a bystander, not once the post is left, and at least two answers form -----------

OFFICE_NAMES = ("one_charged", "whose_court", "charge_great", "your_blessing", "term_ends", "two_tellings", "done_in_your_name")


def _office_told(w, pid):
    qs = questions_for(w, w.persons[pid])
    return ({n for _i, n in qs[0].occasions if n in OFFICE_NAMES} if qs else set()), (qs[0] if qs else None)


def _holder(w, seat):
    return next(t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object == seat)


def _leave(w, pid, seat, kind="hold"):
    """End `pid`'s tie of `kind` to `seat`, as the person leaving the post or being released."""
    for t in w.persons[pid].tenures:
        if t.kind == kind and t.object == seat:
            t.until = 0
    w.discard_caches()


def _unseated(w, n, faction=None):
    """`n` persons who hold nothing, of `faction` where one is named, in id order; each one's own ledger is cleared of word of the others."""
    pool = sorted(Q.members(w, faction)) if faction else sorted(w.persons)
    return [m for m in pool if not w.seat_holds(m) and not w.persons[m].is_cohort][:n]


def _sworn(w, man, seat, lord):
    w.add_tenure(Tenure(f"t_sworn_{man}", man, seat, "oblige", since=0))
    w.persons[lord].ledger.append(Claim(f"c_swore_{lord}_{man}", lord, man, "duty.taken", True, 0, "firsthand", 100, "own"))


def _word(w, who, actor, verb, kind, payload):
    """`who` holds a claim of the Event that `actor`'s act of `verb` made: what was done, to whom, as he was told it."""
    n = f"{verb}_{actor}_{who}_{len(w.log)}"
    w.acts.append(Act(id=f"a_{n}", actor=actor, verb=verb, payload=payload))
    w.log.append(Event(f"ev_{n}", kind, [P.apparatus_receipt(w, actor, "set", "Record")], [f"a_{n}"], w.tick))
    w.log.append(Event(f"dep_{n}", "claim.deposited", [P.apparatus_receipt(w, f"c_{n}", "set", "Claim")], [f"ev_{n}"], w.tick))
    w.persons[who].ledger.append(Claim(f"c_{n}", who, actor, kind, True, w.tick, "told_by", 100, "own", chain=()))


def _one_charged():
    w = build_realm(0)
    seat, lord = "off_duke_varfell", _holder(w, "off_duke_varfell")
    a, other = _unseated(w, 2)
    _sworn(w, a, seat, lord)
    _hears(w, lord, a)
    _hears(w, lord, other)
    _word(w, lord, _holder(w, "off_cardinal_justice"), "open_case", "case.opened", {"subject": a})
    return w, lord, other, lambda: _leave(w, lord, seat)


def _whose_court():
    w = build_realm(0)
    seat, lord = "off_duke_varfell", _holder(w, "off_duke_varfell")
    a = _unseated(w, 1, "fac_varfell")[0]
    other = next(x for x in _unseated(w, 3) if x != a)
    _sworn(w, a, seat, lord)
    _hears(w, lord, a)
    _hears(w, lord, other)
    _hears(w, lord, _holder(w, "off_cardinal_justice"))      # the judge, whom they may tell privately
    _word(w, lord, _holder(w, "off_cardinal_justice"), "open_case", "case.opened", {"subject": a})
    return w, lord, other, lambda: _leave(w, lord, seat)


def _charge_great():
    w = build_realm(0)
    judge, great = _holder(w, "off_cardinal_justice"), _holder(w, "off_guild_leader")
    a, other = _unseated(w, 2)
    w.persons[judge].ledger += [Claim("c_gr_seat", judge, "off_guild_leader", "tenure.opened", True, 0, "firsthand", 100, "own"),
                                Claim("c_gr_who", judge, great, "tenure.opened", True, 0, "firsthand", 100, "own")]
    for x in (great, a, other):
        _hears(w, judge, x)
    _hold_document(w, w.persons[judge], "petition", {"terms": great, "to": [judge], "from": "r_valoria", "asks": []}, rec_id="rec_plea")
    w.acts.append(Act(id="a_plea", actor=a, verb="petition", payload={"subject": great, "to": judge}))
    w.log.append(Event("ev_plea", "petition.filed", [P.apparatus_receipt(w, "rec_plea", "set", "Record")], ["a_plea"], w.tick))
    return w, judge, other, lambda: _leave(w, judge, "off_cardinal_justice")


def _your_blessing():
    w, head, claim = _disputed_hafenmark(creed=True)
    other = next(x for x in _unseated(w, 6) if x not in claim)
    _hears(w, head, other)
    return w, head, other, lambda: _leave(w, head, "off_confessor")


def _term_ends():
    w = build_realm(0)
    seat = "off_guild_leader"
    man = _holder(w, seat)
    other = _unseated(w, 1)[0]
    hold = next(t for t in w.persons[man].tenures if t.kind == "hold" and t.object == seat)
    hold.term = Term(w.tick + 1, "a_confer")
    w.discard_caches()
    _hears(w, man, other)
    return w, man, other, lambda: _leave(w, man, seat)


def _two_tellings():
    w = build_realm(0)
    keeper = _holder(w, "off_skald_chief")
    other = _unseated(w, 1)[0]
    ledger = w.persons[keeper].ledger
    ledger[:] = [c for c in ledger if c.predicate != "conquest_was"]
    for n, value in enumerate(("the_burning", "the_bargain")):
        ledger.append(Claim(f"c_tell{n}", keeper, "r_valoria", "conquest_was", value, n - 1, "told_by", 100, "own", chain=(other,)))      # the second is a later telling
    _hears(w, keeper, other)
    return w, keeper, other, lambda: _leave(w, keeper, "off_skald_chief")


def _done_in_your_name():
    w = build_realm(0)
    seat, lord = "off_duke_varfell", _holder(w, "off_duke_varfell")
    a, teller, other = _unseated(w, 3)
    _sworn(w, a, seat, lord)
    for x in (a, teller, other):
        _hears(w, lord, x)
    w.persons[lord].ledger.append(Claim("c_deed", lord, a, "record.forged", True, w.tick, "told_by", 100, "own", chain=(teller,)))
    return w, lord, other, lambda: _leave(w, lord, seat)


OFFICE_BUILDS = {"one_charged": _one_charged, "whose_court": _whose_court, "charge_great": _charge_great,
                 "your_blessing": _your_blessing, "term_ends": _term_ends, "two_tellings": _two_tellings, "done_in_your_name": _done_in_your_name}


@pytest.mark.parametrize("card", OFFICE_NAMES)
def test_an_office_card_is_told_to_the_post_and_answered_two_ways(card):
    w, who, stranger, cut = OFFICE_BUILDS[card]()
    names, q = _office_told(w, who)
    assert names == {card}, (names, who)
    assert card not in _office_told(w, stranger)[0], stranger
    p = w.persons[who]
    formed = opening_set(p, assemble(p, q, 12), q, w.fixtures)
    hits = {c.verb for c in formed if (h := occasion_of(p, c, q, w.fixtures)) and h[1] == card}
    assert len(hits) >= 2, (card, hits, sorted({c.verb for c in formed}))
    cut()
    assert card not in _office_told(w, who)[0], "still called after the post was left"


def test_an_office_card_stops_when_a_follower_is_released():
    w, lord, _s, _cut = _one_charged()
    charged = next(c.subject for c in w.persons[lord].ledger if c.id.startswith("c_swore_"))
    assert "one_charged" in _office_told(w, lord)[0]
    _leave(w, charged, "off_duke_varfell", "oblige")
    assert "one_charged" not in _office_told(w, lord)[0], "a released follower still counts"


def test_an_office_card_leaves_the_complaint_the_cause_of_the_case_opened_on_it():
    """The first matching occasion names what an act answers (its cause, its worth): the complaint a judge holds still names a case opened on it."""
    w, judge, _s, _cut = _charge_great()
    _names, q = _office_told(w, judge)
    names = {name for _i, name in q.occasions}
    assert {"charge_great", "petition_held"} <= names, names
    first = [name for i, name in q.occasions if i == "rec_plea"]
    assert first.index("petition_held") < first.index("charge_great"), first


def test_a_single_account_is_no_two_tellings():
    w, keeper, _s, _cut = _two_tellings()
    w.persons[keeper].ledger[:] = [c for c in w.persons[keeper].ledger if c.id != "c_tell1"]
    assert "two_tellings" not in _office_told(w, keeper)[0]


# --- v19 OFFICE CARDS, the review's ten: each from acts the game folds and witnesses, no claim planted -------------------------------------------------------------------------------

KING_PAIR = ("p_npc_009", "p_npc_036")      # two sworn to the King's seat who stand where he does at build


def _play(w, d, act, band="Success"):
    """`act` folded at `band` and witnessed: every claim it leaves is the game's own."""
    out = _fold_at(w, d, band, act)
    for e in out:
        d.act_of[e.id] = act      # as `resolve` records it: what a telling carries is read off the act
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    return [e.kind for e in out]


def _card(w, pid):
    w.discard_caches()
    got = Q.private_card(w, w.persons[pid], (), (), ())
    return got[0] if got else None


def _realm():
    w = build_realm(0)
    return w, SeasonDriver(w), _holder(w, "off_king")


def _move_to(w, pid, other):
    """Put `pid` in the room `other` is in: the ground is moved, and nobody is told anything."""
    for t in w.persons[pid].tenures:
        if t.kind == "contain" and t.live:
            t.until = 0
    w.add_tenure(Tenure(f"t_stand_{pid}", pid, Q.place_of(w, other), "contain", since=0))
    w.discard_caches()


def _lord_at_home():
    """`tiny_world`: `p_other` holds a lord's seat, `p_low` is sworn to it and holds a watch seat, all of them in one hearth."""
    w = P.tiny_world()
    w.offices["off_lord"] = Office("off_lord", "Lord", "S", ["dispatch", "determine"], faction="Crown")
    w.offices["off_watch"] = Office("off_watch", "Watch", "D", ["dispatch", "determine"], scope_rung="D", faction="Crown")
    w.add_tenure(Tenure("t_lord", "p_other", "off_lord", "hold", since=0))
    w.add_tenure(Tenure("t_watch", "p_low", "off_watch", "hold", since=0))
    d = SeasonDriver(w)
    d.matter(mint_token(w, WriteClass.MATTER), [])
    return w, d


def _tells(w, d, teller, hearer, subject, only):
    """`teller` tells `hearer` about `subject` the one thing they have of it under a predicate in `only`, chosen as `opening_set` chooses it (`said_of`)."""
    held = w.persons[teller].ledger
    held[:] = [c for c in held if c.subject != subject or c.predicate in only]
    assert _play(w, d, Act(f"tl_{teller}_{hearer}_{len(w.log)}", teller, "tell", payload={"subject": subject, "to": hearer, "said": said_of(held, subject, w.fixtures)})) == ["news.told"]


def _oath(w, man, seat, lord=None):
    """`man` sworn to `seat` as the world is made: the edge, and for `lord` the claim `seed_command_knowledge` writes of it."""
    w.add_tenure(Tenure(f"t_oath_{man}", man, seat, "oblige", since=0))
    if lord:
        w.persons[lord].ledger.append(Claim(f"c_oath_{lord}_{man}", lord, man, "duty.taken", True, 0, "firsthand", 100, "own"))
    w.discard_caches()


def _captures(build, then=None):
    """The first `(w, d)` of `build()` in which `p_low`, after `then`, takes `p_mid` (the scene is fought; act ids are scanned for one they yield in)."""
    for n in range(80):
        w, d = build()
        if then:
            then(w, d)
        out = d.resolve(mint_token(w, WriteClass.ACTS), [Act(f"cap{n}", "p_low", "capture", via="off_watch", payload={"subject": "p_mid"})], w.fixtures.get("contest_max_depth"))
        out = out + d.encounter(mint_token(w, WriteClass.ACTS), out, w.fixtures.get("contest_max_depth"))
        w.log.extend(out)
        if "person.captured" in [e.kind for e in out]:
            d.witness(mint_token(w, WriteClass.INTERIOR), out)
            _tells(w, d, "p_mid", "p_other", "p_low", ("person.captured",))      # word of it reaches the lord as a telling
            return w, d
    raise AssertionError("no scene ended in the captive's yield")


def test_the_judge_who_opened_a_case_is_not_told_of_their_own_court():
    w, d, king = _realm()
    accused = _holder(w, "off_duke_varfell")
    assert _play(w, d, Act("c1", king, "open_case", via="off_king", payload={"subject": accused})) == ["case.opened"]
    assert "whose_court" not in _all_cards(w, king)


@pytest.mark.usefixtures("give_at_success")
def test_a_request_for_a_councils_count_charges_nobody():                                  # fault 2
    w, d = _count_world(**JUDGE)
    w.add_tenure(Tenure("hold_S_owner", OWNER, "S", "hold", since=0))
    seed_seat_news(w)
    _count_witnessed(w, d, _fold(w, d, Act(id="cede", actor=OWNER, verb="give", payload={"subject": "S", "to": RECEIVER})))
    _count_witnessed(w, d, _fold(w, d, Act(id="file", actor=OWNER, verb="petition", payload={"record": PETITION, "subject": "S", "to": COUNT_DUKE, "from": "S"})))
    w.add_tenure(Tenure("t_oath", OWNER, "off_duke", "oblige", since=0))
    w.persons[COUNT_DUKE].ledger.append(Claim("c_oath", COUNT_DUKE, OWNER, "duty.taken", True, 0, "firsthand", 100, "own"))      # the oath's own claim, as `seed_command_knowledge` writes it
    w.tick += 1
    d.witness(mint_token(w, WriteClass.INTERIOR), d.matter(mint_token(w, WriteClass.MATTER), []))
    assert Q.asks_count(w, OWNER) and any(OWNER in ms for _c, ms in Q._docketed_in_ledger(w, w.persons[COUNT_DUKE])), "the request is on the docket and the Duke has heard it"
    assert _card(w, COUNT_DUKE) != "one_charged"


def test_an_order_makes_the_deed_the_leaders_own():                                       # fault 3
    w, d = _captures(_lord_at_home, lambda w, d: _oath(w, "p_low", "off_lord", "p_other"))
    assert _card(w, "p_other") == "done_in_your_name", "not ordered"

    def ordered(w, d):
        _oath(w, "p_low", "off_lord", "p_other")
        assert "order.given" in _play(w, d, Act("o1", "p_other", "dispatch", via="off_lord", payload={"subject": "p_low"}))
    w, d = _captures(_lord_at_home, ordered)
    assert _card(w, "p_other") != "done_in_your_name", "ordered"
    for who in ("p_low", "p_mid"):      # nor to the one sent, nor to the one harmed
        assert _card(w, who) != "done_in_your_name", who


def test_letting_go_of_a_bond_is_no_violent_deed():                                       # fault 4
    w, d, king = _realm()
    man = KING_PAIR[0]
    edge = next(t for t in w.persons[man].tenures if t.live and t.kind == "commit" and t.object.startswith("prop_"))
    _move_to(w, king, "p_npc_052")                                                          # the King is away when it happens
    assert "tenure.closed" in _play(w, d, Act("r1", man, "release", payload={"subject": edge.object}))
    teller = next(x for x, p in sorted(w.persons.items()) if x not in (man, king)
                  and any(c.subject == edge.id and c.predicate == "seen" and getattr(c.value, "who", None) == man for c in p.ledger))
    _move_to(w, king, teller)
    w.persons[king].ledger[:] = [c for c in w.persons[king].ledger if c.subject != edge.id]      # the proclamation passed him by
    _tells(w, d, teller, king, edge.id, ("tenure.closed", "seen"))                          # and hears of it from one who saw
    assert any(c.predicate == "tenure.closed" and c.chain for c in w.persons[king].ledger)
    assert _card(w, king) != "done_in_your_name"


def test_a_later_telling_pairs_with_the_seeded_account_and_two_journeys_do_not():           # fault 5
    w, d, _king = _realm()
    keeper, teller = _holder(w, "off_skald_chief"), "p_npc_008"
    _move_to(w, teller, keeper)
    assert _card(w, keeper) != "two_tellings"
    w.tick = 1
    _tells(w, d, teller, keeper, "r_valoria", ("conquest_was",))
    assert len({c.value for c in w.persons[keeper].ledger if c.predicate == "conquest_was"}) == 2
    assert _card(w, keeper) == "two_tellings"
    w, d, _king = _realm()
    keeper = _holder(w, "off_skald_chief")
    goer = "p_npc_008"
    _move_to(w, goer, keeper)
    for n, to in enumerate((Q.place_of(w, _holder(w, "off_king")), Q.place_of(w, keeper))):
        _play(w, d, Act(f"mv{n}", goer, "move", payload={"subject": to}))
    assert _card(w, keeper) != "two_tellings"


def test_an_answer_is_read_by_what_the_act_was_about_and_not_before_the_news():             # fault 6
    w, d, king = _realm()
    man, hearer = KING_PAIR
    w.persons[king].ledger.append(Claim("c_knows", king, man, "exists:Person", 1, 0, "firsthand", 100, "own"))
    assert _play(w, d, Act("t0", king, "tell", payload={"subject": man, "to": hearer})) == ["news.told"]
    w.tick = 1
    assert _play(w, d, Act("c1", king, "open_case", via="off_king", payload={"subject": man})) == ["case.opened"]
    assert _card(w, king) == "one_charged", "what was said before the charge answers nothing"
    w.tick = 2
    assert _play(w, d, Act("o1", king, "dispatch", via="off_king", payload={"subject": man})) == ["order.given"]
    assert _card(w, king) != "one_charged", "they sent for him: answered"


def test_a_warrant_is_news_only_to_who_it_was_put_to():                               # fault 7
    w, d, king = _realm()
    _play(w, d, Act("c1", king, "open_case", via="off_king", payload={"subject": "p_npc_052"}))
    assert _play(w, d, Act("w1", king, "warrant", via="off_king", payload={"subject": "p_npc_052", "to": "p_npc_033"})) == ["warrant.issued"]
    stander = next(x for x in sorted(w.persons) if x not in (king, "p_npc_033") and any(c.predicate == "warrant.issued" for c in w.persons[x].ledger))
    assert not [n for n in Q._heard_news(w, w.persons[stander], {}) if n[0] == "warrant"], stander


def test_judge_and_harmed_need_no_word_of_the_oath_only_the_oath():                    # fault 8
    w, d, king = _realm()
    cardinal = next(x for x in sorted(Q.members(w, seat_faction(w, "off_confessor"))) if any(t.kind == "oblige" and t.live and t.object == "off_confessor" for t in w.persons[x].tenures)
                    and not any(c.predicate == "duty.taken" and c.subject == x for c in w.persons[king].ledger))
    w.persons[king].ledger[:] = [c for c in w.persons[king].ledger if not (c.predicate == "duty.taken" and c.subject == cardinal)]
    assert _play(w, d, Act("c1", king, "open_case", via="off_king", payload={"subject": cardinal})) == ["case.opened"]
    assert _card(w, king) in ("one_charged", "whose_court"), "the judge"
    assert any(n == "one_charged" for n in _all_cards(w, king)), "the judge"
    w, d = _captures(_lord_at_home, lambda w, d: _oath(w, "p_low", "off_lord"))
    assert _card(w, "p_mid") == "done_in_your_name", "the harmed"


def _all_cards(w, pid):
    """Every office card whose moment is on `pid`, before one is picked."""
    w.discard_caches()
    p = w.persons[pid]
    k = {"ties": Q._ties(w, p), "writs": (), "asking": (), "owed": ()}
    return {name for name, read in Q._OFFICE_CARDS if read(w, p, k)}


def test_a_blessing_is_asked_over_a_seat_still_empty_and_by_a_claimant_of_the_creed():       # fault 9
    w, head, claim = _disputed_hafenmark(creed=False)
    assert _card(w, head) != "your_blessing", "no claimant stands for the faith's creed"
    w, head, claim = _disputed_hafenmark(creed=True)
    assert _card(w, head) == "your_blessing"
    w, d, _king = _realm()
    skald, seat = _holder(w, "off_skald_chief"), "off_duke_varfell"
    duke = _holder(w, seat)
    a, b = [x for x in sorted(Q.members(w, "fac_varfell")) if x not in (duke, skald) and w.seat_holds(x) and not w.persons[x].is_cohort][:2]
    _play(w, d, Act("r1", duke, "release", payload={"subject": seat}))
    assert _play(w, d, Act("s1", a, "succeed", payload={"subject": seat}), "Failure") == ["succession.contested"]
    w.tick += 1      # the claim that takes it comes a season on: hand-folded acts all fall on one day, and the road from one can bring older news in after it
    assert "succession.claimed" in _play(w, d, Act("s2", b, "succeed", payload={"subject": seat}))
    assert _card(w, skald) != "your_blessing", "the seat has been taken"


def _disputed_hafenmark(creed):
    """The Duchess lays her seat down and two of its officers claim it in vain; with `creed`, the first of them stands for the Church's creed."""
    w, d, _king = _realm()
    head, seat = _holder(w, "off_confessor"), "off_duchess_hafenmark"
    duchess = _holder(w, seat)
    claim = [x for x in ("p_npc_081", "p_npc_071") if x != duchess]
    if creed:
        w.persons[claim[0]].conviction["solmund_orthodoxy"] = 5
    _play(w, d, Act("r1", duchess, "release", payload={"subject": seat}))
    for n, c in enumerate(claim):
        assert _play(w, d, Act(f"s{n}", c, "succeed", payload={"subject": seat}), "Failure") == ["succession.contested"]
    return w, head, claim


def test_a_great_man_is_one_with_followers_too():                                          # fault 10
    w = P.tiny_world()
    w.offices["off_bench"] = Office("off_bench", "Bench", "R", ["determine"], faction="Crown")
    w.add_tenure(Tenure("t_bench", "p_king", "off_bench", "hold", since=0))
    d = SeasonDriver(w)
    d.matter(mint_token(w, WriteClass.MATTER), [])
    w.add_tenure(Tenure("t_oath", "p_low", "off_duke", "oblige", since=0))
    w.persons["p_king"].ledger.append(Claim("c_oath", "p_king", "p_low", "duty.taken", True, 0, "firsthand", 100, "own"))
    assert _play(w, d, Act("p1", "p_mid", "petition", payload={"record": "pet", "subject": "p_high", "to": "p_king", "from": "Hh"})) == ["petition.filed"]
    assert not Q.holders_named(w.persons["p_king"].ledger, "off_duke")
    assert _card(w, "p_king") == "charge_great"


def test_a_cards_answer_is_taken_once_however_many_might_hear_it():
    """A telling is offered once a hearer: on an office card it is one answer about one person (`once`), and the control is the same candidates with no card on the question."""
    w, lord, stranger, _cut = _one_charged()
    third = _unseated(w, 3)[2]
    _hears(w, lord, third)
    _names, q = _office_told(w, lord)
    p = w.persons[lord]
    charged = next(c.subject for c in p.ledger if c.id.startswith("c_swore_"))
    tells = [c for c in opening_set(p, assemble(p, q, 12), q, w.fixtures) if c.verb == "tell" and c.subject == charged]
    assert len(tells) >= 2, "two who might hear it"
    order = type("Order", (list,), {"leans": staticmethod(lambda c: True)})(tells)
    packed = lambda on: [a for s in pack_scenes(p, order, 5, w.fixtures, lambda *k: f"a_{len(k)}_{k[-1]}", occasion=on) for a in s.acts if a.verb == "tell"]
    assert len(packed(q)) == 1, packed(q)
    assert len(packed(None)) >= 2, "with no card a telling to each is as it was"


def test_a_telling_settles_no_office_card():
    w, d, king = _realm()
    man, hearer = KING_PAIR
    assert _play(w, d, Act("c1", king, "open_case", via="off_king", payload={"subject": man})) == ["case.opened"]
    w.tick = 1
    held = w.persons[king].ledger
    assert _play(w, d, Act("t1", king, "tell", payload={"subject": man, "to": hearer, "said": said_of(held, man, w.fixtures)})) == ["news.told"]
    assert any(c.predicate == "news.told" and c.subject == man and c.doer == king for c in held), "the telling is about them"
    assert _card(w, king) == "one_charged", "the matter is still theirs to answer"
    p = w.persons[king]
    q = questions_for(w, p)[0]
    again = Candidate("tell", man, {"subject": man, "to": "p_npc_033"})
    assert occasion_of(p, again, q, w.fixtures) is None, "they have told it this season: telling it again is ordinary talk"
    w.tick = 2
    q = questions_for(w, p)[0]
    assert occasion_of(p, again, q, w.fixtures)[1] == "one_charged", "a new season, and the matter is still on them"


def test_a_telling_the_card_puts_to_one_person_answers_it_only_said_to_them(monkeypatch, writ_at_success):
    """"Tell the accused privately": the same telling said to another is ordinary talk, still offered, and no answer. So for each row the card list puts to one person."""
    w, judge, _s, _cut = _charge_great()
    _names, q = _office_told(w, judge)
    p = w.persons[judge]
    accused = _holder(w, "off_guild_leader")
    tells = [c for c in opening_set(p, assemble(p, q, 12), q, w.fixtures) if c.verb == "tell" and c.subject == accused]
    answering = {c.operands["to"] for c in tells if (h := occasion_of(p, c, q, w.fixtures)) and h[1] == "charge_great"}
    assert answering == {accused}, answering
    assert {c.operands["to"] for c in tells} - {accused}, "the accused is still talked of to others"
    formed = opening_set(p, assemble(p, q, 12), q, w.fixtures)
    assert not [c for c in formed if c.verb == "tell" and c.subject == "rec_plea"], "the card makes no talk of the paper"
    assert any(c.verb == "give" and c.subject == "rec_plea" and (h := occasion_of(p, c, q, w.fixtures)) and h[1] == "charge_great" for c in formed), "and it may still be passed on"
    w, lord = _whose_court()[:2]
    p = w.persons[lord]
    assert Q.private_card(w, p, Q.writs_addressed(w, p), Q.terms_in_hand(w, p), tuple(Q._owed(w, p)))[3] == (_holder(w, "off_cardinal_justice"),)


def test_a_card_with_one_answer_open_is_not_put_and_what_they_can_do_stays(monkeypatch):
    """A card with one listed answer open is no choice: the chooser reads the question without it, and every act still forms. The control is the same world with two open."""
    w, who, _s, _cut = _one_charged()
    p = w.persons[who]

    def ranked():
        q = _office_told(w, who)[1]
        v = assemble(p, q, 12, questions=(q,))
        out = make_ranker(w.fixtures, draw=draw_factory(w.world_seed, lambda: w.tick))(p, v)
        return v, {(c.verb, c.subject) for c in out}

    put, formed = ranked()
    assert "one_charged" in {name for _i, name in put.question.occasions}
    open_answer = sorted({c.verb for c in opening_set(p, put, put.question, w.fixtures) if (h := occasion_of(p, c, put.question, w.fixtures)) and h[1] == "one_charged"})[0]
    monkeypatch.setitem(OCCASION_ANSWERS, "one_charged", {**OCCASION_ANSWERS["one_charged"], "answered_by": (open_answer,)})
    v, still = ranked()
    for q in (v.question, v.questions[0]):
        assert "one_charged" not in {name for _i, name in q.occasions} and not q.card
    assert {verb for verb, _s in still} == {verb for verb, _s in formed}, "their acts are offered in the ordinary way"
    assert open_answer in {verb for verb, _s in still}
