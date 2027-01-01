"""B11.65, B11.66 -- THE `public:` COLUMN ON EVERY VERB ROW AND THE NOTICE DRAW (`18_DETERMINISM_notice_is_a_draw`).

B11.65 (Exact edits 1). A deed is public only when its verb row says so, and the column is required: a row without it, or with a value
that is not a boolean, never loads. Each test plants the defect in a copy of `verb_table.yaml` and observes `_load_verb_table` refuse it;
the unplanted copy is the control.

B11.66 (Exact edits 2 to 7). At `notice_arm: on` a bystander admitted to a deed draws once whether he saw it (`notice.notice`); the arm
SHIPS `on` (R07.fi, B98.18), and each test below sets the arm it reads. The hand world is `harness/scenarios.py`'s forging (`FORGER` forges in the room of
two non-party witnesses, `p_low` and `p_mid`), flat-folded so the forging lands; `notice` is asked of the logged Event over many world
seeds (the key is `H(seed, tick, pid, "notice:" + event id)`, so the seed is the sample), and the realm tests read the seeded realm.
"""
from __future__ import annotations

from collections import Counter
from dataclasses import replace

from engine.season import epistemic, notice as N
from engine.season.data import rosters
from engine.season.data.fixtures import DEFAULT_FIXTURES
from engine.season.data.rosters import WITNESS_CHANNELS
from engine.season.harness import probes as P
from engine.season.harness.scenarios import ABOUT, FAC, FORGE_ID, FORGER, INVESTIGATOR, conceal_forger, hear, step
from engine.season.loop import resolve as R, witness as W
from engine.season.loop.driver import SeasonDriver
from engine.season.queries import cache
from engine.season.state.attribution import live_cover
from engine.season.state.carriers import Act, Event, Proposition, Record, StateChange, Tenure
from engine.season.harness.flat_fold import flat_fold
from engine.season.tests.test_u1_capability_surface import _planted_verb_load, _refused, _row, _shipped_rows

ON = DEFAULT_FIXTURES.sweep("notice_arm", "on")
OFF = DEFAULT_FIXTURES.sweep("notice_arm", "off")
BANDS = ("Failure", "Partial", "Success", "Overwhelming")
HEAD = WITNESS_CHANNELS[0]
SEEDS = range(200)







# --------------------------------------------------------------------------------------------------------------------------
# B11.66 -- the notice draw
# --------------------------------------------------------------------------------------------------------------------------

def _forged(fixtures, seed: int = 1, covered: bool = False, plant=None):
    """`(w, d, e)`: the tiny world flat-folded, the forger (in the room of `p_low` and `p_mid`) forging a sheet on `ABOUT`; `e` is the one Event `record.forged`. `covered`: he takes a cover first.
    `plant(w)`: what a test puts on a witness's sheet before the forging."""
    w = flat_fold(P.tiny_world(fixtures))
    w.world_seed = seed
    if plant is not None:
        plant(w)
    w.propositions[FAC] = Proposition(FAC, "HOLDS", "Valorsmark", "is a faction of this world", True, 0)
    for pid in (INVESTIGATOR, ABOUT):
        w.add_tenure(Tenure(f"t_commit_{pid}", pid, FAC, "commit", since=0))
    d = SeasonDriver(w)
    hear(w, FORGER, ABOUT)
    if covered:
        conceal_forger(w, d)
    # v12 B26.09: `forge` copies a paper he holds -- a sheet planted in his hand (a survey would be an Event of its own, noticed by the same witnesses, and the counts below are the forging's)
    w.records["rec:fi03_seed"] = Record("rec:fi03_seed", "Hh", "faction_sheet", subject_matter={"proposition": FAC, "members": [], "holdings": [], "seats": [], "head": None}, stages=[])
    w.add_tenure(Tenure("t_hold_fi03_seed", FORGER, "rec:fi03_seed", "hold", since=0))
    (e,) = step(w, d, Act(id=FORGE_ID, actor=FORGER, verb="forge", payload={"subject": "rec:fi03_seed", "to": FORGER}))
    assert e.kind == "record.forged"
    return w, d, e


