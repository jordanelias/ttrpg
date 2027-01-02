"""v19 WAR AND PEACE (Jordan, 2026-12-30: "yes, build war as a last resort"): a head goes to war for something they can name, after asking for it and being left a season without it, and, between
powers of the realm, after the King was asked too; and a peace between the two heads ends it for both. Every test folds real acts on the built realm, and none runs a season."""
from __future__ import annotations

from dataclasses import replace
from types import SimpleNamespace

import pytest

from ..boot.realm import build_realm, seed_grievance
from ..data.claims_seed import claim_of
from ..data.matrix import Step, WriteClass
from ..data.rosters import HEAD_SEAT, SEEN_PREDICATE
from ..data.verbs import VERB_TABLE
from ..decision import assemble, choose, options
from ..decision.sheet import development_space
from ..epistemic import Seen
from ..harness import chronicle as CH
from ..harness.act_render import Words
from ..harness.probes import apparatus_receipt
from ..loop.driver import SeasonDriver, mint_token
from ..loop.witness import forget
from ..data.days import WROTE
from ..queries import world_q as Q
from ..queries.person_q import held_longer, stands_for, thought_to_hold
from ..state.carriers import Act, Candidate, Claim, Event, Proposition, Question, Record, Tenure, Term, interior_of
from ._no_old_quarrels import no_old_quarrels  # noqa: F401
from ._before_walls import before_the_walls  # noqa: F401  (workplan v19 TOWN WALLS; its reason is in its module)
from .test_command_basis import _move
from .test_cp_t09_declare import _fold
from .test_cr91_claim_to_territory import CROWN, DUCHESS, DUCHY_SEAT, HAF, OTHER, TOWN, VAR, _seized
from .test_v19_decline import _answers
from .test_in10_record_operands import _content_claim, _formed, _hold_document

pytestmark = pytest.mark.usefixtures("no_old_quarrels")      # they lay down the harms they ask about

KING, DUKE = "p_npc_020", "p_npc_052"
SEATS = {CROWN: HEAD_SEAT["Valorsmark"], HAF: DUCHY_SEAT, VAR: HEAD_SEAT["Varfell"]}


def _declare(w, who, own, target, n=0):
    out = _fold(w, SeasonDriver(w), Act(f"a_{own}_{target}_{w.tick}_{n}", who, "declare", payload={"subject": target}, via=SEATS[own]))
    return [e.kind for e in out]


def _hates(w, who, whom):
    w.persons[who].stance = [*(w.persons[who].stance or []), (whom, -1.0, 6)]


def _harmed(w, who, whom, kind, when, touched=None, by=None):
    """`who` has heard that someone of `whom`'s house (`whom`) did `kind` to one of their own people."""
    mine = touched or next(x for x in sorted(w.persons) if x != who and Q.faction_holding(w, x) == Q.faction_holding(w, who))
    c = Claim(f"c_harm_{kind}_{when}_{len(w.persons[who].ledger)}", who, by or whom, kind, True, when, "told_by", 100, "own", touched=mine)
    w.persons[who].ledger.append(c)
    return c.id


def _wronged(w, who, whom):
    """A quarrel that has built up: small harms heard in two seasons, the first a year ago."""
    first = [_harmed(w, who, whom, "commitment.ended", w.tick + n) for n in range(2)][0]
    w.tick += Q.WAR_BUILD
    _tried(w, who, whom)
    return first


def _claimed(w, own, target):
    """`own` lays claim to the first town of `target`'s on their border, so that a quarrel between them is over that town (ED-FA-0144)."""
    town = Q._borders(w, own, target)[0]
    w.propositions[f"claim:{own}:{town}"] = Proposition(f"claim:{own}:{town}", Q.CLAIM_MOOD, own, "claims", town, w.tick)
    return town


def _tried(w, who, whom, *verbs, kind=0):
    """`who` has himself used each of `verbs` toward `whom`, to the effect its row's `kind`-th kind names (`world_q.means_tried`)."""
    for verb in verbs or ("petition", "motion"):
        n = len(w.log)
        w.acts.append(act := Act(f"a_soft{n}", who, verb, payload={"subject": whom, "to": whom}, day=1))
        w.log.append(Event(f"ev_soft{n}", kind or VERB_TABLE[verb].emits[0], [], [act.id], w.tick, day=1))
    w.discard_caches()


def _go_to_war(w, who, own, target):
    """The whole road, where no King stands apart: a quarrel, a demand, a season unmet, a last straw."""
    whom = Q.head(w, target)
    _wronged(w, who, whom)
    assert _declare(w, who, own, target, "ask") == ["demand.made"]
    w.tick += 1
    _harmed(w, who, whom, "tenure.revoked", w.tick)
    assert _declare(w, who, own, target) == ["war.declared"]


def _wars(w):
    return [p for p in w.propositions.values() if p.mood == Q.WAR_MOOD]


def test_nobody_goes_to_war_at_the_start_for_a_dislike_alone():
    """The Duke bears the Duchess a grudge from the start, and made serious it is still no reason. Harms to his people, over a year, are, and what he may do about them is ask. CONTROLS: one season's harms; a quarrel not a
    year old; harms done by another house; harms he has forgiven."""
    w = build_realm(0)
    for who, own in ((KING, CROWN), (DUKE, VAR), (DUCHESS, HAF)):
        assert Q.quarrels(w, w.persons[who]) == ((), (), ()), who
        assert not [c for q in Q.questions_for(w, w.persons[who]) for c in _formed(w, who, q) if c.verb == "declare"], who
    assert _declare(w, DUKE, VAR, HAF) == ["declare.refused"] and not _wars(w)
    duke = w.persons[DUKE]
    _hates(w, DUKE, DUCHESS)
    for n in range(Q.WAR_BUILD):
        _harmed(w, DUKE, DUCHESS, "bond.refused", w.tick + n)
    w.tick += Q.WAR_BUILD
    assert Q.quarrels(w, duke) == ((), (), ()) and Q.harms_between(w, duke, VAR, HAF) == (), "ill will alone, or friendship refused every season of a year"
    _harmed(w, DUKE, DUCHESS, "commitment.ended", w.tick), _harmed(w, DUKE, KING, "tenure.revoked", w.tick)
    w.tick += Q.WAR_BUILD - 1
    _harmed(w, DUKE, DUCHESS, "commitment.ended", w.tick), _harmed(w, DUKE, KING, "tenure.revoked", w.tick - Q.WAR_BUILD + 1)
    assert Q.quarrels(w, duke)[0] == (), "not a year old"
    w.tick += 1
    assert Q.quarrels(w, duke)[0] == (HAF,), "the King's harms all came in one season"
    kept = duke.stance
    duke.stance = [*kept, (DUCHESS, 0.0, 0.0, w.tick, 0.0, 99)]
    assert Q.quarrels(w, duke)[0] == (), "forgiven"
    duke.stance = kept
    assert Q.war_stage(w, w.persons[DUKE], VAR, HAF) == Q.WAR_ASK
    katepano, abroad = "p_npc_089", "fac_altonia"          # ED-FA-0113: nobody from outside the realm brings a war into it, and nobody in it declares one on them
    _hates(w, katepano, KING), _hates(w, KING, katepano)
    assert abroad in Q.declares_for(w, w.persons[katepano]) and Q.quarrels(w, w.persons[katepano])[0] == () and Q.war_stage(w, w.persons[KING], CROWN, abroad) is None


def test_a_war_comes_after_a_demand_and_the_king_and_a_season_of_neither_answering():
    w = build_realm(0)
    duke = w.persons[DUKE]
    _claimed(w, VAR, HAF)
    first = _wronged(w, DUKE, DUCHESS)
    assert _declare(w, DUKE, VAR, HAF) == ["demand.made"] and not _wars(w), "the first word is a demand, never a war"
    demand = Q.demand_standing(w, VAR, HAF)
    assert demand.value in w.rungs and _declare(w, DUKE, VAR, HAF, 1) == ["declare.refused"]
    asks = {(c.subject, c.operands.get("to")) for q in Q.questions_for(w, duke) for c in _formed(w, DUKE, q) if c.verb == "petition" and c.subject == demand.id}
    assert asks == {(demand.id, KING)}, "the demand is not laid before the King"
    given = {(c.subject, c.verb) for q in Q.questions_for(w, w.persons[DUCHESS]) for c in _formed(w, DUCHESS, q) if c.verb == "surrender"}
    assert given == {(demand.value, "surrender")}, "the Duchess is not asked for the town"
    w.tick += 1
    assert _declare(w, DUKE, VAR, HAF) == ["declare.refused"], "a war was declared and the King never asked"
    home = Q.place_of(w, DUKE)
    assert [e.kind for e in _fold(w, SeasonDriver(w), Act("a_plea", DUKE, "petition", payload={"subject": demand.id, "to": KING, "from": home}))] == ["petition.filed"]
    d = SeasonDriver(w)
    d.witness(mint_token(w, WriteClass.INTERIOR), w.log[-1:])
    plea = next(r for r, x in w.records.items() if x.kind == "petition" and x.subject_matter["terms"] == demand.id)
    assert plea in Q.pleas_held(w, w.persons[KING]) and any((i, "petition_held") == (plea, name) for q in Q.questions_for(w, w.persons[KING]) for i, name in q.occasions), "the King is not prompted"
    assert any(c.verb == "evade / defy" and c.subject == plea for q in Q.questions_for(w, w.persons[KING]) for c in _formed(w, KING, q)), "the King cannot say no"
    assert _declare(w, DUKE, VAR, HAF, 1) == ["declare.refused"], "the King was given no season to answer"
    w.tick += 1
    _harmed(w, DUKE, DUCHESS, "commitment.ended", w.tick)
    assert _declare(w, DUKE, VAR, HAF, 2) == ["declare.refused"] and Q.quarrels(w, duke)[0] == (), "a slight tipped it, or the refusals did"
    straw = _harmed(w, DUKE, DUCHESS, "tenure.revoked", w.tick)
    w.tick += 2
    assert _declare(w, DUKE, VAR, HAF, 3) == ["declare.refused"], "a straw two seasons old still tipped it"
    w.tick -= 2
    assert {t for q in Q.questions_for(w, duke) for t in q.straws if t[0] == HAF} == {(HAF, straw, first)}, "the telling has no straw to name"
    assert _declare(w, DUKE, VAR, HAF) == ["war.declared"]
    (war,) = _wars(w)
    assert (war.subject, war.value, war.scope) == (VAR, HAF, demand.value) and Q.at_war(w, VAR, HAF)
    assert Q.war_fields(w, duke) == (demand.value,), "a war for one town marched on others"
    d.witness(mint_token(w, WriteClass.INTERIOR), w.log[-1:])
    others = [t for t in sorted(w.rungs) if t != demand.value and w.rungs[t].kind == "settlement" and Q.holder_faction_of(w, t) == HAF]
    for t in (demand.value, *others):
        duke.ledger.append(Claim(f"c_told_{t}", DUKE, t, "seen", True, w.tick, "firsthand", 100, "own"))
    assert others and set(Q.field_occasions(w, duke)) == {demand.value}, "the side that declared may march on whatever town it has heard of"
    # ED-SE-0128: and a march says in what quarrel it is made, whichever side makes it
    words = Words(w, CH.telling(), {})
    said = lambda who, seat, town: words.act(Act("a_march", who, "march", payload={"subject": town}, via=seat), "march.declared")
    assert Q.march_quarrel(w, Act("a_march", DUKE, "march", payload={"subject": demand.value}, via=SEATS[VAR])) == (HAF, demand.value, demand.predicate, True)
    assert said(DUKE, SEATS[VAR], demand.value).endswith(", " + CH.telling().quarrels[demand.predicate].format(whom=words.name(HAF), what=words.name(demand.value)))
    theirs = next(t for t in sorted(w.rungs) if w.rungs[t].kind == "settlement" and Q.holder_faction_of(w, t) == VAR)
    assert said(DUCHESS, DUCHY_SEAT, theirs).endswith(f"in the war {words.name(VAR)} had declared on them over {words.name(demand.value)}")
    assert Q.march_quarrel(w, Act("a_march", DUKE, "march", payload={"subject": theirs}, via=SEATS[VAR])) is None, "a march on a town of their own is in no quarrel"


