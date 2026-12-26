"""IN-19 -- `harness/storybar.py`, the M2 instrument. These tests pin the INSTRUMENT, never its
numbers (the same stance as `test_aperture.py`): what a season's cause graph reads is the
measurement and it moves whenever the game does.

The falsifier the plan names, observed rather than assumed:
  * a planted severed antecedent edge DROPS the cross-person share -- on a real seeded run, against
    an unplanted copy of the same log that must read identically (so the planting path alone moves
    nothing);
  * forcing off, the two arms read EQUAL -- `--arms off off` is the only comparison this tree can
    run, since no forcing source is built, and an unbuilt arm is refused rather than invented.
"""

from __future__ import annotations

import dataclasses
import importlib
from types import SimpleNamespace as NS

import pytest

from ..harness import probes as P
from ..harness import storybar as SB

SEED, SEASONS, CAP = 0, 2, 10


@pytest.fixture(scope="module")
def driven():
    return SB.drive(SEED, SEASONS, "off", CAP)


def _copy_log(log, act_of, sever_aid=None, sever_from=None):
    """A copy of the log with fresh Event objects (and `act_of` re-keyed onto them). When
    `sever_aid` is given, every cause of that act's Events that names an Event of act `sever_from`
    is removed -- one severed antecedent edge."""
    events, new_act_of = [], {}
    for e in log:
        a = act_of.get(e.id)
        causes = list(e.causes)
        if sever_aid is not None and a is not None and a.id == sever_aid:
            causes = [c for c in causes
                      if getattr(act_of.get(c), "id", None) != sever_from]
        e2 = dataclasses.replace(e, causes=causes)
        events.append(e2)
        if a is not None:
            new_act_of[e2.id] = a
    return events, new_act_of


def test_a_severed_antecedent_edge_drops_the_cross_person_share(driven):
    w, d, bounds = driven
    base = SB.read(w.log, d.act_of, bounds)
    # one act with exactly one cross-person antecedent act, so severing that edge must reclassify it
    target = next((aid for aid, r in base["acts"].items() if len(r["cross"]) == 1), None)
    assert target is not None, (
        "no act in the run has exactly one cross-person antecedent; the falsifier observed nothing")
    severed_from = base["acts"][target]["cross"][0]

    control_log, control_act_of = _copy_log(w.log, d.act_of)
    control = SB.read(control_log, control_act_of, bounds)
    base_ps = SB.per_season(base["acts"].values(), SEASONS)
    assert SB.per_season(control["acts"].values(), SEASONS) == base_ps, (
        "copying the log moved the reading; the planted arm below would not isolate the edge")

    planted_log, planted_act_of = _copy_log(w.log, d.act_of, target, severed_from)
    planted = SB.read(planted_log, planted_act_of, bounds)
    assert planted["acts"][target]["cls"] != "cross"
    planted_ps = SB.per_season(planted["acts"].values(), SEASONS)

    checked = 0
    season = base["acts"][target]["season"]
    for s in range(SEASONS):
        b_this, b_cum = base_ps[s]
        p_this, p_cum = planted_ps[s]
        if s >= season:
            assert p_cum["cross_share"] < b_cum["cross_share"], (s, b_cum, p_cum)
            assert p_cum["classes"]["cross"] == b_cum["classes"]["cross"] - 1
            checked += 1
        if s == season:
            assert p_this["cross_share"] < b_this["cross_share"], (s, b_this, p_this)
            checked += 1
    assert checked >= 2, f"the drop was asserted {checked} time(s); expected at least 2"


def test_forcing_off_the_two_arms_read_equal():
    res = SB.compare(("off", "off"), [SEED], 1, CAP)
    a, b = res[0]["pooled"], res[1]["pooled"]
    assert a[0][0]["acts"] > 0, "the arms read no acts; their equality would be vacuous"
    assert a == b
    assert res[0]["seeds"] == res[1]["seeds"]


def test_an_unbuilt_forcing_arm_is_refused_not_invented():
    unbuilt = "no-such-forcing-arm"
    assert unbuilt not in SB.ARMS
    with pytest.raises(ValueError):
        SB.drive(SEED, 1, unbuilt, CAP)


def test_depth_runs_along_cross_person_edges_only():
    """A hand-built graph: p1's act -> p2's act -> p3's act is depth 3; p3's own follow-up is
    classed `own` and stays depth 1; an act caused only by an actorless Event is `world`."""
    acts = {k: NS(id=k, actor=p) for k, p in
            (("a1", "p1"), ("a2", "p2"), ("a3", "p3"), ("a4", "p3"), ("a5", "p1"))}
    ev = lambda i, causes: NS(id=i, causes=causes)
    log = [ev("m0", []),                      # an actorless Event (MATTER)
           ev("e1", ["a1"]),
           ev("e2", ["a2", "e1"]),
           ev("e3", ["a3", "e2"]),
           ev("e4", ["a4", "e3"]),
           ev("e5", ["a5", "m0"])]
    act_of = {"e1": acts["a1"], "e2": acts["a2"], "e3": acts["a3"], "e4": acts["a4"],
              "e5": acts["a5"]}
    r = SB.read(log, act_of, [0])["acts"]
    assert {k: (v["cls"], v["depth"]) for k, v in r.items()} == {
        "a1": ("none", 1), "a2": ("cross", 2), "a3": ("cross", 3),
        "a4": ("own", 1), "a5": ("world", 1)}


# -- REM-15: `--draw-seeds`, the chooser's draw varied alone on one built world ------------------
# These assert RELATIONS on a small fixture (the cap-10 cast), never a count from a realm run.

DRAWS = (0, 1, 2, 3)


def _small_world(seed=SEED, **sweeps):
    from ..boot.realm import build_realm
    w = build_realm(seed, CAP)
    for name, value in sweeps.items():
        w.fixtures = w.fixtures.sweep(name, value)
    return w


def test_the_same_draw_seed_twice_reads_identical():
    a = SB.draw_seed_arm(_small_world(), SEASONS, [1])["runs"][1]
    b = SB.draw_seed_arm(_small_world(), SEASONS, [1])["runs"][1]
    assert a["acts"] > 0 and sum(a["chains"].values()) > 0, "the run read no acts; equality is vacuous"
    assert a == b


def test_two_draw_seeds_give_at_least_one_differing_chain_and_the_world_is_untouched():
    base = _small_world()
    res = SB.draw_seed_arm(base, SEASONS, DRAWS)
    assert res["base_hash_before"] == res["base_hash_after"], "the arm mutated the base world"
    assert {r["start_hash"] for r in res["runs"].values()} == {res["base_hash_before"]}, (
        "the deep copies were not the same world at the start")
    runs = [res["runs"][d] for d in DRAWS]
    checked = differing = 0
    for i in range(len(runs)):
        for j in range(i + 1, len(runs)):
            checked += 1
            differing += SB.chain_difference(runs[i]["chains"], runs[j]["chains"]) > 0
    assert checked >= 6
    assert differing >= 1, "no two draw seeds differed at the shipped temperature; the arm varies nothing"


def test_a_chooser_that_ignores_its_draw_gives_no_difference_across_draw_seeds():
    """tau = 0 by fixture short-circuits the sampler to the score order, so the draw is never read. Any difference left is a leak of
    the draw seed into something it must not reach (an id-keying leak): the plan's STOP-IF."""
    base = _small_world(choice_temperature=0)
    res = SB.draw_seed_arm(base, SEASONS, DRAWS)
    runs = [res["runs"][d] for d in DRAWS]
    assert runs[0]["acts"] > 0 and sum(runs[0]["chains"].values()) > 0
    checked = 0
    for r in runs[1:]:
        assert r["acts"] == runs[0]["acts"] and r["depth"] == runs[0]["depth"]
        assert SB.chain_difference(runs[0]["chains"], r["chains"]) == 0
        checked += 1
    assert checked >= 3


def test_the_draw_seed_arm_with_the_worlds_own_seed_is_the_default_run():
    """Plumbing control: `draw_seed=w.world_seed` is what `draw_seed=None` means, so the arm's run
    must read exactly as `drive` does by default."""
    w0 = _small_world()
    ref_w, ref_d, ref_b = SB.drive(SEED, SEASONS, "off", CAP)
    ref = SB.read(ref_w.log, ref_d.act_of, ref_b)
    got = SB.draw_seed_arm(w0, SEASONS, [w0.world_seed])["runs"][w0.world_seed]
    assert got["acts"] == len(ref["acts"]) > 0
    assert got["depth"] == SB.summarise(ref["acts"].values())["depth"]
    assert got["chains"] == SB.chains(ref["acts"], {a.id: a.verb for a in ref_d.act_of.values()})


def test_chains_run_forward_along_cross_person_edges_keyed_on_verbs():
    """Planted: a1 (talk) -> a2 (give) -> a3 (give) is one chain from a1; a1 -> a4 (talk) is shorter and
    loses; a5 is a first act with no consequent."""
    row = lambda cross, depth, cls: {"cross": cross, "depth": depth, "cls": cls}
    acts = {"a1": row([], 1, "none"), "a2": row(["a1"], 2, "cross"), "a3": row(["a2"], 3, "cross"),
            "a4": row(["a1"], 2, "cross"), "a5": row([], 1, "world")}
    verbs = {"a1": "talk", "a2": "give", "a3": "give", "a4": "talk", "a5": "move"}
    assert SB.chains(acts, verbs) == {("talk", "give", "give"): 1, ("move",): 1}


# -- CR-15: the executed reading, beside the current one -------------------------------------------
# These assert RELATIONS on a planted log and on the cap-10 fixture, never a count from a realm run.

def _planted_refused_edge():
    """p1's `a1` is REFUSED; p2's `a2` answers it (its only cross-person antecedent). p3's `a3` is
    executed and p4's `a4` answers it (a cross antecedent that stays)."""
    acts = {k: NS(id=k, actor=p) for k, p in (("a1", "p1"), ("a2", "p2"), ("a3", "p3"), ("a4", "p4"))}
    ev = lambda i, causes: NS(id=i, causes=causes)
    log = [ev("e1", ["a1"]), ev("e2", ["a2", "e1"]), ev("e3", ["a3"]), ev("e4", ["a4", "e3"])]
    act_of = {e.id: acts[e.causes[0]] for e in log}
    return log, act_of


