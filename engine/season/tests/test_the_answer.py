"""v17 M.D3 (DAYS-ANSWER): GOING TO SOMEONE ASKS FOR THEIR DAY, AND THEY ANSWER. The worlds are `probes.tiny_world` and hand-written choosers; none needs more than two seasons."""

from __future__ import annotations

import random
from dataclasses import replace

import pytest

from ..data.days import LATER, NO, YES
from ..data.matrix import Step, WriteClass
from ..data.fixtures import DEFAULT_FIXTURES
from ..data.rosters import APPROACH_DEFERRED, APPROACH_LAPSED, APPROACH_REFUSED, BIRTH_REFUSED, SEEN_PREDICATE, FOLD_INELIGIBLE, PURSUITS
from ..data.verbs import align
from ..decision.choose import Request, answer_request, refused_for_birth, settle_requests
from ..boot.realm import build_realm
from ..data.days import WROTE
from ..harness import chronicle as CH, probes as P
from ..harness.act_render import Words
from ..loop import deliberate as DEL
from ..loop.driver import SeasonDriver, mint_token
from ..epistemic import Seen
from ..queries import person_q as PQ, world_q
from ..queries.person_q import projected_axes
from ..state.ids import draw_factory
from ..state.carriers import Act, Asked, Claim, Scene, Tenure, Underway
from ..state.world import canonical, decode, encode

A, B, C = "p_other", "p_mid", "p_low"       # three who stand in one settlement


def _tie(who, to, n=0):
    return Act(f"a_{who}_{to}_{n}", who, "tie", payload={"subject": to, "to": to})


def _busy(who, n):
    """`n` things of their own that take a day each."""
    return [Act(f"a_{who}_own_{k}", who, "survey", payload={"subject": f"x_{k}"}) for k in range(n)]


def _town(*callers):
    """The world, in which each caller has heard of `B`: nobody makes a bond with someone he knows nothing of."""
    w = P.tiny_world()
    for pid in callers or (A,):
        w.persons[pid].ledger.append(Claim(f"c_knows_{pid}", pid, B, "seen", True, w.tick, "firsthand", 100, "own"))
    return w


class Run:
    """A driver over `plan(pid, lap) -> [Act]`; `said` overrides the computed answer; `left` is what each was told they may still start, by (season, lap)."""

    def __init__(self, w, plan, said=None):
        self.w, self.d, self.left = w, SeasonDriver(w), {}

        def choose(p, v, s, ask):
            self.left[p.id, w.tick, self.d.lap] = ask().talks      # v19 FREE WORDS: these meetings are small ones
            return plan(p.id, self.d.lap)
        if said is not None:
            choose.answer = lambda p, v, act: said(p.id, act)
        self.choose = choose

    def season(self):
        self.d.season(self.choose, None, contest_max_depth=1)
        return self

    def events(self, kind):
        return [e for e in self.w.log if e.kind == kind]


def _grudge(w, who, toward):
    w.persons[who].stance.append((toward, -5.0, 5.0))


def test_a_grudge_is_a_no_that_costs_the_asker_the_day_and_no_count_and_both_remember():
    w = _town()
    _grudge(w, B, A)
    r = Run(w, lambda pid, lap: [_tie(A, B, lap)] if pid == A and lap in (0, 1) else [])
    seen = {}
    release = r.d.resolve
    r.d.resolve = lambda t, acts, depth, scenes=None: (seen.setdefault(r.d.lap, {k: set(x) for k, x in r.d._busy.items()}), release(t, acts, depth, scenes=scenes))[1]
    r.season()
    no, = r.events(APPROACH_REFUSED)
    assert (no.day, no.degree, no.changes) == (1, None, []) and len(w.acts) == 1, "once: the second asking is not made while nothing new is heard"
    assert r.left[A, 0, 0] == r.left[A, 0, 1] == r.left[A, 0, 4], r.left
    assert seen[0].get(A) == {1} and not seen[0].get(B), seen[0]
    holders = {pid for pid, p in w.persons.items() if any(c.predicate == APPROACH_REFUSED for c in p.ledger)}
    assert holders == {A, B}, holders
    assert not [e for e in w.log if e.kind.startswith("tie.")], "the act itself is not folded"


