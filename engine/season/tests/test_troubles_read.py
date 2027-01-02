"""Strife decks S1: the kinds of trouble read off the world and its log. Every test asks a world something happened in, and none runs a season."""
from __future__ import annotations

from ..boot.realm import build_realm
from ..data.matrix import Step, WriteClass
from ..data.states import TROUBLE_KINDS
from ..harness import populated
from ..loop.driver import SeasonDriver, mint_token
from ..loop.matter import _write_body
from ..queries import trouble_q as Q
from ..queries import world_q as W
from ..state.carriers import Act, Claim, Event, Tenure
from ..state.ids import ROOT
from ..data.requires import Observation
from .test_b23_08_09_18_won_fold import FIELD, MARCHER, MARCHER_SEAT
from .test_cp_t09_declare import OWN
from .test_march import _contested, _fold_one, _march_act, _patch_won, build_realm as march_realm
from .test_courts import VENUE, _judged, _play, _town
from .test_town_fed import _barrier
from .test_u7_remit import _judge_no_ruler, DUKE, PARTY, _act, _determine, _fold, _open, _world as _u7_world
from .test_v19_plea import PLEADERS, _answers, _plead, _run
from .test_v19_rising import _answers_rise

LORD_SEAT = "off_lord_terr_T12"


def _of(rows, kind) -> list:
    return [t for t in rows if t.kind == kind]


def _lay_down(w, seat):
    """The holder of `seat` gives it up, by their own act."""
    who = W.hold_force(w, seat).subject
    for e in _fold_one(w, Act(f"a_laid_down_{seat}", who, "release", payload={"subject": seat})):
        w.log.append(e)
    return who


def test_an_occupied_town_that_starves_names_who_keeps_the_food_from_it(monkeypatch):
    """The army that took the town shuts its roads: the town goes hungry, and that hunger's keeper is the army's house. Reading it changes nothing."""
    _patch_won(monkeypatch)
    w = _contested(march_realm(0))
    for e in _fold_one(w, _march_act(MARCHER, FIELD, MARCHER_SEAT)):
        w.log.append(e)
    assert not _of(Q.every_trouble(w), "hunger") and not _of(Q.every_trouble(w), "kept_from_food"), "the control: the town is fed"
    for kind in W.demanded(w, FIELD):
        w.rungs[FIELD].stores[kind] = 0
    monkeypatch.setattr(W, "SITE_YIELD", {})
    began = w.tick
    _barrier(w, SeasonDriver(w))
    before = w.content_hash()
    rows = Q.every_trouble(w)
    (hunger,), (kept,) = ([t for t in _of(rows, k) if t.place == FIELD] for k in ("hunger", "kept_from_food"))
    assert kept.sides == (OWN,) and kept.opened == hunger.opened and Q.trouble_over(w, kept, rows) == hunger
    assert Q.trouble_over(w, hunger, rows) is None or Q.trouble_over(w, hunger, rows).kind == "occupation"
    assert Q.past_line(hunger, began) and not Q.past_line(kept, began) and Q.past_line(kept, began + 1), "a hunger is told at once, and who keeps it up only once it has stood"
    assert w.content_hash() == before
    (held,) = _of(rows, "occupation")
    first = w.log[0]
    war = held._replace(kind="civil_war", place=None, sides=held.sides[::-1], opened=first.id, opened_season=first.emitted_at)
    assert Q.trouble_over(w, held, [war, *rows]) == war, "the two powers are at war, and the town one took from the other is part of it"
    assert Q.trouble_over(w, held, [war._replace(sides=(held.sides[0], "fac_guilds")), *rows]) != war, "the control: a war with somebody else"
    assert Q.trouble_over(w, held, [war._replace(closed=first.id, closed_season=first.emitted_at), *rows]) != war, "the control: a war already over"
    before_it = hunger._replace(place=W.enclosing_territory(w, FIELD), opened=first.id, opened_season=first.emitted_at)      # another hunger, standing already, on ground of the same power
    assert Q.strife_of(w, hunger, [war, before_it, hunger]) == before_it, "one power's hungers are one strife, of their own kind, beside the war"
    assert Q.strife_of(w, hunger, [war, before_it._replace(place="set_alt_1"), hunger]) == hunger, "the control: a hunger on another power's ground"
    lord = next(p for p in w.persons.values() if not p.is_cohort and p.id != MARCHER)
    lord.ledger[:] = [Claim("c_later", lord.id, MARCHER, "army.arrived", True, held.opened_season + 1, "told_by", 90, "own")]
    assert Q.troubles_known(w, lord, [held]) == [], "word of another march by the same commander was taken for this one"
    lord.ledger.append(Claim("c_this", lord.id, FIELD, "army.arrived", True, held.opened_season + 1, "told_by", 90, "own"))
    assert Q.troubles_known(w, lord, [held]) == [(held, held.opened_season + 1)]