def test_a_planted_act_whose_only_cross_antecedent_is_refused_reads_cross_by_default_and_not_executed():
    log, act_of = _planted_refused_edge()
    default = SB.read(log, act_of, [0])
    assert "executed" not in default, "the default return gained a key"
    assert default["acts"]["a2"]["cls"] == "cross" and default["acts"]["a2"]["depth"] == 2

    res = SB.read(log, act_of, [0], {"a1"})
    assert res["acts"] == default["acts"] and res["unread"] == default["unread"]   # beside, never instead
    ex = res["executed"]
    assert ex["a2"]["cross"] == [] and ex["a2"]["depth"] == 1, ex["a2"]   # not cross-person once a1 is cut
    assert "a1" not in ex                                   # a refused act is not an executed act
    assert ex["a4"]["cross"] == ["a3"] and ex["a4"]["depth"] == 2   # an executed edge is kept: the cut is not a wipe

    items = SB.executed_items(res["acts"], ex, {"a1"}, frozenset())
    summary = SB.executed_summary(items)
    assert (summary["executed"], summary["with_cross"], summary["refused"]) == (3, 1, 1)
    assert summary["cross"] == 2 and summary["refused_deep"] == 0       # default: a2 and a4 read cross
    # the mutation's control: with nothing refused the planted act reads cross-person in BOTH readings
    none = SB.read(log, act_of, [0], frozenset())["executed"]
    assert none["a2"]["cross"] == ["a1"] and none["a2"]["depth"] == 2


def test_a_refused_antecedent_is_cut_not_bridged_over():
    """a1 -> a2 (refused) -> a3: a3 answers a2 only, so a3 stands at depth 1 whatever lay behind a2."""
    acts = {k: NS(id=k, actor=p) for k, p in (("a1", "p1"), ("a2", "p2"), ("a3", "p3"))}
    ev = lambda i, causes: NS(id=i, causes=causes)
    log = [ev("e1", ["a1"]), ev("e2", ["a2", "e1"]), ev("e3", ["a3", "e2"])]
    act_of = {e.id: acts[e.causes[0]] for e in log}
    res = SB.read(log, act_of, [0], {"a2"})
    assert res["acts"]["a3"]["depth"] == 3
    assert res["executed"]["a3"]["depth"] == 1 and res["executed"]["a3"]["cross"] == []


def test_the_executed_reading_over_a_real_run_is_a_cut_of_the_default_and_the_default_is_untouched(driven):
    w, d, bounds = driven
    default = SB.read(w.log, d.act_of, bounds)
    refused, graded = SB.refusal_sets(w, len(bounds))
    assert graded <= refused, "a graded loss that is not refused"
    rows = default["acts"]
    assert refused & set(rows), "the run refused no act; the cut below observed nothing"
    before = w.content_hash()
    res = SB.read(w.log, d.act_of, bounds, refused)
    assert w.content_hash() == before
    assert res["acts"] == default["acts"]                  # the default keys are the default's, untouched
    ex = res["executed"]
    assert set(ex) == set(rows) - refused
    checked = 0
    for aid, r in ex.items():
        assert r["cross"] == [b for b in rows[aid]["cross"] if b not in refused]
        assert set(r["cross"]) <= set(ex)
        assert r["depth"] <= rows[aid]["depth"]
        checked += 1
    assert checked >= 1
    # with nothing refused the executed reading IS the default's cross and depth
    same = SB.read(w.log, d.act_of, bounds, frozenset())["executed"]
    assert {a: (r["cross"], r["depth"]) for a, r in same.items()} == {
        a: (r["cross"], r["depth"]) for a, r in rows.items()}


def test_the_executed_only_cli_prints_its_lines_beside_the_current_ones_and_the_arms_still_read_equal(capsys):
    args = ["--base-seed", str(SEED), "--n", "1", "--seasons", "1", "--arms", "off", "off", "--cap", str(CAP)]
    assert SB.main(args) == 0
    plain = capsys.readouterr().out
    assert SB.main(args + ["--executed-only"]) == 0
    both = capsys.readouterr().out
    kept = [l for l in both.splitlines() if "executed" not in l]
    assert kept == plain.splitlines(), "the current lines changed under --executed-only"
    execd = [l for l in both.splitlines() if "executed" in l]
    assert len(execd) >= 3, "no executed line was printed"
    assert any("executed seed=" in l and "total:" in l for l in execd)
    assert "arms off vs off: EQUAL" in both


def test_a_repeated_draw_seed_is_refused_before_any_world_is_built():
    """`draw_seed_arm` keys its runs by draw seed, so `--draw-seeds 1 1` would run one copy and print one:
    the CLI refuses it by name instead (no realm is built first, so the refusal is immediate)."""
    import pytest
    with pytest.raises(SystemExit) as e:
        SB.main(["--base-seed", str(SEED), "--seasons", "1", "--draw-seeds", "1", "1"])
    assert e.value.code == 2


# -- B02.14: the removal test, beside the draw-seed arm ----------------------------------------------
# These assert RELATIONS on the cap-10 fixture, never a count from a realm run.

WHEN = (0, 0)


def test_removing_a_person_at_the_first_lap_fires_and_leaves_that_person_out_of_the_reading():
    """The removal can be observed: the wrapper fires once for the person removed, and that person's acts
    are not in the multiset of the OTHERS (the control: the same person's acts ARE in the unperturbed
    copy's, so the exclusion is the arm's doing)."""
    base = _small_world()
    everyone, _f, _h = SB._removal_run(base, SEASONS, None, WHEN)
    acting = sorted({k[0] for k in everyone if k[1:3] == WHEN})
    assert acting, "nobody acted at the first lap; the removal below observed nothing"
    who = acting[0]
    assert any(k[0] == who for k in everyone)
    got, fired, _h = SB._removal_run(base, SEASONS, who, WHEN)
    assert fired == 1
    assert not any(k[0] == who and k[1:3] == WHEN for k in got), "the removed choice still acted"


def test_the_remove_cli_prints_a_replay_of_zero_and_refuses_an_unknown_person(capsys):
    args = ["--base-seed", str(SEED), "--seasons", "1", "--cap", str(CAP)]
    who = sorted(_small_world().persons)[0]
    assert SB.main(args + ["--remove", who]) == 0
    out = capsys.readouterr().out
    replay = next(l for l in out.splitlines() if l.startswith("[replay]"))
    assert "differing=0 " in replay and "(EQUAL to the unperturbed)" in replay
    assert "(unmutated)" in out
    control = next(l for l in out.splitlines() if l.startswith("[control: drive with no wrapper]"))
    assert "(EQUAL to the unperturbed;" in control
    with pytest.raises(SystemExit) as e:
        SB.main(args + ["--remove", "no_such_person"])
    assert e.value.code == 2


# -- B02.19: the removal test states what it expects, and whom it removes ---------------------------

#: BA1.99 re-pin (BA1.01's authored cast): at seed 0 the most-cited person (p_npc_087, cited 3 times) removed at the first lap
#: changed no other person's act (`{'n': 0, 'm': 0, 'replay': 0}`, read `PYTHONHASHSEED=0`), so the test it carried observed nothing;
#: seeds 1, 2 and 3 name p_npc_010 and read n = m = 59, 68, 83. The assertions are unchanged.
#: v17 M.D3 on ED-SE-0098: the quiet control wants someone who chose nothing in a stretch and acted in a later one. Of seeds 0 to 7 only 6 and 7 have one; both pass, and the test reads seed 6.
REMOVAL_SEED = 6


def test_removal_changes_another_persons_later_act():
    """Seed `REMOVAL_SEED`, two seasons, the most-cited person removed at the first lap: others' acts differ (`n`),
    some of them at a later (season, lap) (`m`), the replay arm reads 0 (the control: were it above 0
    every figure would be void), and the removed person's own acts are not in `n`. The second control is
    a person removed at a lap in which the unperturbed copy shows him forming no scene: `n` reads 0."""
    base = _small_world(REMOVAL_SEED)
    who, cited = SB.most_cited(base)        # the instrument's own default, which names an individual (a cohort's removal reads n = 0 since B10.60)
    assert who is not None and cited >= 1, "no individual is cited by another person; the removal observed nothing"
    assert not base.persons[who].is_cohort
    res = SB.removal_report(base, SEASONS, who, WHEN, None)
    v = SB.removal_verdict(res, WHEN)
    assert v["replay"] == 0, "the replay arm moved: every figure below is void"
    assert res["unwrapped_hash"] == res["unperturbed"][1]
    assert res["arms"]["removed"]["fired"] == 1
    assert v["n"] >= 1 and v["m"] >= 1, v

    # `n` recomputed by hand over the two multisets, the removed person's keys left out; the same
    # difference with his keys left IN is larger (his own lap-0 acts are gone), so the exclusion is read
    idle = set()                  # `(person, (tick, lap))` of each call of the chooser that chose nothing: a traveller, or whoever is at long work, is not asked at every lap (v17 M.D1, M.D8), and one whose only meeting
    #                               was put off has no act to count and has taken another's time (M.D3)

    def noting(chooser):
        d = chooser.driver

        def choose(p, v, s, ask_budget):
            chose = chooser(p, v, s, ask_budget)
            if not chose:
                idle.add((p.id, (d.w.tick, d.lap)))
            return chose
        return choose
    everyone, _f, _h = SB._removal_run(base, SEASONS, None, WHEN, inner=noting)
    got, _f, _h = SB._removal_run(base, SEASONS, who, WHEN)
    diff = {k: abs(everyone.get(k, 0) - got.get(k, 0)) for k in set(everyone) | set(got)}
    assert v["n"] == sum(n for k, n in diff.items() if k[0] != who)
    assert sum(diff.values()) > v["n"], "the removed person's own acts did not differ; nothing was excluded"

    # control 2: a person who forms no scene at a lap, removed there, changes nothing
    laps = sorted({k[1:3] for k in everyone})
    quiet = next(((p, at) for at in laps for p in sorted({k[0] for k in everyone})
                  if (p, at) in idle and not any(k[0] == p and k[1:3] == at for k in everyone)
                  and any(k[0] == p and k[1:3] > at for k in everyone)), None)
    assert quiet is not None, "everyone asked at a lap acts at it; the quiet control observed nothing"
    p, at = quiet
    reference = SB._others(everyone, p)
    q, fired, _ = SB._removal_run(base, SEASONS, p, at)
    assert fired == 1, "the quiet person's removal did not fire: the zero below would be a replay's"
    assert SB.chain_difference(reference, SB._others(q, p)) == 0