def test_a_demand_refused_goes_on_pressing_both_houses_and_waiting_wins_no_town(monkeypatch):
    """The Duke has asked the Duchess for a town and had no answer. Each season it stands it adds to what either could already do about the other, a word or a case first and a post taken back only later; raising men is one
    of them. It adds nothing to giving the town up until the Duke's house has done hers some harm since. CONTROLS: the season it is made; a third house's people; forgiven; at war."""
    w = build_realm(0)
    duke, duchess = w.persons[DUKE], w.persons[DUCHESS]
    _wronged(w, DUKE, DUCHESS)
    seat = next(t.object for t in w.seat_holds(KING) if t.object in w.offices)
    about = {(DUCHESS, "Complaint"), (DUCHESS, "Accusable"), (DUKE, "Accusable"), (KING, "Accusable"), (seat, "Office")}
    assert Q.presses(w, duke, about) == (), "nothing has been asked"
    assert _declare(w, DUKE, VAR, HAF) == ["demand.made"]
    asked = Q.demand_standing(w, VAR, HAF)
    assert Q.presses(w, duke, about) == (), "pressed in the season it was asked"
    w.tick += 1
    assert Q.presses(w, duke, about) == (("open_case", DUCHESS, 1.0), ("petition", DUCHESS, 1.0)) and Q.presses(w, duchess, about) == (("open_case", DUKE, 1.0),)
    w.tick += 2
    assert dict((v, s) for v, _x, s in Q.presses(w, duke, about)) == {"open_case": 3.0, "petition": 3.0}, "it did not grow"
    assert Q._harm_of("revoke") == 2 > Q._harm_of("motion") > Q._harm_of("open_case") == 0.0
    q = Question("q:x", "need", (DUCHESS,), DUCHESS, demand_adds=(("open_case", DUCHESS, 3.0),))
    case = Candidate("open_case", DUCHESS, {"subject": DUCHESS})
    assert choose.occasion_of(duke, case, q, w.fixtures) == (DUCHESS, "demand_refused", 3.0) and choose.occasion_of(duke, case, replace(q, demand_adds=()), w.fixtures) is None
    assert choose.occasion_of(duke, case, replace(q, occasions=((DUCHESS, "war_means"),)), w.fixtures) == (DUCHESS, "war_means", w.fixtures.get("occasion_steps") + 3.0), "it did not add to another reason"
    post = next(o for o in sorted(w.offices) if (h := Q.hold_force(w, o)) is not None and h.subject != DUKE and any(Q.may_dismiss(w, DUKE, t.object, w.offices[o]) for t in w.seat_holds(DUKE)))
    sits, army = Q.hold_force(w, post), next(r for r, x in w.records.items() if x.kind == "army" and x.subject_matter["faction"] == VAR)
    hers = next(x for x in sorted(w.persons) if x != DUCHESS and not w.persons[x].is_cohort and Q.faction_holding(w, x) == HAF)
    more = {*about, (post, "Office"), (army, "Record.army")}
    assert "revoke" not in {v for v, _x, _s in Q.presses(w, duke, more)}, "his own man's post"
    sits.until = w.tick
    w.add_tenure(Tenure("t_hers", hers, post, "hold", since=w.tick))
    assert {("revoke", post, 1.0), ("recruit", army, 3.0)} <= set(Q.presses(w, duke, more)), "a post taken back weighs less by the harm it does"
    asks = Q.questions_for(w, duke)
    assert asks and all(("recruit", army, 3.0) in x.demand_adds for x in asks), "no question of his carries it"
    w.tick += 9
    assert {s for _v, _x, s in Q.presses(w, duke, about)} == {w.fixtures.get("occasion_steps")}, "it grew past what an occasion is worth"
    w.tick -= 9
    w.records["rec_no_court"] = Record("rec_no_court", TOWN, "case", subject_matter={"terms": DUCHESS, "accuser": DUKE, "charge": None, "arrangement": None, "unheard": "no court"})
    assert dict((v, s) for v, _x, s in Q.presses(w, duke, about)) == {"petition": 3.0}, "pressed to a case he has been told no court will hear"
    with monkeypatch.context() as tipped:      # and to the war itself, once it is open and for the one who asked alone
        tipped.setattr(Q, "war_stage", lambda w, p, own, target: Q.WAR_OPEN if {own, target} == {VAR, HAF} else None)
        assert ("declare", HAF, 3.0) in Q.presses(w, duke, about) and "declare" not in {v for v, _x, _s in Q.presses(w, duchess, about)}
        q = next(q for q in Q.questions_for(w, duke) if (HAF, "war_aim") in q.occasions)
        assert choose.occasion_of(duke, next(c for c in _formed(w, DUKE, q) if c.verb == "declare" and c.subject == HAF), q, w.fixtures) == (HAF, "war_aim", w.fixtures.get("occasion_steps") + 3.0), "it never reached the choice"
    assert "declare" not in {v for v, _x, _s in Q.presses(w, duke, about)}, "pressed to a war that is not open"
    straw = _harmed(w, DUCHESS, DUKE, "tenure.revoked", w.tick)
    _harmed(w, DUCHESS, DUKE, "arrest.made", w.tick)      # told again, or another that season: the worst of it counts
    assert ("surrender", asked.value, 2) in Q.presses(w, duchess, about) and straw, "pressed on, she has no more reason to yield"
    with monkeypatch.context() as war:
        war.setattr(Q, "at_war", lambda *_: True)
        assert Q.presses(w, duke, about) == ()
    duke.stance = [*duke.stance, (DUCHESS, 0.0, 0.0, w.tick, 0.0, 99)]
    assert Q.presses(w, duke, about) == () == Q.presses(w, duchess, about), "forgiven, and still pressed"


@pytest.mark.usefixtures("before_the_walls")
def test_a_town_taken_by_force_is_no_war_by_itself(monkeypatch):
    """ED-FA-0127: the Crown has taken two Hafenmark towns. That begins a quarrel and opens no war. Once the harms have built up over a year the Duchess may ask for a town back, and what tips it is a fresh one."""
    w = _seized()
    assert _declare(w, DUCHESS, HAF, CROWN) == ["declare.refused"] and Q.quarrels(w, w.persons[DUCHESS])[0] == ()
    _go_to_war(w, DUCHESS, HAF, CROWN)
    war, town = _wars(w)[0], next(r for r in sorted(w.rungs) if Q.holder_faction_of(w, r) == CROWN and w.rungs[r].kind == "settlement")
    told = CH.Words(w, CH.telling(), {})
    march = Act("a_march", DUCHESS, "march", payload={"subject": town}, via=SEATS[HAF])
    assert told.quarrel(march, w.tick) == f" with {told.name(CROWN)}, over {told.name(war.scope)}" and told.quarrel(march, war.when - 1) == "", "an army's reason does not say whose quarrel it is"
    w.propositions["war:other"] = replace(war, id="war:other", subject=VAR, value=HAF, scope=None)      # a newer war of hers with another house is not what this march was for
    assert told.quarrel(march, w.tick) == f" with {told.name(CROWN)}, over {told.name(war.scope)}" and Q.war_told(w, VAR, town, w.tick) is war, "another war was named, or an ally's march told as their own"
    del w.propositions["war:other"]
    (war,) = _wars(w)
    with monkeypatch.context() as m:
        m.setattr(Q, "_taken_from", lambda w_, o, t: "set_s_001")
        assert Q.war_ground(w, w.persons[DUCHESS], HAF, CROWN)[0] == Q.demand_standing(w, HAF, CROWN).value, "a war for a town that was never asked for"
    assert war.scope in (TOWN, OTHER) and Q.war_fields(w, w.persons[DUCHESS]) == (war.scope,) and Q.demand_standing(w, HAF, CROWN).predicate == "taken"
    _peace(w, war.id, DUCHESS, KING, HAF)
    assert not Q.at_war(w, HAF, CROWN)
    assert Q.war_stage(w, w.persons[DUCHESS], HAF, CROWN) is None, "after a peace the quarrel begins again"


def _peace(w, war, maker, to, own, form="peace"):
    """`maker` draws up a peace for `to`, who holds it and accepts. Returns the kinds of the offer and of the answer."""
    d = SeasonDriver(w)
    offered = [e.kind for e in _fold(w, d, Act(f"a_peace_{to}", maker, "covenant", payload={"subject": war, "to": to, "form": form}, via=SEATS[own]))]
    if offered != ["covenant.offered"]:
        return offered, None
    paper = f"rec:a_peace_{to}"
    Q.hold_force(w, paper).until = w.tick          # handed over
    w.add_tenure(Tenure(f"t_paper_{w.tick}", to, paper, "hold", since=w.tick))
    return offered, [e.kind for e in _fold(w, d, Act("a_accept", to, "commit", payload={"subject": war}))]