def test_nobody_knows_of_a_hunger_before_they_have_heard(monkeypatch):
    w = _contested(march_realm(0))
    lord = w.persons[W.governing_hold(w, FIELD).subject]
    monkeypatch.setattr(W, "SITE_YIELD", {})
    for r in w.rungs.values():
        r.stores = {k: 0 for k in (r.stores or {})}
    _barrier(w, SeasonDriver(w))
    rows = [t for t in Q.every_trouble(w) if t.kind == "hunger" and t.place == FIELD]
    lord.ledger[:] = [Claim("c_other", lord.id, "set_s_001", "shortfall:grain", 3, w.tick, "told_by", 90, "own")]
    assert rows and Q.troubles_known(w, lord, rows) == []
    lord.ledger.append(Claim("c_word", lord.id, FIELD, "shortfall:grain", 3, w.tick, "told_by", 90, "own"))
    assert Q.troubles_known(w, lord, rows) == [(rows[0], w.tick)]


def test_a_chair_laid_down_is_empty_until_it_is_filled_and_half_a_lands_chairs_are_counted():
    w = build_realm(0)
    assert not _of(Q.every_trouble(w), "empty_chair"), "a post nobody ever filled is no empty chair"
    _lay_down(w, LORD_SEAT)
    (chair,) = _of(Q.every_trouble(w), "empty_chair")
    assert chair.sides == (LORD_SEAT,) and chair.closed is None and Q.deadline_of(w, chair) == w.tick
    assert not _of(Q.every_trouble(w), "seats_unfilled"), "one chair is not most of them"
    line = TROUBLE_KINDS["seats_unfilled"].line
    land = W.enclosing_territory(w, w.offices[LORD_SEAT].rung)
    held = [s for s, o in w.offices.items() if o.rung == land and s != LORD_SEAT and W.hold_force(w, s) is not None]
    assert len(held) >= line["least"], "premise: the land has more chairs to empty"
    for seat in held:
        _lay_down(w, seat)
    assert [t.place for t in _of(Q.every_trouble(w), "seats_unfilled")] == [land, W.parent_of(w, W.enclosing_province(w, land))], "his land, and, since Halvardshelm's chair is not his, four of his duchy's seven (ED-SE-0119)"


def test_a_thing_that_comes_again_is_one_spell_until_the_seasons_forget_it():
    """Taken from in seasons 0, 2 and 3: twice in four seasons from season 2, once more is the same spell, and it is over once only one of them is left in the four."""
    hits = [Event(id=f"e{n}", kind="requisition.taken", changes=[], causes=[ROOT], emitted_at=n) for n in (0, 2, 3)]
    line = {"many": 2, "within": 4}
    (spell,) = Q._many("uneven_levy", FIELD, (), hits, line, 5)
    assert (spell.opened_season, spell.closed_season) == (2, None)
    assert Q._many("uneven_levy", FIELD, (), hits, line, 6)[0].closed_season == 6
    assert Q._many("uneven_levy", FIELD, (), hits[:1], line, 5) == []