def test_the_most_cited_person_is_the_most_cited_with_ties_by_person_id():
    """Planted: p1's acts are cited by two acts of other persons, p2's by two, p3's by one; p3's own
    follow-up (no cross-person antecedent) counts for nobody. The tie between p1 and p2 goes to p1."""
    row = lambda actor, cross: {"actor": actor, "cross": cross}
    acts = {"a1": row("p1", []), "a2": row("p2", []), "a3": row("p3", []),
            "b1": row("p2", ["a1"]), "b2": row("p3", ["a1", "a2"]), "b3": row("p1", ["a2"]),
            "b4": row("p1", ["a3"]), "b5": row("p3", [])}
    counts = SB.citation_counts(acts)
    assert counts == {"p1": 2, "p2": 2, "p3": 1}
    assert min(counts, key=lambda p: (-counts[p], p)) == "p1"


def test_the_remove_cli_with_no_name_prints_the_name_and_a_verdict_pair_per_seed(capsys):
    args = ["--base-seed", "0", "1", "--seasons", "1", "--cap", str(CAP), "--remove"]
    assert SB.main(args) == 0
    lines = capsys.readouterr().out.splitlines()
    named = [l for l in lines if l.startswith("storybar --remove names ")]
    r01 = [l for l in lines if l.startswith("R-01.c  others' acts differing: ")]
    r02 = [l for l in lines if l.startswith("R-02.b  differing at a later (season, round): ")]
    assert len(named) == len(r01) == len(r02) == 2, (named, r01, r02)
    assert all(l.endswith("(replay 0)") for l in r01), r01
    with pytest.raises(SystemExit) as e:
        SB.main(["--base-seed", "0", "1", "--seasons", "1", "--n", "1", "--arms", "off", "off"])
    assert e.value.code == 2


# -- B02.20: the count of scenes that wrote nothing --------------------------------------------------
# A planted act on a real, witnessed season; relations, never a count from a realm run.

def _uttered(subject):
    """`tiny_world`, one season in which `p_low` utters about `subject`, the witness step run as a season
    runs it. Returns `(w, act)`: the one act of the store."""
    from ..state.carriers import Claim
    w = P.tiny_world()
    w.persons["p_low"].ledger.append(Claim("c_uttered", "p_low", subject, "seen", True, 0, "firsthand", 100, "own"))     # B25.06: `utter` asks that he holds a claim on what he speaks of

    def choose(p, v, s, ask_budget):
        return [P.Act_(w, p, "utter", payload={"subject": subject})] if p.id == "p_low" else []
    P._run_d(w, P.once(choose), contest_max_depth=w.fixtures.get("contest_max_depth"))
    (act,) = list(w.acts)
    return w, act


def _leave_only(w, act, holders):
    """Empty the Receipts of every Event naming `act`, and of every claim deposit those Events caused except
    the ones into a ledger of `holders`. Returns how many deposits were left standing (the plant's size)."""
    held = {c.id: pid for pid, p in w.persons.items() for c in p.ledger}
    own = {e.id for e in w.log if act.id in e.causes}
    kept = 0
    for e in w.log:
        if e.id in own:
            e.changes = []
        elif e.kind == "claim.deposited" and any(c in own for c in e.causes):
            if held.get(e.changes[0].subject) in holders:
                kept += 1
            else:
                e.changes = []
    return kept


def test_null_scenes_sees_a_planted_act_that_writes_nothing(monkeypatch):
    """IS-A-07. The act as the season left it wrote (its Proposition, and claims in the ledgers of those who
    saw it): not null. The same act with every Receipt of its Events removed, and with the deposits of its
    own actor's and counterparty's ledgers removed, is null, class `made`. A deposit into a BYSTANDER's
    ledger alone does not save it; the same deposit into the actor's ledger, or into the counterparty's,
    does (the definition's clause). The control for that clause is the definition it replaced, any claim
    counts, which reads the bystander case as written.

    MUTATION (run 2026-11-15, reverted): `_seat_holders` made to answer every person, so that any claim
    counts -- the bystander arm reads 0 and this test reds."""
    w, act = _uttered("p_high")
    assert (r := SB.null_scenes(w, 1))["total"] == 1 and not r["null"], r      # it wrote: not null
    for holders, null in ((set(), True), ({"p_mid", "p_other"}, True), ({"p_low"}, False)):
        w, act = _uttered("p_high")
        kept = _leave_only(w, act, holders)
        assert (kept >= 1) == bool(holders), f"the plant left {kept} deposits for {holders}"
        got = SB.null_scenes(w, 1)
        assert got["total"] == 1
        assert got["null"] == ({("utter", "made"): 1} if null else {}), (holders, got)
    # the counterparty of the act, `p_mid`: his deposit saves it, a bystander's does not
    for holders, null in (({"p_mid"}, False), ({"p_other"}, True)):
        w, act = _uttered("p_mid")
        assert _leave_only(w, act, holders) >= 1
        assert bool(SB.null_scenes(w, 1)["null"]) is null, holders
    # the control: where any claim counts, the bystander arm is not null
    w, act = _uttered("p_high")
    _leave_only(w, act, {"p_mid", "p_other"})
    assert SB.null_scenes(w, 1)["null"], "the bystander arm is not null before the control"
    monkeypatch.setattr(SB, "_seat_holders", lambda w_, subject: frozenset(w_.persons))
    assert not SB.null_scenes(w, 1)["null"]
    # the scope narrows which acts are counted and nothing else
    assert SB.null_scenes(w, 1, scope=lambda attempt: False) == {"total": 0, "null": SB.Counter()}


def test_null_scenes_per_season_reads_the_whole_run_cut_by_the_acts_each_season_took():
    """`null_by_season`'s seasons add to its whole run (total and null, by verb and class) on the cap-10
    fixture, and the line prints the largest count first."""
    per, whole = SB.null_by_season(SEED, SEASONS, CAP)
    assert len(per) == SEASONS and whole["total"] >= 1
    assert sum(r["total"] for r in per) == whole["total"]
    assert sum((r["null"] for r in per), SB.Counter()) == whole["null"]
    assert SB.pool_null([whole, whole]) == {"total": 2 * whole["total"],
                                            "null": whole["null"] + whole["null"]}
    line = SB.null_line({"total": 9, "null": SB.Counter({("a", "made"): 1, ("b", "refused"): 3})})
    assert line == "null_scenes total=9 null=4 | b/refused=3, a/made=1"
    assert SB.null_line({"total": 2, "null": SB.Counter()}) == "null_scenes total=2 null=0 | none"


# ---------------------------------------------------------------------------------------------
# B36.05 -- open situations, idleness, the flat control.
# ---------------------------------------------------------------------------------------------

def test_two_persons_on_one_vacant_seat_read_open_seat_one():
    """Gate (3). In `_heard_world`, `off_reeve` is vacant and stamped (`world_q.vacancies`) for `p_high` and `p_king`: `situations`
    reads `seat` = {off_reeve}. The CONTROL is the same world with `p_high`'s ledger cleared, so only `p_king` is stamped: the same
    seat reads nothing (one person alone is no situation)."""
    from .test_in53_vacancy_need import _heard_world
    w, _ = _heard_world()
    stamped = sorted(pid for pid, p in w.persons.items() if "off_reeve" in SB.world_q.vacancies(w, p))
    assert stamped == ["p_high", "p_king"], stamped
    got = SB.situations(w)
    assert got["seat"] == frozenset({"off_reeve"}) and set(got) == {"seat", "matter", "custody", "war"}, got
    w.persons["p_high"].ledger.clear()
    assert [pid for pid, p in w.persons.items() if "off_reeve" in SB.world_q.vacancies(w, p)] == ["p_king"]
    assert SB.situations(w)["seat"] == frozenset(), "one person alone read as a situation"


def test_two_ambitions_naming_one_office_read_open_seat_one():
    """`seat` also takes the Offices an `ambitions` Proposition names: two persons committed to an OUGHT about the same Office stamp it;
    one does not."""
    from .test_in53_vacancy_need import _ambition
    from .test_g3_not_yours import _gov_world
    w, _ = _gov_world()
    _ambition(w, "p_low", "prop_a", "off_reeve")
    assert SB.situations(w)["seat"] == frozenset(), "one ambition read as a situation"
    _ambition(w, "p_mid", "prop_b", "off_reeve")
    assert SB.situations(w)["seat"] == frozenset({"off_reeve"})


def test_situations_moves_no_hash_and_no_draw_ordinal(driven):
    """The falsifier: a `situations` call that moves the content hash or `World.draw` read the World lawlessly. Read on a planted world
    whose `seat` is non-empty (so it read something) and on the end state of a driven run."""
    from .test_in53_vacancy_need import _heard_world
    planted, _ = _heard_world()
    played, _d, _bounds = driven
    for w in (planted, played):
        h, draw, tick = w.content_hash(), w.draw, w.tick
        SB.situations(w)
        assert (w.content_hash(), w.draw, w.tick) == (h, draw, tick)
    assert SB.situations(planted)["seat"], "the planted world read no situation; the falsifier observed nothing"


def test_the_situations_and_control_flags_print_their_blocks_and_the_flat_control_moves_the_hash(capsys):
    """`--situations` adds lines and changes none of the others; `--control flat` runs the realm flat beside the shipped one and its content
    hash differs from the shipped arm's (a flat control that equalled it did nothing)."""
    args = ["--base-seed", str(SEED), "--n", "1", "--seasons", "2", "--arms", "off", "--cap", str(CAP)]
    assert SB.main(args) == 0
    plain = capsys.readouterr().out
    assert SB.main(args + ["--situations"]) == 0
    sit = capsys.readouterr().out
    added = [l for l in sit.splitlines() if l not in plain.splitlines()]
    assert [l for l in sit.splitlines() if l in plain.splitlines()] == plain.splitlines(), "--situations changed a current line"
    for key in ("open=", "opened=", "gone=", "motion=", "crossings=", "idle=", "idle_two="):
        assert any(key in l for l in added), (key, added)
    assert len([l for l in added if "motion=" in l]) == SEASONS
    assert SB.main(args + ["--control", "flat", "--situations"]) == 0
    flat = capsys.readouterr().out
    hashes = {}
    for l in flat.splitlines():
        if " hash seed=" in l:
            hashes[l.split("]")[0].split(":")[-1]] = l.split()[-1]
    assert len(hashes) == 2 and len(set(hashes.values())) == 2, (hashes, flat)
    assert "control flat vs none: seed=0 hash DIFFERS" in flat
    assert flat.count("motion=") == 2 * SEASONS, "the flat arm did not print every reading beside the shipped one"