@pytest.mark.usefixtures("before_the_walls")
def test_either_heads_peace_ends_the_war_for_both_and_nobody_elses_does():
    """The King never pledged himself to the war declared on him. Whoever offers, the other's acceptance ends it. CONTROLS: a peace to a head's own officer, or to one who heads nothing."""
    for maker, to, own in ((DUCHESS, KING, HAF), (KING, DUCHESS, CROWN)):
        w = _seized()
        _go_to_war(w, DUCHESS, HAF, CROWN)
        (war,) = _wars(w)
        assert [t.kind for t in Q.troubles(w) if t.kind == "civil_war" and t.closed is None] == ["civil_war"]
        assert _peace(w, war.id, maker, "p_npc_033", own)[0] == ["covenant.refused"] and Q.at_war(w, HAF, CROWN)
        assert _peace(w, war.id, maker, to, own) == (["covenant.offered"], ["peace.accepted"]), maker
        assert not Q.at_war(w, HAF, CROWN) and not [t for t in Q.troubles(w) if t.kind == "civil_war" and t.closed is None], maker


def test_a_town_demanded_may_be_given_up_and_then_there_is_nothing_to_fight_over():
    w = build_realm(0)
    _claimed(w, VAR, HAF), _wronged(w, DUKE, DUCHESS)
    _declare(w, DUKE, VAR, HAF)
    town = Q.demand_standing(w, VAR, HAF).value
    assert [e.kind for e in _fold(w, SeasonDriver(w), Act("a_other", DUCHESS, "surrender", payload={"subject": next(r for r in Q._borders(w, VAR, HAF) if r != town)}, via=DUCHY_SEAT))] == ["surrender.refused"], "control: a town nobody asked for"
    assert [e.kind for e in _fold(w, SeasonDriver(w), Act("a_give", DUCHESS, "surrender", payload={"subject": town}, via=DUCHY_SEAT))] == ["place.surrendered"]
    assert Q.holder_faction_of(w, town) == VAR and Q.demand_standing(w, VAR, HAF) is None


def test_a_march_on_the_others_town_breaks_the_peace_for_whoever_saw_it():
    """The King and the Duchess are at peace. CONTROLS: a march on his own town breaks nothing; nor does one made before the yes, nor one in a later war between them."""
    for town, broken, after, again in (("set_s_016", (KING,), 1, False), ("set_s_012", (), 1, False), ("set_s_016", (), 0, False), ("set_s_016", (), 1, True)):
        w = build_realm(0)
        w.propositions["prop:war"] = Proposition("prop:war", Q.WAR_MOOD, HAF, "", CROWN, w.tick)
        w.acts.append(Act("a_paper", DUCHESS, "covenant", payload={"subject": "prop:war", "to": KING, "form": "peace"}, via=DUCHY_SEAT))
        said = {"terms": "prop:war", "to": [KING], "at": None, "force": None, "form": "peace"}
        _hold_document(w, w.persons[DUCHESS], "dispensation", said, rec_id="rec_paper")
        w.records["rec_paper"].stages = [(w.tick, "accepted", "prop:war", "a_yes")]
        w.log.append(Event("ev_paper", "covenant.offered", [apparatus_receipt(w, "rec_paper", "set", "Act", "exists")], ["a_paper"], w.tick))
        me = w.persons[DUCHESS]
        w.tick += after
        if again:
            w.propositions["prop:again"] = Proposition("prop:again", Q.WAR_MOOD, CROWN, "", HAF, w.tick)
        me.ledger += [Claim("c_march", DUCHESS, KING, "march.declared", True, w.tick, "firsthand", 100, "own", 0),
                      Claim("c_march_seen", DUCHESS, town, SEEN_PREDICATE, Seen(stratum="contested_physical", marks=(), who=KING), w.tick, "firsthand", 100, "own", 0)]
        assert Q.holder_faction_of(w, town) == (CROWN if town == "set_s_012" else HAF), town
        assert Q.breaches(w, me) == broken, (town, after, again)


def test_a_demand_may_be_refused_in_writing_and_the_waiting_is_over(monkeypatch):
    """ED-FA-0187. Whoever heads the house asked may say no, once, by the act that turns down a paper: a written piece that goes back to whoever asked. The demand stands and may still be met; heard, the no ends the season of waiting, so a grave harm
    of that same season tips it; of itself it is no harm. CONTROLS: nobody else may refuse it, nor answer it as an order; unrefused, the same harm tips nothing."""
    w = build_realm(0)
    duke, duchess = w.persons[DUKE], w.persons[DUCHESS]
    _claimed(w, VAR, HAF), _wronged(w, DUKE, DUCHESS)
    assert _declare(w, DUKE, VAR, HAF) == ["demand.made"]
    demand = Q.demand_standing(w, VAR, HAF)
    duchess.ledger.append(Claim("c_asked", DUCHESS, demand.id, "demand.made", True, w.tick, "told_by", 100, "own"))
    answers = lambda who: [c for q in Q.questions_for(w, who) for c in _formed(w, who.id, q) if c.subject == demand.id and c.verb in ("evade / defy", "comply", "construe", "destroy_record", "give")]
    (no,) = answers(duchess)
    assert no.verb == "evade / defy" and answers(duke) == [] == answers(w.persons[KING])
    with monkeypatch.context() as m:
        m.setattr(Q, "at_war", lambda *_: True)
        assert Q.demands_to_answer(w, duchess) == (), "what is already being fought over is past refusing"
    act = Act("a_no", DUCHESS, "evade / defy", payload={"subject": demand.id})
    how = Q.reach_query(w, duchess, {})(act.verb, act.payload, None)
    assert (how.form, how.days, how.other) == (WROTE, 0, DUKE)
    assert [e.kind for e in _fold(w, SeasonDriver(w), Act("a_kings_no", KING, "evade / defy", payload={"subject": demand.id}))] != ["terms.declined"]
    straw = lambda: Q.last_straw(w, duke, Q.harms_between(w, duke, VAR, HAF), demand)
    _harmed(w, DUKE, DUCHESS, "plot.laid", w.tick, DUKE)      # a grave wrong, heard in the demand's own season and before the no
    assert straw() is None, "control: he has heard no no"
    harms = Q.harms_between(w, duke, VAR, HAF)
    (said,) = _answers(w, SeasonDriver(w), replace(act, form=WROTE, day=5))
    assert said.kind == "terms.declined" and (heard := Q.heard_refused(duke, demand.id)) is not None, "whoever asked was not told"
    w.discard_caches()
    assert answers(duchess) == [] and Q.demand_standing(w, VAR, HAF) is demand, "said once, and the demand may still be met"
    assert Q.harms_between(w, duke, VAR, HAF) == harms and straw() is None, "a no is no harm, and what he held against her before it is no straw"
    _harmed(w, DUKE, DUCHESS, "plot.laid", w.tick, DUKE)
    duke.ledger[-1] = replace(duke.ledger[-1], lap=heard[1] + 1)
    w.discard_caches()
    assert straw() is not None and straw()[0] == duke.ledger[-1].id, "a wrong heard after the no, in the same season"


def test_a_demand_is_settled_by_the_two_heads_or_let_drop():
    """The Duke has asked the Duchess for a town. Either may offer the other a settlement of it; the other's yes ends it as a peace ends a war, whatever becomes of their word after, and the wrongs before it build no
    quarrel. Whoever asked may also let it drop, settlement offered or not, which ends nothing the Duchess holds against his house. Settling costs the Duke what he asked for, less the longer it has stood, and the Duchess nothing. CONTROLS: nobody but the two heads can; no other form is offered on it."""
    w = build_realm(0)
    duke, duchess = w.persons[DUKE], w.persons[DUCHESS]
    _claimed(w, VAR, HAF), _wronged(w, DUKE, DUCHESS)
    assert _declare(w, DUKE, VAR, HAF) == ["demand.made"]
    demand = Q.demand_standing(w, VAR, HAF).id

    def offers(who):
        return {(c.operands["form"], c.operands["to"]) for q in Q.questions_for(w, who) for c in _formed(w, who.id, q) if c.verb == "covenant" and c.subject == demand}

    def cost(who):
        q = next(q for q in Q.questions_for(w, who) if (demand, "unsettled") in q.occasions)
        return choose.settling_term(Candidate("commit", demand, {"subject": demand}), w.fixtures, q)
    assert offers(duke) == {("settlement", DUCHESS)} and offers(duchess) == {("settlement", DUKE)}
    w.propositions["demand:now"] = Proposition("demand:now", Q.DEMAND_MOOD, VAR, "redress", next(r for r in sorted(w.rungs) if Q.holder_faction_of(w, r) == HAF), w.tick, HAF)
    assert Q.demand_standing(w, VAR, HAF).id == "demand:now", "one being made, whose Event is not yet written, is read as it stands"
    del w.propositions["demand:now"]
    dear = cost(duke)
    w.tick += 2
    assert dear < cost(duke) < 0.0 == cost(duchess)

    def settle(maker, to, n):
        return [e.kind for e in _fold(w, SeasonDriver(w), Act(f"a_settle{n}", maker, "covenant", payload={"subject": demand, "to": to, "form": "settlement"}, via={DUCHESS: DUCHY_SEAT, KING: SEATS[CROWN]}[maker]))]
    assert "covenant.offered" not in settle(KING, DUKE, 0) and "covenant.offered" not in settle(DUCHESS, KING, 1)
    assert settle(DUCHESS, DUKE, 2) == ["covenant.offered"] and Q.demand_standing(w, VAR, HAF) is not None, "an offer alone settled it"
    paper = next(r for r, x in w.records.items() if x.kind == "dispensation" and x.subject_matter.get("form") == "settlement")
    w.add_tenure(Tenure("t_paper", DUKE, paper, "hold", w.tick))
    assert "commitment.made" in [e.kind for e in _fold(w, SeasonDriver(w), Act("a_yes", DUKE, "commit", payload={"subject": demand, "to": demand}))]
    assert Q.demand_standing(w, VAR, HAF) is None and Q.war_stage(w, duke, VAR, HAF) is None and Q.harms_between(w, duke, VAR, HAF) == () and Q.unsettled(w, duke) == ()
    assert offers(duke) == offers(duchess) == set(), "settled, and something else is offered over it"
    _fold(w, SeasonDriver(w), Act("a_unsay", DUKE, "release", payload={"subject": demand}))
    assert "peace.accepted" not in [e.kind for e in _fold(w, SeasonDriver(w), Act("a_again", DUKE, "commit", payload={"subject": demand, "to": demand}))], "settled twice"
    _fold(w, SeasonDriver(w), Act("a_back", DUCHESS, "release", payload={"subject": demand}))
    w.discard_caches()
    assert Q.demand_standing(w, VAR, HAF) is None and Q.harms_between(w, duke, VAR, HAF) == (), "her word broken is a wrong of its own, and no demand again"

    w = build_realm(0)
    duke, duchess = w.persons[DUKE], w.persons[DUCHESS]
    _wronged(w, DUCHESS, DUKE), _declare(w, DUCHESS, HAF, VAR), _wronged(w, DUKE, DUCHESS)
    assert _declare(w, DUKE, VAR, HAF) == ["demand.made"]
    demand, hers = Q.demand_standing(w, VAR, HAF).id, Q.demand_standing(w, HAF, VAR)
    _fold(w, SeasonDriver(w), Act("a_offer", DUKE, "covenant", payload={"subject": demand, "to": DUCHESS, "form": "settlement"}, via=SEATS[VAR]))
    _fold(w, SeasonDriver(w), Act("a_drop", DUKE, "release", payload={"subject": demand}))
    assert Q.demand_standing(w, VAR, HAF) is None and Q.war_stage(w, duke, VAR, HAF) is None, "let drop, and it still stands"
    assert hers is not None and Q.demand_standing(w, HAF, VAR) == hers and Q.harms_between(w, duchess, HAF, VAR), "he dropped his own demand, and hers went with it"


