"""v17 S2 (PROMPTED): EACH ACT RECORDS WHAT PROMPTED IT (`state/attribution.py::prompt_of`).

`11_time.md` S2: the id of the Event that prompted the act -- the opening of the thing it answers, else the question's own occasion -- or `None`
for a standing want. The falsifiers: an answer to an order that does not name the order; a standing want that names anything; a prompt that
names an Event the act's own Events come before.
"""
import pytest

from types import SimpleNamespace

from engine.season.data.matrix import Step, WriteClass
from engine.season.data.rosters import OCCASION_ANSWERS, RESTRAINT_KINDS
from engine.season.decision.choose import occasion_of
from engine.season.harness import probes as P
from engine.season.loop.driver import SeasonDriver, mint_token, resolvable_verbs
from engine.season.state.attribution import prompt_of
from engine.season.state.carriers import Act, Claim, Event, Question, Scene, Tenure, subject_of
from engine.season.state.ids import ROOT

SCENE = "sc_prompted"
ACTOR = "p_low"


def _world(w, question, *earlier):
    """`w` at a RESOLVE barrier, `earlier` in its log, and one Scene carrying `question`."""
    d = SeasonDriver(w)
    for e in earlier:
        w.log.append(e)
    w.acts.add_scene(Scene(SCENE, ACTOR, [], occasion=question))
    w.step = Step.RESOLVE
    w.frozen = False
    return w, d


def _opening(w_for_receipt, eid, kind, thing):
    return Event(eid, kind, [P.apparatus_receipt(w_for_receipt, thing, "set", "Act")], [ROOT], 0)


def _unrelated(w):
    """The Event a `claim_landed` question rode in on, about nothing the act touches, and its deposit."""
    origin = Event("ev_other_news", "news.told", [], [ROOT], 0)
    deposit = Event("ev_other_deposit", "claim.deposited", [P.apparatus_receipt(w, "claim_other", "set", "Act")], [origin.id], 0)
    return origin, deposit


def _fold_one(w, d, act):
    return d.resolve(mint_token(w, WriteClass.ACTS), [act], 2)


def test_an_answer_to_an_order_names_the_order():
    failures = []
    for kind, classes in (("dispensation.issued", (("rec_order", "Record"),)),
                          ("order.given", (("rec_order", "Record"), ("rec_order", "Record.dispensation")))):      # a `dispatch`'s writ
        w0 = P.tiny_world()
        order = _opening(w0, "ev_order", kind, "rec_order")
        origin, dep = _unrelated(w0)
        q = Question("q", "claim_landed", (), "claim_other", classes=classes, occasions=(("rec_order", "writ"),))
        w, d = _world(w0, q, origin, dep, order)
        a = Act(id="a_comply", actor=ACTOR, verb="comply", payload={"subject": "rec_order"}, scene=SCENE)
        out = _fold_one(w, d, a)
        if not (out and prompt_of(w, a) == order.id):
            failures.append((kind, prompt_of(w, a), [e.causes for e in out]))
    assert not failures, failures


def test_an_answer_named_by_another_operand_than_the_subject_names_the_opening_not_the_question(monkeypatch):
    """A planted row (`needy`, retired by ED-SE-0097: no shipped row names another slot) that `transfer` answers through `to`: the act's subject is the goods, and the place is not what the question asks about."""
    w0 = P.tiny_world()
    monkeypatch.setitem(OCCASION_ANSWERS, "needy", {"answered_by": ("transfer",), "slot": "to", "needs": "shortfall", "steps": None, "narrows": False, "cohorts_only": False, "once": False, "to_named": (), "warns": False})
    short = _opening(w0, "ev_short", "stores.changed", "rg_short")
    origin, dep = _unrelated(w0)
    q = Question("q", "claim_landed", (), "claim_other", classes=(("rg_short", "Needy"),), occasions=(("rg_short", "needy"),))
    w, d = _world(w0, q, origin, dep, short)
    w.persons[ACTOR].ledger.append(Claim("c_short", ACTOR, "rg_short", "shortfall:grain", 1, 0, "firsthand", 100, "own"))
    a = Act(id="a_send", actor=ACTOR, verb="transfer", payload={"subject": "goods", "to": "rg_short"}, scene=SCENE)
    assert occasion_of(w.persons[ACTOR], _as_candidate(a), q, w.fixtures) is not None, "fixture: the act does not answer the occasion"
    out = _fold_one(w, d, a)
    assert out and prompt_of(w, a) == short.id, (prompt_of(w, a), [e.causes for e in out])
    assert all(origin.id not in e.causes for e in out), [e.causes for e in out]