# ---------------------------------------------------------------------------------------------
# B36.11 -- the turn: who closed what another opened.
# ---------------------------------------------------------------------------------------------

def _confer_then_close(closer):
    """`_gov_world` plus `off_marshal` (a Crown seat at `D` whose grant is `revoke`), so `off_reeve`'s revocation basis reaches it. `p_king`
    confers `off_reeve` on `p_mid` through `off_crown` (act `b`); one tick later `closer` ends it (act `a`): `"other"` is `p_other`
    revoking through `off_marshal`, `"self"` is `p_mid` releasing his own hold. Each act's Events are logged and entered in `act_of`."""
    from .test_g3_not_yours import _SUCCESS, _gov_world, _seat_on
    from ..data.matrix import WriteClass
    from ..loop.driver import mint_token
    from ..state.carriers import Act
    w, d = _gov_world()
    _seat_on(w, "p_other", "off_marshal", "Marshal", "D", remit=("revoke",))

    def one(act):
        out = d._fold(w, mint_token(w, WriteClass.ACTS), act, _SUCCESS)
        w.log.extend(out)
        d.act_of.update({e.id: act for e in out})
    one(Act(id="b", actor="p_king", verb="confer", payload={"office": "off_reeve", "to": "p_mid"}, via="off_crown"))
    w.tick += 1
    one(Act(id="a", actor="p_other", verb="revoke", payload={"office": "off_reeve"}, via="off_marshal") if closer == "other"
        else Act(id="a", actor="p_mid", verb="release", payload={"subject": "off_reeve"}))
    return w, d


def test_turns_counts_a_revocation_by_another():
    """A planted world in which A confers and B revokes reads `by_another == 1`; the same world with the holder ending his own hold reads 0
    (and `by_subject == 1`). The call moves no hash. `turns` reads the Tenure store, the log and `act_of` and returns the four keys."""
    keys = {"by_subject", "by_another", "by_clock", "deaths_by_act"}
    w, d = _confer_then_close("other")
    held = next(t for t in w.tenures if t.object == "off_reeve")
    assert held.subject == "p_mid" and held.until == 1, "the plant did not close the hold; the reading below would observe nothing"
    h, draw = w.content_hash(), w.draw
    got = SB.turns(w, d.act_of)
    assert (w.content_hash(), w.draw) == (h, draw), "turns moved the world"
    assert set(got) == keys and got["by_another"] == 1 and got["by_subject"] == 0, got
    w, d = _confer_then_close("self")
    got = SB.turns(w, d.act_of)
    assert got["by_another"] == 0 and got["by_subject"] == 1, got


# ---------------------------------------------------------------------------------------------
# B36.12 -- a cut arm and the noise floor.
# ---------------------------------------------------------------------------------------------

def test_no_calendar_arm_emits_no_date_fired():
    """`build_realm` holds no Date, so one is planted: a vacant Date due at the world's tick, which CALENDAR fires and lapses. Under `off` it
    emits `date.fired` (the control: the plant is one the step reads); under `no_calendar` the same world emits none and the Date stays
    unfired. `--arms off off` still reads EQUAL."""
    from ..boot.realm import build_realm

    def run(arm):
        w = build_realm(SEED, CAP)
        w.dates["d_plant"] = dict(due_at=w.tick, holder=None, fired=False, venue=sorted(w.sites)[0])
        SB.drive(SEED, 1, arm, CAP, world=w)
        return w, [e for e in w.log if e.kind == "date.fired"]
    w, fired = run("off")
    assert fired and w.dates["d_plant"]["fired"], "the plant fired no Date under `off`; the cut below would observe nothing"
    w, fired = run("no_calendar")
    assert not fired and not w.dates["d_plant"]["fired"], fired


def test_compare_prints_a_nonzero_noise_line(capsys):
    """`compare` prints, per seed, the L1 distance of the two arms' executed-verb counts and the same distance between two draw seeds of the
    first arm. `--arms off off` is 0 against a noise above 0, so the yardstick is not itself zero."""
    import re
    assert SB.main(["--base-seed", str(SEED), "--n", "1", "--seasons", str(SEASONS), "--arms", "off", "off", "--cap", str(CAP)]) == 0
    out = capsys.readouterr().out
    got = [re.search(r"distance (\d+) . noise (\d+)", l) for l in out.splitlines() if "noise" in l]
    assert len(got) == 1 and got[0], out
    assert int(got[0].group(1)) == 0 and int(got[0].group(2)) > 0, got[0].group(0)


# ---------------------------------------------------------------------------------------------
# B36.13 -- the overlaps block.
# ---------------------------------------------------------------------------------------------

def _executed_claim_act(w, d, bounds):
    """`(act, about, n)`: an executed act whose occasion is a told-claim question (`claim_landed`), the claim id it is about, and how many executed acts name that id."""
    from ..harness.corpus_run import attempts
    from ..harness.soak import _occasion_row
    done = [a for a, made, refused in attempts(w, len(bounds)) if made and not refused]
    about = {}
    for a in done:
        occ = _occasion_row(d, a)
        if occ is not None and occ["source"] == "claim_landed":
            about.setdefault(occ["about"], []).append(a)
    assert about, "the run formed no executed act on a landed claim; the planted reading below would observe nothing"
    claim_id, acts = next(iter(sorted(about.items())))
    return acts[0], claim_id, len(acts)


def test_g5_told_claim_across_an_incompatible_pair_reads_minus_one():
    """A real one-season run; an executed act whose occasion is a claim (`claim_landed`) has that claim planted in its actor's ledger as TOLD (`chain`) by a teller
    whose conviction and the actor's are an incompatible pair (`affiliations.INCOMPATIBLE`'s first). `overlaps` reads those acts under sign -1 and none under 0; with
    both convictions cleared (the control: the same claim, the same acts) they read under 0 and none under -1."""
    import dataclasses
    from ..data.affiliations import INCOMPATIBLE
    from ..state.carriers import Claim
    w, d, bounds = SB.drive(SEED, 1, "off", CAP)
    a, claim_id, n = _executed_claim_act(w, d, bounds)
    hearer = w.persons[a.actor]
    teller = next(p for pid, p in sorted(w.persons.items()) if pid != a.actor)
    old = next((c for c in hearer.ledger if c.id == claim_id), None)
    told = (dataclasses.replace(old, chain=(teller.id,), source="told_by") if old is not None
            else Claim(claim_id, hearer.id, teller.id, "stores:grain", 8, 0, "told_by", 50, "own", chain=(teller.id,)))
    without = [c for c in hearer.ledger if c.id != claim_id]
    x, y = sorted(next(iter(sorted(INCOMPATIBLE, key=sorted))))

    def added() -> dict:
        """What the planted telling adds to each sign's counts: people in the run act on what others really told them too."""
        reads = []
        for ledger in (without, without + [told]):
            hearer.ledger = ledger
            reads.append(SB.overlaps(w, d, bounds, [SB.told_snapshot(w)])["G5"]["signs"])
        return {sign: {k: reads[1][sign][k] - reads[0][sign][k] for k in ("acts", "convinced")} for sign in reads[1]}
    hearer.conviction, teller.conviction = {x: 3}, {y: 3}
    none = {"acts": 0, "convinced": 0}
    assert (got := added()) == {-1: {"acts": n, "convinced": n}, 0: none, 1: none}, got
    hearer.conviction = teller.conviction = {}
    assert (got := added()) == {-1: none, 0: {"acts": n, "convinced": 0}, 1: none}, got


def test_g6_counts_a_conviction_moved_event_only_with_a_deposit_in_another_ledger():
    """On a real one-season run, a `conviction.moved` Event caused by an executed act reads moved 1; it reads seen 1 only while a claim about the moved person
    (predicate `conviction.moved`, the Event's tick) sits in a ledger other than his own, and a claim in his own ledger alone reads seen 0."""
    from ..data.rosters import CONVICTION_MOVED
    from ..state.carriers import Claim, Event
    w, d, bounds = SB.drive(SEED, 1, "off", CAP)
    a, _claim_id, _n = _executed_claim_act(w, d, bounds)
    moved, other = a.actor, next(pid for pid in sorted(w.persons) if pid != a.actor)
    assert SB.overlaps(w, d, bounds, [{}])["G6"] == {"moved": 0, "seen": 0}, "a shipped run already holds a conviction.moved Event"
    w.log.append(Event("ev_g6", CONVICTION_MOVED, [P.apparatus_receipt(w, moved, "set", "Person")], [a.id], w.tick, "Success"))
    claim = Claim("c_g6", other, moved, CONVICTION_MOVED, True, w.tick, "firsthand", 50, "own")
    w.persons[moved].ledger.append(Claim("c_g6_own", moved, moved, CONVICTION_MOVED, True, w.tick, "firsthand", 50, "own"))
    assert SB.overlaps(w, d, bounds, [{}])["G6"] == {"moved": 1, "seen": 0}
    w.persons[other].ledger.append(claim)
    assert SB.overlaps(w, d, bounds, [{}])["G6"] == {"moved": 1, "seen": 1}


def test_class_with_no_reader_prints_na(driven, monkeypatch):
    """A class whose reader symbol (`READERS`) does not import is `None` and prints `n/a (no reader)`; one whose symbol imports prints `COUNT_NOT_BUILT`, never `n/a`
    and never a zero; G5 and G6 print a count. Planting a reader symbol moves its class from the first to the second."""
    from ..queries import world_q
    w, d, bounds = driven
    res = SB.overlaps(w, d, bounds, [{}] * len(bounds))
    lines = SB.overlap_lines(res)
    for cls in SB.READERS:
        expect = SB.COUNT_NOT_BUILT if SB.reader_landed(cls) else None
        assert res[cls] == expect, (cls, res[cls])
        assert any(l == f"  {cls}: " + ("n/a (no reader)" if expect is None else expect) for l in lines), (cls, lines)
    assert any("G5" in l and "n/a" not in l for l in lines) and any("G6" in l and "n/a" not in l for l in lines)
    if not SB.reader_landed("G2"):
        monkeypatch.setattr(world_q, "own_side", lambda *a: 0, raising=False)
        assert SB.overlaps(w, d, bounds, [{}] * len(bounds))["G2"] == SB.COUNT_NOT_BUILT