def _bands(w, pid: str, e, ch: str = HEAD, seeds=SEEDS) -> list:
    """`pid`'s notice band of `e` at each world seed: the draw's key carries the seed, so each is one independent sample of the one pair."""
    out = []
    for s in seeds:
        w.world_seed = s
        w.discard_caches()
        out.append(N.notice(w, pid, e, ch))
    return out


def _ledger(w, pid: str) -> list:
    return [(c.subject, c.predicate, repr(c.value), c.confidence, c.source) for c in w.persons[pid].ledger]


def _realm_at_on(monkeypatch=None, spy=None):
    """The seed-0 realm, one season of two stretches, at `notice_arm: on`; `spy` (a wrapper of `witness.notice`) is installed for the run."""
    from engine.season.boot.realm import build_realm
    from engine.season.harness.populated import run
    if spy is not None:
        monkeypatch.setattr(W, "notice", spy(W.notice))
    w = build_realm(0, fixtures=ON.sweep("season_laps", 2))
    run(1, 0, w=w)
    return w


def test_all_four_bands_occur(monkeypatch):
    """Gate 1, the first clause: at `notice_arm: on` the seed-0 realm, one season, draws the four bands of the one ladder; pairs out of scope exist (`None`) and pairs that drew exist,
    so both halves of the scope were reached. The spy counts what WITNESS asked of `notice`."""
    seen: Counter = Counter()

    def spy(real):
        def asked(w, pid, e, ch, trail=None, **kw):
            band = real(w, pid, e, ch, trail, **kw)
            seen[band] += 1
            return band
        return asked

    _realm_at_on(monkeypatch, spy)
    assert set(seen) - {None} == set(BANDS), dict(seen)
    assert seen[None] > 0


def test_party_deposits_equal_across_arms():
    """Gate 1, the third clause, at the one barrier where the two arms can be told apart: the same forging witnessed at `off` and at `on`, over 12 world seeds. The DOER'S ledger is
    equal at every seed (a doer who does not know his own act is the falsifier); a non-party's, at `on`, never holds more than at `off`, holds less in sum, and holds something."""
    lower = off_total = on_total = 0
    for seed in range(12):
        (w_off, _d, _e), (w_on, _d2, _e2) = _forged(OFF, seed), _forged(ON, seed)
        assert _ledger(w_on, FORGER) == _ledger(w_off, FORGER) and len(_ledger(w_off, FORGER)) > 0, seed
        for pid in ("p_low", "p_mid"):
            n_off, n_on = len(w_off.persons[pid].ledger), len(w_on.persons[pid].ledger)
            assert n_on <= n_off, (seed, pid)
            off_total, on_total, lower = off_total + n_off, on_total + n_on, lower + (n_on < n_off)
    assert lower > 0 and 0 < on_total < off_total, (lower, on_total, off_total)


def test_a_partial_notice_names_the_event_and_not_the_hand_and_a_failure_nothing():
    """The falsifier's second clause and the graded outcomes: at a seed where a witness draws a Partial, he holds that the deed happened (the sighting's kind, the thing written) and holds
    NO claim about the forger and a `seen` claim whose `who` is withheld, where at `off` he holds both; at a seed where he draws a Failure he holds nothing this Event deposited."""
    seen_partial = seen_failure = 0
    for seed in range(60):
        w_off, _d, e_off = _forged(OFF, seed)
        w_on, _d2, e_on = _forged(ON, seed)
        w_on.discard_caches()
        band = N.notice(w_on, "p_mid", e_on, HEAD)
        held_off, held_on = w_off.persons["p_mid"].ledger, w_on.persons["p_mid"].ledger
        who_off = [c.value.who for c in held_off if c.predicate == epistemic.SEEN_PREDICATE]
        who_on = [c.value.who for c in held_on if c.predicate == epistemic.SEEN_PREDICATE]
        if band == "Partial":
            assert who_off == [FORGER] and who_on == [None], (seed, who_off, who_on)
            assert any(c.subject == FORGER for c in held_off) and not any(c.subject == FORGER for c in held_on), seed
            assert any(c.predicate == e_on.kind for c in held_on), seed
            seen_partial += 1
        elif band == "Failure":
            assert len(held_on) == len(held_off) - len([c for c in held_off if c.predicate in (e_off.kind, epistemic.SEEN_PREDICATE)]), seed
            seen_failure += 1
    assert seen_partial > 0 and seen_failure > 0, (seen_partial, seen_failure)