def _as_candidate(a):
    ops = a.payload if isinstance(a.payload, dict) else {}
    return SimpleNamespace(verb=a.verb, subject=subject_of(a), operands=ops)


def test_a_thing_with_no_opening_event_prompts_nothing():
    w0 = P.tiny_world()
    origin, dep = _unrelated(w0)
    q = Question("q", "claim_landed", (), "claim_other", occasions=(("rec_nobody_opened", "writ"),),
                 classes=(("rec_nobody_opened", "Record"),))
    w, d = _world(w0, q, origin, dep)
    a = Act(id="a_want", actor=ACTOR, verb="comply", payload={"subject": "rec_nobody_opened"}, scene=SCENE)
    out = _fold_one(w, d, a)
    assert out and prompt_of(w, a) is None, (prompt_of(w, a), [e.causes for e in out])
    assert all(e.causes == [a.id] for e in out), [e.causes for e in out]


def test_a_class_the_act_does_not_form_on_prompts_nothing():
    """One man carried as `Disputant` and as something a wound opens, whichever is stamped first: a `challenge` answers his quarrel, not his wound."""
    failures = []
    for beside in ("Wounded", "Person"):
        for first in (True, False):
            w0 = P.tiny_world()
            wound = _opening(w0, "ev_wound", "body.changed", "p_mid")
            origin, dep = _unrelated(w0)
            q = Question("q", "claim_landed", (), "claim_other", classes=(("p_mid", beside), ("p_mid", "Disputant"))[::1 if first else -1])
            w, d = _world(w0, q, origin, dep, wound)
            a = Act(id="a_call", actor=ACTOR, verb="challenge", payload={"subject": "p_mid"}, scene=SCENE)
            out = _fold_one(w, d, a)
            if not (out and prompt_of(w, a) is None and all(wound.id not in e.causes for e in out)):
                failures.append((beside, first, prompt_of(w, a), [e.causes for e in out]))
    assert not failures, failures


def test_a_vacancy_is_opened_by_the_dismissal_that_made_it_and_not_by_an_older_death():
    """A dismissal closes the holding of the seat, so its Event names that edge's id; the death of an earlier holder names the seat's own. A prisoner of the seat set free since is no
    part of its vacancy."""
    w0 = P.tiny_world()
    w0.add_tenure(Tenure("t_dismissed", "p_other", "off_duke", "hold", since=0, until=0))
    w0.add_tenure(Tenure("t_prisoner", "p_king", "off_duke", "detain", since=0))
    death, dismissal, freed = (_opening(w0, eid, "tenure.closed", thing) for eid, thing in (("ev_death", "off_duke"), ("ev_dismissal", "t_dismissed"), ("ev_freed", "t_prisoner")))
    origin, dep = _unrelated(w0)
    q = Question("q", "claim_landed", (), "claim_other", classes=(("off_duke", "Office"),))
    w, d = _world(w0, q, origin, dep, death, dismissal, freed)
    a = Act(id="a_fill", actor=ACTOR, verb="confer", payload={"subject": "off_duke", "to": "p_mid"}, scene=SCENE)
    out = _fold_one(w, d, a)
    assert out and prompt_of(w, a) == dismissal.id, (prompt_of(w, a), [e.causes for e in out])
    oath = Act(id="a_oath", actor=ACTOR, verb="oblige", payload={"subject": "off_duke"}, scene=SCENE)
    out = _fold_one(w, d, oath)
    assert out and prompt_of(w, oath) is None, "an oath to the seat was laid to the fall of a man who held it once"