def test_a_war_whose_aim_is_had_marches_nowhere_and_asks_for_its_end():
    w = build_realm(0)
    duke = w.persons[DUKE]
    _claimed(w, VAR, HAF), _wronged(w, DUKE, DUCHESS)
    _declare(w, DUKE, VAR, HAF)
    demand = Q.demand_standing(w, VAR, HAF)
    _fold(w, SeasonDriver(w), Act("a_plea", DUKE, "petition", payload={"subject": demand.id, "to": KING, "from": Q.place_of(w, DUKE)}))
    w.tick += 1
    _harmed(w, DUKE, DUCHESS, "tenure.revoked", w.tick)
    assert _declare(w, DUKE, VAR, HAF) == ["war.declared"]
    (war,) = _wars(w)
    assert Q.quarrels(w, duke)[2] == () and Q.war_fields(w, duke) == (demand.value,), "control: the town is still to be had"
    w.tick += Q.WAR_WEARY
    assert Q.quarrels(w, duke)[2] == (war.id,), "a war two seasons old gives its heads no cause to seek terms"
    w.tick -= Q.WAR_WEARY
    w.add_tenure(Tenure("t_won", DUKE, demand.value, "hold", since=w.tick))
    assert Q.holder_faction_of(w, demand.value) == VAR
    assert Q.war_fields(w, duke) == () and Q.quarrels(w, duke)[2] == (war.id,) == Q.quarrels(w, w.persons[DUCHESS])[2]


@pytest.mark.usefixtures("before_the_walls")
def test_taking_the_declarer_does_not_end_the_war():
    """The Duchess declared, and is taken. The war stands, both sides now have reason to end it, and she may still accept a peace for her house."""
    w = _seized()
    _go_to_war(w, DUCHESS, HAF, CROWN)
    (war,) = _wars(w)
    assert not Q.quarrels(w, w.persons[KING])[2], "control: nothing asks for an end yet"
    w.add_tenure(Tenure("t_taken", DUCHESS, SEATS[VAR], "detain", since=w.tick))
    assert Q.at_war(w, HAF, CROWN), "the war ended the day she was captured"
    assert Q.quarrels(w, w.persons[KING])[2] == (war.id,)
    assert _peace(w, war.id, KING, DUCHESS, CROWN) == (["covenant.offered"], ["peace.accepted"]) and not Q.at_war(w, HAF, CROWN)


@pytest.mark.usefixtures("before_the_walls")
def test_a_peace_calls_the_army_home_and_staying_a_season_breaks_it():
    """The Crown's soldiers took a Hafenmark town that has since been given back to it. At the peace their commander has reason to lead them home; a season on, still there, the peace is broken."""
    w = _seized()
    marshal = w.persons["p_npc_033"]
    w.add_tenure(Tenure("t_back", DUCHESS, OTHER, "hold", since=w.tick))
    for t in w.tenures:
        if t.kind == "hold" and t.object == OTHER and t.live and t.id != "t_back":
            t.until = w.tick
    assert Q.holder_faction_of(w, OTHER) == HAF and Q.occupies(w, OTHER, CROWN), "premise: Crown soldiers stand in her town"
    _go_to_war(w, DUCHESS, HAF, CROWN)
    (war,) = _wars(w)
    assert Q.homeward(w, marshal) == (), "control: at war, nothing calls them home"
    assert _peace(w, war.id, DUCHESS, KING, HAF)[1] == ["peace.accepted"]
    paper = Q._peaces(w)[war.id][1]
    assert Q.homeward(w, marshal) == (), "no word of the peace has reached him"
    marshal.ledger.append(Claim("c_heard", marshal.id, paper, Q.PEACE_ACCEPTED_KIND, True, w.tick, "told_by", 100, "own"))
    (home,) = Q.homeward(w, marshal)
    assert Q.holder_faction_of(w, home) == CROWN
    assert any(c.verb == "march" and c.subject == home for q in Q.questions_for(w, marshal) for c in _formed(w, marshal.id, q)), "he is offered no road home"
    said = _content_claim("c_paper", DUCHESS, paper, "dispensation", w.records[paper].subject_matter)
    w.persons[DUCHESS].ledger.append(said)
    assert Q.breaches(w, w.persons[DUCHESS]) == (), "the day of the peace is no breach"
    w.tick += 1
    assert Q.breaches(w, w.persons[DUCHESS]) == (KING,)


@pytest.mark.usefixtures("before_the_walls")
def test_a_head_does_not_forget_a_war_until_its_peace_and_offers_nothing_else():
    """The King heard war declared on him; then a flood of small news fills his memory. He still knows the war and who leads the other side, and what he may draw up about it is a peace, to her.
    Once its peace is known to him the war is forgotten like any old news, and so is a leader who has been followed by another."""
    w = _seized()
    king = w.persons[KING]
    d = SeasonDriver(w)
    _go_to_war(w, DUCHESS, HAF, CROWN)
    (war,) = _wars(w)
    d.witness(mint_token(w, WriteClass.INTERIOR), w.log[-1:])
    assert any(c.subject == war.id and c.predicate == "war.declared" for c in king.ledger), "premise: he heard it"
    w.tick += Q.WAR_WEARY
    news = [Claim(f"c_{n}", KING, f"nobody_{n}", "news.told", True, w.tick, "told_by", 100, "own") for n in range(300)]
    king.ledger.extend(news)
    forget(w, mint_token(w, WriteClass.INTERIOR), king, 300, frozenset())
    assert len(king.ledger) == 300 and sum(c in king.ledger for c in news) < 300, "premise: his memory is full and something had to go"
    made = {(c.operands["form"], c.operands["to"]) for q in Q.questions_for(w, king) for c in _formed(w, KING, q) if c.verb == "covenant" and c.subject == war.id}
    assert made == {("peace_letter", DUCHESS)}, "by letter, since she is not there; to the head of the other side, and to no other leader"
    said = {"terms": war.id, "to": [DUCHESS], "at": None, "force": None, "form": "peace_letter"}
    me = lambda: interior_of(king, w.tick, w.fixtures.claim_decay())      # as the season hands him to his own decision: he knows what season it is
    offers = lambda: [c for q in Q.questions_for(w, king) for c in options.opening_set(me(), assemble(me(), q, 12), q, w.fixtures) if c.verb == "covenant" and c.subject == war.id]
    assert offers(), "control: he has written nothing yet"
    king.ledger.append(replace(_content_claim("c_mine", KING, "rec:mine", "dispensation", said), when=w.tick, doer=KING))
    assert not offers(), "the same peace written to her twice in one season"
    king.ledger[-1] = replace(king.ledger[-1], when=w.tick - 1)
    assert offers(), "a season on, he may write again"
    rank = lambda pred, subj: {held_longer(king, frozenset(), w.tick, Q.wars_heard_over(w, king))(c) for c in king.ledger if c.predicate == pred and c.subject == subj}
    assert rank("war.declared", war.id) == {2} and rank("tenure.opened", DUCHY_SEAT) == {2}
    assert _peace(w, war.id, DUCHESS, KING, HAF)[1] == ["peace.accepted"]
    king.ledger.append(Claim("c_peace", KING, Q._peaces(w)[war.id][1], Q.PEACE_ACCEPTED_KIND, True, w.tick, "told_by", 100, "own"))
    heir = "p_npc_051"
    king.ledger.extend(Claim(f"c_heir_{x}", KING, x, "tenure.opened", True, w.tick, "told_by", 100, "own", 3) for x in (DUCHY_SEAT, heir))
    assert 2 not in rank("war.declared", war.id) and thought_to_hold(king, DUCHY_SEAT) == heir
    assert rank("tenure.opened", heir) == {2} and 2 not in rank("tenure.opened", DUCHESS)


@pytest.mark.usefixtures("before_the_walls")
def test_whoever_comes_to_head_both_sides_is_at_war_with_neither():
    w = _seized()
    _go_to_war(w, DUCHESS, HAF, CROWN)
    assert Q.at_war(w, HAF, CROWN)
    for t in w.tenures:
        if t.kind == "hold" and t.object == SEATS[CROWN] and t.live:
            t.until = w.tick
    w.add_tenure(Tenure("t_crown", DUCHESS, SEATS[CROWN], "hold", since=w.tick))
    assert Q.head(w, CROWN) == DUCHESS == Q.head(w, HAF)
    assert not Q.at_war(w, HAF, CROWN) and Q.quarrels(w, w.persons[DUCHESS]) == ((), (), ())