@pytest.mark.parametrize("news,asked_again", [(None, False), (dict(source="firsthand", doer=A), False), (dict(source="told_by", chain=(C,)), True)])
def test_the_no_stands_into_the_next_season_until_somebody_elses_news(news, asked_again):
    """Nothing heard, a claim of the asker's own doing, and word from a third person."""
    w = _town()
    _grudge(w, B, A)
    r = Run(w, lambda pid, lap: [_tie(A, B, w.tick)] if pid == A and lap == 0 else []).season()
    if news:
        w.persons[A].ledger.append(Claim("c_news", A, B, "seen", True, w.tick, confidence=100, visibility="own", lap=1, **news))
    r.season()
    assert len(r.events(APPROACH_REFUSED)) == 1 + asked_again


def test_leaving_custody_does_not_lift_another_persons_no():
    """He was let out this season, before he asked: a refusal by a rule he met in custody is lifted on release, and B's no is not."""
    w = _town()
    _grudge(w, B, A)
    held = Tenure("t_let_out", A, "off_duke", "detain", since=0)
    w.add_tenure(held)
    held.until = 0
    r = Run(w, lambda pid, lap: [_tie(A, B, lap)] if pid == A and lap in (0, 1) else []).season()
    assert len(r.events(APPROACH_REFUSED)) == 1


def test_the_no_stands_in_a_saved_game_as_in_one_played_on():
    """The world saved after the season of the no and read back is asked nothing again, and ends as the one that was never saved."""
    ask = lambda w: lambda pid, lap: [_tie(A, B, w.tick)] if pid == A and lap == 0 else []
    w = _town()
    _grudge(w, B, A)
    r = Run(w, ask(w)).season()
    saved = decode(encode(w)).world
    r.season()
    again = Run(saved, ask(saved)).season()
    assert len(r.events(APPROACH_REFUSED)) == len(again.events(APPROACH_REFUSED)) == 1
    assert saved.content_hash() == w.content_hash()


def test_with_no_day_left_the_answer_is_another_day_and_the_count_falls_only_when_it_is_held():
    w = _town()
    r = Run(w, lambda pid, lap: ([_tie(A, B)] if pid == A else _busy(B, 18) if pid == B else []) if lap == 0 else []).season()
    put_off, = r.events(APPROACH_DEFERRED)
    assert put_off.day == 1 and not w.booked
    held = [a for a in w.acts if a.verb == "tie" and a.day != 1]
    assert [a.day for a in held] == [19], "the first day of the next stretch"
    assert [e.day for e in w.log if held[0].id in e.causes and not e.kind.startswith("claim.")][:1] == [19]
    assert r.left[A, 0, 1] == r.left[A, 0, 0] - 1, "one of the five small meetings is held back while it is promised"
    assert r.d._spent[A, "talk"] == 1


def test_a_meeting_put_off_from_the_last_stretch_is_held_next_season_and_is_state():
    w = _town()
    r = Run(w, lambda pid, lap: ([_tie(A, B)] if pid == A else _busy(B, 18) if pid == B else []) if (w.tick, lap) == (0, 4) else []).season()
    b, = w.booked
    assert (b["season"], b["day"], b["asker"], b["asked"]) == (1, 1, A, B)
    assert r.d._spent.get((A, "talk"), 0) == 0
    told = w.content_hash()
    back = decode(encode(w), w.fixtures).world
    assert canonical(back.booked) == canonical(w.booked), "it is saved with the world"
    w.booked[0]["day"] = 2
    assert w.content_hash() != told, "and hashed"
    w.booked[0]["day"] = 1
    r.season()
    assert not w.booked and r.left[A, 1, 0] == r.left[A, 0, 0] - 1
    assert r.d._spent[A, "talk"] == 1, "and it is one of that season's five"