def test_an_overwhelming_and_a_success_notice_both_deposit_the_default_confidence():
    """The graded outcomes' last two: since `competence_gain` left, a witness (`inquiry` 7) whose draw is Overwhelming and one whose draw is a Success both hold the deed at
    `confidence_default`, the `off` confidence exactly. Over 40 world seeds both bands are met."""
    full = DEFAULT_FIXTURES.get("confidence_default")
    met = Counter()

    def trained_witness(w):
        w.persons["p_mid"].capability["inquiry"] = 7

    for seed in range(40):
        (w_off, _d, e_off), (w_on, _d2, e_on) = (_forged(OFF, seed, plant=trained_witness),
                                                 _forged(ON.sweep("notice_ob", "plain"), seed, plant=trained_witness))
        w_on.discard_caches()
        band = N.notice(w_on, "p_mid", e_on, HEAD)
        kind_conf = lambda w, e: [c.confidence for c in w.persons["p_mid"].ledger if c.predicate == e.kind]      # noqa: E731
        if band == "Overwhelming":
            assert kind_conf(w_on, e_on) and set(kind_conf(w_on, e_on)) == {full} and kind_conf(w_off, e_off) and set(kind_conf(w_off, e_off)) == {full}, seed
        elif band == "Success":
            assert kind_conf(w_on, e_on) == kind_conf(w_off, e_off) and kind_conf(w_on, e_on), seed
        met[band] += 1
    assert met["Overwhelming"] > 0 and met["Success"] > 0, dict(met)


def test_inquiry_three_notices_more_often_than_default():
    """Gate 2, the first clause: over 200 world seeds a witness holding `inquiry` 3 notices a forging (any band above Failure) more often than one holding none, and neither share is 0 or 1.
    `plain` is the level, so the covert step is the only one on the obstacle (a heavier one saturates at the ceiling and the two pools read alike)."""
    w, _d, e = _forged(ON.sweep("notice_ob", "plain"))
    w.persons["p_low"].capability["inquiry"] = 3
    trained, untrained = (sum(b != "Failure" for b in _bands(w, pid, e)) / len(SEEDS) for pid in ("p_low", "p_mid"))
    assert 0 < untrained < trained < 1, (untrained, trained)


def test_cover_quality_lowers_notice():
    """Gate 2, the second clause: a forger holding a cover of quality 1 (a Success `conceal`) is noticed less often than one whose cover is of quality 0 -- the same world, the same
    Event, the same 200 seeds, only the cover Record's `forgery_quality` differs -- no seed noticing him MORE under the better cover, some noticing him less, and no share 0 or 1."""
    w, _d, e = _forged(ON.sweep("notice_ob", "plain"), covered=True)
    cover = w.records[live_cover(w, FORGER)]
    assert cover.forgery_quality == 1
    rank = {b: i for i, b in enumerate(BANDS)}
    good = [rank[b] for b in _bands(w, "p_mid", e)]
    cover.forgery_quality = 0
    none = [rank[b] for b in _bands(w, "p_mid", e)]
    assert all(g <= n for g, n in zip(good, none)) and any(g < n for g, n in zip(good, none)), (sum(good), sum(none))
    assert 0 < sum(n > 0 for n in none) / len(SEEDS) < 1 and 0 < sum(g > 0 for g in good) / len(SEEDS) < 1


