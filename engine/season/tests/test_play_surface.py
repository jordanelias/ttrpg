"""B34.01 -- THE GATE TESTS OF THE PLAYER SURFACE (`proposals/11_GO_player_surface_contract_B.md` "Build order and tests" 1; one file, `IS-B3` part 2 §6.1), and the later
B34 items' tests below them. The §3 own-outcome test is `test_play_surface_own_outcome.py`.

  * `test_transcript_hash_equals_plain_run` (gate 1) -- the transcript `harness/play_surface.py` prints for the seated person ends at the
    `content_hash` of the plain run on the same seed (seeds 0-2, one season): the surface reads and writes nothing. Lands green at B34.04.
  * `test_offer_rows_follow_make_ranker_and_watch_terms` (gate 2) -- for each deliberation, `offer(p, v).rows` is the order `make_ranker`
    gave, and each row's `terms` is what CHAR's `watch` hook reported for it; and a planted claim that changes his belief about ONE subject
    changes `odds` for acts on that subject only. Lands green at B34.02.
  * `test_account_prior_teller_unattributed` (gate 4) -- `account(p, since)` over a hand-built ledger: a told claim reads `own=False` with
    `claim.teller` set, two claims on one cell give the later row a `prior`, an event-kind deposit with no doer reads `unattributed=True`.
    Lands green at B34.03.
  * `test_withheld_rows_are_own_state_only` (gate 5) -- a withheld row names only an own-state conjunct (`OWN_STATE_STEMS`), of a verb whose
    cell asks one; no verb whose requirement is the world's appears. Lands green at B34.02.

THE READERS EXIST (`situation`, `offer`, `account`, and the runner's `--seed/--person/--seasons` command). `offer` takes the `fx`, `verbs` and `draw` `make_ranker`
needs beside `(p, v)` (its source's two-argument form had no way to reach them), so this file's one call of it is `_offer`, below.

The planted-claim arm of gate 2 stands a believer's odds in for `View.odds` (a closure over the planted ledger): the claim-to-odds law is
`seam/wrappers/sigma.py::believed_chance`'s and `test_odds_of.py`'s; this arm asks only that `offer` routes the View's answer to the row
of the act it prices, subject by subject.
"""
from __future__ import annotations

import dataclasses
import json
import io
import re
from types import SimpleNamespace

import pytest

from ..data.fixtures import DEFAULT_FIXTURES, REALM_FIXTURES
from ..boot.realm import build_realm
from ..data.requires import OWN_STATE_STEMS
from ..data.rosters import NEWCOMER_PREFIX
from ..data.verbs import VERB_TABLE
from ..decision import options as O
from ..decision.choose import _writing_bands
from ..harness import populated as POP
from ..harness import probes as P
from ..harness.play_surface import creation_lines, person_called, serve
from ..loop.driver import SeasonDriver, resolvable_verbs
from ..queries.person_q import CAPABILITY_CLAIM
from ..queries.world_q import questions_for
from ..state.ids import draw_factory
from ..state.carriers import Act, Claim, Person, View

SEATED = "p_npc_001"


_CHOOSER = {}       # the fixtures and the draw `_deliberations`' chooser was built with: what the sheet is built from (`(p, v)` cannot reach them)


def _offer(p, v, asked_index=0):
    """The one call of `decision/sheet.py::offer` this file makes: the sheet `development_space` builds for `(p, v)` with the chooser's own `fx`, `verbs` and `draw`, ranked on question `asked_index`, and its offer."""
    from ..decision.sheet import development_space, offer
    got: list = []
    ask = (lambda s: asked_index) if asked_index else None
    development_space(_CHOOSER["fx"], lambda who, verb, subj: f"{who}:{verb}:{subj}", lambda sheet: (got.append(sheet), [])[1], _CHOOSER["verbs"], _CHOOSER["draw"], ask=ask)(p, v, None, lambda: 5)
    return offer(p, got[0])