def test_a_yes_takes_the_day_of_both_and_moves_to_the_first_both_have_free():
    w = _town()
    r = Run(w, lambda pid, lap: ([_tie(A, B)] if pid == A else _busy(B, 3) if pid == B else []) if lap == 0 else [], lambda pid, act: YES)
    days = {}
    resolve = r.d.resolve
    r.d.resolve = lambda t, acts, depth, scenes=None: (days.setdefault(r.d.lap, {k: set(x) for k, x in r.d._busy.items()}), resolve(t, acts, depth, scenes=scenes))[1]
    r.season()
    assert [a.day for a in w.acts if a.verb == "tie"] == [4]
    assert days[0][A] == {4} and days[0][B] == {1, 2, 3, 4}, "he had not set out, so waiting costs him nothing"
    assert r.d._spent[A, "talk"] == 1 and (B, "talk") not in r.d._spent, "being asked spends none of theirs"


def test_a_promised_meeting_lapses_when_one_of_them_cannot_be_met_and_the_other_learns_why():
    for how, why in (("dies", "dead"), ("held", "held"), ("goes", "elsewhere"), ("asker goes", "elsewhere")):
        w = _town()
        r = Run(w, lambda pid, lap: ([_tie(A, B)] if pid == A else _busy(B, 18) if pid == B else []) if lap == 0 else [])
        fall_due, missing = r.d.fall_due, A if how == "asker goes" else B

        def between(t, day):
            if day == 19 and w.booked:
                if how == "dies":
                    w.persons.pop(B)
                elif how == "held":
                    w.add_tenure(Tenure("t_cell", B, "off_duke", "detain", since=w.tick))
                else:
                    next(t for t in w.persons[missing].tenures if t.kind == "contain" and t.live).until = w.tick
                w.discard_caches()
            return fall_due(t, day)
        r.d.fall_due = between
        r.season()
        gone, = r.events(APPROACH_LAPSED)
        assert gone.day == 19 and not w.booked and r.d._spent.get((A, "talk"), 0) == 0, how
        assert [c.value for c in w.persons[B if missing == A else A].ledger if (c.subject, c.predicate) == (missing, APPROACH_LAPSED) and c.value is not True] == [why], how


def test_force_asks_nobody_and_neither_does_a_word_in_passing():
    w = P.tiny_world()
    asked = []
    r = Run(w, lambda pid, lap: [Act("a_f", A, "fight", payload={"subject": B}), Act("a_t", A, "tell", payload={"subject": "S", "to": C})] if (pid, lap) == (A, 0) else [],
            lambda pid, act: asked.append((pid, act.verb)) or NO).season()
    assert not asked and not r.events(APPROACH_REFUSED)


def test_a_meeting_that_means_force_asks_nobody_whatever_else_is_done_in_it():
    from ..state.carriers import Scene
    w = _town()
    asked = []
    r = Run(w, lambda pid, lap: [Scene("sc_x", A, [_tie(A, B), Act("a_f", A, "fight", payload={"subject": B})])] if (pid, lap) == (A, 0) else [],
            lambda pid, act: asked.append(pid) or NO).season()
    assert not asked and {a.verb for a in w.acts} >= {"tie", "fight"} and not r.events(APPROACH_REFUSED)


def test_a_meeting_is_not_moved_past_the_day_one_of_them_sets_out(monkeypatch):
    from ..queries import world_q
    monkeypatch.setattr(world_q, "road_days", lambda *a, **k: 10)        # the little world has one town: it is a road he goes on, not a walk across it
    w = _town()
    r = Run(w, lambda pid, lap: ([_tie(A, B)] if pid == A else [Act("a_go", B, "move", payload={"subject": "S"})] if pid == B else []) if lap == 0 else [],
            lambda pid, act: YES).season()
    assert len(r.events(APPROACH_DEFERRED)) == 1, "day 2 is free for both, and one of them has left by then"
    assert r.left[B, 0, 1] == 5