def test_a_better_sabotage_is_noticed_less_often():
    """B12c.09 (`IS-B3-SE-05`): a deed done well is noticed less often. The same Event, the same witness, the same 200 world seeds, only the deed's own band (`Event.degree`) differs: the
    share of seeds on which he notices it (any band above Failure) falls strictly from a Failure to an Overwhelming deed, no band's share is 0 or 1, and no seed notices a better deed that
    it missed at a worse one (the draw is keyed to the pair and the Event, so the seeds are paired). `plain` is the level, so no heavier term saturates at the ceiling. CONTROL: a deed with
    no band reads as a Failure's, the term not listed."""
    w, _d, e = _forged(ON.sweep("notice_ob", "plain"))
    seen = {band: [b != "Failure" for b in _bands(w, "p_mid", replace(e, degree=band))] for band in BANDS}
    assert [b != "Failure" for b in _bands(w, "p_mid", replace(e, degree=None))] == seen["Failure"], "a deed with no band moved a draw"
    checked = len(seen["Failure"])
    assert checked >= 200 and all(len(v) == checked for v in seen.values())
    share = {band: sum(v) / checked for band, v in seen.items()}
    assert share["Failure"] > share["Partial"] > share["Success"] > share["Overwhelming"], share
    assert all(0 < x < 1 for x in share.values()), share
    ranked = [seen[b] for b in BANDS]
    for worse, better in zip(ranked, ranked[1:]):
        assert all(w_ or not b_ for w_, b_ in zip(worse, better)), "a seed noticed a better deed that it missed at a worse one"


def test_the_scope_of_a_draw():
    """A pair draws iff the Event is a deed and he is neither its doer, nor the person its act is aimed at (the verb row's `counterparty`), nor a subject of its changes; a `public` row's deed deposits without a draw to those presence admitted and still
    draws for one a later channel did. Each clause beside its control: the same Event asked of a person in scope reads a band."""
    w, _d, e = _forged(ON)
    assert N.notice(w, "p_mid", e, HEAD) in BANDS                                 # control: a non-party at the head channel draws
    assert N.notice(w, FORGER, e, HEAD) is None                                    # the doer
    subject_event = Event("ev_subject", e.kind, [StateChange("p_low", "set", "Event", field="body")], list(e.causes), w.tick)
    assert N.notice(w, "p_low", subject_event, HEAD) is None                       # a subject of the changes (the forger's act caused it; p_low is what it changed)
    w.acts.append(Act(id="a_aimed", actor=FORGER, verb="give", payload={"to": "p_mid", "subject": "x"}))
    aimed_event = Event("ev_aimed", e.kind, [], ["a_aimed"], w.tick)
    assert N.notice(w, "p_mid", aimed_event, HEAD) is None                         # the person the act is aimed at (`give`'s `to`, the row's `counterparty`)
    assert N.notice(w, "p_low", aimed_event, HEAD) in BANDS                        # control: a bystander of the same act draws
    not_a_deed = Event("ev_plain", "claim.deposited", list(e.changes), list(e.causes), w.tick)
    assert N.notice(w, "p_mid", not_a_deed, HEAD) is None                          # not a deed kind
    w.acts.append(Act(id="a_public", actor=FORGER, verb="petition", payload=None))
    public = Event("ev_public", "petition.filed", [], ["a_public"], w.tick)
    assert N.notice(w, "p_mid", public, HEAD) is None                              # a public row's deed, presence-admitted
    assert N.notice(w, "p_mid", public, "document_key") in BANDS                    # the same deed, admitted by a later channel, draws (a watch does not: NOTICE/3)
    w.acts.append(Act(id="a_private", actor=FORGER, verb="forge", payload=None))
    assert N.notice(w, "p_mid", Event("ev_private", "petition.filed", [], ["a_private"], w.tick), HEAD) in BANDS   # control: the same kind from a row that is not public