def _deliberations(seed: int, per_person=None, limit: int = 10 ** 9, overlay=None):
    """One season of the plain realm run (`populated.run`'s composition), the chooser built with CHAR's `watch` hook. For each deliberation that
    formed a candidate set, `per_person(p, v, ranked, terms)` is called inside the chooser call, so `v.odds` still closes over the
    barrier's world. Writes nothing the plain run does not. Returns how many deliberations it was called for. `overlay(w)` is called once on the
    built world before the first season (a `Fixtures` sweep, as `scenarios.run`'s `on_build`)."""
    w = build_realm(seed)
    if overlay is not None:
        overlay(w)
    d = SeasonDriver(w)
    seen: list = []
    _CHOOSER.update(fx=w.fixtures, verbs=resolvable_verbs(), draw=draw_factory(w.world_seed, lambda: w.tick))

    def hook(p, q, ranked, terms, sampled):
        # `make_ranker` RETURNS the sampled order (`rank`'s value, the order the chooser packs and the player's sheet shows), so a row is read in
        # that order, each with the `terms` the hook reported for the same candidate (`terms` is parallel to `ranked`, which is not the sampled order).
        by = {id(c): t for c, t in zip(ranked, terms)}
        seen.append((list(sampled), [by[id(c)] for c in sampled]))
    real = P.chooser(w, verbs=_CHOOSER["verbs"], watch=hook)
    n = 0

    def choose(p, v, s, ask_budget):
        nonlocal n
        before = len(seen)
        out = real(p, v, s, ask_budget)
        if len(seen) > before and n < limit:
            n += 1
            per_person(p, v, *seen[-1])
        return out
    d.season(choose, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    return n


# -- gate 1 ----------------------------------------------------------------------------------------------------

@pytest.mark.stretches(2)
@pytest.mark.slow
@pytest.mark.parametrize("seed", [0, 1, 2])
def test_transcript_hash_equals_plain_run(seed, capsys):
    """GATE 1: the command `play_surface --seed S --person p_npc_001 --seasons 1` ends 0 and its `content_hash` is the plain run's (`build_realm(S)`, `populated.run(1, S)`) at the same
    seed. The CONTROL is the plain run on this tree. In process (`main` is what `python -m` calls), so both sides play the season the mark sets; that the module starts as a
    command of its own is `test_play_surface_stdio.py`'s."""
    from ..harness import play_surface as PS
    w = build_realm(seed)
    POP.run(1, seed, w=w)
    plain = w.content_hash()
    capsys.readouterr()
    assert PS.main(["--seed", str(seed), "--person", SEATED, "--seasons", "1", "--developer"]) == 0
    out = capsys.readouterr().out
    hashes = re.findall(r"content_hash\W+([0-9a-f]{32})", out)
    assert hashes, f"the transcript printed no content_hash:\n{out[-1500:]}"
    assert hashes[-1] == plain, (seed, hashes[-1], plain)


# -- gate 2 ----------------------------------------------------------------------------------------------------

@pytest.mark.stretches(1)
def test_offer_rows_follow_make_ranker_and_watch_terms():
    """GATE 2, in two arms read in one season of the realm. (a) At each of the first 40 deliberations the order of `Offer.rows` is `make_ranker`'s
    (the order the `watch` hook was handed) and each row's `terms` is what the hook reported for it. (b) At the first deliberation that prices an
    act on one subject and an act on another, one planted claim of his about S moves the `odds` of the rows on S and no other row's. The
    believer of arm (b) is the stand-in the module docstring names: 0.25 for every act, 0.75 for an act on a subject he holds the planted
    claim about."""
    from ..decision.choose import deliberation_memo, thought_of
    checked, planted = [0], []

    def believer(holder):
        def odds(act, bands):
            named = {c.subject for c in holder.ledger if c.id == "c_plant"}
            return 0.75 if named & set((act.payload or {}).values()) else 0.25
        return odds

    def by(rows):
        out: dict = {}
        for r in rows:
            out.setdefault((r.candidate.verb, r.candidate.subject), set()).add(r.odds)
        return out

    def per_person(p, v, ranked, terms):
        if checked[0] < 40:
            offered = _offer(p, v).rows
            rows, after = offered[:len(ranked)], offered[len(ranked):]      # what would not come to their mind, and what a line of theirs holds, is offered a player last (ED-IN-0656)
            memo = deliberation_memo(p, _CHOOSER["fx"])
            assert all(r.line or not thought_of(p, r.candidate, _CHOOSER["fx"], v.question, memo) for r in after), p.id
            assert [(r.candidate.verb, r.candidate.subject) for r in rows] == [(c.verb, c.subject) for c in ranked], p.id
            assert [tuple(r.terms) for r in rows] == [tuple(t) for t in terms], p.id
            checked[0] += 1
        priced = [c for c in ranked if c.subject is not None and _writing_bands(c) is not None]
        if planted or not priced or all(c.subject == priced[0].subject for c in ranked if c.subject is not None):
            return
        subject = priced[0].subject
        p1 = dataclasses.replace(p, ledger=tuple(p.ledger) + (Claim("c_plant", p.id, subject, CAPABILITY_CLAIM + "argue", 9, 0, "told", 5, "own"),))
        view = lambda who: View(v.holder, list(v.claim_ids), max(len(v.claim_ids), 1), v.question, v.questions, believer(who))
        before, after = by(_offer(p, view(p)).rows), by(_offer(p1, view(p1)).rows)
        assert set(before) == set(after)
        moved = {k for k in before if before[k] != after[k]}
        assert moved and all(k[1] == subject for k in moved), (subject, sorted(moved, key=str))
        assert any(k[1] != subject and before[k] == after[k] for k in before), "no act on another subject was priced to compare"
        planted.append(subject)
    _deliberations(0, per_person)
    assert checked[0] >= 20, f"only {checked[0]} deliberations were read: the hook or the reader did not run"
    assert planted, "no deliberation priced an act on one subject beside an act on another"


def test_printed_offer_is_the_order_and_terms_the_chooser_ranked():
    """`deliberation_lines`' `[i]` rows are what the chooser ranks: the order and the terms of the `PersonInterior` DELIBERATE builds (his claims read at the tick), not of
    the stored `Person` (whose claims read unfaded). The seed-0 realm is opened at tick 3 and, at the first deliberation, a refusal of one of the verbs it remembers one for
    (`emits_on_refusal`, on the row with the largest pursuit term, so the change survives the print's two decimals) is planted in his ledger at tick 2, so the claim reads faded (one season) in the interior and unfaded in the person.
    The printed rows are then read against the ranker's own over that interior. CONTROL: the planted row's pursuit term is not what it was before the plant."""
    from ..decision.choose import make_ranker
    from ..decision.sheet import development_space
    from ..harness import play_surface as PS
    from ..state.carriers import interior_of
    built, checked = [], [0]

    def per_person(p, v, ranked, terms):
        w, fx, verbs, draw = built[0], _CHOOSER["fx"], _CHOOSER["verbs"], _CHOOSER["draw"]
        c, before = max(((c, t) for c, t in zip(ranked, terms) if VERB_TABLE[c.verb].emits_on_refusal and c.subject), key=lambda ct: abs(ct[1][0]))
        w.persons[p.id].ledger.append(Claim("c_refused", p.id, c.subject, VERB_TABLE[c.verb].emits_on_refusal[0], True, 2, "firsthand",
                                            fx.get("confidence_default"), "own", 0, doer=p.id))
        me = interior_of(w.persons[p.id], w.tick, fx.claim_decay())
        seen: list = []
        order = make_ranker(fx, verbs, draw, lambda _p, _q, r, t, s: seen.append(({id(x): y for x, y in zip(r, t)}, s)))(me, v)
        by, sampled = seen[-1]
        got: list = []
        development_space(fx, lambda who, verb, subj: f"{who}:{verb}:{subj}", lambda sheet: (got.append(sheet), [])[1], verbs, draw)(me, v, None, lambda: 5)
        rows = [ln for ln in PS.deliberation_lines(w, got[0], verbs) if re.match(r"   \[\d+\] ", ln)]
        assert len(rows) == len(sampled), p.id
        for i, (ln, x) in enumerate(zip(rows, sampled)):
            assert ln.startswith(f"   [{i}] {x.verb} {x.subject or ''}".rstrip()) and " ".join(f"{n} {t:+.2f}" for n, t in zip(PS.TERM_NAMES, by[id(x)])) in ln, (p.id, ln)
            if (x.verb, x.subject) == (c.verb, c.subject):
                assert by[id(x)][0] != before[0], "the planted refusal did not move the pursuit term: the arm observed nothing"
                checked[0] += 1

    def at_tick_three(w):
        w.tick = 3
        built.append(w)
    _deliberations(0, per_person, limit=1, overlay=at_tick_three)
    assert checked[0] == 1


# -- gate 4 ----------------------------------------------------------------------------------------------------

def test_account_prior_teller_unattributed():
    """GATE 4 over a hand-built ledger (`account` reads `p`'s own ledger and nothing else): a told claim reads `own=False` with `claim.teller`
    set; two claims on one cell give the later row a `prior` (the earlier one) and the earlier none; an event-kind deposit with no doer reads
    `unattributed=True`, and the same deposit with his own doer does not (it is `own=True`, the echo of his deed)."""
    from ..decision.sheet import account
    p = Person("p_holder")
    told = Claim("c_told", "p_holder", "p_x", "at", "here", 2, "told", 5, "own", chain=("p_teller",))
    old = Claim("c_old", "p_holder", "p_y", "at", "there", 2, "firsthand", 5, "own")
    new = Claim("c_new", "p_holder", "p_y", "at", "elsewhere", 3, "firsthand", 5, "own")
    bare = Claim("c_bare", "p_holder", "p_z", "travel.moved", True, 3, "firsthand", 5, "own")
    done = Claim("c_done", "p_holder", "p_w", "travel.moved", True, 3, "firsthand", 5, "own", doer="p_holder")
    p.ledger.extend([told, old, new, bare, done])
    rows = {r.claim.id: r for r in account(p, (1, 0))}
    assert set(rows) == {"c_told", "c_old", "c_new", "c_bare", "c_done"}, sorted(rows)
    assert rows["c_told"].own is False and rows["c_told"].claim.teller == "p_teller"
    assert rows["c_new"].prior is not None and rows["c_new"].prior.id == "c_old" and rows["c_old"].prior is None
    assert rows["c_bare"].unattributed is True and rows["c_bare"].own is False
    assert rows["c_done"].own is True and rows["c_done"].unattributed is False


# -- gate 5 ----------------------------------------------------------------------------------------------------

@pytest.mark.stretches(1)
def test_withheld_rows_are_own_state_only():
    """GATE 5, over the realm's first season: every `WithheldRow` is of a verb whose `requires_typed` cell asks an own-state stem, and its `unmet`
    names one; so no verb whose requirement is the world's is ever withheld. `checked` is asserted, so a season that withheld nothing is a red
    test and not a vacuous one."""
    checked = [0]

    def per_person(p, v, ranked, terms):
        for r in _offer(p, v).withheld:
            if r.unmet == O.DUTY_UNMET:     # B21d.05: the duty decline, his own seat and his own ledger (`decision/options.py`), not a conjunct of the row
                assert O.subject_is_opponent(VERB_TABLE[r.verb]), (p.id, r.verb, r.unmet)
                checked[0] += 1
                continue
            stems = set(VERB_TABLE[r.verb].requires_typed.stems()) if VERB_TABLE[r.verb].requires_typed is not None else set()
            own = stems & OWN_STATE_STEMS
            assert own, (p.id, r.verb, "withheld, but its cell asks no own-state stem", sorted(stems))
            assert any(s in r.unmet for s in own), (p.id, r.verb, r.unmet, sorted(own))
            checked[0] += 1
    _deliberations(0, per_person)
    assert checked[0] >= 1, "no row was withheld at the realm's first season: the gate observed nothing"


# -- B34.16: the player is shown all his questions ----------------------------------------------------------------

@pytest.mark.stretches(1)
def test_development_space_ranks_for_the_picked_question():
    """B34.16 (`01_CORE` edit 5). The sheet is shown the player's questions (`Situation.asked`) and `development_space(..., ask=)` takes his pick of one, ranking FOR it.
    Read at the realm's first season under the SHIPPED `question_aggregation_rule` (`first`: `v.question` is the head question alone), at each of the first 40
    deliberations that ask two or more questions: (a) CONTROL, a pick of the first question and no `ask` at all give today's ranking and the head question;
    (b) a pick of the second forms the set the second question forms: the sheet carries that question, some candidate is on a referent of it, no candidate is on a
    referent only the head question names (its classed referents are the standing set `release` forms on from his own ledger under any question), and the set differs from the head question's; (c) the Scenes the pick packs
    carry the picked question as their `occasion` (and the first question's under no `ask`), so the acts that answer one question are never stamped as caused by
    another. `moved` is asserted, so a season whose picks changed no set is a red test and not a vacuous one."""
    from ..decision.sheet import development_space, situation, take_ranked
    seen = {}

    from ..queries import want_q

    def arm(rule):
        checked, moved, formed = [0], [0], [0]

        def per_person(p, v, ranked, terms):
            if len(v.questions) < 2 or checked[0] >= 40:
                return
            fx, verbs, draw = _CHOOSER["fx"], _CHOOSER["verbs"], _CHOOSER["draw"]
            mint = lambda who, verb, subj: f"{who}:{verb}:{subj}"

            def under(ask, pick=lambda sheet: []):
                got: list = []
                out = development_space(fx, mint, lambda sheet: (got.append(sheet), pick(sheet))[1], verbs, draw, ask=ask)(p, v, None, lambda: 5)
                return got[0], out

            def order(sheet):
                return [(c.verb, c.subject) for c in sheet.candidates]
            (plain, _), (first, _), (second, _) = under(None), under(lambda s: 0), under(lambda s: 1)
            assert order(first) == order(plain) and order(plain)[:len(ranked)] == [(c.verb, c.subject) for c in ranked], p.id      # and after them what did not come to mind
            assert first.question is plain.question and plain.question is v.question
            want = v.questions[1]
            assert second.question.id == want.id and second.asked_index == 1
            head, mine = set(v.question.referents), set(want.referents)
            own = {c.subject for c in second.candidates if c.verb == "petition"} & {want_q.matter(x)[0] for x, _giver in want_q.to_ask(p, fx)}      # what they want for themself they may ask for whatever the question (ED-IN-0656)
            assert all(c.subject not in head or c.subject in mine or c.verb == "petition" and c.subject in own for c in second.candidates), (p.id, rule, want.id)
            formed[0] += any(c.subject in mine for c in second.candidates)
            assert [a.question.id for a in situation(p, v, lambda: 5).asked] == [q.id for q in v.questions]
            assert [r.candidate.subject for r in _offer(p, v, 1).rows] == [c.subject for c in second.candidates]
            for ask, q in ((None, v.question), (lambda s: 0, v.question), (lambda s: 1, want)):
                scenes = under(ask, take_ranked)[1]
                assert all(sc.occasion is q for sc in scenes), (p.id, rule, [sc.occasion.id for sc in scenes], q.id)
            checked[0] += 1
            moved[0] += order(second) != order(plain)
        _deliberations(0, per_person, overlay=lambda w: setattr(w, "fixtures", w.fixtures.sweep("question_aggregation_rule", rule)))
        seen[rule] = (checked[0], moved[0], formed[0])
    arm("first")
    assert seen["first"][0] == 40, f"only {seen['first'][0]} deliberations asked two questions at the shipped rule: the arm did not run"
    assert seen["first"][1] >= 1 and seen["first"][2] >= 1, "a pick of the second question formed no candidate on it at the shipped rule: the arm observed nothing"


# -- gate 3 of `11_GO_fidelity_and_campaign_modes` (B34.08) ------------------------------------------------------

@pytest.mark.stretches(4)
@pytest.mark.slow
def test_scene_budget_overlay_gives_two_scenes():
    """FIDELITY GATE 3 (B34.08): difficulty is a `Fixtures` overlay chosen at world build, and nothing else in the engine reads one. A realm built with `scene_budget`
    swept to 2 (`on_build`, before the seat is bound) is played one season with `p_npc_001` seated on the shipped ranking. (a) The overlay differs from the shipped
    `Fixtures` in that one key. (b) His own `budget` at his first deliberation is 2, the shipped 5's replacement, and he starts no more than two meetings in
    the season (over the scenes the fold stored with him as actor, less those the rules turned away); he holds at least one meeting. (c) The season's `content_hash` is not the plain run's,
    which is the control: the same seed and the same chooser, with the shipped fixtures, are `test_transcript_hash_equals_plain_run`'s hash."""
    from ..data.fixtures import DEFAULT_FIXTURES
    from ..decision.sheet import take_ranked
    from ..harness import scenarios as SC
    shipped = DEFAULT_FIXTURES.get("scene_budget")
    assert shipped == 5
    budgets: list = []
    built: list = []

    def pick(sheet):
        budgets.append(sheet.budget)
        return take_ranked(sheet)

    def overlay(w):
        built.append(w.fixtures)
        w.fixtures = w.fixtures.sweep("scene_budget", 2)
    r = SC.run("life", 0, 1, pick=pick, person=SEATED, on_build=overlay)
    w = r["world"]
    changed = {k for k in built[0]._v if built[0]._v[k] != w.fixtures._v[k]}
    assert changed == {"scene_budget"}, changed
    assert budgets and budgets[0] == 2, budgets
    mine = [sc for sc in w.acts.scenes() if sc.actor == SEATED]
    spent = sum(sc.met for sc in mine)
    assert spent <= 2 and sum(sc.met + sc.talk for sc in mine) >= 1, spent      # v19 FREE WORDS: his ordinary meetings are not of the five
    plain = build_realm(0)
    POP.run(1, 0, w=plain)
    assert r["hash"] != plain.content_hash(), "scene_budget swept to 2 left the season's hash where the shipped fixtures put it"


# -- B34.19: the transcript stops (`U5a_CORE_owed_edits` §F) ----------------------------------------------------------------------------------------
# GAME-STATE, lane season_loop. The ending is planted through `world_q.endings_reached` (a roster ending reached once a season has been played, an
# `EndingReached` of its own id); the seats are persons of the built realm read by `world_q.continuations`, never named.

def _planted_ending(monkeypatch):
    from ..queries import world_q
    monkeypatch.setattr(world_q, "endings_reached",
                        lambda w, season=None: [world_q.EndingReached("planted_end", True, (), (), ())] if w.tick > 0 else [])


def _seats():
    """A person of the realm with no continuation and one with (the realm as `life` builds it), read by the Query."""
    from ..queries import world_q
    w = build_realm(0)
    by = {p: sum(c.tie != "anyone" for c in world_q.continuations(w, w.persons[p])) for p in sorted(w.persons)}
    return next(p for p, n in by.items() if n == 0), next(p for p, n in by.items() if n >= 1)


@pytest.mark.stretches(1)
def test_a_reached_victory_stops_the_transcript_for_every_seat(monkeypatch):
    """v17 S8 (R28): a victory ending reached in season 1 ends the transcript at season 1 whether or not the seat has a continuation, naming the ending's id and
    `realm_ended`, never won or lost. The control is the run with nothing planted, which plays both."""
    from ..harness import play_surface as PS
    alone, heir = _seats()
    plain = PS.transcript("life", 0, 2, alone, out=lambda s: None)
    assert (plain["seasons"], plain["ending"]) == (2, "unfinished"), plain["ending"]
    _planted_ending(monkeypatch)
    checked = 0
    for pid in (alone, heir):
        lines: list = []
        r = PS.transcript("life", 0, 2, pid, out=lines.append, developer=True)
        assert (r["seasons"], r["ending"], r["kind"]) == (1, "realm_ended", "drawn"), pid
        assert any("planted_end" in line for line in lines), lines[-6:]
        assert lines[-1] == "ENDING realm_ended drawn", lines[-1]
        checked += 1
    assert checked == 2


@pytest.mark.stretches(1)
def test_an_ending_that_is_no_victory_is_recorded_and_plays_on(monkeypatch):
    """A reached row that is nobody's win (`theocracy`'s shape) is printed and recorded, and the run plays both seasons."""
    from ..harness import play_surface as PS
    from ..queries import world_q
    _, heir = _seats()
    monkeypatch.setattr(world_q, "endings_reached",
                        lambda w, season=None: [world_q.EndingReached("planted_end", False, (), (), ())] if w.tick > 0 else [])
    lines: list = []
    r = PS.transcript("life", 0, 2, heir, out=lines.append, developer=True)
    assert (r["seasons"], r["ending"]) == (2, "unfinished"), (r["seasons"], r["ending"])
    assert r["recorded"] == ["planted_end"] and any("planted_end" in line for line in lines)


@pytest.mark.stretches(1)
def test_a_killed_seat_continues_under_the_heir(monkeypatch):
    """§F rule 2: the seat dies (planted through the row's `ending`, as the matter step would kill him) and `carry_on` offers his living ties. The transcript says it
    re-seated him and the second season is deliberated by the one he became."""
    from ..data.matrix import Step, WriteClass
    from ..harness import play_surface as PS, scenarios as SC
    from ..loop.matter import _die
    from ..loop.driver import mint_token
    from ..queries import world_q
    _, pid = _seats()
    heir = world_q.continuations(build_realm(0), build_realm(0).persons[pid])[0].person
    row, done = SC.SCENARIOS["life"], []

    def ending(w, who, left):
        if not done:
            done.append(who)
            w.step, w._emitted_by_write = Step.MATTER, []
            _die(w, mint_token(w, WriteClass.MATTER), who)
        return row.ending(w, who, left)
    monkeypatch.setitem(SC.SCENARIOS, "life_dying", SC.Scenario(build=build_realm, seat=None, ending=ending, kinds=row.kinds))
    lines: list = []
    r = PS.transcript("life_dying", 0, 2, pid, out=lines.append, developer=True)
    assert done == [pid] and pid not in r["world"].persons
    assert r["passed"] == (pid, heir) and r["seat"] == heir and r["seasons"] == 2, (r["passed"], r["seasons"])
    assert any(line.startswith("-- re-seated") and pid in line and heir in line for line in lines), lines[-8:]
    assert any(line.startswith("-- deliberation") and line.endswith(heir) for line in lines)


# -- B34.20: a run's ending reaches the surface, with its kind (`IS-B3-GO-02`) ------------------------------------------------------------------------
# GAME-STATE, lane season_loop. (1) one season of the realm through the transcript on a planted reader; (2) the hand-built governance world `test_in27_endings.py`
# plants its `crowned_reeve` row on, no season played; (3) the readers on the built realm, no season played.

@pytest.mark.stretches(2)
def test_the_transcript_stops_on_an_ending_and_prints_its_kind(monkeypatch):
    """A planted reader names `planted_won` once a season has been played, of a row whose `kinds` makes it `won`; three seasons are asked. The transcript stops at one,
    prints the seated person's chronicle and his WHOLE `account` (one row a claim of his ledger), and its last line is `ENDING planted_won won`, once."""
    from ..decision.sheet import account
    from ..harness import play_surface as PS, scenarios as SC
    monkeypatch.setitem(SC.SCENARIOS, "planted", SC.Scenario(build=build_realm, seat=None, kinds={"planted_won": "won"},
                                                             ending=lambda w, pid, left: "planted_won" if w.tick > 0 else None))
    lines: list = []
    held_sizes: list = []                                  # his ledger's size at each deliberation, read where the printer is called
    real = PS.deliberation_lines
    monkeypatch.setattr(PS, "deliberation_lines", lambda w, sheet, verbs=None: (held_sizes.append(len(w.persons[sheet.person_id].ledger)), real(w, sheet, verbs))[1])
    r = PS.transcript("planted", 0, 3, SEATED, out=lines.append, developer=True)
    assert (r["seasons"], r["ending"], r["kind"]) == (1, "planted_won", "won"), (r["seasons"], r["ending"], r["kind"])
    assert [x for x in lines if x.startswith("ENDING")] == ["ENDING planted_won won"] and lines[-1] == "ENDING planted_won won", lines[-4:]
    assert lines.index(f"content_hash {r['hash']}") < len(lines) - 1
    held = r["world"].persons[SEATED]
    start = next(i for i, x in enumerate(lines) if x.startswith("-- the ending"))
    whole = [x for x in lines[start:] if x.startswith("   learned ")]
    assert len(whole) == len(account(held, ())) == len(held.ledger) >= 1, (len(whole), len(held.ledger))
    assert SEATED in lines[start] and f"{len(held.ledger)} claim" in lines[start], lines[start]
    # what he learned between his first and second deliberations at tick 0 is not dropped for sharing the stamp of the lap just played (his ledger gained claims there)
    learned = [int(x.split()[3]) for x in lines if x.startswith("   he has learned ")]
    assert learned and learned[0] >= 1 and learned[:len(held_sizes) - 1] == [b - a for a, b in zip(held_sizes, held_sizes[1:])], (learned, held_sizes)


def _reeve_world(monkeypatch):
    """The governance world with `crowned_reeve` planted (`test_in27_endings.REEVE_ROW`, here a VICTORY row): `p_king` confers `off_reeve` on `p_mid`, a Crown
    man, and two quiet seasons later the row is reached. Returns `(w, reached)`; three more persons stand for the three seats."""
    from ..queries import world_q as Q
    from ..state.carriers import Tenure
    from .test_g3_not_yours import _gov_world
    from .test_in27_endings import CHURCH, CROWN, REEVE_ROW, _fold
    w, d = _gov_world()
    monkeypatch.setattr(Q, "ENDINGS", {"crowned_reeve": dataclasses.replace(REEVE_ROW["crowned_reeve"], victory=True)})
    w.add_tenure(Tenure("t_mid_crown", "p_mid", CROWN, "commit", 0))
    w.add_tenure(Tenure("t_other_crown", "p_other", CROWN, "commit", 0))
    w.add_tenure(Tenure("t_high_church", "p_high", CHURCH, "commit", 0))
    assert _fold(w, d, Act(id="in27_cf", actor="p_king", verb="confer", via="off_crown",
                           payload={"subject": "off_reeve", "office": "off_reeve", "to": "p_mid"})) == ["tenure.opened"]
    w.tick += w.fixtures.get("era_quiet_seasons")
    return w, Q.endings_reached(w)


def test_a_reached_victory_ends_the_run_for_every_seat_and_names_nobody_the_winner(monkeypatch):
    """v17 S8: `crowned_reeve` (a victory row here) reads `realm_ended` (`drawn`) for a seat of the holding faction, of another, of none and for nobody seated.
    A reached row that is no victory names no ending, and nothing reached names none."""
    from ..harness import scenarios as SC
    from ..queries import world_q as Q
    w, reached = _reeve_world(monkeypatch)
    assert [(e.ending, e.victory) for e in reached] == [("crowned_reeve", True)] and len(reached[0].holds) == 1, reached
    monkeypatch.setattr(Q, "endings_reached", lambda world, season=None: reached)
    checked = 0
    for pid in ("p_other", "p_high", "p_low", None):
        for row in ("season", "life"):
            if row == "life" and pid is None:       # the life row reads his line first (`life_ending`'s own order)
                assert SC.SCENARIOS[row].ending(w, pid, 1) == "line_extinct"
                continue
            got = SC.SCENARIOS[row].ending(w, pid, 1)
            assert got == "realm_ended" and SC.SCENARIOS[row].kinds[got] == "drawn", (row, pid, got)
            checked += 1
    assert checked == 7
    monkeypatch.setattr(Q, "endings_reached", lambda world, season=None: [dataclasses.replace(reached[0], victory=False)])
    assert SC.season_ending(w, "p_other", 1) is None and SC.life_ending(w, "p_other", 1) is None
    monkeypatch.setattr(Q, "endings_reached", lambda world, season=None: [])
    assert SC.season_ending(w, "p_other", 1) is None and SC.life_ending(w, "p_other", 1) is None


def test_line_extinct_is_lost_and_a_victory_ends_it_for_any_seat(monkeypatch):
    """On the built realm: with nothing reached and nobody seated the season row names `line_extinct`, `lost`. With a victory reached, a seated
    person reads `realm_ended` (R28)."""
    from ..harness import scenarios as SC
    from ..queries import world_q as Q
    w = build_realm(0)
    seated = sorted(w.persons)[:2]
    assert SC.season_ending(w, None, 3) == "line_extinct" and SC.SCENARIOS["season"].kinds["line_extinct"] == "lost"
    assert SC.life_ending(w, None, 3) == "line_extinct" and SC.SCENARIOS["life"].kinds["line_extinct"] == "lost"
    monkeypatch.setattr(Q, "endings_reached", lambda world, season=None: [Q.EndingReached("planted_end", True, (), (), ())])
    for pid in seated:
        assert SC.season_ending(w, pid, 3) == "realm_ended" and SC.life_ending(w, pid, 3) == "realm_ended", pid


# -- B38.77: the end reveal, gated on the run's ending (`IS-B3-GO-04`, A-49) ------------------------------------------------------------------------
# GAME-STATE, lane season_loop. The refusal is observed on the built realm (no season played): the same call with the ending named (or nobody left to play) is the control that it can pass.

def test_reveal_opens_at_the_end_of_the_game_and_never_at_a_death():
    """A-49 as ED-WR-0137 amends it: with no ending it is REFUSED while anyone is left to play, a death of the whole line included; so is a line that is empty or names an id the world never held.
    CONTROLS: the same world and line with an ending named is shown, and so is a world in which no named adult is left."""
    from ..data.matrix import Step, WriteClass
    from ..gaps import Forbidden
    from ..harness import play_surface as PS
    from ..loop.driver import mint_token
    from ..queries import world_q
    from ..state.ids import ROOT
    w = build_realm(0)
    for bad in (SEATED, (SEATED, "p_npc_002"), (), ("p_nobody",), (SEATED, "p_nobody")):
        with pytest.raises(Forbidden):
            PS.reveal(w, bad, None)
    for bad in ((), ("p_nobody",), (SEATED, "p_nobody")):
        with pytest.raises(Forbidden):
            PS.reveal(w, bad, "unfinished")
    assert PS.reveal(w, SEATED, "unfinished").held_against_true
    gone = "p_npc_002"
    w.step = Step.MATTER
    w.write("exists", mint_token(w, WriteClass.MATTER), lambda: w.remove_person(gone), record_kind="Person", fieldname="exists", driver="Event",
            emits="person.died", subject=gone, causes=[ROOT])
    assert gone not in w.persons and PS.is_person(w, gone) and not PS.is_person(w, "p_nobody")
    with pytest.raises(Forbidden):
        PS.reveal(w, (gone,), None)              # their death ends nothing
    w.fixtures = w.fixtures.sweep("majority_years", 1000)      # nobody is of age
    assert PS.reveal(w, (gone,), None).held_against_true == ()


def test_reveal_returns_what_the_line_believed_beside_what_was_so():
    """One season of `life` seated on `SEATED` ends `unfinished`. Four lies are planted in a living person's ledger and each appears in `held_against_true` with the world's answer, while the
    claims left alone agree: a sighting that names a wrong hand (doer), a wrong holder named for a seat, a `held_by` claim naming a wrong holder (what the marker shows), and a death said of a person who lives; the `held_by` claims the builder seeded agree. CONTROL: `content_hash()` is equal before and
    after the reveal (it writes nothing)."""
    from ..harness import play_surface as PS, scenarios as SC
    from ..queries.person_q import HAND_PREDICATE, SEEN_PREDICATE, TENURE_OPENED
    from ..data.rosters import PERSON_DIED
    from ..queries import world_q
    r = SC.run("life", 3, 1, person=SEATED)    # the season must leave a sighting to alter: seed 0 stopped (workplan v17 CHOOSE/1), and 1 and 2 with the small offices; 3 is the first after (seeds 2-6 run once)
    w, ending = r["world"], r["ending"]
    assert ending is not None
    # a person with a doer row, whose sighting is the pairing of it, and none of whose claims the season has already left stale (v17 DEC-2: the control below needs every
    # one of his seeded claims to agree, and a season's acts may move a holding he has not heard of, which the reveal then rightly shows). Nor one who holds who struck a man
    # (`struck_by`): that names the hand too, so altering his sighting leaves him two names and no doer row.
    def sightings(p, row):
        deed = next(c for c in w.persons[p].ledger if c.id == row.claim)
        return [x for x in w.persons[p].ledger if x.predicate == SEEN_PREDICATE and not x.chain and x.subject == deed.subject and (x.when, x.lap) == (deed.when, deed.lap)
                and getattr(x.value, "who", None) == row.believed]
    who, row = next((p, h) for p in sorted(w.persons) if not any(c.predicate == HAND_PREDICATE for c in w.persons[p].ledger)
                    for rows in (PS.reveal(w, p, ending).held_against_true,) if all(x.agrees for x in rows)
                    for h in rows if h.kind == "doer" and h.about != h.believed and sightings(p, h))
    ledger = w.persons[who].ledger
    deed, seen = next(c for c in ledger if c.id == row.claim), sightings(who, row)
    wrong = next(p for p in sorted(w.persons) if p not in (who, row.believed, row.so, deed.subject))
    before_rows = PS.reveal(w, who, ending).held_against_true
    assert row.agrees and all(h.agrees for h in before_rows), [h for h in before_rows if not h.agrees]
    for s in seen:
        ledger[ledger.index(s)] = dataclasses.replace(s, value=dataclasses.replace(s.value, who=wrong))      # a held claim is never edited (`person_q._filed`): another takes its place
    # a wrong holder: a hold opener's claim about a seat he has heard nothing of and one naming `wrong` at the same key
    heard = {c.subject for c in ledger}
    seat = next(o for o in sorted(w.offices) if o not in heard and world_q.hold_force(w, o) is not None and world_q.hold_force(w, o).subject != wrong)
    kind, key = TENURE_OPENED, (w.tick + 1, 0)
    ledger += [Claim("c_lie_seat", who, seat, kind, True, key[0], "firsthand", 1, "own", key[1]),
               Claim("c_lie_holder", who, wrong, kind, True, key[0], "firsthand", 1, "own", key[1])]
    # what the marker reads: a `held_by` claim naming a wrong holder for a seat he has heard nothing of (the control is the seat whose `held_by` claim names the world's holder, below)
    seat_b = next(o for o in sorted(w.offices) if o not in heard and o != seat and world_q.hold_force(w, o) is not None and world_q.hold_force(w, o).subject != wrong)
    ledger.append(Claim("c_lie_held_by", who, seat_b, "held_by", wrong, w.tick, "firsthand", 1, "own"))
    assert any(h.kind == "held_by" and h.agrees for h in before_rows), "control: the claims the builder seeded him with agree, so a disagreement below is the planted one"
    # a death said of someone who lives
    ledger.append(Claim("c_lie_dead", who, wrong, PERSON_DIED, True, w.tick, "firsthand", 1, "own"))
    h0 = w.content_hash()
    shown = PS.reveal(w, [who], ending).held_against_true
    got = {(h.kind, h.about): h for h in shown}
    assert w.content_hash() == h0, "reveal wrote the world"
    d = next(h for h in shown if h.claim == row.claim)
    assert (d.kind, d.believed, d.so, d.agrees) == ("doer", wrong, row.so, False), d
    h = got[("holder", seat)]
    assert (h.kind, h.about, wrong in h.believed, h.so, h.agrees) == ("holder", seat, True, world_q.hold_force(w, seat).subject, False), h
    lie = got[("held_by", seat_b)]
    assert (lie.claim, lie.believed, lie.so, lie.agrees) == ("c_lie_held_by", wrong, world_q.hold_force(w, seat_b).subject, False), lie
    x = got[("death", wrong)]
    assert (x.kind, x.about, x.believed, x.so, x.agrees) == ("death", wrong, True, False, False), x
    bad = [g for g in shown if not g.agrees]           # the planted three, the doer's claims that rest on the one altered sighting, and nothing else
    assert sum(1 for g in shown if g.agrees) >= 1 and sorted(g.kind for g in bad if g.kind != "doer") == ["death", "held_by", "holder"], bad
    assert [g for g in bad if g.kind == "doer"] and all(g.believed == wrong for g in bad if g.kind == "doer"), bad


# -- v17 M.D10: his plan from one stretch to the next, his calendar, and when the days stop ------------------------------------------------
def _openings(w, pid, plan, seasons=1):
    """`[(the day, his calendar, what he sent, why the days stop)]` at each opening of `pid`, who plans nothing and is offered nothing; `plan` as `test_travel.py::_drive`'s."""
    from ..data.days import stretch_days
    from ..decision.sheet import Offer
    from ..harness import play_surface as PS
    from .test_travel import _drive
    out, book = [], [None]
    off = Offer((), ())

    def opening(d):
        p = w.persons[pid]
        before = book[0]
        kept = PS.noted(w, p, off, before or PS.Kept(), (w.tick, *stretch_days(w.fixtures, d.lap)))
        out.append((d.day, PS.calendar_rows(w, p, kept), PS.sent_rows(p, kept), PS.stop_reasons(p, kept, before)))
        book[0] = kept
    real = SeasonDriver.deliberate

    def deliberate(d, *a):
        if pid in w.persons:
            opening(d)
        return real(d, *a)
    SeasonDriver.deliberate = deliberate
    try:
        for n in range(seasons):
            _drive(w, plan if n == 0 else [])
    finally:
        SeasonDriver.deliberate = real
    return out


def test_an_order_obeyed_goes_on_the_list_and_one_refused_stops_the_days(monkeypatch):
    from ..harness.play_surface import BROKEN, SEASON
    from ..loop import resolve as R
    from . import test_letters as TL
    from .test_letters import DUKE, WHO, _order, _world
    from .test_travel import NEAR
    monkeypatch.setattr(TL, "flat_fold", lambda w: w)              # an answer to an order is drawn for, and the draw is what its giver hears of
    monkeypatch.setattr(R, "degree_of", lambda *a, **k: "Success")
    other = "p_mid"
    w = _world(**{WHO: NEAR, other: NEAR})
    answer = lambda key, who, verb: Act(f"a_{key}", who, verb, payload={"subject": f"rec:{key}"})
    got = _openings(w, DUKE, [(DUKE, 1, _order("o1", WHO)), (DUKE, 2, _order("o2", other)), (WHO, 20, answer("o1", WHO, "comply")), (other, 40, answer("o2", other, "evade / defy"))])
    assert [day for day, *_ in got] == [1, 19, 37, 55, 73]
    words = [{r["to"]: r["word"] and (r["word"]["says"], r["word"]["when"]) for r in sent} for _day, _cal, sent, _why in got]
    yes, no = ("compliance.given", (0, 23)), ("compliance.withheld", (0, 43))       # each three days after it was said: a rider's road of one leg
    assert words == [{}, {WHO: None, other: None}, {WHO: yes, other: None}, {WHO: yes, other: no}, {WHO: yes, other: no}]
    assert [[why for why, _ in x[3]] for x in got] == [[SEASON], [], [], [BROKEN], []], got
    assert [sorted((r["mark"], r["with"]) for r in x[1]) for x in got] == [[], sorted([("asked", WHO), ("asked", other)]), [("asked", other)], [], []]


def test_a_season_with_nothing_planned_stops_only_as_a_season_opens():
    from ..harness.play_surface import SEASON
    from .test_letters import DUKE, _world
    got = _openings(_world(), DUKE, [], seasons=2)
    assert [(day, [why for why, _ in reasons]) for day, _c, _s, reasons in got] == [(1, [SEASON]), (19, []), (37, []), (55, []), (73, [])] * 2


def test_what_is_booked_begins_and_one_that_lapsed_stops_the_days():
    from ..harness import play_surface as PS
    from .test_letters import DUKE, WHO, _world
    w = _world()
    p = w.persons[DUKE]
    tie = Act("t", WHO, "tie", payload={"subject": DUKE, "to": DUKE})
    w.booked.append({"act": "t", "asker": WHO, "asked": DUKE, "season": 0, "day": 40, "days": 2, "at": None, "acts": [tie], "occasion": None, "forgone": ()})
    blank = type("Off", (), {"rows": ()})()
    early = PS.noted(w, p, blank, PS.Kept(), (0, 19, 36))
    assert PS.stop_reasons(p, early, early) == ()
    assert PS.calendar_rows(w, p, early) == ({"mark": "firm", "what": "tie", "subject": DUKE, "with": WHO, "from": (0, 40), "until": (0, 41)},)
    p.ledger.append(Claim("lost", DUKE, WHO, "approach.lapsed", "dead", 0, "firsthand", 90, "own", 31, doer=DUKE))     # as WITNESS stamps it for the one who asked
    p.ledger.append(Claim("not_his", DUKE, "p_low", "approach.lapsed", "dead", 0, "firsthand", 90, "own", 31))
    due = PS.noted(w, p, blank, early, (0, 37, 54))
    assert PS.stop_reasons(p, due, early) == ((PS.BEGINS, ((0, 40), 2, WHO, "tie", DUKE)), (PS.BROKEN, "lost"))
    assert PS.stop_reasons(p, due, due) == ((PS.BEGINS, ((0, 40), 2, WHO, "tie", DUKE)),), "what he was stopped for once does not stop him again"


def test_a_pick_stays_until_it_begins_or_he_hears_it_cannot_happen():
    from ..harness import play_surface as PS
    from .test_letters import DUKE, WHO, _world
    w = _world()
    p = w.persons[DUKE]
    row = lambda verb, subject, **ops: type("Row", (), {"candidate": O.Candidate(verb, subject, {"subject": subject, **ops}), "reach": type("R", (), {"form": "met", "other": None})()})()
    offered = lambda *rows: type("Off", (), {"rows": rows})()
    a, b = row("tie", WHO, to=WHO), row("survey", "x_1")
    key = lambda r: PS.plan_key(r.candidate.verb, r.candidate.subject, r.candidate.operands)
    kept = PS.noted(w, p, offered(a, b), PS.Kept(picks=(key(a), key(b))), (0, 19, 36))
    assert kept.picks == (key(a), key(b)) and kept.gone == () and PS.stop_reasons(p, kept, kept) == ()
    waits = PS.noted(w, p, offered(b), kept, (0, 37, 54))
    assert waits.gone == () and PS.stop_reasons(p, waits, kept) == (), "one that nobody asks about this time is his plan still"
    p.ledger.append(Claim("dead", DUKE, WHO, "exists:Person", 0, 0, "told_by", 90, "own", 40))
    gone = PS.noted(w, p, offered(b), kept, (0, 37, 54))
    assert PS.stop_reasons(p, gone, kept) == ((PS.BROKEN, key(a)),)
    assert [(r["what"], r["possible"]) for r in PS.calendar_rows(w, p, gone)] == [("tie", False), ("survey", True)]
    # What he is in the middle of is a plan no longer: it has begun, and the calendar says it is firm.
    from ..state.carriers import Underway
    p.under_way = Underway(Act("s", DUKE, "survey", payload={"subject": "x_1"}, form="work"), "S", "S", (0, 20), (0, 60))
    begun = PS.noted(w, p, offered(b), kept, (0, 37, 54))
    assert begun.picks == (key(a),) and [(r["mark"], r["what"]) for r in PS.calendar_rows(w, p, begun)] == [("firm", "survey"), ("own", "tie")]


def _piped(monkeypatch, w, seat, replies, seasons=1):
    """`serve` over the hand-built `w`, its lines answered by `replies(message)`: every line it wrote."""
    import json
    from ..harness import play_surface as PS
    monkeypatch.setattr(PS, "build_realm", lambda seed: w)
    said: list = []
    out = type("Out", (), {"write": lambda s, x: said.append(json.loads(x)), "flush": lambda s: None})()
    rin = type("In", (), {"readline": lambda s: json.dumps(replies(said[-1]))})()
    PS.serve(0, seasons, [seat], rin, out)
    return said


def test_the_days_run_on_until_he_halts_them(monkeypatch):
    from .test_letters import DUKE, _world
    halting = []

    def reply(m):
        if "runs_on" in m and m["runs_on"]["stretch"] == 3:
            halting.append(m)
            return {"halt": True}
        return {"pick": []} if "deliberation" in m else {"answer": "no"} if "approach" in m else {}
    said = _piped(monkeypatch, _world(news=False), DUKE, reply)
    where = [(next(iter(m)), (m.get("runs_on") or m.get("stretch") or {}).get("stretch"), [x[0] for x in m.get("why", ())]) for m in said if "approach" not in m]
    # He has heard nothing when the first stretch opens, so nobody asks him anything there, and the season's own stop waits for the second.
    assert where == [("deliberation", 2, ["a season opens"]), ("runs_on", 3, []), ("deliberation", 3, []), ("runs_on", 4, []), ("runs_on", 5, []), ("end", None, [])], where
    assert len(halting) == 1 and said[0]["stretch"] == {"season": 0, "stretch": 2, "of": 5, "days": [19, 36]}


def test_one_who_is_set_upon_is_stopped_and_one_who_looked_on_is_not(monkeypatch):
    from ..harness.play_surface import FORCE, SEASON
    from ..loop import resolve as R
    from . import test_letters as TL
    from .test_letters import DUKE, STAYS, WHO, _world
    from .test_travel import HOME
    monkeypatch.setattr(TL, "flat_fold", lambda w: w)
    monkeypatch.setattr(R, "degree_of", lambda *a, **k: "Wounded")
    for pid, stops in ((DUKE, True), (STAYS, False)):
        w = _world(**{WHO: HOME, STAYS: HOME})
        got = _openings(w, pid, [(WHO, 5, Act("hit", WHO, "fight", payload={"subject": DUKE}))])
        assert any(c.predicate == "fight.declared" for c in w.persons[pid].ledger), "both hold that there was a fight"
        assert [{why for why, _ in x[3]} for x in got][:3] == [{SEASON}, {FORCE} if stops else set(), set()], got


def test_an_order_that_ran_out_unanswered_stops_the_days_and_one_answered_does_not():
    from ..harness import play_surface as PS
    from .test_letters import DUKE, WHO, _world
    p = _world().persons[DUKE]
    kept = PS.Kept(now=(1, 1, 18), sent=(PS.Sent("o1", "issue", "order", WHO, "S", (0, 5), "rec:o1"),))
    p.ledger.append(Claim("out", DUKE, "rec:o1", "term.matured", True, 1, "firsthand", 90, "own", 1))
    assert PS.stop_reasons(p, kept, PS.Kept(now=(1, 1, 18))) == ((PS.BROKEN, "out"),)
    p.ledger.append(Claim("yes", DUKE, "rec:o1", "compliance.given", True, 0, "told_by", 90, "own", 30))
    assert PS.stop_reasons(p, kept, PS.Kept(now=(1, 1, 18))) == () and PS.sent_rows(p, kept)[0]["word"]["claim"] == "yes"


def test_a_court_he_is_called_to_is_on_his_calendar_from_the_day_he_hears_and_stops_him_when_it_sits(monkeypatch):
    from ..harness.play_surface import BEGINS, SEASON
    from .test_courts import VENUE, _town
    from .test_u7_remit import DUKE, _act
    w = _town(monkeypatch)
    got = _openings(w, DUKE, [(DUKE, 5, _act("cv", "convene", subject=VENUE, when=0, day=40))])
    sits = [[(r["subject"], r["from"], r["until"]) for r in cal if r["what"] == "sitting" and r["mark"] == "firm"] for _day, cal, _sent, _why in got]
    assert sits == [[], [(VENUE, (0, 40), (0, 42))], [(VENUE, (0, 40), (0, 42))], [], []]
    assert [[why for why, _ in reasons] for *_, reasons in got] == [[SEASON], [], [BEGINS], [], []]
    held = {c.id for c in w.persons[DUKE].ledger}
    assert all(r["claim"] in held for _d, cal, *_ in got for r in cal if r["what"] == "sitting"), "a claim of his says so"


# -- v17 SEAT/1: what became of what he chose --------------------------------------------------------------------

KING = "p_npc_020"
#: One done at a meeting, one turned away, one long work: the three picks of the scripted seat.
CHOSEN = (("create_record", "r_valoria"), ("confer", "off_investigator"), ("research", "works_hearth_auerheim"))


class _Seat:
    """A scripted client on `serve`'s two pipes: it reads each line written and keeps the line it will be asked for. It picks `CHOSEN` at the first
    deliberation, leaves the plan standing after, and asks to be stopped at every opening."""

    def __init__(self):
        self.seen: list = []
        self.reply = None

    def write(self, text):
        msg = json.loads(text)
        self.seen.append(msg)
        if "approach" in msg:
            self.reply = {"answer": None}
        elif "runs_on" in msg:
            self.reply = {"halt": True}
        elif "deliberation" in msg:
            self.reply = {"halt": True}
            if msg["deliberation"] == 1:
                at = {(r["candidate"]["verb"], r["candidate"]["subject"]): r["index"] for r in reversed(msg["offer"]["rows"])
                      if not str(r["candidate"]["operands"].get("to")).startswith(NEWCOMER_PREFIX)}      # v19 JOINING: a named person, not someone of the place (who is sent for first)
                self.reply["pick"] = [at[k] for k in CHOSEN]

    def flush(self):
        pass

    def readline(self):
        return json.dumps(self.reply) + "\n"

    def deliberations(self):
        return [m for m in self.seen if "deliberation" in m]


@pytest.fixture(scope="module")
def seat_run():
    """The King on the pipe for one season at seed 0, in stretches of nine days (FORMS, v19: in the shipped eighteen the third pick now finishes inside its stretch, so nothing
    waits; nine days hold it over, which is the fate the test asks to see told)."""
    with pytest.MonkeyPatch.context() as m:
        for fx in (DEFAULT_FIXTURES, REALM_FIXTURES):
            m.setitem(fx._v, "season_laps", 10)
        client = _Seat()
        assert serve(0, 1, [KING], rin=client, wout=client) is not None
    return client


def test_a_scripted_seat_reads_what_became_of_all_three_picks(seat_run):
    first, second = seat_run.deliberations()[:2]
    assert first["fates"] == []
    fates = {(f["verb"], f["about"][0]): f for f in second["fates"]}
    ran, refused, waits = (fates[k] for k in CHOSEN)
    if ran["fate"] == "waited":      # a day set with the other party: told the stretch it is held
        ran = next(f for f in seat_run.deliberations()[2]["fates"] if (f["verb"], f["about"][0]) == CHOSEN[0])
    assert ran["fate"] == "ran" and ran["why"]["outcomes"], ran
    assert refused["fate"] == "refused" and refused["why"]["outcomes"][0]["kind"] == "approach.refused", refused
    assert waits["fate"] == "waited" and waits["why"]["reason"] == "under_way", waits
    told = [(f["verb"], f["about"][0]) for m in seat_run.deliberations()[1:] for f in m["fates"] if f["fate"] != "waited"]
    assert len(told) == len(set(told)), "a thing that is over is told once"
    end = seat_run.seen[-1]
    assert end["end"] is True
    settled = set(told) | {(f["verb"], f["about"][0]) for f in end["fates"][KING]}
    assert set(CHOSEN) <= settled, "a pick made and never accounted for, at the run's end included"


def test_the_account_and_the_sheet_are_data_with_keys(seat_run):
    first, second = seat_run.deliberations()[:2]
    assert first["sheet"]["id"] == KING and first["sheet"]["capability"] and first["sheet"]["holdings"]
    assert first["account"] and {"claim", "own", "unattributed", "prior"} <= set(first["account"][0])
    before = {r["claim"]["id"] for r in first["account"]}
    assert not before & {r["claim"]["id"] for r in second["account"]}, "what he was told once is told again"


def test_the_first_page_is_answers_then_folds_and_holds_every_row_once(seat_run):
    msg = seat_run.deliberations()[0]
    page = msg["page"]
    rows = msg["offer"]["rows"]
    lines = [*page["answers"], *(l for f in page["folds"] for l in f["lines"])]
    assert sorted(i for l in lines for i in l["rows"]) == [r["index"] for r in rows]
    # v19 OFFERS: one line an act, its offices best odds first, what differs between them said; no pledge to his own post; a "cannot" only where no row is open
    act = lambda i: (rows[i]["candidate"]["verb"], rows[i]["candidate"]["subject"], str(sorted((k, str(x)) for k, x in rows[i]["candidate"]["operands"].items() if k not in ("via", "issuer_seat", "effort") and not (k == "from" and "via" in rows[i]["candidate"]["operands"]))))
    assert len({act(l["rows"][0]) for l in lines}) == len(lines) and all(len({act(i) for i in l["rows"]}) == 1 for l in lines)
    several = [l for l in lines if len(l["rows"]) > 1]
    assert several and all("via" in l["differs"] for l in several)
    for l in several:
        odds = [-1.0 if rows[i]["odds"] is None else rows[i]["odds"] for i in l["rows"]]
        assert odds == sorted(odds, reverse=True)
    mine = {t[1] for t in msg["situation"]["holdings"] if t[0] == "hold"}
    assert mine and not [r for r in rows if r["candidate"]["verb"] == "oblige" and r["candidate"]["subject"] in mine]
    seen = 0
    for m in seat_run.deliberations():
        open_on = {(r["candidate"]["verb"], r["candidate"]["subject"]) for r in m["offer"]["rows"]}
        assert all((v, x) not in open_on and why for v, x, why in m["page"]["cannot"])
        seen += len(m["page"]["cannot"])
    assert seen
    assert len(page["answers"]) + len(page["folds"]) <= 60 < len(msg["offer"]["rows"])
    assert {f["by"] for f in page["folds"]} >= {"person", "place"}


def test_only_people_who_can_act_are_listed_to_play():
    w = build_realm(0)
    lines = creation_lines(w)
    listed = {person_called(w, line.partition(":")[0]) for line in lines}                 # the list names people, and a name printed there is one a player can be seated by
    assert listed == {p.id for p in w.persons.values() if not p.is_cohort} and len(lines) == len(listed)
    assert listed and len(listed) < len(w.persons)


def test_the_endings_a_run_seldom_shows_are_each_told_as_what_they_were(monkeypatch):
    """`noted` over a hand-written log: a lost draw ran, a march declared and then turned away was refused, an order put off still waits, a thing begun that nothing holds any longer
    is gone, and the reason for a refusal is what reached him from it."""
    from ..harness import play_surface as PS
    from ..state.carriers import PUT_OFF
    monkeypatch.setattr(PS.world_q, "courts_of", lambda w, p: [])

    def act(aid, verb, subject, **payload):
        return SimpleNamespace(id=aid, actor="me", verb=verb, payload={"subject": subject, **payload}, form="own", sent_to=None, day=1)

    def event(eid, cause, kind, degree=None, changes=()):
        return SimpleNamespace(id=eid, kind=kind, degree=degree, causes=[cause], changes=list(changes), observed=(), emitted_at=0)

    acts = {a.id: a for a in (act("a1", "survey", "lost"), act("a2", "march", "shut"), act("a3", "comply", "order", **{PUT_OFF: True}))}
    log = [event("e1", "a1", "survey.failed", "Failure"), event("e2", "a2", "march.declared", "Declared"), event("e3", "a2", "march.refused"),
           event("e4", "a3", "compliance.deferred"), event("e5", "e3", "claim.deposited", changes=[SimpleNamespace(subject="c1")]),
           event("e5a", "e1", "claim.deposited", changes=[SimpleNamespace(subject="c2")])]
    w = SimpleNamespace(log=log, acts=acts, booked=[], records={}, dates={}, class_of=lambda x: None)
    p = SimpleNamespace(id="me", under_way=None, ledger=[SimpleNamespace(id="c1", subject="shut", predicate="march.refused", value=True, when=0, lap=1, teller=None, doer=None),
                                                   SimpleNamespace(id="c2", subject="lost", predicate="survey.failed", value=True, when=0, lap=1, teller=None, doer=None)])
    picks = tuple(PS.plan_key(a.verb, "lost" if a.id == "a1" else "shut" if a.id == "a2" else "order", a.payload) for a in acts.values())
    begun = PS.plan_key("found", "works", {"subject": "works"})
    kept = PS.noted(w, p, None, PS.Kept(picks=picks, watch=(*picks, begun)), (0, 1, 1))
    got = {r["verb"]: (r["fate"], r["why"]) for r in PS.fates(kept)}
    assert got["survey"][0] == "ran" and got["survey"][1]["outcomes"] == ({"kind": "survey.failed", "degree": "Failure"},)
    assert got["march"][0] == "refused" and got["march"][1]["outcomes"] == ({"kind": "march.refused", "heard": (("shut", "march.refused", True),),
                                                                          "short": (None, "clause:nothing it could change", False)},)
    deaf = PS.noted(w, SimpleNamespace(id="me", under_way=None, ledger=[]), None, PS.Kept(picks=picks), (0, 1, 1))
    assert {r["verb"]: (r["fate"], r["why"]) for r in PS.fates(deaf)}["survey"] == ("ran", {"outcomes": ()})
    assert got["comply"] == ("waited", {"reason": "put_off"}) and "comply" not in {k[0] for k in kept.watch}
    assert got["found"] == ("gone", {"reason": "broken_off"})

    # later the log speaks again of an act that had ended (its term runs out) while he means to do the same thing again: the new pick is untouched
    again = PS.plan_key("survey", "lost", acts["a1"].payload)
    w.log.append(event("e6", "a1", "survey.failed", "Failure"))
    kept = PS.noted(w, p, None, dataclasses.replace(kept, picks=(again,), ended=()), (0, 2, 2))
    assert kept.picks == (again,) and [r["fate"] for r in PS.fates(kept) if r["verb"] == "survey"] == ["waited"]

    # what is about himself is not past doing, offered or not
    rest = PS.plan_key("tend", "me", {"subject": "me"})
    kept = PS.noted(w, p, None, PS.Kept(picks=(rest,), folded=len(w.log)), (0, 3, 3))
    assert kept.gone == () and [(r["fate"], r["why"]["reason"]) for r in PS.fates(kept)] == [("waited", "not_begun")]


def test_the_barriers_one_reading_asks_everyone_what_a_plain_reading_asks_them():
    """v19 PAGE: `_questions_at_barrier` asks inside `World.reading()`, where a place, a seat or a faction is read once for all. A lord's and a commoner's questions are
    the ones each is asked alone, and nothing is kept after."""
    w = build_realm(0)
    plain = {p.id: questions_for(w, p) for p in w.persons.values()}
    with w.reading():
        assert {p.id: questions_for(w, p) for p in w.persons.values()} == plain
        assert w.kept, "nothing was read once: this compared two plain readings"
    assert w.kept is None
    assert any(q.referents for qs in plain.values() for q in qs)


def test_what_is_put_to_him_waits_whether_or_not_a_row_answers_it():
    """v19 WAITING (D8 a): a plea on his question waits on him and stops the days once, with or without a row that answers it; a writ on the question is not by itself a thing put to him."""
    from ..harness import play_surface as PS
    from .test_letters import DUKE, _world
    w = _world()
    p = w.persons[DUKE]
    asked = PS.asked_of((SimpleNamespace(occasions=(("short_town", "petition_held"), ("some_writ", "writ"))),) * 2)
    assert asked == (("petition_held", "short_town"),), asked
    blank = SimpleNamespace(rows=())
    early = PS.noted(w, p, blank, PS.Kept(), (0, 19, 36), asked)
    assert early.asks == asked and (PS.ASKS, asked[0]) in PS.stop_reasons(p, early, None)
    assert (PS.ASKS, asked[0]) not in PS.stop_reasons(p, early, early)
    row = SimpleNamespace(candidate=SimpleNamespace(verb="issue", subject="short_town", operands={"plea": "short_town"}), reach=SimpleNamespace(form="met"))     # v19 PLEA: an answer names the paper
    assert PS.answers_him(row, asked) == asked[0]
    # a reply owed about the same thing is no second entry, and does not hide the plea
    reply = SimpleNamespace(candidate=SimpleNamespace(verb="tell", subject="short_town", operands={}), reach=SimpleNamespace(form="reply", other="p_low"))
    assert PS.noted(w, p, SimpleNamespace(rows=()), early, (0, 37, 54), asked).asks == asked
    # one paper and what it says are one thing
    paper = {"the_paper": SimpleNamespace(subject_matter={"terms": "the_terms"})}
    held = SimpleNamespace(occasions=(("the_terms", "terms_held"), ("the_paper", "terms_held")))
    assert PS.asked_of((held,), paper) == (("terms_held", "the_terms"),)


@pytest.mark.stretches(1)
def test_the_pipe_offers_a_dead_players_friend_first_and_plays_whoever_is_taken(monkeypatch):
    """ED-WR-0137 on the loop a client plays: the seat dies after the first season (planted as the matter step would kill them), the pipe says so with the season it happened in, offers their friend
    first and no dead person, and the second season is the taken one's. CONTROL: an id not offered is refused."""
    import json

    from ..data.matrix import Step, WriteClass
    from ..harness import play_surface as PS
    from ..loop.driver import SeasonDriver, mint_token
    from ..loop.matter import _die
    from ..queries import world_q
    from ..state.carriers import Tenure
    probe = build_realm(0)
    dead, friend = next((p, q) for p in world_q.playable(probe) if not [c for c in world_q.continuations(probe, probe.persons[p]) if c.tie != "anyone"]
                        for q in world_q.playable(probe) if q != p)
    real_build, real_season = PS.build_realm, SeasonDriver.season

    def build(seed):
        w = real_build(seed)
        w.add_tenure(Tenure("t_pipe_friend", dead, friend, "tie", 0))
        return w
    monkeypatch.setattr(PS, "build_realm", build)

    def play(take):
        played = []

        def season(self, *a, **k):
            out = real_season(self, *a, **k)
            played.append(self.w.tick)
            if len(played) == 1:
                self.w.step, self.w._emitted_by_write = Step.MATTER, []
                _die(self.w, mint_token(self.w, WriteClass.MATTER), dead)
            return out
        monkeypatch.setattr(SeasonDriver, "season", season)
        said: list = []

        class Wire:
            def write(self, s):
                said.append(json.loads(s))

            def flush(self):
                pass

            def readline(self):
                m = said[-1]
                if "died" in m:
                    return json.dumps({"take": take(m["offer"])}) + "\n"
                return '{"answer": null}\n' if "approach" in m else '{"halt": true}\n' if "runs_on" in m else '{"pick": []}\n'
        wire = Wire()
        PS.serve(0, 2, [dead], wire, wire)
        return said

    said = play(lambda offer: offer[0]["person"])
    (died,) = [m for m in said if "died" in m]
    assert died["died"] == {"person": dead, "season": 0}, died["died"]
    assert died["offer"][0] == {"person": friend, "name": probe.persons[friend].name, "tie": "friend"} and dead not in [c["person"] for c in died["offer"]]
    after = said[said.index(died) + 1:]
    assert any(m.get("sheet", {}) and m.get("stretch", {}).get("season") == 1 for m in after) and said[-1].get("end"), said[-1].keys()
    assert "refused" in play(lambda offer: "p_nobody")[-1]


# -- the page in words ------------------------------------------------------------------------------------------------------------------------------------
# GAME-STATE, lane season_loop: one season of the valley and two stretches of the realm are played from the seat, and the page is read as a player has it.

#: What no line for a player may hold: an id, a dotted or colon-joined code, `predicate = value`, a Python value, or a score.
CODE = re.compile(r"[A-Za-z0-9]_[A-Za-z0-9]|[0-9a-f]{12,}|\b[a-z]+:[a-z0-9]|\b[a-z]+\.[a-z]+\b|=|[{}]|\b(?:True|False|None)\b|\d\.\d")


@pytest.mark.stretches(2)
@pytest.mark.parametrize("name, person", [("valley", None), ("life", "Edeyja")])
def test_what_a_player_reads_holds_no_code_and_leaves_the_run_as_it_was(name, person):
    """Each stop's page is short, every word for more is answered, no line holds an id, a code or a score, and the world played under the pages is the plain run's. CONTROL: the instrument's own
    lines of the same stop do hold them, so the pattern can see one."""
    from ..harness import play_surface as PS, scenarios as SC
    made, pages, raw = [], [], []

    def pick(sheet):
        page = made[0].open(sheet)
        pages.append(page)
        raw.extend(PS.deliberation_lines(made[0].w, sheet))
        taken = list(PS.take_ranked(sheet))
        pages.append([line for word in PS.PAGE_MORE for line in made[0].ask(word)] + made[0].chose(taken))
        assert len(page) <= 13 and "They may:" in page, page
        assert made[0].ask("nonsense") is None
        return taken
    r = SC.run(name, 0, 1, pick=pick, person=person, on_build=lambda w: made.append(PS.Pages(w)))
    pages.append(made[0].close(r["seat"], r["ending"], r["kind"]))
    lines = [line for page in pages for line in page]
    assert r["seat_deliberations"] >= 1 and len(lines) > 40
    assert not [x for x in lines if CODE.search(x)]
    assert any(CODE.search(x) for x in raw)
    assert r["hash"] == SC.run(name, 0, 1, person=person)["hash"]


def test_a_mistyped_choice_asks_again_and_ends_nothing(monkeypatch, capsys):
    """`--play`: a word, a number the page does not hold and a number twice are each said to be no choice and asked again; the season plays to its end."""
    from ..harness import scenarios as SC
    monkeypatch.setattr("sys.stdin", io.StringIO("abc\n99999\n-1\n0 0\nself\n0\nnone\n" + "\n" * 40))
    assert SC.main(["valley", "--play"]) == 0
    said = capsys.readouterr().out
    assert said.count("is not a choice.") == 2 and "There is no choice 99999." in said and "Each choice can be named once." in said
    assert "They let the days go by." in said and said.rstrip().endswith("The seasons asked for have been played.")


@pytest.mark.stretches(2)
def test_a_death_is_read_in_words_and_another_taken_up_by_name(monkeypatch, capsys):
    """The seat dies after a season of the valley: the player is told so, offered the living by name, asked again after a slip, and reads the other's page, where what they knew is remembered
    and not heard. No line holds a code."""
    from ..data.matrix import Step, WriteClass
    from ..harness import scenarios as SC
    from ..loop.driver import mint_token
    from ..loop.matter import _die
    row = SC.SCENARIOS["valley"]

    def ending(w, who, left):
        if w.tick == 1 and "p_steward" in w.persons:
            w.step, w._emitted_by_write = Step.MATTER, []
            _die(w, mint_token(w, WriteClass.MATTER), "p_steward")
        return "time" if left <= 0 else None
    real = SC.carry_on

    def carry_on(w, overrides, pid, last, take, **more):
        ending(w, pid, 1)                                  # dead before the seat is looked at between the seasons
        return real(w, overrides, pid, last, take, **more)
    monkeypatch.setattr(SC, "carry_on", carry_on)
    monkeypatch.setitem(SC.SCENARIOS, "valley", SC.Scenario(build=row.build, seat=row.seat, ending=ending, kinds=row.kinds))
    replies = iter(["none"] * 4 + ["nobody", "0 1", "0"])
    monkeypatch.setattr("builtins.input", lambda prompt="": print(prompt) or next(replies, ""))
    assert SC.main(["valley", "--play", "--seasons", "2"]) == 0
    said = capsys.readouterr().out
    after = said.partition("Their character is dead.")[2]
    assert "   [0] the " in after and "'nobody' is not a choice." in after and "One must be chosen." in after
    assert "The steward is dead. The world goes on, and is played now as the " in after and "They remember: " in after
    assert not [x for x in said.splitlines() if CODE.search(x)]


def test_a_page_names_nothing_the_reader_could_not():
    """A paper is named by what it says only to one who has read it, and a tie by its two ends only to one whose tie it is. CONTROL: the telling that knows everything names both."""
    from types import SimpleNamespace as NS
    from ..harness import scenarios as SC
    from ..harness.act_render import Words
    from ..harness.chronicle import telling
    w = SC.inquiry_world(0)
    sheet, reader = f"rec:{SC.FORGE_ID}", w.persons[SC.INVESTIGATOR_SEAT]
    tie = next(t for t in w.tenures if t.kind == "hold" and t.subject == "p_bench_a").id
    told, shown = Words(w, telling(), {}), Words(w, telling(), {}, reader)
    assert shown.name(sheet) == "a paper" != told.name(sheet)
    assert shown.name(tie) == "something" != told.name(tie)
    has_read = NS(id=reader.id, tenures=reader.tenures, ledger=[*reader.ledger, NS(subject=sheet, predicate="content:faction_sheet", value=tuple(w.records[sheet].subject_matter.items()))])
    as_read = told.name(sheet)
    assert Words(w, telling(), {}, has_read).name(sheet) == as_read
    del w.records[sheet]                                   # burned unseen: to them it is the paper they read
    assert Words(w, telling(), {}, has_read).name(sheet) == as_read


def test_a_deed_names_nobody_for_what_they_may_not_have_done_or_suffered():
    """WITNESS claims a deed of its doer as well as of whom it was done to. A page says which only where the reader's own claims do: `touched`, a sighting, a death they know of."""
    from types import SimpleNamespace as NS
    from ..harness import scenarios as SC
    from ..harness.act_render import Words
    from ..harness.chronicle import telling
    w = SC.inquiry_world(0)
    a, b = "p_bench_a", "p_bench_b"
    claim = lambda who, kind, value=True, lap=3: Claim(f"c_{who}_{kind}_{lap}", "p_holder", who, kind, value, 1, "firsthand", 100, "own", lap)
    words = lambda *ledger: Words(w, telling(), {}, NS(id="p_holder", tenures=[], ledger=list(ledger)))
    A, B = words().name(a), words().name(b)
    both = words(claim(a, "person.died"), claim(b, "person.died"))           # one killed the other, and the two claims do not say which
    assert "died" not in both.claim(a, "person.died", True) and A in both.claim(a, "person.died", True)
    assert words(claim(a, "person.died")).claim(a, "person.died", True) == f"{A} died"
    assert words(claim(a, "person.died"), claim(b, "person.died"), claim(b, "exists:Person", 0)).claim(b, "person.died", True) == f"{B} died"
    said = words()
    assert said.claim(a, "challenge.issued", True, touched=b) == f"{A} challenged {B}"
    assert said.claim(a, "bond.refused", True, touched=b) == f"{A} turned away {B}'s friendship"       # its doer is the one asked
    assert said.claim(b, "requisition.taken", True, touched=b) == f"goods were taken from {B}"
    assert said.claim(a, "arrest.made", True) != f"{A} was arrested"
    assert "not held" in said.claim(f"rec:{SC.FORGE_ID}", f"held_by:{a}", False)


def test_what_a_cause_an_answer_and_two_claims_of_one_deed_say():
    """Whoever begins an argument speaks for its matter, and the choice says so; a plot names whom it is to unseat. What they were told to their face is told back where no claim of theirs holds it, and that it
    was a lie is not. A deed that reached them as two claims is one line with its doer. CONTROL: with a second deed of that kind that day, nobody is named for either."""
    from ..harness import play_surface as PS
    from ..epistemic import Seen
    from ..queries.person_q import Said
    from ..state.carriers import Event, Proposition
    w = build_realm(0)
    page, me = PS.Pages(w), w.persons[SEATED]
    a, b = (w.persons[x] for x in sorted(x for x, p in w.persons.items() if x != SEATED and not p.is_cohort)[:2])
    seats = [x for x in sorted(w.offices) if w.offices[x].rung][:2]
    plot = f"plot:{b.id}:{seats[0]}:{a.id}"
    w.propositions[plot] = Proposition(plot, "OUGHT", a.id, f"plot:{seats[0]}", None, 0)
    words = page.words = page.words_for(me)
    A, B = words.name(a.id), words.name(b.id)
    aim = f"a plot to unseat {A} from {words.office(seats[0])}"
    assert words.choice("argue", plot, {"to": a.id}) == f"try to win {A} over to {aim}"
    assert words.claim(plot, "plot.laid", True) == f"someone laid {aim}"                 # and not whose it is, though its id holds it
    heard = lambda n, subject, kind, lap=3: me.ledger.append(Claim(f"c_two{n}", SEATED, subject, kind, True, w.tick, "told_by", 100, "own", lap))
    heard(0, a.id, "office.established")
    heard(1, seats[0], "office.established")
    line = f"{A} set up {words.name(seats[0])}."
    assert line in page.news(me)
    heard(2, seats[1], "office.established")
    assert line not in page.news(me) and not any(A in x and "the office" in x for x in page.news(me)), page.news(me)
    w.acts.append(Act(id="lied", actor=b.id, verb="lie", payload={"subject": a.id, "to": SEATED, "said": Said(a.id, "person.died", True, 90, ())}))
    w.log.append(Event("ev_lied", "news.told", [], ["lied"], w.tick))
    me.ledger.append(Claim("c_lied", SEATED, a.id, "news.told", True, w.tick, "firsthand", 100, "own", 4))
    assert not any(" told them that " in x for x in page.news(me))                       # they do not hold who it was that spoke
    me.ledger.append(Claim("c_spoke", SEATED, "r_here", "seen", Seen("social", (), b.id, None), w.tick, "firsthand", 100, "own", 4))
    w.log.append(Event("ev_lied_dep", PS.DEPOSITED, [P.apparatus_receipt(w, "c_lied", "append", "Claim")], ["ev_lied"], w.tick))
    told = [x for x in page.news(me) if " told them that " in x]
    assert words.choice("argue", plot, {"to": b.id}, a.id) == f"try to win {B} over to a plot to unseat them from {words.office(seats[0])}"
    assert words.vague(f"{B} told {words.name(SEATED)} that someone tried to go unrecognised and failed", me) and not words.vague(f"{B} told {words.name(SEATED)} that {A} died", me)
    assert len(told) == 1 and told[0].startswith(f"{B} told them that ") and "fals" not in told[0], page.news(me)


def test_ones_own_blow_is_told_as_ones_own():
    """The claim of their own deed that is about themselves tells it the right way round. CONTROL: a blow they took in their own fight is told as one they took."""
    from ..harness import play_surface as PS, scenarios as SC
    from ..state.carriers import Event
    for struck, line in (("p_bench_b", "They wounded the bench b."), ("p_bench_a", "The bench b wounded them.")):
        w = SC.inquiry_world(0)
        page, me = PS.Pages(w), w.persons["p_bench_a"]
        w.acts.append(Act(id="blow", actor=me.id, verb="fight", payload={"subject": "p_bench_b"}))
        w.log.append(Event("ev_blow", "body.changed", [P.apparatus_receipt(w, struck, "set", "Person")], ["blow"], w.tick))
        me.ledger.append(Claim("c_blow", me.id, me.id, "body.changed", True, w.tick, "firsthand", 100, "own", 1, doer=me.id))
        w.log.append(Event("ev_dep", PS.DEPOSITED, [P.apparatus_receipt(w, "c_blow", "append", "Claim")], ["ev_blow"], w.tick))
        page.words = page.words_for(me)
        assert line in page.news(me), page.news(me)


def test_news_of_the_reader_says_they_and_what_says_little_waits_for_more():
    """Their name reads as `they`, `them`, `their` in news told to them and nobody else's does; a line that leaves out who or what is no line of the page's few."""
    from ..harness import play_surface as PS
    say = lambda text: PS.as_they(text, "the steward")
    assert say("the steward was dismissed from a post") == "they were dismissed from a post"
    assert say("the miller would not answer the steward's questions") == "the miller would not answer their questions"
    assert say("Bo says that the steward has a new standing") == "Bo says that they have a new standing"
    assert say("the miller challenged the steward") == "the miller challenged them"
    assert say("the fight between Bo and the steward was stopped") == "the fight between Bo and them was stopped"
    assert say("Bo and the steward became friends") == "they and Bo became friends"
    w = build_realm(0)
    page, me, other = PS.Pages(w), w.persons[SEATED], next(p for p in w.persons.values() if p.id != SEATED and not p.is_cohort)
    page.words, page.pid = page.words_for(me), SEATED
    name, town = page.words.name(other.id), next(r.id for r in w.rungs.values() if r.kind == "settlement")
    heard = lambda n, subject, kind, value=True, source="firsthand", **more: me.ledger.append(Claim(f"c_new{n}", SEATED, subject, kind, value, 3, source, 100, "own", 1, **more))
    heard(0, other.id, "proposition.uttered")                                        # says too little for the page
    heard(1, SEATED, "arrest.made")                                                  # says little, and it happened to them
    heard(2, town, "stores:grain", 5, doer=SEATED)                                   # what they went and found
    heard(3, SEATED, "warrant.issued", source="told_by", chain=(other.id,))          # what they are told of themselves, and did not know
    heard(4, town, f"held_by:{SEATED}")                                              # how things stand with them
    page.fresh = page.news(me)
    shown = {"There was an arrest, and they were in it.", f"{name} says that a warrant went out that had to do with them.",
             f"{page.words.name(town)[:1].upper() + page.words.name(town)[1:]} has 5 measures of grain in store."}
    assert set(page.shown_news(9)) == shown, page.fresh
    assert set(page.fresh) - shown == {f"{name} proclaimed something."}


def test_a_sitting_is_argued_in_words_and_every_move_of_it_has_its_own(monkeypatch):
    """The played speaker reads what is in issue, how the room leans and what they may say, with no code; `more` shows the rest; a slip is asked again; a number says what it reads as, and a blank leaves
    it to them. Every move, ground and issue the rosters hold has its words."""
    from ..data.rosters import GROUNDS, ISSUE_RUNGS, PROCEEDING_MOVES
    from ..harness import governance_spine as G, scenarios as SC
    from ..harness.chronicle import telling
    from .test_sc_hearing_sitting import _sit
    rows = set(telling().sitting)
    assert {*PROCEEDING_MOVES, *(f"ground.{g}" for g in GROUNDS), *(f"issue.{i}" for i in ISSUE_RUNGS)} <= rows
    made, lines, seen, real = [], [], [], G.build_hearing
    monkeypatch.setattr(G, "build_hearing", lambda *a: (made.append(SC.Pages(w := real(*a))), w)[1])
    replies = iter(["more", "news", "zz", "1 2", "14"])
    host = SC.played_host(G.ACCUSER, read=lambda prompt: next(replies, ""), out=lines.append, pages=lambda: made[0])
    _sit(2, decide=lambda v: (seen.append((v, c := host.deciders["social_contest.proceeding"](v))), c)[1])
    assert len(seen) == 2 and "In issue: what happened. Turns left to them: 2." in lines and lines.count("They may:") == 2
    assert "There is nothing to tell." in lines                                            # a word of the page is answered there too
    assert "'zz' is not a choice." in lines and "One thing is said at a time." in lines
    first, second = seen
    assert first[1].move == first[0].options[14].move == "present" and any(x.startswith("   [14] bring out ") for x in lines)
    assert second[0].board and any(x.startswith("Brought out so far: ") for x in lines)
    assert second[1] is None                               # left to their own judgement
    # a talk that is no court has no rung in issue but the matter itself, and a point beaten down is no longer said to stand
    page = made[0].sitting(dataclasses.replace(second[0], issue=G.CHARGE, live_theirs=(0, "authority", None, 0.0)))
    assert any(x.startswith("In issue: the aim ") for x in page) and not any(x.startswith("Unanswered") for x in page)
    assert not [x for x in (*lines, *page) if CODE.search(x) or "court" in x]


@pytest.mark.stretches(2)
def test_a_talk_of_theirs_is_put_to_the_player_and_left_to_them_is_the_run_unplayed(monkeypatch):
    """An argument between two is put to the player of either, with no judge and no court. Every talk is asked for, so the season has some: blanks throughout leave the hash of the run nobody plays;
    keeping silent throughout leaves another."""
    from types import SimpleNamespace as NS
    from ..harness import play_surface as PS, scenarios as SC
    from ..harness.play_surface import set_apart

    def played(reply):
        made, lines, asked = [], [], []

        def pick(sheet):
            page = made[0]
            page.every_talk = True
            page.open(sheet)
            page.chose(taken := list(PS.take_ranked(sheet)))
            return taken

        def host(pid):
            h = SC.played_host(pid, read=lambda prompt: reply(asked[-1]), out=lines.append, pages=lambda: made[0])
            (role, decide), = h.deciders.items()
            return dataclasses.replace(h, deciders={role: lambda v: (asked.append(v), decide(v))[1]})
        r = SC.run("life", 0, 1, pick=pick, person="Aldric Tormann", host=host, on_build=lambda w: made.append(PS.Pages(w)))
        return r["hash"], lines, asked
    plain = SC.run("life", 0, 1, person="Aldric Tormann")["hash"]
    left, lines, asked = played(lambda v: "")
    silent, _, _ = played(lambda v: str(next(i for i, o in enumerate(v.options) if o.move == "rest")))
    assert asked and left == plain and silent != plain, (len(asked), left, plain, silent)
    assert any(" try to win " in x or " tries to win them over to " in x or " with them about " in x for x in lines), lines[:12]
    assert any(x.startswith("What told most was ") for x in lines)                        # how it went, as it ends
    # what moved whoever heard it, and not what moved the one who said it
    page = PS.Pages(w := build_realm(0), SEATED)
    other = next(p.id for p in w.persons.values() if p.id != SEATED and not p.is_cohort)
    beat = lambda who, side, *moved: NS(mover=who, voice=who, side=side, ground="consequence", moved=moved)
    monkeypatch.setattr(PS.world_q, "ending_beats", lambda e: e.beats)
    act = Act(id="t", actor=SEATED, verb="argue", payload={"subject": "fac_valorsmark", "to": other})
    page.spoke = True
    said = page.ended(act, [NS(kind="argument.held", beats=(beat(SEATED, "for", (other, 1439)), beat(other, "against", (SEATED, -719), (other, -1792))))])
    assert said[1] == "What told most was their own argument from what will come of it.", said
    assert set_apart([{"order": 5.0, "chance": 2.0}, {"order": 5.0}, {"order": 5.0, "kin": 0.1}, {"order": 5.0, "chance": 1.0, "fear": 3.0}, {}]) == [["chance"], ["order"], ["order"], ["fear"], []]
    assert set_apart([{"order": 5.0, "chance": 1.0}] * 2) == [["chance", "order"]] * 2   # two that would say one thing say a second
    assert not [x for x in lines if CODE.search(x) or "court" in x]


@pytest.mark.stretches(3)
def test_a_day_round_the_town_is_asked_and_answered_in_words():
    """Who can be called on, what can be asked, what each answered and what may be asked next, in names; the last answer, which no question follows, is on the next page; a slip is asked again. Blanks throughout are
    the run unplayed. And who asks the player is told, with what they may answer."""
    from types import SimpleNamespace as NS
    from ..decision.options import Candidate
    from ..harness import play_surface as PS, scenarios as SC

    def played(going, reply):
        made, lines = [], []

        def pick(sheet):
            page = made[0]
            lines.extend(page.open(sheet))
            if going and "There is nobody here they could call on now." not in (listed := page.visit("visit")):
                lines.extend([*listed, *page.visit("visit 0"), *page.visit("visit 0 99"), *page.visit("visit 0 1")])
            taken = PS.Picks(PS.take_ranked(sheet) if page.call is None else ())
            taken.calls = page.call
            lines.extend(page.chose(taken))
            return taken
        asks = []
        hands = SC.own_hands(lambda: made[0], lambda prompt: "" if prompt.startswith("They say") else (asks.append(prompt), reply(len(asks)))[1], lambda text: lines.extend(text.split("\n")))
        r = SC.run("life", 0, 1, pick=pick, person="Peder Almstedt", hands=hands, on_build=lambda w: made.append(PS.Pages(w)))
        return r, lines, asks, made[0]
    r, lines, asks, page = played(True, lambda n: {1: "zz", 2: "0 1"}.get(n, "0"))
    assert len(asks) > 3 and "'zz' is not a choice." in lines and "One at a time." in lines and "There is no such call." in lines
    assert any(" says that " in x and not x.startswith("Heard") for x in lines) and any(x.startswith("Heard: ") and " told them that " in x for x in lines)
    assert not [x for x in lines if CODE.search(x)]
    me = r["world"].persons[r["seat"]]
    other = next(x for x in page.names if x != me.id)
    asks = page.answered(me, None, None, (PS.FollowUp(other, me.id), PS.FollowUp(other, me.id, True)))
    assert asks[1:] == [f"   [0] ask {page.names[other]} about them", f"   [1] have it out with {page.names[other]}, who would not speak of them"]
    # what they noticed of an answer is said and names the matter as the question did; where they noticed nothing, nothing is said of it; and they may press on a hint though they were answered
    third = next(x for x in page.names if x not in (me.id, other) and x in r["world"].persons)
    def heard(about, *hints):
        said = page.answered(me, NS(payload={"subject": other, "on": about, "hints": hints}), "interview.unknown", (PS.FollowUp(other, about, True, hints=hints),))
        return said[2:said.index("They may:")], said[-1]
    assert heard(third, "uneasy", "misfit") == ([f"{page.names[other]} was not easy when asked about {page.names[third]}.", f"{page.names[other]}'s answer about {page.names[third]} does not fit what they remember."],
                                                f"   [0] press {page.names[other]} further about {page.names[third]}")
    assert heard(other, "uneasy")[0] == [f"{page.names[other]} was not easy when asked about themself."] and heard(me.id, "uneasy")[0] == [f"{page.names[other]} was not easy when asked about them."]
    assert heard(third)[0] == []
    both = (PS.FollowUp(third, other), PS.FollowUp(third, other, True), PS.FollowUp(other, third, True))
    assert [x[:6] for x in page.answered(me, NS(payload={"subject": other, "on": third}), "interview.unknown", both)[-3:]] == ["   [2]", "   [0]", "   [1]"]      # to press on what was just heard is first, under its own number
    put = page.asked_about(me, NS(actor=other, payload={"subject": me.id, "on": other}), (Candidate("tell", other, {"to": other, "said": None}), "refused"))
    assert put[1].startswith(f"{page.names[other]} asks them about ") and put[-1] == "   [1] say nothing of it"
    assert played(False, lambda n: "")[0]["hash"] == SC.run("life", 0, 1, person="Peder Almstedt")["hash"]


def test_which_talks_are_put_to_the_player():
    """What is about them, or touches an aim, a post or a kinsman of theirs, or one who wronged them, or what they chose by number; no other, unless they ask for every one. A sitting always."""
    from types import SimpleNamespace as NS
    from ..harness import play_surface as PS
    from ..queries import world_q
    from ..state.carriers import Proposition, Tenure
    w = build_realm(0)
    page, me = PS.Pages(w), w.persons[SEATED]
    other = next(p.id for p in w.persons.values() if p.id != SEATED and not p.is_cohort and not any(t.kind == "kin" and me.id in (t.subject, t.object) for t in p.tenures))
    for name, subject in (("idle", "set_s_020"), ("mine", SEATED), ("seat", next(t.object for t in me.tenures if t.kind == "hold"))):
        w.propositions[name] = Proposition(name, "HOLDS", subject, "is spoken of", True, 0)
    def talk(matter, rite="conversation", act=None, mine="for", theirs="against", turns=1):
        """Why it is put to the player, or `None`."""
        room = [NS(id=SEATED, side=mine, decides=mine == "against"), NS(id=other, side=theirs, decides=theirs == "against")]
        put = page.talk(SEATED, NS(matter=matter, rite=NS(id=rite, turns=turns), room=room), act)
        return None if not put else "sitting" if page.now is None else page.now[4]
    assert [talk("idle"), talk("mine"), talk(world_q.ambitions(w, me)[0]), talk("seat"), talk("idle", rite="default")] == [None, "self", "aim", "post", "sitting"]
    assert talk("mine") and page.now[5] == "talk." and talk("mine", mine="against", theirs="for") and page.now[5] == "own."      # whose mind is to be moved
    assert talk("idle", turns=6) == "long" and talk("mine", turns=6) == "self"
    argue = Act(id="a_talk", actor=SEATED, verb="argue", payload={"subject": "idle", "to": other})
    assert not talk("idle", act=argue)
    page.picked[SEATED] = {PS.plan_key("argue", "idle", argue.payload)}
    assert talk("idle", act=argue) == "chosen" and not talk("idle")
    assert page.talks() and talk("idle") == "all" and page.talks() and not talk("idle")
    me.ledger.append(Claim("c_wrong", SEATED, other, "person.captured", True, w.tick, "firsthand", 100, "own", 1, touched=SEATED))
    assert talk("idle") == "harmed"
    w.add_tenure(Tenure("t_kin_talk", SEATED, other, "kin", since=0))
    assert talk("idle") == "kin"


def test_a_sitting_left_to_them_is_decided_as_it_is_unplayed():
    """In the hearing the accuser decides by a draw over their own interior, and a turn the player leaves blank is theirs in the same way: one Event at one band, at each of several seeds. CONTROL: one
    who only keeps silent comes to another somewhere among them."""
    from ..harness import scenarios as SC
    from ..queries.inputs import Choice
    from .test_sc_hearing_sitting import _sit
    seen = [[_sit(seed, decide=d)[4] for seed in range(6)] for d in (None, lambda v: None, lambda v: Choice("rest"))]
    assert seen[0] == seen[1] != seen[2]


def test_the_rest_of_a_talk_can_be_left_to_them(monkeypatch):
    """`leave` at the first turn asks nothing more of this talk, which is then decided as it is unplayed; the next talk asks again."""
    from ..harness import governance_spine as G, scenarios as SC
    from .test_sc_hearing_sitting import _sit
    made, asked, real = [], [], G.build_hearing

    def build(*a):                                         # one `Pages` over both sittings, as over one run
        w = real(*a)
        made.append(SC.Pages(w)) if not made else setattr(made[0], "w", w)
        return w
    monkeypatch.setattr(G, "build_hearing", build)
    host = lambda: SC.played_host(G.ACCUSER, read=lambda prompt: (asked.append(prompt), "leave")[1], out=lambda line: None, pages=lambda: made[0])
    assert _sit(2, decide=host())[4] == _sit(2)[4] and len(asked) == 1
    assert made[0].left
    _sit(2, decide=host())
    assert len(asked) == 2


def test_every_ending_a_scenario_can_reach_has_its_words():
    from ..harness import scenarios as SC
    from ..harness.chronicle import telling
    ends = {name for row in SC.SCENARIOS.values() for name in row.kinds} | set(SC.ENDING_KINDS)
    assert ends == set(telling().endings)