def test_overlaps_block_moves_no_hash():
    """The same seeded realm run with and without the overlaps block (its per-season snapshots and the reading) ends at one content hash and the same executed verbs."""
    on = SB.run_seed(SEED, 1, "off", CAP, with_overlaps=True)
    off = SB.run_seed(SEED, 1, "off", CAP)
    assert "overlaps" in on and "overlaps" not in off
    assert on["hash"] == off["hash"] and on["verbs"] == off["verbs"] and sum(on["verbs"].values()) > 0


def test_the_conviction_ablation_clears_every_conviction_and_moves_the_world():
    """`noconv` runs the realm with every `Person.conviction` empty: the shipped realm holds some (so the ablation cleared something), the arm holds none, and its end
    hash differs from `off`'s. `basis_off` sets nothing and reads the shipped hash (no fixture of `20_NARRATIVE_A` to `E` exists to cut)."""
    off = SB.drive(SEED, 1, "off", CAP)[0]
    assert any(p.conviction for p in off.persons.values()), "the shipped realm holds no conviction; the ablation below would clear nothing"
    cut = SB.drive(SEED, 1, "noconv", CAP)[0]
    assert not any(p.conviction for p in cut.persons.values())
    assert cut.content_hash() != off.content_hash()
    assert SB.drive(SEED, 1, "basis_off", CAP)[0].content_hash() == off.content_hash()


# ---------------------------------------------------------------------------------------------
# B36.14 -- the story count: shapes, the first table, the plants.
# ---------------------------------------------------------------------------------------------

FILLERS = tuple(f"pF{i}" for i in range(40))      # earlier acts by other persons: what `edge_null` re-draws a cause from


def _plant(shape, drop=None, cost="held", spread=0):
    """A hand-built log that holds exactly one instance of `shape`: filler acts by other persons first (the pool a re-drawn cause is taken from), then the shape's beats in order, each linked
    to the one before through `causes[]` as the loop writes them. A beat takes its Event kind from the shape's table (the first of its kinds; `news.told` for a wildcard), its actor and its
    subject from its role against the opening's actor `pA`. `drop` leaves one beat out of the log (its id stays cited), `cost` is `held` (a receipt with a `delta` on the shape's first cost cell,
    on a party), `elsewhere` (the same receipt on a filler, no party) or `none` (no receipt), `spread` the seasons from the opening to the close. Returns the world and driver stand-ins, the
    `bounds` and the ids of the beats. An Event cites the Events it answers, as `_act_events` writes them."""
    from ..state.carriers import Event, Receipt, Tenure
    from ..state.ids import ROOT
    persons = {pid: NS(ledger=[]) for pid in ("pA", "pB", *FILLERS)}
    log, act_of, beats = [], {}, []
    for i, pid in enumerate(FILLERS):
        a = NS(id=f"af{i}", actor=pid, verb="tell", payload={})
        log.append(Event(f"ef{i}", "news.told", [], [a.id], 0))
        act_of[f"ef{i}"] = a
    prev, about = None, None                              # the Event id of the beat before, and what that beat itself cites
    plan = [shape.opening] + ([shape.turn] if shape.turn is not None else []) + [shape.close]
    for j, beat in enumerate(plan):
        kind = beat.kinds[0] if beat.kinds else "news.told"
        deposit = kind == "claim.deposited"
        acted = beat.role != "world" and not deposit
        actor = "pA" if j == 0 or beat.role == "same" else "pB"
        eid, aid = f"e{j}", f"a{j}"
        # an act formed on a claim cites the Event the claim is about, never the deposit (`world_q.occasioned_by`)
        cites = [] if prev is None else [about if (acted and plan[j - 1].kinds[:1] == ("claim.deposited",)) else prev]
        changes = []
        if deposit:
            holder = "pA" if beat.role == "counterparty" else "pB"
            persons[holder].ledger.append(NS(id=f"cl{j}"))
            changes = [NS(subject=f"cl{j}")]
        if j == len(plan) - 1 and shape.cost and cost != "none":
            kind_, field = shape.cost[0].split(".")
            subject = "t1" if kind_ == "Tenure" else ("pB" if cost == "held" else FILLERS[0])
            changes.append(Receipt(subject, "set", "Act", field, None if kind_ == "Tenure" else (0, 1)))   # an edge subject's receipt carries no delta (`state/world.py::_delta`)
        causes = ([aid] if acted else []) + cites or [ROOT]
        if acted:
            a = NS(id=aid, actor=actor, verb="tell", payload={"subject": "pA"} if beat.role == "counterparty" else {})
            act_of[eid] = a
        if j != drop:
            log.append(Event(eid, kind, changes, causes, 0))
        beats.append(eid)
        prev, about = eid, (cites[0] if cites else None)
    ev = {e.id: e for e in log}
    bounds = [0] + [len(log) - 1] * spread
    tenures = [Tenure("t1", "pA", "seat", "hold", 0)]
    w = NS(log=log, persons=persons, tenures=tenures, class_of=lambda s: "Person" if s in persons else None)
    return NS(w=w, d=NS(act_of=act_of), bounds=bounds, beats=beats, log=log, ev=ev)


def _read(p, shape):
    return SB.stories(p.w, p.d, p.bounds, (shape,))[shape.id]


def _emitted_shapes():
    """The shapes `_plant` can build from their Beats: those some verb row or MATTER pass emits, less the two whose reader is not a causal chain of Beats (`SB.SHAPE_READERS`: E-12, E-13), which plant their own."""
    return [s for s in SB.SHAPES if not SB.unemitted(s) and s.id not in SB.SHAPE_READERS]


def test_each_shape_full_plant_reads_one():
    """GAME STATE (the instrument's reading of a log), lane `season_loop`. For every shape whose kinds some verb row or MATTER pass emits, the log holding exactly its beats, linked, reads ONE
    instance at the close; a shape with a cost reads `held` where a receipt with a `delta` on its cost cell falls on a party, and `unread` where the cell is a Tenure's (an edge, whose receipt the gate mints with no `delta`)."""
    checked = 0
    for shape in _emitted_shapes():
        p = _plant(shape)
        got = _read(p, shape)
        assert got is not None and len(got) == 1, (shape.id, got)
        i = got[0]
        assert (i.opening, i.close) == (p.beats[0], p.beats[-1]) and i.season == 0, (shape.id, i)
        assert i.cost == ("" if not shape.cost else "unread" if shape.cost[0].startswith("Tenure.") else "held"), (shape.id, i)
        checked += 1
    assert checked == len(_emitted_shapes()) and checked > 0


def test_removing_any_single_beat_reads_zero():
    """With each beat of each emitted shape left out in turn (its id still cited by the next), the shape reads 0; the whole plant beside it reads 1, so a zero is the missing beat and
    not the plant."""
    checked = 0
    for shape in _emitted_shapes():
        assert len(_read(_plant(shape), shape)) == 1, shape.id
        n = 2 + (shape.turn is not None)
        for j in range(n):
            got = _read(_plant(shape, drop=j), shape)
            assert got == [], (shape.id, j, got)
            checked += 1
    assert checked >= 2 * len(_emitted_shapes())


def test_edge_null_redrawn_causes_read_zero():
    """The plant's causes re-drawn by `storybar.redrawn` (`edge_null`, B36.01) read 0 at every seed that moved an Event's causes, and some seeds did: the instance is the link and not the kinds. The
    plant beside it reads 1, so the redraw alone is what removed it."""
    checked = 0
    for shape in _emitted_shapes():
        p = _plant(shape)
        assert len(_read(p, shape)) == 1, shape.id
        moved = 0
        for seed in range(5):
            r = SB.redrawn(p.w, p.d, seed)
            if [e.causes for e in r.log] != [e.causes for e in p.log]:
                moved += 1
                got = SB.stories(r, p.d, p.bounds, (shape,))[shape.id]
                assert got == [], (shape.id, seed, got)
        assert moved >= 3, (shape.id, "the redraw moved no Event's causes at most seeds; the control observed nothing")
        checked += 1
    assert checked == len(_emitted_shapes())


def test_unemitted_kind_prints_na_no_emitter():
    """A shape any of whose kinds `EVENT_KINDS` does not hold reads `None` and prints `n/a (no emitter)` with the kind, whatever the log holds; the same shape with an emitted kind reads a count
    (0 on an empty log, never `n/a`). Over the shipped table the `n/a` shapes are exactly those naming a kind outside `EVENT_KINDS`, and some of each exist."""
    from ..data.verbs import EVENT_KINDS
    ghost = SB.Shape("X-0", "a ghost", SB.Beat(("no.such_kind",)), None, SB.Beat(("claim.deposited",)), (), SB.YEAR, "kind")
    real = ghost._replace(id="X-1", opening=SB.Beat(("transfer.refused",)))
    assert "no.such_kind" not in EVENT_KINDS and "transfer.refused" in EVENT_KINDS
    p = _plant(real)
    res = SB.stories(p.w, p.d, p.bounds, (ghost, real))
    assert res["X-0"] is None and res["X-1"] is not None
    lines = SB.story_lines(res, (ghost, real))
    assert lines[0] == f"  X-0 a ghost: {SB.NO_EMITTER} [no.such_kind]", lines
    assert SB.NO_EMITTER not in lines[1] and SB.stories(NS(log=[], persons={}, tenures=[]), NS(act_of={}), [0], (real,)) == {"X-1": []}
    na = {s.id for s in SB.SHAPES if SB.stories(NS(log=[], persons={}, tenures=[]), NS(act_of={}), [0], (s,))[s.id] is None}
    kinds_missing = {s.id for s in SB.SHAPES for b in (s.opening, s.turn, s.close) if b is not None for k in b.kinds if k not in EVENT_KINDS}
    assert na == kinds_missing and na and na != {s.id for s in SB.SHAPES}