def test_the_people_an_edge_change_is_about_do_not_draw():
    """NOTICE/1 (v17; W4, change 2): a change to a seat, to custody or to a paper's holding names the EDGE's id, so the dismissed, the freed and the robbed are parties and no
    bystanders (`_public_edge_ends` returns both ends). Each beside its control: a man at neither end of the same edge draws."""
    w, _d, e = _forged(ON)
    w.records["rec:taken"] = Record("rec:taken", "Hh", "text", stages=[])
    for tid, kind, obj in (("t_seat", "hold", "off:seat"), ("t_held", "hold", "rec:taken"), ("t_custody", "detain", FORGER)):
        w.add_tenure(Tenure(tid, "p_mid", obj, kind, since=0))
        ev = Event(f"ev_{tid}", e.kind, [StateChange(tid, "close", "Tenure", field="until")], list(e.causes), w.tick)
        assert N.notice(w, "p_mid", ev, HEAD) is None, f"{kind} of {obj}: the end of the edge drew"
        assert N.notice(w, "p_low", ev, HEAD) in BANDS, f"{kind} of {obj}: the control did not draw"


def test_the_man_an_act_is_done_to_does_not_draw_it():
    """NOTICE/1: the `dispatch` row names its counterparty (`subject`), so the man an order names is a party; so is the man fought, tended or taught, whose row names none and asks him
    present (`with`), even where the act came to nothing and changed nobody. A bystander of the same act draws, and so does the man an account is only ABOUT."""
    w, _d, e = _forged(ON)
    for verb in ("dispatch", "fight", "tend", "train"):
        w.acts.append(Act(id=f"a_{verb}", actor=FORGER, verb=verb, payload={"subject": "p_mid"}))
        ev = Event(f"ev_{verb}", e.kind, [], [f"a_{verb}"], w.tick)
        assert N.notice(w, "p_mid", ev, HEAD) is None, f"the man a {verb} was done to drew to notice it"
        assert N.notice(w, "p_low", ev, HEAD) in BANDS, verb
    w.offices["off:kept"] = replace(w.offices["off_duke"], id="off:kept")
    w.add_tenure(Tenure("t_kept", "p_mid", "off:kept", "hold", since=0))
    w.acts.append(Act(id="a_revoke", actor=FORGER, verb="revoke", payload={"subject": "off:kept"}))
    withstood = Event("ev_withstood", "revocation.resisted", [], ["a_revoke"], w.tick)
    assert N.notice(w, "p_mid", withstood, HEAD) is None and N.notice(w, "p_low", withstood, HEAD) in BANDS, "the officer who kept his seat drew to notice the attempt on it"
    next(t for t in w.tenures if t.id == "t_kept").until = w.tick
    assert N.notice(w, "p_mid", withstood, HEAD) is None, "he kept the seat, lost it later in the lap, and drew to notice the attempt he had withstood"
    w.acts.append(Act(id="a_about", actor=FORGER, verb="create_record", payload={"subject": "p_mid"}))
    assert N.notice(w, "p_mid", Event("ev_about", e.kind, [], ["a_about"], w.tick), HEAD) in BANDS


def test_a_watch_is_no_blindfold():
    """NOTICE/3 (v17; VD 06, `surveil`): a person admitted to a deed by his watch draws against what a bystander draws against, not a level harder, and a public row's deed
    deposits to him without a draw. Over 200 seeds (each one theft) his band by the watch is his band by presence; the control is a later channel, which still sees less."""
    w, _d, e = _forged(ON)
    watch, present, other = (_bands(w, "p_mid", e, ch) for ch in ("surveil", HEAD, "document_key"))
    assert watch == present
    seen = lambda bands: sum(b != "Failure" for b in bands)
    assert seen(other) < seen(present), "the control channel draws no harder: the test observes nothing"
    w.acts.append(Act(id="a_pub", actor=FORGER, verb="petition", payload=None))
    public = Event("ev_pub", "petition.filed", [], ["a_pub"], w.tick)
    assert N.notice(w, "p_mid", public, "surveil") is None


def test_a_telling_is_not_a_notice_draw(monkeypatch):
    """The source's "a telling ... is unchanged": a `news.told` Event never reaches `notice` through WITNESS, so its hearers keep the told channel at `on` as at `off`. Observed as the
    spy never being asked of that kind over a realm season that held a telling (the control)."""
    asked = []

    def spy(real):
        def seen(w, pid, e, ch, trail=None, **kw):
            asked.append(e.kind)
            return real(w, pid, e, ch, trail, **kw)
        return seen

    w = _realm_at_on(monkeypatch, spy)
    assert asked and W.TELLING_KIND not in asked, sorted(set(asked))
    assert any(e.kind == W.TELLING_KIND for e in w.log)