def test_a_trouble_read_while_it_stood_is_still_read_after_it_ends():
    """The Chronicle (`proposals/2027-01-01-chronicle.md`, section 6): every trouble that stood at a season's close is in every later reading, its opening unmoved and, once it is over, with its end. A realm of fifteen, four seasons."""
    stood, ends = {}, {}

    def after(w) -> None:
        now = w.tick - 1
        rows = {(t.kind, t.sides, t.opened): t for t in Q.every_trouble(w, now)}
        assert not (gone := [k for k in stood if k not in rows]), f"season {now}: {gone} stood before and left no end"
        assert not (early := [k for k, at in stood.items() if rows[k].closed_season is not None and rows[k].closed_season < at]), f"season {now}: {early} ended while they stood"
        assert not (moved := [k for k, end in ends.items() if (rows[k].closed, rows[k].closed_season) != end]), f"season {now}: the end of {moved} moved"
        stood.update({k: now for k, t in rows.items() if t.closed_season is None})
        ends.update({k: (rows[k].closed, rows[k].closed_season) for k in stood if rows[k].closed_season is not None})
        # ONE ENDING BROUGHT ABOUT, NOT WAITED FOR (ED-IN-0635; by chance one came in 1 of 16 such worlds): a lord is badly hurt as the second season opens, and is whole as the third does
        if now < 2:
            step, w.step = w.step, Step.MATTER
            who = next(h.subject for o in sorted(w.offices) if o.startswith("off_lord_terr_") and (h := W.hold_force(w, o)) is not None)
            body = w.persons[who].body_ceiling * (1 if now == 0 else 10) // 10
            _write_body(w, mint_token(w, WriteClass.MATTER), who, w.persons[who], body, observed=(Observation(who, "body", body),))
            w.step = step
    populated.run(3, 0, cap=15, on_season=after)
    assert ends, "nothing that stood at a season's close ended in the run, so it shows nothing"


def test_a_land_in_arms_keeps_its_opening_and_its_end_in_every_later_reading():
    """By hand, in the Duke's four towns: one rises, two more a season after, and the land is in arms from the third. The first is over, so the land's is, whatever its towns do later."""
    w, duchy = build_realm(0), "duchy_varfell"
    towns = sorted(r for r, g in w.rungs.items() if g.kind == "settlement" and duchy in W.ancestry(w, r))
    (over, of), began = TROUBLE_KINDS["land_risen"].line["share"], w.tick
    assert over * len(towns) // of + 1 == 3, "premise: three of them make the land's"

    def rises(n):
        w.log.append(Event(id=f"rose{n}", kind=W.TOWN_REFUSED, changes=[], causes=[ROOT], emitted_at=w.tick, observed=(Observation(towns[n], W.ROSE_PREDICATE, f"pet{n}"),)))

    def read(season):
        w.tick = season
        return [t for t in _of(Q.every_trouble(w), "land_risen") if t.place == duchy]
    rises(0)
    w.tick = began + 1
    rises(1)
    assert read(began + 1) == [], "two of four are not most of them"
    rises(2)
    (stood,) = read(began + 1)
    assert (stood.opened, stood.opened_season, stood.closed) == ("rose2", began + 1, None)
    (ended,) = read(began + 2)
    assert ended == stood._replace(closed="rose0", closed_season=began + 2), "two are left"
    assert read(began + 3) == [ended], "the other two are over as well"
    rises(3)
    assert read(began + 4) == [ended], "one town risen after is not the land"