def test_what_a_head_demands_is_read_off_the_wrong():
    """ED-FA-0144. The thing itself: a captive let go; a place taken or claimed; whoever did a grave wrong; else the wrong made good to whoever it was done to. Never a town for being near, or its people leaning to the one who asks. Each is met by its own answer, as the one
    who asked has heard it, and then the next wrong is asked over. CONTROLS: talk asks for nothing; an arrest is no answer to a wrong, nor the loss of a post to a killing; a gift from before the wrong, or to somebody else, makes nothing good."""
    w = build_realm(0)
    duke, now = w.persons[DUKE], w.tick + 3
    ground = lambda: Q.war_ground(w, duke, VAR, HAF)
    mine = next(x for x in sorted(w.persons) if x != DUKE and Q.faction_holding(w, x) == VAR and not w.persons[x].is_cohort)
    town = next(r for r in sorted(w.rungs) if w.rungs[r].kind == "settlement" and Q.holder_faction_of(w, r) == VAR)
    doer = next(x for x in sorted(w.persons) if x != DUCHESS and Q.faction_holding(w, x) == HAF and w.seat_holds(x))
    heard = lambda subject, kind, when, touched=None: duke.ledger.append(Claim(f"c_{kind}_{when}_{len(duke.ledger)}", DUKE, subject, kind, True, when, "told_by", 100, "own", touched=touched))
    assert ground() is None, "no wrong, and a town wanted all the same"
    _harmed(w, DUKE, DUCHESS, "lie.called", now, mine)
    assert ground() is None, "talk asks for nothing"
    heard(DUCHESS, "transfer.made", now - 1, town)
    _harmed(w, DUKE, DUCHESS, "requisition.taken", now, town)
    assert ground() == (town, "redress:requisition.taken")
    heard(DUCHESS, "transfer.made", now + 1, mine)
    assert ground() == (town, "redress:requisition.taken"), "goods to somebody else"
    heard(doer, "transfer.made", now + 2, town)
    assert ground() is None, "made good by anybody of her house"
    _harmed(w, DUKE, DUCHESS, "tenure.revoked", now + 3, mine)
    assert ground() == (mine, "redress:tenure.revoked")
    _harmed(w, DUKE, DUCHESS, "plot.laid", now + 3, mine, by=doer)
    assert ground() == (mine, "redress:tenure.revoked"), "the graver of the two"
    heard(DUCHESS, "tenure.opened", now + 4, mine)
    assert ground() == (doer, "wrong")
    heard(doer, "arrest.made", now + 4)
    assert ground() == (doer, "wrong"), "a day in a cell is no answer"
    heard(doer, "matter.determined", now + 5)
    assert ground() is None
    w.propositions["claim:x"] = Proposition("claim:x", Q.CLAIM_MOOD, VAR, "claims", (claimed := Q._borders(w, VAR, HAF)[0]), w.tick)
    assert ground() == (claimed, "claim")
    _harmed(w, DUKE, DUCHESS, "arrest.made", now + 6, mine)
    heard(mine, "arrest.made", now + 6)
    assert ground() == (mine, "held"), "one of theirs in a cell comes before any town"
    heard(mine, "detention.ended", now + 7)
    assert ground() == (claimed, "claim")
    assert Q.DEMAND_REASONS[0] == "held" and set(CH.telling()["demands"] if isinstance(CH.telling(), dict) else CH.telling().demands) >= set(Q.DEMAND_REASONS)


def test_a_demand_to_make_good_is_put_to_the_other_head_and_told():
    """ED-FA-0144. The Duchess is offered sending goods to the town that was wronged, which is the Duke's and not hers; the chronicle says what was asked; what he would give up by settling it is small beside a town. Sent, the demand is met; and a war for it refused marches on her
    nearest town, and ends when it is made good."""
    w = build_realm(0)
    duke = w.persons[DUKE]
    town = next(r for r in sorted(w.rungs) if w.rungs[r].kind == "settlement" and Q.holder_faction_of(w, r) == VAR)
    _harmed(w, DUKE, DUCHESS, "requisition.taken", w.tick, town), _harmed(w, DUKE, DUCHESS, "requisition.taken", w.tick + 1, town)
    w.tick += Q.WAR_BUILD
    _tried(w, DUKE, DUCHESS)
    act = Act("a_ask", DUKE, "declare", payload={"subject": HAF}, via=SEATS[VAR])
    assert [e.kind for e in _fold(w, SeasonDriver(w), act)] == ["demand.made"]
    demand = Q.demand_standing(w, VAR, HAF)
    assert (demand.value, demand.predicate) == (town, "redress:requisition.taken")
    said = CH.Words(w, CH.telling(), {DUKE: "Ada"}).act(act, "demand.made")
    assert said.startswith("Ada demanded that ") and "make good what was taken from" in said, said
    w.discard_caches()
    assert (town, "redress_owed") in {o for q in Q.questions_for(w, w.persons[DUCHESS]) for o in q.occasions} and not Q.demands_on(w, w.persons[DUCHESS])
    assert Q.ASKED_WORTH["redress"] < Q.ASKED_WORTH["claim"]
    assert Q.war_scope(w, VAR, HAF, town) in Q._borders(w, VAR, HAF), "the war marches on his own town"
    war = Proposition("prop:w", Q.WAR_MOOD, VAR, "", HAF, w.tick, Q.war_scope(w, VAR, HAF, town))
    assert not Q._demand_behind_met(w, war)
    home, duchess = w.offices[DUCHY_SEAT].rung, w.persons[DUCHESS]
    w.rungs[home].stores = {**(w.rungs[home].stores or {}), "grain": 400}
    duchess.ledger.append(Claim("c_store", DUCHESS, home, "stores:grain", 400, w.tick, "firsthand", 100, "own"))
    w.discard_caches()
    sends = [c for q in Q.questions_for(w, duchess) for c in _formed(w, DUCHESS, q) if c.verb == "transfer" and c.operands.get("to") == town]
    assert sends, "she is not offered sending the goods"
    out = _fold(w, d := SeasonDriver(w), Act("a_send", DUCHESS, "transfer", payload=dict(sends[0].operands), via=DUCHY_SEAT))
    assert [e.kind for e in out] == ["transfer.sent"]
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    assert Q.demand_standing(w, VAR, HAF) is not None, "goods on the road have made nothing good"
    w.tick, d.day = w.tick + 1, 1
    out = d.arrivals(mint_token(w, WriteClass.ACTS))
    w.log.extend(out)
    assert "transfer.made" in [e.kind for e in out]
    d.witness(mint_token(w, WriteClass.INTERIOR), out)          # the Duke, wherever he is, hears that what he asked for has come
    assert Q.demand_standing(w, VAR, HAF) is None and Q._demand_behind_met(w, war)


@pytest.mark.usefixtures("before_the_walls")
def test_a_head_who_never_swore_to_the_war_is_asked_to_accept_its_peace():
    """The Duchess declared and writes to the King; he is no sworn party to the war, and still he may say yes, and has reason to. CONTROLS: before the letter, and once he has answered."""
    w = _seized()
    king = w.persons[KING]
    d = SeasonDriver(w)
    _go_to_war(w, DUCHESS, HAF, CROWN)
    (war,) = _wars(w)
    d.witness(mint_token(w, WriteClass.INTERIOR), w.log[-1:])
    asked = lambda: {name for q in Q.questions_for(w, king) for i, name in q.occasions if i == war.id and name == "peace_offered"
                     and any(c.verb == "commit" and c.subject == war.id for c in _formed(w, KING, q))}
    assert not asked() and not any(t.kind == "commit" and t.object == war.id for t in king.tenures)
    lord = next(p for p in w.persons if p != KING and Q.may_wage(w, p, CROWN))
    w.add_tenure(Tenure("t_sworn", lord, war.id, "commit", since=w.tick))
    assert Q.road_enemies(w, next(r for r in sorted(w.rungs) if w.rungs[r].kind == "settlement" and Q.holder_faction_of(w, r) == HAF)) == ((KING, war.id),), \
        "a peace to open a road goes to the other side's head, never to a lord sworn to the war"
    said = {"terms": war.id, "to": [KING], "at": None, "force": None, "form": "peace_letter"}
    folded = {n: _fold(w, d, Act(f"a_letter{n}", DUCHESS, "covenant", payload={"subject": war.id, "to": KING, "form": "peace_letter"}, via=SEATS[HAF])) for n in range(20)}
    assert {e.kind for out in folded.values() for e in out} == {"covenant.offered"}, "whether a peace may even be put was left to a draw"
    (paper,) = folded[19]
    rid = next(c.subject for c in paper.changes if c.subject in w.records)
    king.ledger.append(_content_claim("c_letter", KING, rid, "dispensation", said))
    assert asked() == {"peace_offered"}
    assert [e.kind for e in _fold(w, d, Act("a_yes", KING, "commit", payload={"subject": war.id}))] == ["peace.accepted"] and not Q.at_war(w, HAF, CROWN)
    d.witness(mint_token(w, WriteClass.INTERIOR), w.log[-1:])
    assert not asked()