@pytest.mark.parametrize("busy", [0, 18])
def test_someone_who_has_left_town_asks_nobody_there(monkeypatch, busy):
    from ..queries import world_q
    monkeypatch.setattr(world_q, "road_days", lambda *a, **k: 10)        # as above: a road out of the one town
    w = _town()
    _grudge(w, B, A)
    asked = []
    r = Run(w, lambda pid, lap: ([Act("a_go", A, "move", payload={"subject": "S"}), _tie(A, B)] if pid == A else _busy(B, busy) if pid == B else []) if lap == 0 else [],
            lambda pid, act: asked.append(pid) or NO).season()
    assert not asked and not r.events(APPROACH_REFUSED) and not w.booked


@pytest.mark.parametrize("said", [NO, LATER, YES])
def test_nobody_answers_from_the_grave(said):
    w = _town()
    r = Run(w, lambda pid, lap: ([*_busy(A, 2), _tie(A, B)] if pid == A else [Act("a_c", C, "survey", payload={"subject": "x"})] if pid == C else []) if lap == 0 else [], lambda pid, act: said)
    resolve = r.d.resolve
    r.d.resolve = lambda t, acts, depth, scenes=None: (r.d.day == 3 and w.persons.pop(B, None), resolve(t, acts, depth, scenes=scenes))[1]
    r.season()
    gone, = r.events(APPROACH_LAPSED)
    assert gone.day == 3 and not w.booked and not r.events(APPROACH_REFUSED) and not r.events(APPROACH_DEFERRED)
    assert A not in r.d._refused or not any(v[-1] for v in r.d._refused[A].values()), "and it is no one's no"


def test_what_a_man_had_planned_before_he_was_marched_off_nobody_refused_him():
    w = _town()
    r = Run(w, lambda pid, lap: _busy(A, 3) if pid == A and lap == 0 else [])
    resolve = r.d.resolve

    def marched_off(t, acts, depth, scenes=None):
        if r.d.day == 3:
            w.persons[A].under_way = Underway(Act("a_march", C, "march", payload={"subject": "S"}), None, "S", (0, 2), (3, 1), to="S")
        return resolve(t, acts, depth, scenes=scenes)
    r.d.resolve = marched_off
    r.season()
    assert [e.day for e in r.events(FOLD_INELIGIBLE)] == [3], "he was not there to do it"
    assert not any("x_2" in str(k) for k in r.d._refused.get(A, ())), "and it is not closed to him, as what a rule refused is"


def test_a_meeting_of_two_things_lapses_once():
    w = _town()
    scene = Scene("sc_two", A, [replace(_tie(A, B, n), scene="sc_two", form="met", day=1) for n in range(2)], asked=Asked(B, YES, (0, 1), 1, world_q.home_settlement(w, A)))
    w.persons.pop(B)
    d = SeasonDriver(w)
    w.step, w.frozen = Step.RESOLVE, False
    out = d.resolve(mint_token(w, WriteClass.ACTS), list(scene.acts), 1, scenes={"sc_two": scene})
    assert [e.kind for e in out] == [APPROACH_LAPSED]


def test_a_promise_that_lapses_after_the_world_is_loaded_is_still_told():
    w = _town()
    Run(w, lambda pid, lap: ([_tie(A, B)] if pid == A else _busy(B, 18) if pid == B else []) if lap == 4 else []).season()
    back = decode(encode(w), w.fixtures).world
    back.persons.pop(B)
    asking = back.acts.get(back.booked[0]["act"])
    assert back.acts.scene(asking.scene) is not None, "and what the asker had gone for is saved with it"
    r = Run(back, lambda pid, lap: []).season()
    assert len(r.events(APPROACH_LAPSED)) == 1
    assert "dead" in [c.value for c in back.persons[A].ledger if c.predicate == APPROACH_LAPSED]