def test_checked_covers_every_shape():
    """THE TEST THAT ASSERTS IT ASSERTED (CLAUDE.md §0.1 pt 2): every row of `SHAPES` is observed once, either reading one instance on its full plant or reading `n/a` for its unemitted kind;
    a shape the loops above skipped would leave `checked` short."""
    checked = 0
    for shape in (s for s in SB.SHAPES if s.id not in SB.SHAPE_READERS):
        got = _read(_plant(shape), shape)
        if SB.unemitted(shape):
            assert got is None, shape.id
        else:
            assert got is not None and len(got) == 1, shape.id
        checked += 1
    assert checked + len(SB.SHAPE_READERS) == len(SB.SHAPES) and checked >= 10 and len({s.id for s in SB.SHAPES}) == len(SB.SHAPES)


def test_a_cost_reads_held_unread_or_not_at_all_and_a_window_closes():
    """GAME STATE, lane `season_loop`. On S-27 (cost `Person.body`): a receipt with a `delta` on a party reads `held`; the same receipt on a person who is no party reads 0 (the cost is
    readable and did not fall on them); no receipt with a `delta` anywhere reads the instance counted as `unread`. On C-b the close is read at the window's edge: `YEAR` seasons after
    the opening reads 1 and one season later reads 0."""
    duel = next(s for s in SB.SHAPES if s.id == "S-27")
    held, unread = _read(_plant(duel, cost="held"), duel), _read(_plant(duel, cost="none"), duel)
    assert [i.cost for i in held] == ["held"] and [i.cost for i in unread] == ["unread"]
    assert _read(_plant(duel, cost="elsewhere"), duel) == []
    march = next(s for s in SB.SHAPES if s.id == "C-b")
    assert len(_read(_plant(march, spread=SB.YEAR), march)) == 1
    assert _read(_plant(march, spread=SB.YEAR + 1), march) == []
    store = next(s for s in SB.SHAPES if s.id == "C-c")                 # `seat`: the story as one person's ledger lets him follow it (a deposit in pA's ledger, the refused actor's)
    p = _plant(store)
    assert [len(SB.stories(p.w, p.d, p.bounds, (store,), seat=who)["C-c"]) for who in ("pA", "pB")] == [1, 0]
    # two turns answering one opening: the first close counts (opening, turn 1); a second close answering BOTH turns finds that pair counted and counts (opening, turn 2), not nothing
    from ..state.carriers import Event
    lapse = next(s for s in SB.SHAPES if s.id == "C-a")
    p = _plant(lapse)
    assert len(_read(p, lapse)) == 1
    p.d.act_of["e1b"] = NS(id="a1b", actor="pB", verb="tell", payload={})
    p.log.append(Event("e1b", "docket.formed", [], ["a1b", p.beats[0]], 0))
    p.log.append(Event("e2b", "matter.lapsed", [], [p.beats[1], "e1b"], 0))
    assert len(_read(p, lapse)) == 2


def test_control_shapes_read_above_zero_on_the_shipped_realm():
    """GAME STATE, lane `season_loop` (C0: the story count can see a petition lapse). On a driven shipped realm (the cap-10 cast, one season, not the full realm: the full realm reads these
    controls at zero in two seasons and costs a minute) the three control shapes are planted into the real log by REAL acts of real persons, each as the loop would write it (a petition
    filed, its docket formed, the matter lapsed with no act; a march declared and its arrival unopposed; a transfer refused and a claim deposited in the refused actor's ledger). Each reads
    one more than the realm's own reading before the plant, and above zero."""
    from ..state.carriers import Claim, Event
    w, d, bounds = SB.drive(SEED, 1, "off", CAP)
    controls = [s for s in SB.SHAPES if s.id.startswith("C-")]
    assert len(controls) == 3
    before = SB.stories(w, d, bounds, controls)
    a1 = next(iter(w.acts))
    a2 = next(a for a in w.acts if a.actor != a1.actor)
    log = []

    def plant(eid, kind, causes, act=None, changes=()):
        e = Event(eid, kind, list(changes), list(causes), w.tick)
        w.log.append(e)
        if act is not None:
            d.act_of[eid] = act
        log.append(eid)
    plant("pl_pet", "petition.filed", [a1.id], a1)
    plant("pl_doc", "docket.formed", ["pl_pet"])
    plant("pl_lap", "matter.lapsed", ["pl_doc"])
    plant("pl_march", "march.declared", [a2.id], a2)
    plant("pl_arr", "field.unopposed", [a2.id], a2)                  # one fold writes both as one act's Events, as the realm does
    plant("pl_ref", "transfer.refused", [a1.id], a1)
    w.persons[a1.actor].ledger.append(Claim("pl_claim", a1.actor, "x", "stores:grain", 0, w.tick, "firsthand", 50, "own"))
    plant("pl_dep", "claim.deposited", ["pl_ref"], None, [P.apparatus_receipt(w, "pl_claim", "set", "Event")])
    after = SB.stories(w, d, bounds, controls)
    checked = 0
    for s in controls:
        assert len(after[s.id]) == len(before[s.id]) + 1 and len(after[s.id]) > 0, (s.id, before[s.id], after[s.id])
        checked += 1
    assert checked == len(controls) and len(log) == 7


def test_stories_block_moves_no_hash(driven):
    """Reading `stories` over a driven realm leaves its content hash where it was (it reads and draws nothing), and over the realm it reads the three controls and the stories into the
    same keys the table names; `story_count` counts only the four story shapes."""
    w, d, bounds = driven
    before = w.content_hash()
    res = SB.stories(w, d, bounds)
    assert w.content_hash() == before
    assert list(res) == [s.id for s in SB.SHAPES]
    assert SB.story_count({"C-c": [1, 2], "S-32": [1], "S-04": None, "S-27": [1, 2, 3]}) == 4
    assert all(i in res for i in SB.REALM_STORIES) and not set(SB.REALM_STORIES) & {"C-a", "C-b", "C-c"}


# ---------------------------------------------------------------------------------------------
# B36.15 -- the story count's switches and the seat reading.
# ---------------------------------------------------------------------------------------------

def test_pin_rolls_returns_the_band_for_every_graded_draw(monkeypatch):
    """GAME STATE, lane `season_loop`. Under `storybar.pin_rolls(BAND)` every graded draw reads `BAND`: (1) no module of the tree still holds the ladder's own function (by name or in a tuple,
    `seam/ladder.py::_LADDER`), so no site grades a draw on the unpinned ladder; (2) nets drawn from the one `Draw` read `BAND` against every obstacle, while a plain number is graded as the owner
    does (`band_floor`'s bisection of the ladder still works); (3) a driven realm's every Event that carries a band carries `BAND`, at each of the four bands; (4) the control, the same draws
    unpinned and the same realm unpinned, read at least two bands, so a pinned run reading one is the pin and not the draws; (5) the ladder and `Draw` are restored on exit."""
    import sys
    from engine.dice_engine import dice_engine as DE
    from engine.dice_engine.draw import Draw
    own = DE.degree_from_net
    from ..data.rosters import COMBAT_BANDS, roster
    from ..seam.wrappers import sigma
    # an Event's band need not be a graded draw's: a field's bands are read off its end (`Declared`, the fold's deferral token, `Won`, `Lost`, ...: `field_degree_bands`) and `Felled` / `Wounded` /
    # `Untouched` off the fight's own wounds (`combat_degree_bands`, H-98). v17 M.C: a season of ninety days marches, so the field's others are met, and a sitting ends in a yield, whose band
    # is a rule and no draw (`sigma._YIELDS`): it is set to the pinned band below.
    ungraded = {*roster("field_degree_bands"), *COMBAT_BANDS}
    assert not ungraded & set(DE.DEGREE_LABEL.values()), ungraded
    graded = lambda w: {e.degree for e in w.log if e.degree is not None} - ungraded
    assert DE.degree_from_net(0, 5) is DE.Degree.FAILURE and DE.degree_from_net(9, 5) is DE.Degree.OVERWHELMING
    free = graded(SB.drive(SEED, 1, "off", CAP)[0])
    assert len(free) >= 2, free
    checked = 0
    band_floor = importlib.import_module("modules.combat.core").band_floor
    unpinned = {DE.degree_from_net(DE.continuous_engine_sample(pool, rng=Draw(f"{k:016x}")), ob) for pool in (1, 4, 9) for k in (7, 99, 12345) for ob in (0.1, 3, 9, 30)}
    assert len(unpinned) >= 3, unpinned
    for label in DE.DEGREE_LABEL.values():
        want = next(k for k, v in DE.DEGREE_LABEL.items() if v == label)
        monkeypatch.setattr(sigma, "_YIELDS", {who: want for who in sigma._YIELDS})
        with SB.pin_rolls(label):
            held = [(m.__name__, n) for m in list(sys.modules.values()) if m is not None and hasattr(m, "__dict__")
                    for n, v in list(vars(m).items()) if v is own or (isinstance(v, tuple) and any(x is own for x in v))]
            assert held == [], (label, held)
            nets = [DE.continuous_engine_sample(pool, rng=Draw(f"{k:016x}")) for pool in (1, 4, 9) for k in (7, 99, 12345)]
            assert {DE.degree_from_net(net, ob) for net in nets for ob in (0.1, 3, 9, 30)} == {want}, label
            assert DE.degree_from_net(float(nets[0]), 0.0) is not None and {DE.degree_from_net(0.0, 5), DE.degree_from_net(9.0, 5)} == {DE.Degree.FAILURE, DE.Degree.OVERWHELMING}
            assert band_floor("overwhelming", 0.8) == band_floor.__wrapped__("overwhelming", 0.8)
            got = graded(SB.drive(SEED, 1, "off", CAP)[0])
            assert got == {label}, (label, got)
        checked += 1
    assert checked == len(DE.DEGREE_LABEL) == 4
    assert DE.degree_from_net is own and DE.degree_from_net(0, 5) is DE.Degree.FAILURE and type(Draw("00" * 8).normal(0.0, 1.0)) is float
    with pytest.raises(ValueError):
        with SB.pin_rolls("Nothing"):
            pass
    import types
    first, second = list(DE.DEGREE_LABEL.values())[:2]
    late = types.ModuleType("storybar_late_importer")                   # a module first imported INSIDE a pin: it binds the ladder by name, as `modules/mass_battle/*` do in a fresh process
    sys.modules[late.__name__] = late
    try:
        with SB.pin_rolls(first):
            exec("from engine.dice_engine.dice_engine import degree_from_net", late.__dict__)
            assert late.degree_from_net is not own
        assert late.degree_from_net is own, "the exit left a module first imported inside the pin on the pinned ladder"
        with SB.pin_rolls(second):
            net = DE.continuous_engine_sample(4, rng=Draw(f"{7:016x}"))
            assert late.degree_from_net(net, 3) is next(k for k, v in DE.DEGREE_LABEL.items() if v == second)
    finally:
        del sys.modules[late.__name__]