@pytest.mark.usefixtures("before_the_walls")
def test_a_head_weighs_what_a_peace_would_cost_them(monkeypatch):
    """The Duchess went to war for a town the Crown took, and the Crown holds it still. She leans against a peace offered at once, and a player in her place is offered it all the same. She leans to it once the war is weary, or a
    ruler is held, or, on the first day, while the enemy sits before a town of hers. CONTROLS: the King, whom it costs nothing; a second town lost, which takes longer to bear; a besieger of another house."""
    w = _seized()
    d = SeasonDriver(w)
    _go_to_war(w, DUCHESS, HAF, CROWN)
    (war,) = _wars(w)
    d.witness(mint_token(w, WriteClass.INTERIOR), w.log[-1:])
    for who, to, own in ((KING, DUCHESS, CROWN), (DUCHESS, KING, HAF)):
        (paper,) = _fold(w, d, Act(f"a_letter_{to}", who, "covenant", payload={"subject": war.id, "to": to, "form": "peace_letter"}, via=SEATS[own]))
        rid = next(c.subject for c in paper.changes if c.subject in w.records)
        w.persons[to].ledger.append(_content_claim(f"c_letter_{to}", to, rid, "dispensation", {"terms": war.id, "to": [to], "at": None, "force": None, "form": "peace_letter"}))

    def asked(who):
        return next(q for q in Q.questions_for(w, w.persons[who]) if (war.id, "peace_offered") in q.occasions)

    def lean(who, verb="commit"):
        """What a yes is worth to them, all told: above nothing they lean to it, below they do not (`answer_request`'s line)."""
        p, q = w.persons[who], asked(who)
        yes = next(c for c in _formed(w, who, q) if (c.verb, c.subject) == (verb, war.id))
        return choose.score_total(choose.score_terms(p, yes, w.fixtures, choose.deliberation_memo(p, w.fixtures), None, q))

    (both,) = asked(DUCHESS).peaces
    assert both == (war.id, 2, 0, 0, False) and asked(KING).peaces == ((war.id, 0, 0, 0, False),)
    two = lean(DUCHESS)
    real = Q._all_taken
    monkeypatch.setattr(Q, "_all_taken", lambda *a: [t for t in real(*a) if t != OTHER])      # the town she went to war for, alone
    assert two < lean(DUCHESS) < 0 < lean(KING)
    with monkeypatch.context() as mp:
        cost = lambda: choose.peace_term(SimpleNamespace(verb="release", subject=war.id), w.fixtures, asked(DUCHESS))
        one = cost()
        mp.setattr(Q, "_all_taken", lambda *a: [])
        assert asked(DUCHESS).peaces[0][1] == 1 and cost() == one < 0, "what the war was for counts though it was never theirs, and leaving the war by the other door costs the same"
        mp.setitem(w.propositions, war.id, replace(war, scope=None))
        assert asked(DUCHESS).peaces[0][1] == 0 and cost() == 0
    sheets: list = []
    development_space(w.fixtures.sweep("choice_temperature", 0), lambda *a: ":".join(a), lambda sheet: (sheets.append(sheet), [])[1])(w.persons[DUCHESS], assemble(w.persons[DUCHESS], asked(DUCHESS), 12), None, lambda: 5)
    assert ("commit", war.id) in {(c.verb, c.subject) for c in sheets[0].candidates}, "the player may take a bad peace on the first day"
    held = Tenure("t_held", KING, TOWN, "detain", since=w.tick)
    w.add_tenure(held)
    assert lean(DUCHESS) > 0
    held.until = w.tick
    assert lean(DUCHESS) < 0
    mine = next(r for r in sorted(w.rungs) if w.rungs[r].kind == "settlement" and Q.holder_faction_of(w, r) == HAF)
    for own, yes in ((CROWN, True), (VAR, False)):
        monkeypatch.setattr(Q, "sieges_known", lambda _w, _p: [(SimpleNamespace(under_way=SimpleNamespace(begun=(w.tick, 1), act=SimpleNamespace(via=SEATS[own]))), (mine,))])
        assert (lean(DUCHESS) > 0) is yes, own
    w.tick += Q.WAR_WEARY
    assert lean(DUCHESS) > 0
    monkeypatch.setattr(Q, "_all_taken", real)
    assert lean(DUCHESS) < 0
    w.tick += Q.WAR_WEARY
    assert lean(DUCHESS) > 0


def test_somebody_is_not_of_the_house_whose_ground_they_stand_on():
    """Whoever did a wrong can be had of their own house wherever they are, and of nobody once jailed."""
    w = build_realm(0)
    far = next(r for r in sorted(w.rungs) if w.rungs[r].kind == "settlement" and Q.holder_faction_of(w, r) == HAF)
    _move(w, DUKE, far)
    assert Q.holder_faction_of(w, DUKE) == HAF and Q._still_theirs(w, DUKE, VAR) and not Q._still_theirs(w, DUKE, HAF)
    w.add_tenure(Tenure("t_jail", DUKE, far, "detain", since=w.tick))
    assert not Q._still_theirs(w, DUKE, VAR)


def test_a_head_who_holds_another_powers_seat_declares_through_their_own():
    """The Duke also commands the Riskbreakers, who are the Loewenritter's: the demand goes out through a seat of Varfell's, or it is refused. CONTROL: for giving orders to soldiers both seats serve."""
    w = build_realm(0)
    duke, other = w.persons[DUKE], "off_riskbreaker_commander"
    w.add_tenure(Tenure("t_other", DUKE, other, "hold", since=w.tick))
    _wronged(w, DUKE, DUCHESS)
    assert {SEATS[VAR], other} <= set(options.exercisable_seats(duke, VERB_TABLE["march"]))
    made = {options.seat_of(duke, c) for q in Q.questions_for(w, duke) for c in _formed(w, DUKE, q) if c.verb == "declare" and c.subject == HAF}
    assert made == {SEATS[VAR]}


@pytest.mark.usefixtures("before_the_walls")
def test_a_war_can_be_ended_by_whoever_leads_each_side_now():
    """The Duchess declared on the Crown and has lost her seat to another. Both heads are still offered a peace with the other. CONTROL: she, who leads nothing now, is not."""
    w = _seized()
    heir = "p_npc_033"
    d = SeasonDriver(w)
    _go_to_war(w, DUCHESS, HAF, CROWN)
    (war,) = _wars(w)
    d.witness(mint_token(w, WriteClass.INTERIOR), w.log[-1:])
    for t in w.tenures:
        if t.kind == "hold" and t.object == SEATS[HAF] and t.live:
            granted, t.until = t.payload, w.tick
    w.add_tenure(Tenure("t_heir", heir, SEATS[HAF], "hold", since=w.tick, payload=granted))
    assert Q.head(w, HAF) == heir and Q.at_war(w, HAF, CROWN), "premise: the war passed with the seat"
    assert Q.war_foes(w, w.persons[heir]) == ((war.id, CROWN),) and Q.war_foes(w, w.persons[KING]) == ((war.id, HAF),) and Q.war_foes(w, w.persons[DUCHESS]) == ()
    w.tick += Q.WAR_WEARY
    made = {(c.operands.get("to"), c.operands.get("form")) for q in Q.questions_for(w, w.persons[heir]) for c in _formed(w, heir, q) if c.verb == "covenant" and c.subject == war.id}
    assert made == {(KING, "peace_letter")}, "the heir is offered no peace to make with the King"
    assert _peace(w, war.id, heir, KING, HAF)[1] == ["peace.accepted"] and not Q.at_war(w, HAF, CROWN)


@pytest.mark.usefixtures("before_the_walls")
def test_a_town_taken_and_lost_again_was_never_the_takers():
    """The Crown took a Hafenmark town and Hafenmark took it back: the Crown was robbed of nothing. CONTROL: before, it is the Duchess's house that was."""
    w = _seized()
    assert Q._taken_from(w, HAF, CROWN) in (TOWN, OTHER) and Q._taken_from(w, CROWN, HAF) is None
    for town in (TOWN, OTHER):
        mine = next(t for t in w.tenures if t.kind == "hold" and t.object == Q.hold_rung(w, town) and t.live)      # its title stands on its land
        mine.until = w.tick
        back = Tenure(f"t_back_{town}", DUCHESS, Q.hold_rung(w, town), "hold", since=w.tick)
        w.add_tenure(back)
        a = w.acts.append(Act(f"a_back_{town}", DUCHESS, "seize_place", payload={"subject": town}, via=DUCHY_SEAT))
        w.log.append(Event(f"ev_back_{town}", "rung.seized", [apparatus_receipt(w, mine.id, "write", "planted", "until"), apparatus_receipt(w, back.id, "set", "planted", "exists")], [a.id], w.tick))
        assert Q.holder_faction_of(w, town) == HAF and Q._seized_from_faction(w, "", CROWN, town), "premise"
    assert Q._taken_from(w, CROWN, HAF) is None and Q._taken_from(w, HAF, CROWN) is None


@pytest.mark.parametrize("kind, verb", [("body.changed", "fight"), ("arrest.made", "arrest"), ("bond.refused", "tie"), ("tenure.revoked", "revoke")])
def test_a_harm_to_one_of_a_house_reaches_its_head_and_says_who_did_it(kind, verb):
    """ED-FA-0127: one of the King's men harms one of the Duchess's, far from her. Word comes to her, and it is a harm of the Crown's in her quarrel with it, all but friendship refused, which is no wrong. CONTROLS: the same between two of her own; done under a cover, which
    she hears of and can lay to nobody."""
    for case in ("other house", "own house", "covered", "her own town"):
        w = build_realm(0)
        if case == "her own town":
            for who in [x for x in w.persons if x != DUCHESS and not w.persons[x].is_cohort and Q.faction_holding(w, x) in (HAF, CROWN) and x != KING]:
                for t in w.persons[who].tenures:
                    if t.kind == "contain" and t.live:
                        t.object = Q.settlement_at(w, Q.place_of(w, DUCHESS))      # in the town, not in the room
            w.discard_caches()
        away = [x for x in sorted(w.persons) if x not in (DUCHESS, KING) and not w.persons[x].is_cohort and Q.place_of(w, x) not in (None, Q.place_of(w, DUCHESS))]
        hers = [x for x in away if Q.faction_holding(w, x) == HAF]
        hurt, by = hers[0], hers[1] if case == "own house" else next(x for x in away if Q.faction_holding(w, x) == CROWN)
        if kind == "tenure.revoked":
            hurt = next(x for x in hers if x != by and any(t.kind == "hold" and t.live and t.object in w.offices for t in w.persons[x].tenures))
        if case == "covered":
            _hold_document(w, w.persons[by], "cover", {"terms": by, "as": "someone"}, rec_id="rec_cover")
            w.records["rec_cover"].stages = [(w.tick + 3, "fades")]
        d = SeasonDriver(w)
        if kind in ("bond.refused", "tenure.revoked") and case == "covered":
            continue      # neither is done in disguise
        act = w.acts.append(Act("a_harm", by, verb, payload={"subject": hurt if kind != "tenure.revoked" else next(t.object for t in w.persons[hurt].tenures if t.kind == "hold" and t.live and t.object in w.offices), "to": hurt}) if kind != "bond.refused" else Act("a_harm", hurt, verb, payload={"subject": by, "to": by}))
        touched = hurt
        if kind == "tenure.revoked":      # the post it took is what the Event names
            post = next(t for t in w.tenures if t.kind == "hold" and t.live and t.object == act.payload["subject"])
            post.until, touched = w.tick, post.id
        e = Event("ev_harm", kind, [apparatus_receipt(w, touched, "write", "planted", "body")], [act.id], w.tick, day=1)
        w.log.append(e)
        d.act_of[e.id] = act
        d.lap = 0
        d.witness(mint_token(w, WriteClass.INTERIOR), [e])
        for lap in range(1, 6):
            d.lap = lap
            d.witness(mint_token(w, WriteClass.INTERIOR), [])
        heard = [c for c in w.persons[DUCHESS].ledger if c.predicate == kind and c.subject == (by if kind in ("bond.refused", "tenure.revoked") or kind == "arrest.made" and case != "covered" else hurt)]      # the doer's own claim, where it names whom they did it to
        assert bool(heard) == (case != "own house") or (case, kind) == ("own house", "tenure.revoked"), (case, "the head was not told")      # a post emptied is told to whoever may fill it
        assert [i for _when, grade, i in Q.harms_between(w, w.persons[DUCHESS], HAF, CROWN)] == ([heard[0].id] if case in ("other house", "her own town") and kind != "bond.refused" else []), case