def test_a_rules_refusal_is_let_go_with_the_season_and_a_persons_no_is_not():
    w = _town()
    _grudge(w, B, A)
    r = Run(w, lambda pid, lap: [_tie(A, B), Act("a_x", A, "survey", payload={"subject": "nowhere"})] if (pid, w.tick, lap) == (A, 0, 4) else []).season()
    assert sorted(v[-1] for v in r.d._refused[A].values()) == [False, True]
    kept, deliberate = [], r.d.deliberate
    r.d.deliberate = lambda *a: (kept.append([v[-1] for v in r.d._refused.get(A, {}).values()]), deliberate(*a))[1]
    r.season()
    assert kept[0] == [True]


def test_an_asker_who_dies_before_asking_leaves_the_other_their_day():
    w = _town()
    r = Run(w, lambda pid, lap: ([_tie(A, B)] if pid == A else _busy(B, 18) if pid == B else []) if lap == 0 else [])
    resolve = r.d.resolve
    r.d.resolve = lambda t, acts, depth, scenes=None: (r.d.lap == 0 and w.persons.pop(A, None), resolve(t, acts, depth, scenes=scenes))[1]
    r.season()
    assert not w.booked and max(r.d._busy[B]) == 18


def test_two_callers_for_one_day_get_the_same_answers_whatever_order_people_are_stored_in(monkeypatch):
    def run(shuffle):
        w = _town(A, C, "p_high")
        monkeypatch.setattr(DEL, "deliberation_order", lambda w: random.Random(shuffle).sample(list(w.persons.values()), len(w.persons)))
        r = Run(w, lambda pid, lap: ([_tie(pid, B)] if pid in (A, C, "p_high") else _busy(B, 17) if pid == B else []) if lap == 0 else [], lambda pid, act: YES).season()
        return sorted((a.actor, a.day) for a in w.acts if a.verb == "tie"), len(r.events(APPROACH_DEFERRED)), w.content_hash()
    got = [run(n) for n in range(4)]
    assert all(x == got[0] for x in got) and got[0][1] == 2, got[0]
    assert sorted(day for _who, day in got[0][0]) == [1, 1, 18, 19, 20], "one on the day left, the others on the first two of the next stretch"


def test_the_score_is_the_one_they_already_have():
    w, fx = P.tiny_world(), DEFAULT_FIXTURES
    assert answer_request(w.persons[B], None, _tie(A, B), fx) == YES, "a stranger with an ordinary matter is received"
    _grudge(w, B, A)
    assert answer_request(w.persons[B], None, _tie(A, B), fx) == NO
    assert answer_request(w.persons[B], None, _tie(C, B), fx) == YES, "the grudge is toward one person"


def test_a_cohort_gives_no_day_and_never_puts_anyone_off():
    full = {(0, day) for day in range(1, 19)}
    got = settle_requests([Request("s", A, "coh", (3,), YES, True)], {A: {(0, 3)}, "coh": set(full)}, DEFAULT_FIXTURES, 0, 18)
    assert got == {"s": (YES, (0, 3))}
    assert settle_requests([Request("s", A, B, (3,), LATER)], {A: {(0, 3)}, B: set()}, DEFAULT_FIXTURES, 0, 18) == {"s": (LATER, (0, 19))}


def test_a_meeting_put_off_keeps_its_nameless_acts_apart_and_holds_back_what_is_written_in_it():
    from ..state.carriers import Scene
    w, wrote = _town(), {}
    acts = [_tie(A, B), Act("a_n1", A, "utter", payload={"said": "x"}), Act("a_n2", A, "utter", payload={"said": "y"}), Act("a_p", A, "petition", payload={"subject": "p_far", "to": "p_far"})]
    r = Run(w, lambda pid, lap: ([Scene("sc_x", A, acts)] if pid == A else _busy(B, 18) if pid == B else []) if lap == 0 else [])
    inner = r.choose

    def choose(p, v, s, ask):
        wrote[p.id, r.d.lap] = ask().wrote
        return inner(p, v, s, ask)
    w.fixtures = w.fixtures.sweep("interactions_per_scene", 4)
    r.choose = choose
    r.season()
    assert sorted(a.payload["said"] for a in w.acts if a.verb == "utter" and a.day == 19) == ["x", "y"]
    assert wrote[A, 1] == wrote[A, 0] - 1