def _seen(p, shape, holder, beats=None):
    """The plant with a `claim.deposited` Event citing each of `beats` (every beat where `None`) as its subject, the claim in `holder`'s ledger: what it is to be told of the beat."""
    from ..state.carriers import Event
    for j in (range(len(p.beats)) if beats is None else beats):
        p.w.persons[holder].ledger.append(NS(id=f"seen{j}"))
        p.log.append(Event(f"dep{j}", "claim.deposited", [NS(subject=f"seen{j}")], [p.beats[j]], 0))
    return p


def test_seat_counts_only_beats_its_holder_holds():
    """GAME STATE (the instrument's reading of a log), lane `season_loop`. `stories(..., seat=PID)` keeps a beat only where PID holds a claim deposited from it: on each emitted shape that has no
    deposit of its own, the seat that holds a claim of every beat reads the one instance the world reads; the seat that holds one of every beat but one reads 0, for each beat left out in turn; a
    seat holding nothing, and another person holding all of them, read 0; the world's reading (no seat) beside each is 1."""
    checked = 0
    for shape in _emitted_shapes():
        if any(k == "claim.deposited" for b in (shape.opening, shape.turn, shape.close) if b is not None for k in b.kinds):
            continue
        n = 2 + (shape.turn is not None)
        assert len(_read(_plant(shape), shape)) == 1, shape.id
        seat = lambda p, who: SB.stories(p.w, p.d, p.bounds, (shape,), seat=who)[shape.id]
        assert len(seat(_seen(_plant(shape), shape, "pA"), "pA")) == 1, shape.id
        assert seat(_seen(_plant(shape), shape, "pA"), "pB") == [] and seat(_plant(shape), "pA") == [], shape.id
        for left in range(n):
            assert seat(_seen(_plant(shape), shape, "pA", [j for j in range(n) if j != left]), "pA") == [], (shape.id, left)
            checked += 1
    assert checked >= 2 * len([s for s in _emitted_shapes() if s.id not in ("C-c", "S-02")])


def test_the_seat_flag_reads_the_stories_from_one_persons_ledger(capsys):
    """GAME STATE, lane `season_loop`. `--stories --seat PID` prints the story block for that person's ledger (the header names the seat, a count line per seed); a person the world does not hold
    is refused; and the same run without `--stories` prints no story block at all (the default output is unchanged)."""
    from ..boot.realm import build_realm
    pid = sorted(build_realm(SEED, CAP).persons)[0]
    base = ["--base-seed", str(SEED), "--n", "1", "--seasons", "1", "--cap", str(CAP), "--arms", "off"]
    assert SB.main(base) == 0
    plain = capsys.readouterr().out
    assert "stories" not in plain and "storybar world" not in plain
    assert SB.main(base + ["--stories", "--seat", pid]) == 0
    out = capsys.readouterr().out
    assert f"stories seed={SEED} seat={pid} count=" in out and "S-32 a famine:" in out and "C-a the petition that lapses (control):" in out, out
    with pytest.raises(ValueError):
        SB.main(base + ["--stories", "--seat", "nobody"])
    with pytest.raises(SystemExit):
        SB.main(base + ["--seat", pid])


# ---------------------------------------------------------------------------------------------
# B38.71 -- the cascade census: the entrenched arm, the fork lift, shapes E-01 to E-13.
# ---------------------------------------------------------------------------------------------

def test_the_entrenched_arm_pins_contested_draws_and_no_others():
    """GAME STATE, lane `season_loop`. (1) Inside `SB.entrenched(w)` the keyed draw of an act whose row declares `contests:` (`roll:<prize>:<act id>`, `resolve._contest`'s stream) hands out a marked net
    the pinned ladder reads as the challenger's Failure, and the NUMBER is the owner's; the draw of an act whose row declares none, and every purpose that is not a roll, are the owner's own draw (equal
    to its stream, a plain float); the by-name copies of `draw_factory` are put back on exit. (2) On a driven realm the entrenched arm's graded Events of contested acts all read Failure, which the free
    arm's do not, and the two arms choose the same acts up to the first one the pin's consequences moved (an uncontested draw is untouched)."""
    from ..data.rosters import COMBAT_BANDS, ENDING_HEAD, ENDING_YIELDED, roster
    from ..data.verbs import VERB_TABLE
    from ..loop import resolve
    from ..state import ids
    seed = 2       # ED-SE-0098: at seed 0 no pinned contest moves a later act of the one season as it is now played
    ungraded = {*roster("field_degree_bands"), *COMBAT_BANDS}          # read off a field's end or a fight's wounds, as above: no draw to pin
    w, d, _ = SB.drive(seed, 1, "off", CAP)
    contested = next(a for a in w.acts if VERB_TABLE[a.verb].contests)
    plain = next(a for a in w.acts if not VERB_TABLE[a.verb].contests)
    own = ids.draw_factory
    mine = own(w.world_seed, lambda: w.tick)
    with SB.entrenched(w):
        assert resolve.draw_factory is not own, "the by-name copy in `loop/resolve.py` was not swapped"
        f = ids.draw_factory(w.world_seed, lambda: w.tick)
        pinned = f(contested.actor, f"roll:x:{contested.id}").normal(0.0, 1.0)
        assert isinstance(pinned, SB._Drawn) and float(pinned) == mine(contested.actor, f"roll:x:{contested.id}").normal(0.0, 1.0)
        checked = 0
        for who, purpose in ((plain.actor, f"roll:x:{plain.id}"), (contested.actor, f"choose:x:{contested.id}"), (contested.actor, "roll:x:no_such_act")):
            got = f(who, purpose).normal(0.0, 1.0)
            assert type(got) is float and got == mine(who, purpose).normal(0.0, 1.0), purpose
            checked += 1
        assert checked == 3
    assert resolve.draw_factory is own and ids.draw_factory is own
    (free, df), (held, dh) = SB.drive(seed, 1, "off", CAP)[:2], SB.drive(seed, 1, "entrenched", CAP)[:2]
    # An argument the other man CONCEDES ends with no net drawn (its ending reads `yielded`), so there is nothing to pin: it is left out, and is not the escape this looks for.
    yielded = lambda e: any(part[0] == ENDING_HEAD and ENDING_YIELDED in part for part in e.ending)
    graded = lambda w_, d_: [e.degree for e in w_.log if not yielded(e) and e.id in d_.act_of and VERB_TABLE[d_.act_of[e.id].verb].contests and e.degree is not None and e.degree not in ungraded]
    assert graded(held, dh) and set(graded(held, dh)) == {"Failure"}, "the arm pinned no graded contested Event, or one escaped"
    assert set(graded(free, df)) - {"Failure"}, "the free arm reads Failure only: the control cannot tell the pin"
    fa, ha = [(a.id, a.actor, a.verb) for a in free.acts], [(a.id, a.actor, a.verb) for a in held.acts]
    same = next((i for i, (x, y) in enumerate(zip(fa, ha)) if x != y), min(len(fa), len(ha)))
    assert same > 0 and fa != ha and held.content_hash() != free.content_hash()


def _stub_forks(monkeypatch, a_in, b_in):
    """`fork_lift`'s forks as PLANTED logs, so the grouping arithmetic is read on a history the test owns: draw seed `s`'s window holds a `claim.deposited` (a) in its first season when `s in a_in`
    and a `march.declared` (b) in its second when `s in b_in`; every fork starts from the one hash."""
    from ..state.carriers import Event
    from ..state.ids import ROOT

    def drive(seed, seasons, arm, cap=None, on_season=None, world=None, draw_seed=None, **_kw):
        log = [Event(f"a{draw_seed}", "claim.deposited", [], [ROOT], 0)] if draw_seed in a_in else []
        mid = len(log)
        log += [Event(f"b{draw_seed}", "march.declared", [], [ROOT], 0)] if draw_seed in b_in else []
        return NS(log=log, content_hash=lambda: "one"), NS(act_of={}), [0, mid]
    monkeypatch.setattr(SB, "fork", lambda base: NS(world_seed=0, content_hash=lambda: "one", log=[]))
    monkeypatch.setattr(SB, "drive", drive)
    return SB.beat_pred(SB.Beat(("claim.deposited",))), SB.beat_pred(SB.Beat(("march.declared",)))


def test_fork_lift_is_one_on_a_planted_coincidence(monkeypatch):
    """GAME STATE (the instrument's reading of planted forks), lane `season_loop`. b follows a in half the forks and follows its absence in half: both come from the build and neither makes the
    other likelier, so the lift is EXACTLY 1 (a ratio of 2/4 to 2/4), its leave-one-fork-out range holds 1, and the groups are 4 and 4. The FALSIFIER of the row: a lift above 1 here means the
    groups are not built from one history."""
    a, b = _stub_forks(monkeypatch, a_in={0, 1, 2, 3}, b_in={0, 1, 4, 5})
    got = SB.fork_lift(NS(), 0, 2, tuple(range(8)), a, b)
    assert (got["with_a"], got["b_given_a"], got["without_a"], got["b_given_not_a"]) == (4, 2, 4, 2), got
    assert got["lift"] == 1.0 and got["range"][0] <= 1.0 <= got["range"][1] and got["one_history"] is True, got


def test_fork_lift_is_above_one_on_a_planted_cause(monkeypatch):
    """GAME STATE (planted forks), lane `season_loop`. b occurs in every fork where a occurred and in one of the four where it did not: lift = 1 / (1/4) = 4, and even the leave-one-fork-out range
    stays above 1, so the lift is more than the spread across fork groups."""
    a, b = _stub_forks(monkeypatch, a_in={0, 1, 2, 3}, b_in={0, 1, 2, 3, 4})
    got = SB.fork_lift(NS(), 0, 2, tuple(range(8)), a, b)
    assert (got["b_given_a"], got["b_given_not_a"]) == (4, 1) and got["lift"] == 4.0, got
    assert got["range"][0] > 1.0, got