def test_the_notice_site_rows_load_and_move_only_notice(monkeypatch):
    """U1-E's per-site check, `[ASSUMPTION: name, E-3]`. The site's rows load (`dice` on `inquiry`, `edge` on Perception, both the actor's); a planted holder moves only that site's reader's output
    (a Perception of 7 moves `notice_edges`, not `notice_pools` and not the crisis site's net sigma; an `inquiry` of 3 moves `notice_pools`); and the loader refuses the site's rows once the
    site is not registered, naming it (the control: registered, they load)."""
    assert _refused(_shipped_rows()) is None
    dice, edge = (next(r for r in rosters.capability_rows("notice") if r.role == role) for role in ("dice", "edge"))
    assert (dice.key, dice.side, edge.key, edge.side) == ("inquiry", "actor", "attr.mind.perception", "actor")
    w = P.tiny_world(ON)
    p = w.persons["p_low"]
    base_pool, base_edge, base_crisis = cache.notice_pools(w)["p_low"], cache.notice_edges(w)["p_low"], R._crisis_net_sigma(w, p)
    assert base_pool == int(DEFAULT_FIXTURES.get("pool_default")) and base_edge == 0.0
    p.attributes = {**(p.attributes or {}), "attr.mind.perception": 7}
    w.discard_caches()
    assert cache.notice_edges(w)["p_low"] > base_edge and cache.notice_pools(w)["p_low"] == base_pool and R._crisis_net_sigma(w, p) == base_crisis
    p.capability["inquiry"] = 3
    w.discard_caches()
    assert cache.notice_pools(w)["p_low"] == 3
    sites = dict(rosters.CAPABILITY_USE_SITES)
    sites.pop("notice")
    monkeypatch.setitem(rosters._ROSTERS, "capability_use_sites", sites)
    msg = _refused(_shipped_rows())
    assert msg is not None and "notice" in msg and "unregistered site" in msg, msg




def test_a_deed_in_secret_is_hidden_by_its_doers_deceit_and_may_reach_whoever_keeps_the_town(monkeypatch):
    """ED-FA-0158. The same forging: seen less often of a practised deceiver. And the lord of the place, who was not in the room, gets wind of it: oftener with an able eye, by nobody at all where the deed is not secret or there is no lord."""
    w, _d, e = _forged(ON)
    seen = lambda pid, ch=HEAD: sum(b != "Failure" for b in _bands(w, pid, e, ch))
    plainly = seen("p_mid")
    w.persons[FORGER].capability = {"deceit": 5}
    assert seen("p_mid") < plainly
    w.persons[FORGER].capability = {}

    def heard(rank, lord=INVESTIGATOR, kinds=epistemic.COVERT_KINDS, aimed=False, **fx):
        monkeypatch.setattr(W.world_q, "lord_over", lambda _w, _rung: lord)
        monkeypatch.setattr(W, "COVERT_KINDS", kinds)
        out = 0
        for seed in range(40):
            def plant(w):
                w.persons[INVESTIGATOR].capability = {"inquiry": rank}
                monkeypatch.setattr(W, "observers_for", lambda w, e, mode, everyone: [pair for pair in epistemic.observers_for(w, e, mode, everyone) if pair[0] != INVESTIGATOR])
            if aimed:
                monkeypatch.setattr(N, "counterparty_of", lambda verb, payload: INVESTIGATOR)
            got, _d, done = _forged(ON.sweep("fan_out_mode", fx["mode"]) if fx else ON, seed, plant=plant)
            out += any(c.predicate == done.kind and c.source == "inferred" for c in got.persons[INVESTIGATOR].ledger)
        return out
    able, untrained = heard(5), heard(0)
    assert able > untrained
    assert heard(5, lord=None) == 0 and heard(5, kinds=frozenset()) == 0 and heard(5, mode="presence_only") == 0
    assert heard(0, aimed=True) == untrained < 40            # that it was done against them tells them nothing by itself