@pytest.mark.parametrize("load", (False, True))
def test_a_meeting_put_off_keeps_why_he_set_out_through_a_save(load):
    from ..state.carriers import Question, Scene
    why = Question(id="q_x", source="claim_landed", referents=(B,), about="c_x")
    w = _town()

    def plan(pid, lap):
        return [Scene("sc_x", A, [_tie(A, B)], occasion=why, forgone=(("tie", B, 1.0),))] if (pid, lap) == (A, 4) else _busy(B, 18) if (pid, lap) == (B, 4) else []
    Run(w, plan).season()
    if load:
        w = decode(encode(w), w.fixtures).world
    Run(w, lambda pid, lap: []).season()
    held, = [a for a in w.acts if a.verb == "tie" and w.acts.scene_of(a.id) is not None and w.acts.scene_of(a.id).asked.said == YES]
    sc = w.acts.scene_of(held.id)
    assert (sc.occasion, sc.forgone) == (why, (("tie", B, 1.0),))


@pytest.mark.parametrize("said", [NO, LATER])
def test_a_plot_joined_to_a_friendship_gives_its_scene_back_when_he_is_not_seen(said):
    """v19 FREE WORDS: a plot joining a small meeting makes it a scene; refused or put off, what is left is the friendship, which spends a small meeting and no scene."""
    w = _town()
    plot = Act("a_plot", A, "conspire", payload={"subject": "p_high", "to": B})
    r = Run(w, lambda pid, lap: [Scene("s_two", A, [_tie(A, B), plot])] if (pid, lap) == (A, 0) else [], lambda pid, act: said).season()
    assert all(n >= 0 for n in r.d._spent.values()), r.d._spent
    if said == NO:
        assert r.d._spent.get((A, "met"), 0) == 0 == r.d._spent.get((A, "talk"), 0), r.d._spent      # not seen: neither is spent
    else:
        assert r.d._spent.get((A, "met"), 0) == 1, r.d._spent      # put to another day of this season, held then with its plot


def _keeps_the_caste(w, who, caller, born="southern_einhir"):
    """`who` is for the caste, has seen `caller` for a southerner and owes them no other dislike."""
    p = w.persons[who]
    p.sides = {"caste": "keep"}
    p.ledger.append(Claim(f"c_born_{caller}", who, "Hh", SEEN_PREDICATE, Seen(stratum="speech", marks=(born,), who=caller), w.tick, "firsthand", 100, "own"))


def test_a_no_for_somebodys_birth_says_so_and_they_and_whoever_was_there_remember_it():
    """ED-FA-0176. FALSIFIERS: one who is for the caste turns a southerner away and nobody learns why; the reason is given for a no that birth did not decide (a grudge beside it, a northerner, one who would end the
    caste); the
    wrong is held against the one turned away, or about what was asked for; the sentence names the wrong one as having said no; the no of somebody played is given a reason."""
    def asked(prepare, said=None):
        w = _town()
        prepare(w)
        r = Run(w, lambda pid, lap: [_tie(A, B)] if pid == A and not lap else [], said).season()
        return w, len(r.events(APPROACH_REFUSED)), r.events(BIRTH_REFUSED)
    w, noes, why = asked(lambda w: _keeps_the_caste(w, B, A))
    assert noes == len(why) == 1
    mine = [c for c in w.persons[A].ledger if c.predicate == BIRTH_REFUSED]
    assert {(c.subject, c.touched) for c in mine} == {(B, A), (A, A)}, mine      # what B did to A, and what was done to A
    said = Words(w, CH.telling(), {pid: p.name for pid, p in w.persons.items()}).act(w.acts.get(why[0].causes[0]), BIRTH_REFUSED)
    assert said.index(w.persons[B].name) < said.index("turned") < said.index(w.persons[A].name), said
    assert PQ._harms(w.persons[A], B)[0] < 0 == PQ._harms(w.persons[A], "p_x")[0]
    assert asked(lambda w: (_keeps_the_caste(w, B, A), _grudge(w, B, A)))[1:] == (1, []), "a grudge would have been no enough"
    assert asked(lambda w: _keeps_the_caste(w, B, A, "northern_einhir"))[1:] == (0, [])
    assert asked(lambda w: (_keeps_the_caste(w, B, A), setattr(w.persons[B], "sides", {"caste": "end"})))[1:] == (0, [])
    assert asked(lambda w: _keeps_the_caste(w, B, A), lambda who, act: "no")[1:] == (1, []), "a reason was put in a player's mouth"