def test_the_opening_is_the_latest_thing_that_opened_it():
    """A ravage long mended is not what wore the site this season, nor a capture he was freed from what holds the man now; a custody is named by its edge."""
    failures = []
    for verb, cls, thing, earlier, later in (
            ("restore", "Worn", "site_seam", ("site.ravaged", "site_seam"), ("condition.worn", "site_seam")),
            ("interrogate", "Detainee", "p_mid", ("person.captured", "t_old_custody"), ("arrest.made", "t_custody")),
            ("interrogate", "Detainee", "p_mid", ("arrest.made", "t_old_custody"), ("matter.determined", "t_custody"))):
        w0 = P.tiny_world()
        for tid in ("t_old_custody", "t_custody"):
            w0.add_tenure(Tenure(tid, "p_mid", "off_duke", "detain", since=0))
        old, new = _opening(w0, "ev_old", *earlier), _opening(w0, "ev_new", *later)
        origin, dep = _unrelated(w0)
        w, d = _world(w0, Question("q", "claim_landed", (), "claim_other", classes=((thing, cls),)), origin, dep, old, new)
        a = Act(id="a_latest", actor=ACTOR, verb=verb, payload={"subject": thing}, scene=SCENE)
        out = _fold_one(w, d, a)
        if not (out and prompt_of(w, a) == new.id):
            failures.append((verb, earlier, later, prompt_of(w, a), [e.causes for e in out]))
    assert not failures, failures


def test_a_standing_want_prompts_nothing_and_an_unfolded_act_has_none():
    q = Question("q", "need", (), "amb")
    w, d = _world(P.tiny_world(), q)
    a = Act(id="a_need", actor=ACTOR, verb="work", payload={"subject": "site_seam"}, scene=SCENE)
    assert prompt_of(w, a) is None
    out = _fold_one(w, d, a)
    assert out and prompt_of(w, a) is None and all(e.causes == [a.id] for e in out)


@pytest.mark.stretches(2)
def test_in_a_season_no_prompt_names_a_later_event_and_standing_wants_name_none():
    from engine.season.boot.realm import build_realm
    w = build_realm(0)
    SeasonDriver(w).season(P.chooser(w, verbs=resolvable_verbs()), question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    position = {e.id: i for i, e in enumerate(w.log)}
    by_id = {e.id: e for e in w.log}
    own = {}
    for e in w.log:
        for c in e.causes[:1]:
            if c in w.acts:
                own.setdefault(c, position[e.id])
    prompted = wants = 0
    for aid, first in own.items():
        a = w.acts.get(aid)
        p = prompt_of(w, a)
        sc = w.acts.scene_of(aid)
        q = getattr(sc, "occasion", None)
        if p is not None:
            # an engine-formed act names the act that formed it, which is no Event: that act's own first Event comes no later than this one
            assert (own.get(p, first) <= first) if p in w.acts else (position[p] < first), (a.verb, p)
            prompted += 1
        if q is not None and q.source == "need":
            if p is None:
                wants += 1
            elif p in w.acts:       # FIELDWORK: a call on whoever they rode to see is prompted by their own ride, and a pressing by their own visit; no Event opened either
                assert (w.acts.get(p).actor, a.verb) == (a.actor, "interview") and w.acts.get(p).verb in ("move", "interview"), (a.verb, p)
            else:
                # a want may be prompted only by the Event that opened a thing the act names: the Event's receipts name one of the act's operands
                named = {v for v in a.payload.values() if isinstance(v, str)} if isinstance(a.payload, dict) else set()
                named |= {t.id for t in w.tenures if (t.kind == "hold" and t.object in named) or (t.kind in RESTRAINT_KINDS and t.subject in named)}      # or the holding of it, or its custody
                # or, for one called to it who canvasses beforehand, that set the day of a motion concerning somebody the act names
                day = next((w.dates[c.subject] for c in by_id[p].changes if c.subject in w.dates), {})
                canvassed = a.verb == "tell" and a.actor in day.get("called", ()) and named & {*day["called"], day["caller"], day["against"], day.get("heir")}
                assert named & {c.subject for c in by_id[p].changes} or canvassed, (a.verb, a.payload, p)
    assert prompted >= 20 and wants >= 1, (prompted, wants)
