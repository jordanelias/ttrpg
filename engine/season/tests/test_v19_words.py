"""v19 WORDS -- the chronicle is told in sentences, and a warrant or an errand is prompted by what opened it.

What each observes: the telling of a played season names places and people and never an id or a blank (WLD-003, WLD-013); an `arrest` made on a warrant
cites the writing of that warrant, not the arrested man's last change (WLD-021)."""
from __future__ import annotations

import re
from types import SimpleNamespace as NS

import pytest

from ..boot.realm import build_realm
from ..data.matrix import WriteClass
from ..decision import assemble
from ..decision.choose import occasion_of
from ..decision.options import opening_set
from ..harness import probes as P
from ..loop.driver import SeasonDriver, mint_token
from ..queries import world_q as Q
from ..queries.world_q import questions_for
from ..state.carriers import Act, Claim, Event, Proposition
from ..state.gate import seat_faction
from ..harness import chronicle as CH
from ..harness import storybar as SB
from ..loop import resolve as R
from ..state.carriers import Question, Tenure
from .test_in12_arrest import DUKE, PRISONER, WATCH, WATCHMAN, _act, _fold, _fold_at, _warrant_to_watchman, _world
from ._gov_fixtures import see
from .test_cp_t09_conspire import MAN, OTHER, PLOTTER, TARGET as MARK, _bring, _conspire, _laid
from .test_cp_t09_declare import OWN, TARGET, _declare, _declarer
from .test_in10_record_operands import _hold_document
from .test_instruments import _pay, _rented
from ._seat_at_success import writ_at_success  # noqa: F401  (the fixture)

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


def test_a_private_card_is_not_called_by_what_does_not_make_it(writ_at_success, monkeypatch):
    # C02: an errand, and a bare order naming a kinsman, are not orders against them
    from ..loop import predicates
    monkeypatch.setattr(predicates, "order_stands", lambda w, a: True)     # ORDERS: the hand-built errand has no cause behind it; what is asked here is the card (`test_dispatch_sends.py::cause_assumed`)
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