def test_a_letter_refused_for_somebodys_birth_says_so():
    """ED-FA-0176. FALSIFIERS: a post, or a place in a house, refused by letter gives no reason; what is asked for is remembered as the one who refused; nobody in the room learns it."""
    for verb, liking in (("commit", 1), ("confer", 0)):
        w = build_realm(0)
        king = next(t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object == "off_king")
        seat = next(o for o in sorted(w.offices) if o.startswith("off_") and w.offices[o].conferral == "appointed" and world_q.may_fill(w, king, "off_king", w.offices[o]))
        for t in w.tenures:
            if t.kind == "hold" and t.object == seat and t.live:
                t.until = w.tick
        w.discard_caches()
        what = {"commit": "fac_guilds", "confer": seat}[verb]

        def letter_to(to):
            return Act("a_letter", king, verb, payload={"subject": what, "to": to}, form=WROTE, sent_to=to, via="off_king" if verb == "confer" else None)
        asked = world_q.members(w, what) if verb == "commit" else [p for p in sorted(w.persons) if not w.persons[p].is_cohort and not w.seat_holds(p) and world_q.may_sit(w, p)]
        asked = [p for p in asked if p != king and not world_q.stand_together(w, king, p)]
        for pid in asked:
            _keeps_the_caste(w, pid, king)
            w.persons[pid].stance = [(king, liking, 5)]
        to = next(p for p in asked if answer_request(w.persons[p], None, letter_to(p), w.fixtures) == NO and refused_for_birth(w.persons[p], letter_to(p), w.fixtures))
        letter = letter_to(to)
        r = Run(w, lambda pid, lap: [letter] if (pid, lap) == (king, 0) else []).season()
        assert letter.payload.get("answered") == "no", letter.payload
        assert len(r.events(BIRTH_REFUSED)) == 1
        holds = {pid: [(c.subject, c.touched) for c in p.ledger if c.predicate == BIRTH_REFUSED] for pid, p in w.persons.items()}
        holds = {pid: h for pid, h in holds.items() if h}
        assert king in holds and set(holds) - {king, to} and {x for h in holds.values() for x in h} == {(to, king), (king, king)}, holds


def test_whoever_would_never_go_asking_questions_still_hears_one():
    """To be asked is not to ask. Somebody whose whole bent is against it receives a stranger with a question; a grudge still shuts the door. CONTROL: what is done WITH them goes by their own bent."""
    w = P.tiny_world()
    fx, p, draw = w.fixtures.sweep("line_holds", 1.0), w.persons[B], draw_factory(0, lambda: 0)
    bent = lambda verb: min(PURSUITS, key=lambda x: sum(v * align(verb, ax) for ax, v in projected_axes(replace(p, pursuits={x: 1.0})).items()))
    p.pursuits, p.lines = {bent("interview"): 1.0}, ("interview",)
    assert sum(v * align("interview", ax) for ax, v in projected_axes(p).items()) < 0
    ask = Act("a_q", A, "interview", payload={"subject": B, "on": B}, day=1)
    assert answer_request(p, None, ask, fx, draw) == YES
    p.pursuits = {bent("tie"): 1.0}
    assert answer_request(p, None, _tie(A, B), fx) == NO
    p.stance.append((A, -1, 1))
    assert answer_request(p, None, ask, fx, draw) == NO