def test_a_head_remembers_what_a_quarrel_is_built_on():
    """A flood of small news fills the Duke's memory: the harms his quarrel rests on stay, and nobody else's do. CONTROL: once forgiven they may go like any old news."""
    for forgiven in (False, True):
        w = build_realm(0)
        duke = w.persons[DUKE]
        _wronged(w, DUKE, DUCHESS)
        held = {i for _when, _grade, i in Q.harms_between(w, duke, VAR, HAF)}
        assert Q.harms_kept(w, duke) == held and len(held) == 2 and Q.harms_kept(w, w.persons["p_npc_033"]) == frozenset()
        if forgiven:
            duke.stance = [*(duke.stance or []), (DUCHESS, 0.0, 0.0, w.tick, 0.0, 99)]
        duke.ledger.extend(Claim(f"c_{n}", DUKE, f"nobody_{n}", "news.told", True, w.tick, "told_by", 100, "own") for n in range(300))
        w.step = Step.WITNESS
        forget(w, mint_token(w, WriteClass.INTERIOR), duke, 300, frozenset())
        assert len(duke.ledger) == 300 and (held <= {c.id for c in duke.ledger}) == (not forgiven), forgiven


def test_a_harm_is_laid_to_the_house_its_doer_was_of_that_day():
    """One of the Duchess's men strips one of the Duke's of a post, then goes over to the Crown: it stays Hafenmark's wrong and becomes none of the Crown's. CONTROLS: a head sworn elsewhere still acts for the power they head;
    a dead man was of the house he was sworn to, so his own lord's dismissal of him is no other house's wrong."""
    w = build_realm(0)
    duke = w.persons[DUKE]
    by = next(x for x in sorted(w.persons) if x != DUCHESS and Q.faction_holding(w, x) == HAF)
    w.tick = 2
    kept = _harmed(w, DUKE, DUCHESS, "tenure.revoked", 2, by=by)
    w.tick = 4
    for who in (by, DUCHESS):
        for t in w.persons[who].tenures:
            if t.kind == "commit" and t.object == HAF and t.live:
                t.until = 3
        w.add_tenure(Tenure(f"t_over_{who}", who, CROWN, "commit", since=3))
    hers = _harmed(w, DUKE, DUCHESS, "tenure.revoked", 4)
    w.discard_caches()
    assert [i for _w, _g, i in Q.harms_between(w, duke, VAR, HAF)] == [kept, hers] and Q.harms_between(w, duke, VAR, CROWN) == ()
    gone = next(x for x in sorted(w.persons) if x not in (KING, DUKE, DUCHESS) and Q.faction_holding(w, x) == CROWN and x != by)
    _harmed(w, DUKE, KING, "tenure.revoked", 4, touched=gone)
    w.estates[gone] = {"tick": 4, "objects": (), "bound": (SEATS[VAR],), "quarrel": None, "ties": (("commit", HAF, 0, 2), ("commit", CROWN, 2, None))}
    del w.persons[gone]
    assert Q.harms_between(w, duke, VAR, CROWN) == ()
    assert (Q.house_then(w, gone, 1), Q.house_then(w, gone, 5)) == (HAF, CROWN), "the dead are read season by season"
    lost = next(r for r in sorted(w.rungs) if w.rungs[r].kind == "settlement" and Q.holder_faction_of(w, r) == VAR)
    for n, (at, place) in enumerate(((2, lost), (6, lost), (6, "town_razed"))):      # a levy on his town; the same once another has held it; word that a town since razed was taken
        duke.ledger.append(Claim(f"c_town{n}", DUKE, DUCHESS if n < 2 else place, "requisition.taken" if n < 2 else "town.taken", True if n < 2 else DUCHESS, at, "told_by", 100, "own", touched=place if n < 2 else None))
    for t in w.tenures:
        if t.kind == "hold" and t.live and t.object in (lost, *Q.ancestry(w, lost)):
            t.until = 4
    w.add_tenure(Tenure("t_lost", KING, Q.hold_rung(w, lost), "hold", since=4))
    w.tick = 7
    w.discard_caches()
    assert {i for _w, _g, i in Q.harms_between(w, duke, VAR, HAF)} == {kept, hers, "c_town0", "c_town2"}