def test_a_failing_holder_is_dated_from_the_first_fall_and_ends_when_they_mend():
    w = build_realm(0)
    who = W.hold_force(w, LORD_SEAT).subject
    p, token = w.persons[who], mint_token(w, WriteClass.MATTER)
    w.step = Step.MATTER

    def to(body):
        _write_body(w, token, who, p, body, observed=(Observation(who, "body", body),))
        return [t for t in _of(Q.every_trouble(w), "failing_holder") if t.sides[0] == who]
    assert to(p.body_ceiling * 6 // 10) == [], "the control: hurt, and not below half"
    (fell,) = to(p.body_ceiling * 4 // 10)
    (worse,) = to(p.body_ceiling // 10)
    assert worse == fell and fell.closed is None, "a second wound is no new trouble and moves no date"
    (over,) = to(p.body_ceiling * 9 // 10)
    assert over.opened == fell.opened and over.closed is not None
    assert [t.closed is None for t in to(p.body_ceiling * 3 // 10)] == [False, True], "a second failing is a second trouble, and the first keeps its end"


def test_a_case_stops_waiting_when_it_is_given_a_day_or_judged(monkeypatch):
    def waiting(w):
        return [(t.sides, t.closed is None) for t in _of(Q.every_trouble(w), "case_waiting")]
    w = _town(monkeypatch)
    assert waiting(w) == [((PARTY,), True)]
    _play(w, [(DUKE, 5, _act("cv", "convene", subject=VENUE, when=0, day=40))])
    formed = next(e for e in w.log if e.kind == "docket.formed")
    (case,) = _of(Q.every_trouble(w), "case_waiting")
    assert _judged(w) and case.closed == formed.id, "it has its day, and the judgment after it moves no end"
    w.docket.clear()
    assert _of(Q.every_trouble(w), "case_waiting") == [case], "nor does its leaving the court's list"
    w, d = _u7_world()
    _judge_no_ruler(w)
    _fold(w, d, _open("o2"))
    _fold(w, d, _determine("j2"))
    ruled = next(e for e in reversed(w.log) if e.kind in ("matter.determined", "matter.dismissed"))
    (case,) = _of(Q.every_trouble(w), "case_waiting")
    assert case.closed == ruled.id and not W.docketed(w, PARTY), "judged with no day set: the judgment ends the wait"


def test_a_plea_and_the_rising_over_it_keep_their_ends_whatever_comes_after():
    """A town asks, is refused, and rises: the plea ends at the refusal, and the rising, its hunger two seasons gone, when that time is up. A grant three seasons later answers neither again; nor does the lord's death."""
    w = build_realm(0)
    d, pid = SeasonDriver(w), PLEADERS[0]
    lord = _plead(w, d, pid, "pet0")
    town = W.settlement_at(w, W.containing_rung_of(w.persons[pid]))

    def read(kind):
        return [t for t in _of(Q.every_trouble(w), kind) if t.place == town]
    (plea,) = read("plea_unanswered")
    assert plea.closed is None and plea.sides == (lord,)
    _run(w, d, Act(id="no", actor=lord, verb="evade / defy", payload=dict(_answers(w, lord, "pet0")["evade / defy"].operands)))
    (refused,) = read(plea.kind)
    assert refused.opened == plea.opened and w.log.by_id(refused.closed).kind == "terms.declined"
    _run(w, d, Act(id="rise", actor=pid, verb="evade / defy", payload=dict(_answers_rise(w, pid).operands)))
    (risen,), (dues,) = read("risen"), read("dues_refused")
    assert risen.closed is None and dues.closed is None and risen.opened == dues.opened
    rose = w.tick
    w.tick = rose + 2
    (over,) = read("risen")
    assert over.closed_season == rose + 2 and read("dues_refused")[0].closed_season == rose + 2
    asked = w.records["pet0"].subject_matter["asks"][0]
    w.log.append(Event(id="late", kind="plea.granted", changes=[], causes=[ROOT], emitted_at=rose + 5, observed=(Observation("pet0", W.PLEA_PREDICATE, asked),)))
    w.tick = rose + 5
    assert read("risen") == [over], "a grant long after moves no end"
    del w.persons[lord]
    assert [t.closed for t in read("plea_unanswered")] == [refused.closed], "the lord is dead, and the record still reads"


def test_a_plea_whose_paper_the_lord_burned_ends_there_and_is_not_forgotten():
    """A town's plea stands unanswered; its lord burns the paper. The plea keeps its opening and ends with the burning. CONTROL: one he refused first ends at the no."""
    for refused in (False, True):
        w = build_realm(0)
        d, pid = SeasonDriver(w), PLEADERS[0]
        lord = _plead(w, d, pid, "pet0")
        (stood,) = _of(Q.every_trouble(w), "plea_unanswered")
        if refused:
            _run(w, d, Act(id="no", actor=lord, verb="evade / defy", payload=dict(_answers(w, lord, "pet0")["evade / defy"].operands)))
        w.add_tenure(Tenure("t_paper", lord, "pet0", "hold", since=w.tick))
        assert "record.destroyed" in _run(w, d, Act(id="burn", actor=lord, verb="destroy_record", payload={"subject": "pet0"})) and "pet0" not in w.records
        (after,) = _of(Q.every_trouble(w), "plea_unanswered")
        assert after._replace(closed=None, closed_season=None) == stood
        assert w.log.by_id(after.closed).kind == ("terms.declined" if refused else "record.destroyed")


def test_a_plea_is_of_those_held_lower_where_another_town_was_given_what_they_asked():
    """Two towns ask one lord for the same. That the southern one waits is no such thing by itself; that the other is given it, and they are not, is. It ends when he tries to answer, though he is barred. CONTROLS: a lord of their
    own descent; a southern town given it too."""
    w = build_realm(0)
    d = SeasonDriver(w)
    south, other = next((a.id, b.id) for a in w.persons.values() for b in w.persons.values() if a.is_cohort and b.is_cohort and (lords := W.governors_named(w, a)) and lords[:1] == W.governors_named(w, b)[:1]
                        and W.home_settlement(w, a.id) != W.home_settlement(w, b.id) and "northern" in (w.persons[lords[0]].heritage or "") and W.home_settlement(w, a.id) and W.home_settlement(w, b.id))
    w.persons[south].heritage, w.persons[other].heritage = "southern_einhir", "northern_einhir"
    lord = _plead(w, d, south, "pet_s")
    assert _plead(w, d, other, "pet_o") == lord

    def read():
        return _of(Q.every_trouble(w), "lower_plea")
    assert read() == [] and len(_of(Q.every_trouble(w), "plea_unanswered")) == 2, "who asks is not what is asked"
    yes = next(c for v, c in _answers(w, lord, "pet_o").items() if v not in W.REFUSING_ANSWERS and c.operands.get("ask") == w.records["pet_o"].subject_matter["asks"][0])
    kinds = _run(w, d, Act(id="yes", actor=lord, verb=yes.verb, payload=dict(yes.operands), via=yes.operands.get("via")))
    assert "plea.granted" in kinds, kinds
    (passed,) = read()
    assert w.log.by_id(passed.opened).kind == "plea.granted" and passed.sides == (lord,) and passed.place == W.home_settlement(w, south) and passed.closed is None
    for who, born in ((lord, "southern_einhir"), (other, "southern_einhir")):
        was, w.persons[who].heritage = w.persons[who].heritage, born
        assert read() == [], "the control"
        w.persons[who].heritage = was
    w.acts.append(Act("a_try", lord, yes.verb, payload={**yes.operands, "plea": "pet_s"}))
    w.log.append(Event(id="barred", kind="act.refused", changes=[], causes=["a_try"], emitted_at=w.tick))
    (tried,) = read()
    assert tried.opened == passed.opened and tried.closed == "barred", "he tried, and was not deaf to them"


def test_the_realm_is_at_odds_where_two_powers_order_for_their_own_sides():
    """The Duke's house orders for the old faith (the Restoration has no seat to order from, ED-IN-0660), and the Church against it: the faith is contended, from the second order until one of them has ordered nothing for four seasons. CONTROLS: one side alone; the Confessor ordering
    for the old faith, which is not his side; an order from before those seasons; and the Empire's quarrel, of which none of these is a part."""
    w = build_realm(0)
    church, old = ("p_npc_021", "off_confessor", "goal_church_suppress_restoration"), ("p_npc_052", "off_duke_varfell", "goal_restoration_einhir_revival")

    def orders(n, who, season, kind="dispensation.issued"):
        pid, seat, goal = who
        w.acts.append(Act(f"a_{n}", pid, "issue", payload={"subject": goal}, via=seat))
        w.log.append(Event(id=f"e_{n}", kind=kind, changes=[], causes=[f"a_{n}"], emitted_at=season))
        w.tick = season

    def read(kind="faith_contended"):
        return _of(Q.every_trouble(w), kind)
    orders(0, old, 0)
    orders(1, (*church[:2], old[2]), 1)
    assert read() == []
    orders(2, church, 4)
    assert read() == [], "the other side's order is four seasons old"
    orders(3, old, 5)
    (at_odds,) = read()
    assert (at_odds.opened, at_odds.sides, at_odds.place, at_odds.closed) == ("e_3", ("fac_varfell", "fac_church_of_solmund"), None, None) and read("empire_contended") == []
    orders(4, old, 7, "dispensation.ignored")
    assert read() == [at_odds]
    w.tick = 8
    (over,) = read()
    assert over == at_odds._replace(closed="e_4", closed_season=8), "the Church has ordered nothing since season 4"
    orders(5, church, 8, "dispensation.ignored")
    again = read()
    assert again == [over, at_odds._replace(opened="e_5", opened_season=8, sides=at_odds.sides[::-1])], "an order nobody heeds is an order, and a new one after the end is a new quarrel"
    orders(6, ("p_npc_020", "off_king", "goal_crown_resist_altonia"), 9)
    assert read("empire_contended") == []
    orders(7, ("p_npc_011", "off_kommerkiarios", "goal_altonia_conquer_valoria"), 9)
    assert [t.sides for t in read("empire_contended")] == [("fac_altonia", "fac_valorsmark")]