def test_fork_lift_reports_a_schedule(monkeypatch):
    """GAME STATE (planted forks), lane `season_loop`. a in EVERY fork, a in NONE, and b never without a each read `lift None` and the note says which: a lift is never computed from an empty group."""
    checked = 0
    for a_in, b_in, word in ((set(range(8)), {0, 1}, "every fork"), (set(), {0, 1}, "no fork"), ({0, 1, 2, 3}, {0, 1}, "never without")):
        a, b = _stub_forks(monkeypatch, a_in, b_in)
        got = SB.fork_lift(NS(), 0, 2, tuple(range(8)), a, b)
        assert got["lift"] is None and word in got["note"], (word, got)
        checked += 1
    assert checked == 3
    with pytest.raises(ValueError):
        SB.fork_lift(NS(), 0, 1, (0, 1), a, b)            # a window of one season has no season after a's to read b in


def test_fork_lift_on_the_real_realm_forks_one_history_and_leaves_the_base_alone():
    """GAME STATE, lane `season_loop`. On a driven realm (cap 10), `fork_lift` run one season in, over two draw seeds, two seasons each: every fork starts from the one hash (`one_history`), the base is
    not mutated, the groups partition the forks, the table `CASCADES` keys only LOOP rows of `hole_register.yaml` that `harness/loops.py` maps to a cycle, and `--cascade` refuses what it cannot
    read: an unkeyed id, and a run with no draw seeds (no default for either)."""
    import yaml
    from ..boot.realm import build_realm
    from ..data import files
    from ..harness import loops
    base = build_realm(SEED, CAP)
    before = base.content_hash()
    a, b = SB.beat_pred(SB.Beat(("claim.deposited",))), SB.beat_pred(SB.Beat((), "any", ("Success", "Overwhelming")))
    got = SB.fork_lift(base, 1, 2, (0, 1), a, b)
    assert base.content_hash() == before and got["one_history"] is True and got["forks"] == 2
    assert got["with_a"] + got["without_a"] == 2 and got["b_given_a"] <= got["with_a"] and got["b_given_not_a"] <= got["without_a"], got
    rows = {r["id"]: r for r in yaml.safe_load(open(files.HOLE_REGISTER_YAML))["rows"]}
    assert SB.CASCADES and all(i in rows and rows[i]["kind"] == "LOOP" and i in loops.DECLARED_CYCLES for i in SB.CASCADES), sorted(SB.CASCADES)
    base_args = ["--base-seed", str(SEED), "--seasons", "2", "--cap", str(CAP)]
    with pytest.raises(SystemExit):
        SB.main(base_args + ["--draw-seeds", "0", "1", "--cascade", "H-0"])
    with pytest.raises(SystemExit):
        SB.main(base_args + ["--cascade", next(iter(SB.CASCADES))])


# E-12 and E-13 are not a causal chain of Beats (a chain of four acts writing three cells; a second means by the same man), so they plant their own.

_CELL_KIND = {"Rung.stores": ("stores.changed", "rg"), "Site.condition": ("condition.worn", "st"), "Record.exists": ("record.created", "rc"), "Person.stance": ("stance.moved", "ps")}


def _plant_cascade(cells=("Rung.stores", "Site.condition", "Record.exists", "Rung.stores"), drop=None):
    """A log of `FILLERS` then a chain of acts by four persons, each citing the Event before it and writing one cell of `arc.ARC_WORLD` on a record that is not the actor's. `drop` leaves one
    act's Event out of the log (its id still cited)."""
    from ..state.carriers import Event, Receipt
    from ..state.ids import ROOT
    persons = {pid: NS(ledger=[]) for pid in ("pA", "pB", "pC", "pD", *FILLERS)}
    log, act_of = [], {}
    for i, pid in enumerate(FILLERS):
        a = NS(id=f"af{i}", actor=pid, verb="tell", payload={})
        log.append(Event(f"ef{i}", "news.told", [], [a.id], 0))
        act_of[f"ef{i}"] = a
    prev = None
    for j, cell in enumerate(cells):
        kind, subj = _CELL_KIND[cell]
        a = NS(id=f"a{j}", actor=("pA", "pB", "pC", "pD")[j], verb="tell", payload={})
        act_of[f"e{j}"] = a
        if j != drop:
            log.append(Event(f"e{j}", kind, [Receipt(f"{subj}{j}", "set", "Act", cell.split(".")[1], (0, 1))], [a.id] + ([prev] if prev else []) or [ROOT], 0))
        prev = f"e{j}"
    w = NS(log=log, persons=persons, tenures=[], offices={}, class_of=lambda s: {"rg": "Rung", "st": "Site", "rc": "Record", "ps": "Person"}.get(s[:2]))
    return NS(w=w, d=NS(act_of=act_of), bounds=[0], log=log)


def test_e12_a_cascade_reads_one_on_its_plant_and_zero_without_a_link_or_three_cells():
    """GAME STATE (the instrument's reading of a log), lane `season_loop`. E-12: a chain of four acts by four persons, each citing the one before, whose Receipts write three different cells of
    `arc.ARC_WORLD`, reads ONE instance whose variant is the cells in order. Each act left out reads 0 (the chain is under depth 4 or broken); the same chain writing only two different cells
    reads 0; and the plant's causes re-drawn by `edge_null` (`redrawn`) read 0 at every seed that moved a cause."""
    shape = next(s for s in SB.SHAPES if s.id == "E-12")
    read = lambda p: SB.stories(p.w, p.d, p.bounds, (shape,))["E-12"]
    full = read(_plant_cascade())
    assert len(full) == 1 and full[0].variant == "Rung.stores > Site.condition > Record.exists", full
    checked = 0
    for j in range(4):
        assert read(_plant_cascade(drop=j)) == [], j
        checked += 1
    assert read(_plant_cascade(cells=("Rung.stores", "Site.condition", "Site.condition", "Rung.stores"))) == []
    p, moved = _plant_cascade(), 0
    for seed in range(5):
        r = SB.redrawn(p.w, p.d, seed)
        if [e.causes for e in r.log] != [e.causes for e in p.log]:
            moved += 1
            assert SB.stories(r, p.d, p.bounds, (shape,))["E-12"] == [], seed
            checked += 1
    assert moved >= 3 and checked >= 4 + 3


def _plant_means(verb1="tell", verb2="petition", who2="pA", subject2="pX", gap=2, band="Failure", refused2=False):
    """E-13's plant: pA's contested act (`verb1`) at `band` against pX in season 0, then, `gap` seasons later, `who2`'s act `verb2` on `subject2` (a refusal where `refused2`)."""
    from ..state.carriers import Event
    from ..state.ids import ROOT
    log, act_of = [], {}
    a1 = NS(id="a1", actor="pA", verb=verb1, payload={"subject": "pX"})
    act_of["e1"] = a1
    log.append(Event("e1", "news.told", [], ["a1"], 0, band))
    for g in range(gap - 1):
        log.append(Event(f"pad{g}", "date.fired", [], [ROOT], 0))
    a2 = NS(id="a2", actor=who2, verb=verb2, payload={"subject": subject2})
    act_of["e2"] = a2
    log.append(Event("e2", "petition.refused" if refused2 else "petition.filed", [], ["a2"], 0))
    w = NS(log=log, persons={"pA": NS(ledger=[]), "pX": NS(ledger=[]), "pB": NS(ledger=[])}, tenures=[], offices={}, class_of=lambda s: None)
    return NS(w=w, d=NS(act_of=act_of), bounds=list(range(len(log))))


def test_e13_another_means_reads_one_on_its_plant_and_zero_for_each_missing_part():
    """GAME STATE (the instrument's reading of a log), lane `season_loop`. E-13: a contested act at its Failure band against X, then within two seasons an executed act by the SAME man with a DIFFERENT
    verb on X, reads ONE instance whose variant is the means (`petition` is the forum). Each part removed reads 0: another band, an uncontested first act, another actor, the same verb, another subject, a
    refused second act, the second act a season too late. (It is no causal chain, so `edge_null` re-draws nothing it reads: the controls are these.)"""
    shape = next(s for s in SB.SHAPES if s.id == "E-13")
    read = lambda p: SB.stories(p.w, p.d, p.bounds, (shape,))["E-13"]
    full = read(_plant_means())
    assert [i.variant for i in full] == ["forum"], full
    assert [i.variant for i in read(_plant_means(verb2="march"))] == ["force"]
    cuts = [{"band": "Success"}, dict(verb1="petition"), dict(who2="pB"), dict(verb1="march", verb2="march"), dict(subject2="pB"), dict(refused2=True), dict(gap=3)]
    checked = 0
    for kw in cuts:
        assert read(_plant_means(**kw)) == [], kw
        checked += 1
    assert checked == len(cuts) and len(read(_plant_means(gap=1))) == 1


def test_the_census_cli_prints_the_shapes_the_clauses_and_the_null_line(capsys):
    """GAME STATE, lane `season_loop`. `--arms off entrenched --stories --null-scenes` over a driven cap-10 realm prints, per arm and seed, a `null_scenes` line; a row for every shape E-01 to E-13 (a count, or
    `n/a (no emitter)` with the kinds, E-06 and E-10 among them); E-07, E-09 and E-11 by reference; the gate block C7 to C13 (each a reading or `n/a` with its reason, C9 asserting the zero of the
    `null_scenes` it printed); and whether the arms read equal. The default output of `--arms off off` carries none of it without `--stories`."""
    base = ["--base-seed", str(SEED), "--n", "1", "--seasons", "1", "--cap", str(CAP), "--arms", "off", "entrenched"]
    assert SB.main(base + ["--stories", "--null-scenes"]) == 0
    out = capsys.readouterr().out
    checked = 0
    for sid in ("E-01", "E-02", "E-03", "E-04", "E-05", "E-06", "E-08", "E-10", "E-12", "E-13"):
        assert f"  {sid} " in out, sid
        checked += 1
    for sid in ("E-07", "E-09", "E-11"):
        assert f"{sid} " in out and "by reference" in out, sid
        checked += 1
    assert "E-10 the man who would not do as his house does: n/a" in out and "E-06 a famine's end: n/a (no emitter)" in out
    assert out.count("null_scenes total=") == 2 and "[arm 1:entrenched] seed=0 null_scenes" in out
    for c in ("C7", "C8", "C9", "C10", "C11", "C12", "C13"):
        assert f"\n{c} " in out, c
        checked += 1
    assert "arms off vs entrenched" in out and checked == 10 + 3 + 7
    assert SB.main(base[:-2] + ["off", "off"]) == 0
    assert "C9" not in capsys.readouterr().out