def test_wrongs_from_before_the_first_day_build_a_quarrel_and_tip_none():
    """ED-FA-0151: two small wrongs laid down before the world began, a year and half a year back, are a quarrel built up on the first day: a demand may be made. They are no last straw; a fresh grave one is. CONTROL: a single old wrong."""
    for before in ((-4, -2), (-4,)):
        w = build_realm(0)
        duke, year = w.persons[DUKE], Q.WAR_BUILD
        hurt = next(x for x in sorted(w.persons) if x != DUKE and Q.faction_holding(w, x) == VAR)
        card = [claim_of({"id": f"card_x/{n}", "source": "test", "holders": ["NPC-052"], "subject": DUCHESS, "predicate": "tenure.revoked", "touched": hurt, "seasons_ago": -when * year // 4}) for n, when in enumerate(before)]
        seed_grievance(w, card, {"NPC-052": DUKE})      # as a card of `deck/*.yaml` lays it down
        assert Q.quarrels(w, duke)[0] == ((HAF,) if len(before) == 2 else ()), before
        if len(before) == 1:
            continue
        assert _declare(w, DUKE, VAR, HAF) == ["demand.made"]
        demand = Q.demand_standing(w, VAR, HAF)
        assert Q.last_straw(w, duke, Q.harms_between(w, duke, VAR, HAF), demand) is None
        _harmed(w, DUKE, DUCHESS, "tenure.revoked", w.tick)
        assert Q.last_straw(w, duke, Q.harms_between(w, duke, VAR, HAF), demand) is None, "a harm of the demand's own season tipped it"
        w.tick += 1
        straw = _harmed(w, DUKE, DUCHESS, "tenure.revoked", w.tick)
        assert Q.last_straw(w, duke, Q.harms_between(w, duke, VAR, HAF), demand)[0] == straw
    w = build_realm(0)      # a town lost before the first day, which no seizure in the log records: the Duke's own word that it was taken says it was his
    duke, kept = w.persons[DUKE], len(Q.harms_between(w, w.persons[DUKE], VAR, HAF))
    assert Q.holder_faction_of(w, TOWN) == HAF and kept == 0
    duke.ledger.append(Claim("c_lost", DUKE, TOWN, "town.taken", DUCHESS, -Q.WAR_BUILD, "told_by", 100, "own"))
    w.propositions["claim:t"] = Proposition("claim:t", Q.CLAIM_MOOD, VAR, "claims", TOWN, 0)
    assert Q.war_ground(w, duke, VAR, HAF) == (TOWN, "claim"), "the town lost is not the one asked for"
    duke.ledger.append(Claim("c_later", DUKE, TOWN, "town.taken", DUCHESS, 0, "told_by", 100, "own"))      # CONTROL: in play the log says whose it was, and this was never his
    assert [i for _w, _g, i in Q.harms_between(w, duke, VAR, HAF)] == ["c_lost"]


def test_once_a_demand_has_stood_a_year_any_fresh_wrong_is_the_last_straw():
    """ED-FA-0127: a last straw is a small thing on a large pile. In the first year a demand stands only a grave wrong tips it; after that a promise broken does. CONTROLS: an old one does not, nor a motion carried against him,
    which is a loss and no wrong, nor friendship refused."""
    w = build_realm(0)
    duke = w.persons[DUKE]
    _wronged(w, DUKE, DUCHESS)
    assert _declare(w, DUKE, VAR, HAF) == ["demand.made"]
    demand = Q.demand_standing(w, VAR, HAF)

    def tipped():
        return Q.last_straw(w, duke, Q.harms_between(w, duke, VAR, HAF), demand)
    w.tick = demand.when + Q.WAR_BUILD - 1
    small = _harmed(w, DUKE, DUCHESS, "commitment.ended", w.tick)
    assert tipped() is None, "a small wrong tipped it before the year was out"
    w.tick += 1
    assert tipped()[0] == small
    w.tick += 1
    assert tipped() is None, "a wrong two seasons old tipped it"
    _harmed(w, DUKE, DUCHESS, "bond.refused", w.tick)
    chair = "p_npc_037"      # a motion the Duchess moved against him, counted by another
    w.dates["d_m"] = {"id": "d_m", "holder": None, "caller": DUCHESS, "motion": "off_lord_treasurer", "seat": "off_lord_treasurer", "leave": None, "against": DUKE, "named_by": "a_x", "convening_attached": True,
                      "venue": next(r for r, g in w.rungs.items() if g.kind == "realm"), "due_at": w.tick, "due_day": 1, "called": (DUKE, DUCHESS), "votes": {}, "cast": {}, "carried": w.tick}
    _heard(w, DUKE, Act("a_count", chair, "motion", payload={"subject": DUKE, Q.MOTION_KEY: "d_m"}, day=1), "motion.carried", "d_m", ("d_m",), "carried")
    assert Q.harms_between(w, duke, VAR, HAF)[-1][2] == "c_carried"
    assert tipped() is None


def _heard(w, who, act, kind, subject, changes, n, causes=()):
    """`act` is done, an Event of `kind` comes of it, and `who` is told by somebody: the claim rests on the telling and not on the Event."""
    w.acts.append(act)
    w.log.append(Event(f"ev_{n}", kind, [apparatus_receipt(w, x, "write", "planted", "body") for x in changes], [act.id, *causes], w.tick, day=1))
    w.persons[who].ledger.append(Claim(f"c_{n}", who, subject, kind, True, w.tick, "told_by", 100, "own"))
    w.discard_caches()


@pytest.mark.parametrize("forgiven", [False, True])
def test_ground_lost_quietly_is_laid_to_whoever_brought_it_and_is_no_last_straw(forgiven):
    """ED-FA-0144, being gained on. A motion carried against the Duke, moved by the Duchess and counted by the King's man, builds his quarrel with her once he is told, and not with the King, at the least grade: it tips no war and
    lowers what he feels for nobody. CONTROL: wholly forgiven, it builds nothing."""
    w = build_realm(0)
    duke, chair = w.persons[DUKE], "p_npc_037"
    w.dates["d_m"] = {"id": "d_m", "holder": None, "caller": DUCHESS, "motion": "off_lord_treasurer", "seat": "off_lord_treasurer", "leave": None, "against": DUKE, "named_by": "a_x", "convening_attached": True,
                      "venue": next(r for r, g in w.rungs.items() if g.kind == "realm"), "due_at": w.tick, "due_day": 1, "called": (DUKE, DUCHESS), "votes": {}, "cast": {}, "carried": w.tick}
    felt = {x: Q.regard(duke, x, w.fixtures) for x in (DUCHESS, chair)}
    act = Act("a_count", chair, "motion", payload={"subject": DUKE, Q.MOTION_KEY: "d_m"}, day=1)
    w.acts.append(act)
    w.log.append(Event("ev_carried", "motion.carried", [apparatus_receipt(w, "d_m", "write", "planted", "body")], [act.id], w.tick, day=1))
    w.discard_caches()
    assert Q.harms_between(w, duke, VAR, HAF) == (), "control: he has not heard"
    duke.ledger.append(Claim("c_carried", DUKE, "d_m", "motion.carried", True, w.tick, "told_by", 100, "own"))
    if forgiven:
        duke.stance = [*(duke.stance or []), (DUCHESS, 0.0, 0.0, w.tick, 0.0, 99)]
    w.discard_caches()
    got = Q.harms_between(w, duke, VAR, HAF)
    assert [(g, i) for _when, g, i in got] == ([] if forgiven else [(0.33, "c_carried")]) and Q.harms_between(w, duke, VAR, CROWN) == ()
    assert all(g < Q.WAR_STRAW_GRADE for _when, g, _i in got)
    if not forgiven:
        assert {x: Q.regard(duke, x, w.fixtures) for x in felt} == felt


def test_two_soft_means_untried_weigh_against_a_war_and_forbid_none(monkeypatch):
    """ED-FA-0174. The quarrel built up, the demand stood and the straw fallen: the Duke may go to war, and until he has himself tried two different means on the Duchess's house it weighs against it as much as the quarrel weighs for it, which enough ill will overcomes.
    CONTROLS: three tried on the King are none on her, a motion refused is none, and one means twice is one; nothing weighs against asking for what he wants, nor on a head whose town was besieged first."""
    w = build_realm(0)
    duke = w.persons[DUKE]
    monkeypatch.setattr(Q, "harms_between", lambda w, p, own, target: ((0, 1, "c_first"),) if target == HAF else ())
    monkeypatch.setattr(Q, "built_up", lambda w, harms: bool(harms))
    monkeypatch.setattr(Q, "war_aim", lambda *a: "a_town")
    monkeypatch.setattr(Q, "demand_standing", lambda w, own, target: SimpleNamespace(id="prop_d", when=w.tick - 1, scope=HAF, value="a_town", predicate="redress", subject=VAR) if (own, target) == (VAR, HAF) else None)
    monkeypatch.setattr(Q, "_king_apart", lambda *a: None)
    monkeypatch.setattr(Q, "last_straw", lambda *a: ("c_straw", "c_first"))
    monkeypatch.setattr(Q, "unsettled", lambda *a: ())

    def weighs():
        q = next(q for q in Q.questions_for(w, duke) if (HAF, "war_aim") in q.occasions)
        war = next(c for c in _formed(w, DUKE, q) if c.verb == "declare" and c.subject == HAF)
        assert ((DUCHESS, "war_means") in q.occasions) == ((f"{VAR}|{HAF}", "untried") in q.occasions)
        assert choose.haste_term(duke, replace(war, operands={**war.operands, "via": SEATS[CROWN]}), w.fixtures, q) == 0.0, "a war of another power they head"
        return choose.haste_term(duke, war, w.fixtures, q), sum(choose.score_terms(duke, war, w.fixtures, choose.deliberation_memo(duke, w.fixtures), None, q)), choose.haste_term(duke, replace(war, verb="petition"), w.fixtures, q)
    _tried(w, DUKE, KING, "petition", "argue", "open_case")
    _tried(w, DUKE, DUCHESS, "motion", kind="motion.refused")
    full = -choose.occasion_worth(w.fixtures, w.fixtures.get("occasion_steps"))
    scores = []
    for verb, untried in (("petition", True), ("petition", True), ("argue", False)):
        _tried(w, DUKE, DUCHESS, verb)
        assert Q.war_stage(w, duke, VAR, HAF) == Q.WAR_OPEN
        cost, score, other = weighs()
        assert (cost, other) == (full if untried else 0.0, 0.0), verb
        scores.append(score)
    assert scores[1] < scores[2], "it never reached the choice"
    w = build_realm(0)
    duke = w.persons[DUKE]
    calm = weighs()[1]
    _hates(w, DUKE, DUCHESS), w.discard_caches()
    assert weighs()[1] > max(calm, 0.0), "untried, and no ill will could ever outweigh it"
    assert "war.declared" in _declare(w, DUKE, VAR, HAF), "chosen, and then refused"
    for kind, untried in (("requisition.taken", ((VAR, HAF, DUCHESS),)), ("siege.pressed", ())):      # whoever is attacked first may answer
        w = build_realm(0)
        w.persons[DUKE].ledger.append(Claim("c_first", DUKE, DUCHESS, kind, True, 0, "told_by", 100, "own", touched=DUKE))
        assert Q.means_untried(w, w.persons[DUKE], (HAF,)) == untried, kind
    monkeypatch.setattr(Q, "demand_standing", lambda *a: None)
    assert Q.war_stage(w, w.persons[DUKE], VAR, HAF) == Q.WAR_ASK and Q.means_untried(w, w.persons[DUKE], (HAF,)) == ()


def test_a_judgment_is_laid_to_who_brought_it_and_a_lord_won_away_to_the_seat_he_swore_to():
    """ED-FA-0144. The Duchess petitions against two of the Duke's people: on one the bench rules straight off the docket, on the other the judge opens the case her paper asked for. CONTROLS: a judge's own case, over an old one
    another opened; a matter judged that binds nobody; an oath let run out; a lord still sworn to the Duke elsewhere."""
    w = build_realm(0)
    duke, judge, seat = w.persons[DUKE], "p_npc_021", SEATS[VAR]
    men = [x for x in sorted(w.persons) if x != DUKE and Q.house_then(w, x, 0) == VAR and not w.persons[x].is_cohort][:4]
    petition = lambda n, man: _filed(w, n, DUCHESS, man, judge)
    for n, (man, how) in enumerate(zip(men, ("docketed", "asked for", "own case", "binds nobody"))):
        rid = petition(n, man) if how != "own case" else None
        if how == "own case":      # an old case of the Duchess's making, and nothing to do with this one
            petition(n, man)
        kind = "matter.docketed" if how in ("docketed", "binds nobody") else "case.opened"
        opener = [] if kind == "matter.docketed" else [f"a_open{n}"]
        if opener:
            w.acts.append(Act(opener[0], judge, "open_case", payload={"subject": man, **({Q.DOCKET_PETITION: rid} if rid else {})}, day=1))
        w.log.append(Event(f"ev_open{n}", kind, [apparatus_receipt(w, rid, "write", "planted", "body")] if rid else [], opener or [f"ev_pet{n}"], w.tick, day=1))
        if how != "binds nobody":
            w.add_tenure(Tenure(f"t_bound{n}", man, "off_confessor", "detain", since=w.tick))
        _heard(w, DUKE, Act(f"a_judge{n}", judge, "determine", payload={"subject": man}, day=1), "matter.determined", man, [man] if how == "binds nobody" else [f"t_bound{n}"], f"judged{n}", causes=[f"ev_open{n}"])
    assert [(by, kind, x) for by, kind, x, _c in Q.gains_known(w, duke)] == [(DUCHESS, "matter.determined", men[0]), (DUCHESS, "matter.determined", men[1])]

    w = build_realm(0)
    duke = w.persons[DUKE]
    w.tick = 2
    for n, (man, how) in enumerate(zip(men, ("leaves", "ran out", "still sworn", "offered"))):
        for t in w.persons[man].tenures:
            if t.live and (t.kind == "commit" or t.kind == "oblige" and Q.seat_faction(w, t.object) == VAR):
                t.until = 0
        w.add_tenure(Tenure(f"t_was{n}", man, seat, "oblige", since=0, until=2, term=Term(2, "a_x") if how == "ran out" else None))
        if how == "still sworn":
            w.add_tenure(Tenure("t_else", man, "off_senior_jarl_west", "oblige", since=0))
        w.add_tenure(Tenure(f"t_new{n}", man, SEATS[HAF], "oblige", since=2))
        act = Act(f"a_swear{n}", DUCHESS, "retain", payload={"to": man}, via=SEATS[HAF], day=1) if how == "offered" else Act(f"a_swear{n}", man, "oblige", payload={"subject": SEATS[HAF]}, day=1)
        _heard(w, DUKE, act, "retain.accepted" if how == "offered" else "duty.taken", man, [f"t_new{n}"], f"sworn{n}")
    assert {(by, kind, x, c.id) for by, kind, x, c in Q.gains_known(w, duke)} == {(DUCHESS, "duty.taken", VAR, "c_sworn0"), (DUCHESS, "retain.accepted", VAR, "c_sworn3")}
    assert {i for _w, _g, i in Q.harms_between(w, duke, VAR, HAF)} == {"c_sworn0", "c_sworn3"}


def _filed(w, n, who, man, to):
    """A petition of `who`'s about `man`, and the act and Event that made it; its id."""
    rid = f"rec:a_pet{n}"
    w.records[rid] = Record(rid, next(r for r, g in w.rungs.items() if g.kind == "settlement"), "petition", subject_matter={"terms": man, "to": [to], "from": None})
    w.acts.append(Act(f"a_pet{n}", who, "petition", payload={"subject": man, "to": to}, day=1))
    w.log.append(Event(f"ev_pet{n}", "petition.filed", [apparatus_receipt(w, rid, "write", "planted", "body")], [f"a_pet{n}"], w.tick, day=1))
    return rid
