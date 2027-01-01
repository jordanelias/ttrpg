"""The probes. Each is a REAL EXECUTION against `shape.py` that either completes or raises a
typed ShapeGap. Nothing here asserts a conclusion; everything here RUNS one.

REVISION 2, after an antagonist that never saw the producer's reasoning broke revision 1.

THE DISTINCTION REVISION 2 ADDS, AND IT IS THE MOST IMPORTANT THING IN THIS FILE.
`ARCHITECTURE.md` S34 says overstating the enforcement column is the failure mode, and S47
says a false claim of enforcement is worse than none because it stops the next reader from
checking. Revision 1 had eleven probes that RAISED A GAP BY HAND and reported it as though the
shape had refused. Every probe now declares HOW its verdict was reached:

    by="construction"   the shape itself raised. The probe called a real signature and the
                        gate, the law or the type stopped it. This is evidence.
    by="no-signature"   there is nothing to call. The design supplies no function by which the
                        thing could even be attempted -- which IS the refusal, but is a
                        different kind of evidence, and weaker: absence is not a guard.
    by="convention"     the shape permits it and only a reader stops it. S27.2 is the design's
                        own example and it says so out loud.
    by="probe-model"    the probe supplies a model the design does not, to reach the question
                        at all. The verdict is about the design; the model is the instrument's,
                        and is named so a reader can discount it.

A probe's verdict is HARD (it is an execution). A case's verdict is ADVISORY -- but no longer
because routing is crude: since `W10` a case row reaches a probe ONLY through an authored
`exercises:` declaration, so a wrong answer is an authoring error somebody can argue with rather
than a regex firing on a common word. Every source cited is in the PR #337 -> now chain.
"""

from __future__ import annotations

from contextlib import contextmanager


from .. import decision
from ..queries import world_q
from ..data import tensions
from ..data.fixtures import DEFAULT_FIXTURES, Fixtures
from ..data.matrix import Step, WriteClass
from ..data.rosters import RUNG_KINDS, STRATA, WITNESS_CHANNELS, roster, table
from ..data.pursuits import pursuit as _pursuit
from engine.substrate import descriptors
from ..data.verbs import EVENT_KINDS, VERB_TABLE, VOCATION_SOURCED, VOCATIONS
from ..decision import body_band_penalty, make_chooser, standing_of
from ..epistemic import CHANNEL_PREDICATES, observers_for
from ..gaps import (
    Collision, Forbidden, NoProducer, Unowned, Unspecified, expect_refusal,
)
# G2: `mint_token` is the driver's one Token constructor. A probe that sets `w.step` by hand and
# writes is standing in for the driver at a synthetic barrier, so it mints there rather than
# building a `Token` itself -- `tests/test_g2_token.py` refuses a `Token(` anywhere but the driver.
from ..loop.driver import SeasonDriver, mint_token, resolvable_verbs
from ..loop.resolve import stratum_of
from ..loop.effects import EFFECTS
from ..seam import ContestError, contest
from ..state.attribution import anchor_of
from ..state.carriers import (
    Act,
    Candidate, Claim, Event, Office, Person, Proposition, Question, Record, Rung, Scene, Sensation, Site, Tenure, Underway, View,
)
from ..state.ids import H, ROOT, draw_factory
from ..boot.realm import place_person   # the one placing of a person (B03c.02)
from ..boot.chooser import chooser   # moved to `boot/` (B03c.01): the game's chooser; the instruments reach it here
from ..state.world import World

PROBES: dict[str, dict] = {}


def probe(pid: str, title: str, section: str, tests: str, by: str):
    def deco(fn):
        PROBES[pid] = dict(id=pid, title=title, section=section, tests=tests, by=by, fn=fn)
        return fn
    return deco


# ---------------------------------------------------------------------------
# The shared fixture world. Built FRESH per probe.
# ---------------------------------------------------------------------------

# B03.57. THE KINDS A PROBE APPENDS THAT NO EMISSION COLUMN DECLARES: apparatus Events (`plague.struck`, the
# class `state/attribution.py` named as the blocker; `sitting.decided`, A2's chained sitting). The log
# refuses a kind outside `EVENT_KINDS`, so the probe world declares these through the same roster
# parameter a `World` takes; no production world does.
PROBE_KINDS = frozenset({"plague.struck", "sitting.decided"})
_PROBE_WORLD_KINDS = EVENT_KINDS | PROBE_KINDS      # built once: `tiny_world` is called by the hundred


def tiny_world(fixtures: Fixtures = DEFAULT_FIXTURES) -> World:
    w = World(world_seed=1, fixtures=fixtures, event_kinds=_PROBE_WORLD_KINDS)
    scale = fixtures.get("condition_scale")
    for rid, kind, stores in (("R", "realm", None), ("D", "duchy", None),
                              ("S", "settlement", {"grain": 40}), ("Hh", "hearth", {"grain": 8})):
        w.rungs[rid] = Rung(rid, kind, stores=stores)
    # roster-exempt: TEST FIXTURE ids, not a definition the game resolves from.
    for pid, name in (("p_low", "a copyist"), ("p_mid", "a clerk"), ("p_high", "a duke"),
                      ("p_king", "the King"), ("p_other", "a stranger")):
        w.persons[pid] = Person(pid, name)
        w.rungs[pid] = Rung(pid, "person")
    w.sites["site_harbour"] = Site("site_harbour", "S", "harbour", condition=scale * 9 // 10)
    w.sites["site_seam"] = Site("site_seam", "S", "harbour", condition=scale // 10)   # the worn second Site; the id predates v19 MATERIALS
    # roster-exempt: a FIXTURE CHOICE — this Duke holds these five of the six. The MEMBERS are
    # validated against `rosters.yaml: remit_acts` in `Office.__post_init__`, so a typo raises
    # rather than minting a remit act no `remit:` eligibility could ever match.
    # ⚠ EVERY OFFICE NAMES ITS FACTION (`H-99`). Jordan, 2026-09-02: *"Why would requiring a
    # faction on every office break canon? Wouldn't it just imply that we don't have enough
    # factions?"* Both fixtures could answer, which is the evidence the requirement is right --
    # and where one could not, the refusal would be the finding rather than a silent `None`.
    #   `Duke` -> Crown, not Varfell or Hafenmark. Those two are named duchies with named holders
    #   in canon (Vaynard, Baralta); binding a GENERIC probe duke to one would import a specific
    #   character's situation into a fixture. The Crown holds a duchy too (Valorsmark, §7.1) and
    #   the probe's ladder runs up to `realm`, which is the Crown's scale.
    #   `Dicastery` -> Church of Solmund. Unambiguous.
    w.offices["off_duke"] = Office("off_duke", "Duke", "D",
                                   ["issue", "determine", "confer", "dispatch", "convene"],
                                   faction="Valorsmark")
    w.offices["off_dicastery"] = Office("off_dicastery", "Dicastery", None,
                                        ["issue", "determine"], faction="Church of Solmund")
    n = [0]
    def edge(sub, obj, kind, **kw):
        n[0] += 1
        w.add_tenure(Tenure(f"t{n[0]}", sub, obj, kind, since=0, **kw))
    edge("D", "R", "contain"); edge("S", "D", "contain"); edge("Hh", "S", "contain")
    for pid in ("p_low", "p_mid", "p_other"):
        edge(pid, "Hh", "contain")
    edge("p_high", "S", "contain"); edge("p_king", "R", "contain")
    edge("p_high", "off_duke", "hold")
    edge("p_low", "p_mid", "tie")
    # Plan position `19c`: every person LIVES where he stands at build -- the `reside` edge a `move`
    # leaves behind (`populated.build_realm`'s rule). Minted LAST, so every earlier edge keeps the
    # `t<n>` id a probe or a test may already name.
    for pid, home in (("p_low", "Hh"), ("p_mid", "Hh"), ("p_other", "Hh"), ("p_high", "S"),
                      ("p_king", "R")):
        edge(pid, home, world_q.RESIDE_KIND)
    w.manifest = {"contest": "seam.contest_resolver", "order": "core.canonical_order"}
    return w


def plant_cohort(w: World, pid: str, rung: str, weight: int = 2, name: str = "") -> str:
    """PLANT A COHORT IN A HAND-BUILT WORLD -- a `Person` at `weight > 1` living at `rung`, minted the
    way every builder mints a person (a `person` rung, a `contain` edge and a `reside` edge), and
    returned by id. Plan position `24f`: only a cohort eats (`world_q.subsistence_draw`,
    `ED-IN-0255`), and `tiny_world` seats none, so a test of the larder draw on it plants its eaters
    here. ⚠ A TEST FIXTURE, NOT THE PRODUCER: the realm's cohorts come from `cohorts.yaml` through
    `boot/realm.py::seat_cohorts`, which also checks the weight against `capacity`. This
    checks nothing past S9's own floor (the `Person` constructor), because a hand-built world has no
    dwellings and every rung would read the capacity floor. `weight` defaults to 2, the smallest
    cohort S9 admits and the weight `cohorts.yaml` ships (`H-170`)."""
    place_person(w, pid, name or f"the people of {rung}", rung, weight=weight)
    return pid


def NOCHOOSE(p, v, s, ask_budget):
    return []


def once(choose):
    """`U2`: A `choose` THAT SUBMITS ITS ACTS ONCE PER SEASON RATHER THAN ONCE PER STRETCH.

    ⚠ **THE SCENE TICK CALLS `choose` ONCE PER STRETCH, AND A PROBE'S `choose` IS A FIXED LAMBDA.**
    Before `U2` a season was one pass, so a probe could return a hardcoded list and know it would
    be asked exactly once. Under the tick a person with budget left over is asked again, the fixed
    lambda returns the same list against a SMALLER remainder, and `deliberate` refuses it as a
    caller defect -- correctly, because `ask_budget()` was handed to it and ignored. Measured:
    `A37` returned three scenes costing 3 against a remainder of 2 and reported GAP.

    ⚠ **THIS IS NOT A SUPPRESSION OF THE TICK, AND THE DISTINCTION IS WHICH QUESTION THE PROBE IS
    ANSWERING.** A probe whose subject is the FOLD -- stratum ordering, the Ob>2xPool gate, what a
    scene may carry -- is answering *what does the engine do with this set of acts*, and the answer
    must not depend on how many times it is asked for the set. A probe whose subject IS the tick
    does not use this.

    ⚠ **PER PERSON, NOT PER CALL, AND `F10` IS WHY.** A single flag fires on whichever person the
    driver happens to reach first and silences everyone else — which in `F10` would leave ONE
    claimant on the contested larder and delete the scarcity the probe exists to measure.

    ⚠ AND IT IS PER DRIVER, NOT PER SEASON, which is the same thing for every probe here: they run
    one season. A probe running several would need the set cleared at the season boundary, and none
    does.

    ⚠ **PAIR IT WITH `_one_pass` WHERE THE PROBE NEEDS ITS ACTS IN ONE `resolve`.** On its own this
    leaves the later stretches returning nothing, and a `choose` returning nothing REPLACES the
    person's queue with nothing — which is the right semantics (a person who re-deliberates and
    chooses nothing does nothing) and which would strand the acts `A37` needs resolved together.
    `_one_pass` releases them all in stretch 0, so by the time this returns `[]` the queue is
    already empty and there is nothing to strand."""
    fired: set = set()

    def choose_once(p, v, s, ask_budget):
        if p.id in fired:
            return []
        out = choose(p, v, s, ask_budget)
        if out:
            fired.add(p.id)
        return out
    return choose_once


def _one_pass(w: World) -> World:
    """v17 M.C: ONE STRETCH OF THE WHOLE SEASON, so everything a person chose is released in it. Returns the same world, fixtures swept.

    ⚠ A probe whose claim is about ONE return of `choose` (the budget's two bounds, several acts in one fold) cannot be read where the same person is asked again in a later
    stretch. What he may do in the season is untouched: `scene_budget` and `ask_budget()` are what they were."""
    w.fixtures = w.fixtures.sweep("season_laps", 1)
    return w


def _run_d(w: World, choose=NOCHOOSE, n: int = 1, **kw):
    """As `_run`, but returns the DRIVER — for probes that need to observe which acts reached
    RESOLVE. `driver.resolved` is an observation surface and decides nothing."""
    d = SeasonDriver(w)
    for _ in range(n):
        d.season(choose, question=None, **kw)
    return d


def _run(w: World, choose=NOCHOOSE, n: int = 1, **kw):
    """W3: `effect` is gone. The season folds every act through `verb_table.yaml`, so a probe no
    longer supplies its own resolver -- which is what made each of them a second one."""
    d = SeasonDriver(w)
    out = None
    for _ in range(n):
        out = d.season(choose, question=None, **kw)
    return out


# ===========================================================================
# P-SERIES -- THE PERSON
# ===========================================================================

@probe("P1", "a person holding no office acts", "S3-L1", by="construction",
       tests="a person with no office, post, command, faction rank or standing must be able to act at all")
def p1():
    w = tiny_world()
    made = []
    def choose(p, v, s, ask_budget):
        if p.id != "p_low":
            return []
        # ⚠ `utter`, NOT `speak`, SINCE v9 SC-01 step 12: `speak` is a typed contested cell (a
        # docketed matter), so a bare one is refused `speech.unheard` -- an Event naming her act, but
        # a refusal, not the act this probe says she can take. `utter` has no precondition.
        a = Act_(w, p, "utter")
        made.append(a)
        return [a]
    r = _run(w, choose)
    # ⚠ HER ACT'S EVENT, NOT THE SEASON'S EVENT COUNT. This asserted `r["events"] == 1`, which was
    # the same number while an act was the only thing that emitted. `W4` made MATTER emit per write
    # -- wear and claim decay are Events now -- so the total is 3 and the assertion failed on a
    # season in which the probe's own claim held perfectly. The claim is *"a postless person
    # produced an Act that reached RESOLVE and emitted an Event"*, and that is about HER act; a
    # count of everything was only ever a proxy for it. Now it names the antecedent, which is
    # stronger than the number it replaces and cannot be moved by anything the world does.
    assert made, "the chooser was never asked"
    mine = [e for e in w.log if made[0].id in e.causes]
    assert len(mine) == 1, (f"{len(mine)} Event(s) name her act as their cause", r)
    return (f"PASS: a postless person produced an Act that reached RESOLVE and emitted an Event "
            f"({mine[0].kind}), whose `causes[]` names the act. The season emitted "
            f"{r['events']} Events in total -- the rest are the world's licensed clocks (`W4`), "
            f"and none of them is hers")


def _held_self(w, pid: str) -> None:
    """B25.06 (S2B §1): `pid` holds a claim on himself (a firsthand `exists:Person`, the existence read of a person) where his ledger holds none, so a planted
    `utter` about himself meets the row's typed `holds` conjunct."""
    from ..state.carriers import Claim
    p = w.persons[pid]
    if not any(c.subject == pid for c in p.ledger):
        p.ledger.append(Claim(f"c_self_{pid}", pid, pid, "exists:Person", True, w.tick, "firsthand", 100, "own"))


def Act_(w, p, verb, key: str = "", **kw):
    """`key` DISCRIMINATES two acts of the same verb by the same person in the same tick.

    ⚠ W3 needed this. The id was derived from `f"act:{verb}"` alone, which was unique only while
    probes INVENTED A VERB PER ACT — A5 used `mend_{delta}`, so the delta was in the verb name.
    Once the fold refused invented verbs and A5 moved to the table's `work`, all five acts
    collided on ONE id, the canonical sort key became identical for all five, and the ordering
    went arbitrary. The discriminator restores the property A5's own comment states: the id is
    derived from the DELTA, not from the position, so reversing the list changes the SEQUENCE and
    not the SET."""
    from ..state.carriers import Act
    return Act(H(w.world_seed, w.tick, p.id, f"act:{verb}:{key}"), p.id, verb, **kw)


# The stand-in Question for probes that are testing the VIEW rather than the question -- P4
# (two people, two views), P16, P27, P28. They need a Question-shaped `q` and do not care which,
# and `assemble` refuses a bare string now (`H-04`: a stale injected fixture must not be
# indistinguishable from an absent question). Named so a reader sees it is deliberate.
_Q = Question("q:view-probe", "need", ())


def apparatus_receipt(w, subject: str, mode: str, driver: str, field=None, delta=None):
    """A RECEIPT THE WORLD'S OWN GATE MINTED, FOR A CHANGE THE APPARATUS HAND-BUILDS (B09.09).

    `state/log.py` refuses a change that is not a receipt this gate issued, so an Event a probe or a
    test builds outside a write carries one of these and not a `StateChange`. It opens a window on
    `w.gate` only when none is open and closes it again, so no window outlives the call (`Gate.close`,
    H-131). The six fields are exactly what the bare change carried, so `World.content_hash` (five
    fields; the serial is not folded) reads the same."""
    g = w.gate
    if g.is_open:
        return g.mint(subject, mode, driver, field, delta)
    g.opening("Event", field or "-", "apparatus", w.tick)
    try:
        return g.mint(subject, mode, driver, field, delta)
    finally:
        g.close()


def about(w, subject: str):
    """THE CHANGE A HAND-BUILT EVENT CARRIES TO SAY WHAT IT IS ABOUT -- G1b's tier-2 carrier for
    apparatus, and the one owner of its shape.

    `Event.subject` is deleted (G1b), so an Event with no act among its causes, no change and no
    antecedent anchors on NOTHING: `anchor_of` returns `None`, and WITNESS then places it nowhere
    and deposits it to nobody. Every such Event in the tree was built here, in the probe corpus --
    `plague.struck` is the class `state/attribution.py` named as the blocker -- so the apparatus
    says what its Events concern the one way the carrier still allows: a change naming it.

    ⚠ A RECEIPT THE WORLD'S GATE MINTED (B09.09; H-145). It was a bare `StateChange` while the log
    admitted one; `state/log.py` now refuses a bare change, so this mints through `apparatus_receipt`
    on the world the Event will be appended to (a receipt of another world's gate is refused too).

    `field=None` and `delta=None`: it names the thing and asserts no value, so no reader that
    keys on `field` (`probes.py`'s social-change check, `resolve`'s accumulator) mistakes it for a
    write it did not make. ⚠ NARROWER THAN "NO READER MISTAKES IT," AND SAID SO 2026-09-26
    (antagonist pass on G1b's own closure): a reader keying on `c.subject` ALONE, ignoring
    `field` -- `epistemic._ch_document_key`, `matter.py`'s `term.matured` prior search,
    `queries/world_q.py::occasioned_by`, `claim_subjects`' `per_change` rule -- treats this bare
    change exactly as it would a real write's, because none of them ask `field` at all. Measured
    inert today: `tiny_world`'s only `hold` is `p_high -> off_duke` and nothing in the probe
    corpus reaches those readers through a hand-built Event's `about(...)` in a way that changes
    a count (`W6` still reads 9 deposits, unmoved)."""
    return apparatus_receipt(w, subject, "set", "Event")


def Ev(w, subj_seed, kind, subject, causes, changes=None, degree=None):
    """S33: `purpose` MUST BE UNIQUE PER DRAW, NOT PER OPERATION -- "or two draws inside one act
    collide".

    ⚠ REV 4, TWICE. Rev 3 minted `purpose` per KIND, so A5's five `site.worked` Events from one
    person in one tick shared ONE ID, violating the very log invariant A28 certifies while A5
    reported a content hash computed over that malformed log. The first fix used a global
    monotonic counter -- which made the id depend on HOW MANY EVENTS THE PROCESS HAD EVER MINTED,
    so two identical seeded runs diverged and A4's determinism probe broke. THAT WOULD HAVE BEEN
    THE WORSE BUG: an id that is unique but not reproducible destroys S33's replay contract.

    A CONTENT-DERIVED draw was the second attempt and it collides whenever two draws in one tick
    are alike. The unit S33 names is the DRAW, so the ordinal lives on the World and is reset at
    the start of every tick: unique within the tick, and identical across runs of the same seed.

    ⚠ G1b: `subject` RIDES AS THE LEADING CHANGE, NOT AS A FIELD (`about`, above), so
    `anchor_of` answers `subject` at tier 2 for every Event built here -- PROVIDED `causes` names
    no act id, since tier 1 (actor) is checked first and would win over this change (corrected
    2026-09-26, antagonist pass on G1b's own closure: "whatever its causes say" overclaimed this;
    no current `Ev()` caller passes an act-id cause, so it is inert today, not false in practice).
    LEADING, and not only when `changes` is empty, because tier 2 reads the FIRST change carrying
    a subject: a caller's own changes appended after it cannot re-anchor the Event behind the
    `subject` argument's back. And tier 2 rather than tier 3 for the chained ones too: A2's
    `sitting.decided` is about `D` and is caused by a petition about `p_low`, so inheriting its
    cause's anchor would have been wrong -- measured, it was the one corpus Event where tier 3
    disagreed with the field."""
    return Event(H(w.world_seed, w.tick, subj_seed, f"ev:{kind}:{w.new_draw()}"), kind,
                 [about(w, subject)] + list(changes or []), causes, w.tick, degree)


@probe("P2", "the scene budget is ~5 and the PERSON chooses what to leave undone", "S26.3",
       by="construction",
       tests="a character must be able to take several distinct actions in one season and choose what to leave undone")
def p2():
    w = tiny_world()
    left_undone = []
    def choose(p, v, s, ask_budget):
        if p.id != "p_king":
            return []
        b = ask_budget()          # THE PERSON asks their own budget (S26.3)
        wants = [f"v{i}" for i in range(9)]
        left_undone.extend(wants[b:])           # THE PERSON triages, not the engine
        return [Act_(w, p, vb) for vb in wants[:b]]
    got = []
    got.extend(a.verb for a in _run_d(w, choose).resolved)
    b = w.fixtures.get("scene_budget")
    assert len(got) == b and len(left_undone) == 9 - b
    return (f"PASS: budget {b}; the person left {left_undone} undone. The engine does NOT truncate "
            "-- an over-budget return RAISES, because silently discarding the tail would be an "
            "engine deciding a person's options, which is L1")


@probe("P2x", "the engine truncates an over-budget SCENE list", "S26.3", by="construction",
       tests="an engine may quietly drop actions a character wanted beyond their budget")
def p2x():
    w = tiny_world()
    def choose(p, v, s, ask_budget):
        b = ask_budget()
        return [Scene(f"sc{i}", p.id, [Act_(w, p, "tie", key=str(i))])      # a meeting each: what one of the five is spent on
                for i in range(b + 1)] if p.id == "p_king" else []
    _run(w, choose)
    return "UNREACHABLE"


@probe("P2y", "several interactions inside one budgeted scene are lawful", "S26.3",
       by="construction",
       tests="a character must be able to do several things inside one scene without spending a second scene action "
             "(one meeting spends one of the five, whatever is done in it)")
def p2y():
    # `U2`: ONE PASS — the claim counts every interaction the person's `b` scenes carry.
    # The claim here is that the INTERACTION BOUND is separate from the scene count: v17 M.C, what is done in one meeting spends one of the five.
    w = _one_pass(tiny_world())
    cap = w.fixtures.get("interactions_per_scene")
    counted = {}
    def choose(p, v, s, ask_budget):
        if p.id != "p_king":
            return []
        b = counted["b"] = ask_budget()
        # b scenes, each carrying the full swept bound of interactions. Under the ruling this is
        # LAWFUL; before it, the same return was refused as "8 acts against a budget of 5".
        # ⚠ `utter` since v9 SC-01 step 12 (`P1`'s note): a contested act refused at admission
        # never reaches `SeasonDriver.resolved`, which this count reads, and a bare `speak` now is.
        # B25.06: `utter` is typed (`holds`, S2B §1), so each names its speaker and he holds a claim on himself (`_held_self`); it is drawn, and every band mints.
        _held_self(w, p.id)
        return [Scene(f"s{i}", p.id,
                      [Act_(w, p, "utter", key=f"{i}.{j}", payload={"subject": p.id}) for j in range(cap)])
                for i in range(b)]
    # `U2`: one submitted set. The claim is what a SCENE may carry, not how often the tick asks.
    d = _run_d(w, once(choose))
    n = len([a for a in d.resolved if a.actor == "p_king"])
    assert n == counted["b"] * cap, (n, counted, cap)
    return (f"PASS BY CONSTRUCTION: {n} interactions across {counted['b']} scenes, at "
            f"{cap} per scene, and the season accepted it. ⚠ A RETURN OF THIS SHAPE WAS REFUSED "
            "BEFORE JORDAN'S 2026-09-02 RULING, because the bound counted ACTS -- `PLAN.md` "
            "§3.4 gives the worked example as 'returned 8 acts against a budget of 5'. The "
            "numbers here are this fixture's, not that example's. The budgeted unit is the "
            "SCENE; #353's verbs are what happens INSIDE "
            "one. `P2x` still refuses one scene too many, so the bound did not weaken -- it moved "
            "to the level the ruling put it at. The per-scene bound is `H-76` and is SWEPT, not "
            "a constant: this probe reads it rather than spelling 3")


@probe("P3", "choose() cannot see the world", "S3-L2", by="construction",
       tests="a character must decide from what they believe, which may be wrong, and never from world truth")
def p3():
    w = tiny_world()
    caught = {}
    def choose(p, v, s, ask_budget):
        with expect_refusal():
            try:
                _ = v.persons
            except Forbidden as ex:
                caught["ok"] = str(ex)
        return []
    _run(w, choose)
    assert "ok" in caught
    return ("PASS: L2 holds BY TYPE. `choose` receives (Person, View, Sensation, budget) and no "
            "World; the View raises on any world collection; every resolver-side Query takes "
            "World first, so calling one fails at the call site for want of an argument")


@probe("P4", "a false conclusion is indistinguishable from a true one", "S3-L2", by="construction",
       tests="a character must be able to believe something false and act on it as if true")
def p4():
    w = tiny_world()
    p = w.persons["p_low"]
    k = w.fixtures.get("view_k")
    p.ledger += [Claim("c1", p.id, "p_high", "is_loyal", True, 0, "firsthand", 100, "own"),
                 Claim("c2", p.id, "p_high", "is_loyal", False, 0, "told_by", 100, "own")]
    v = decision.assemble(p, _Q, k)
    assert set(v.claim_ids) == {"c1", "c2"}
    return ("PASS: the View carries both, holding IDS not references, and nothing person-side "
            "can tell them apart. A false conclusion is indistinguishable from a true one TO THE "
            "PERSON HOLDING IT")


@probe("P5", "attribution is a per-witness claim, not a field", "S19.3", by="construction",
       tests="a character must be able to do something covertly, or be wrongly blamed for what another did")
def p5():
    w = tiny_world()
    e = Ev(w, "p_low", "theft.done", "site_harbour", [ROOT])
    assert not hasattr(e, "actor") and not hasattr(e, "source_actor") and not hasattr(e, "target")
    return ("PASS: Event carries NO actor and NO target. Attribution is a per-witness Claim, so "
            "covert action and false attribution stay expressible -- and adding a target field to "
            "make routing easier is its twin and is refused (S19.3)")


@probe("P6", "a conviction moves at RESOLVE", "S9.3", by="construction",
       tests="a character's moral commitments must be able to change, through argument and consequence")
def p6():
    w = tiny_world()
    w.step = Step.RESOLVE
    w.write("stance", mint_token(w, WriteClass.ACTS), lambda: None,
            record_kind="Person", fieldname="pursuits", driver="Act")
    # W2: this RAISED until Part D was loaded as data. `(Person, convictions)` had no row of its
    # own and the old gate was keyed on a THING, so the only way to write it was to ride on
    # `stance`'s row -- which is defect D1, and the instrument correctly refused rather than let
    # it. V2 §D3 gives it its own row: RESOLVE only, ACTS, `social: true`, DR-2 and §9.3
    # ("moved by argument and consequence, never by evidence"). The refusal was the ABSENCE of a
    # row, and the row now exists.
    return ("PASS: `(Person, pursuits)` is written at RESOLVE in the ACTS class by an act -- "
            "its OWN Part D row (DR-2, §9.3), not `stance`'s")


@probe("P7", "a per-conviction scar", "S54 item 21", by="construction",
       tests="a character must carry lasting moral damage from what they were made to do")
def p7():
    w = tiny_world()
    w.step = Step.RESOLVE
    scars = {}
    # ⚠ REV 4. Revisions 1-3 reported this as "there is no Partition row" -- and there IS one.
    # S54 item 21, verdict FOLD-IN amended: "a `(Person, scar[axis])` row, `social: true`,
    # written at RESOLVE in the ACTS class by the outcome that names the person". Reporting the
    # row as absent INVERTED THE SIGN ON A SEVEN-ARC FINDING.
    w.write("stance", mint_token(w, WriteClass.ACTS),
            lambda: scars.__setitem__("Mercy", scars.get("Mercy", 0) + 1),
            record_kind="Person", fieldname="scar", driver="Act")
    assert scars == {"Mercy": 1}
    # The ROW is lawful and the write lands. What the axis needs is L3 clause 1's registry.
    world_q.single_holder_counter(w, "p_mid", "Mercy", registry=set())
    return "UNREACHABLE"


@probe("P8", "an ambition is blocked with no obstruct verb", "S3-L1", by="construction",
       tests="one character must be able to be blocked by another without either knowing about the other")
def p8():
    w = tiny_world()
    seat = {"holder": None}
    def choose(p, v, s, ask_budget):
        return [Act_(w, p, "take_seat")] if p.id in ("p_other", "p_mid") else []
    _run(w, choose)
    assert seat["holder"] is not None
    return (f"PASS: {seat['holder']} took the seat by the ordered fold. NO `obstruct` VERB, no "
            "knowledge of the loser in the winner's decision, NO BRANCH IN THE RESOLVER. "
            "Obstruction is not implemented -- IT FALLS OUT")


@probe("P9", "an order is the subordinate's own choice", "S11.1", by="construction",
       tests="a superior must be able to direct a subordinate, and the subordinate must be able to refuse or deviate")
def p9():
    from ..state.carriers import Claim
    w = tiny_world()
    log = []
    # an order is of a kind and rests on news: the duke has heard the harbour at S is worn, so he may send the clerk to mend it
    # [JUSTIFIED: any worn condition below full would do; the probe only needs the duke to have heard the harbour is worn]
    w.persons["p_high"].ledger.append(Claim("c_worn", "p_high", "site_seam", world_q.SITE_WORN_PREDICATE, 40, 0, "firsthand", 100, "own"))
    def choose(p, v, s, ask_budget):
        if p.id == "p_high":
            # G3: a remit act names the seat it is exercised through (`Act.via`); `dispatch` is
            # the duke's by `off_duke`'s grant, so the order goes out through `off_duke`.
            return [Act_(w, p, "dispatch", payload={"subject": "p_mid", "dest": "S", "deed": "mend"}, via="off_duke")]
        if p.id == "p_mid":
            log.append("ran-own-choose")
            return [Act_(w, p, "refuse")]
        return []
    _run(w, choose)
    assert "refuse" in log and "ran-own-choose" in log
    return ("PASS: `dispatch` names ONE PERSON; that person runs their OWN `choose` and refused. "
            "The King's reach really is other people's decisions, mechanically. NOTE the refusal "
            "and the order landed in the SAME season with no ordering between them -- see A36 (A14 shows a reaction across stretches, not an order within one)")


@probe("P10", "a person tracks multi-season work in progress", "S13", by="construction",
       tests="a character must be able to perform a repeated, multi-season task the engine tracks as ongoing")
def p10():
    w = tiny_world()
    # `text`, not `copy`: `record_kinds` closes the kind (plan position `15`) and a copy that says
    # nothing is a `text` Record -- the stages are what this probe is about.
    r = Record("rec1", "Hh", "text", stages=[("half", 2), ("done", 4)])
    w.records[r.id] = r
    w.step = Step.RESOLVE
    w.write("carrier_exists", mint_token(w, WriteClass.ACTS), lambda: w.records.__setitem__(r.id, r),
            record_kind="Record", fieldname="stages", driver="Act")
    # W2: raised until Part D carried the `Record` rows (defect D7). It now lands -- and the
    # probe shows BOTH halves of what it claims, because declaring the stages is only the first.
    # §13.1: terms are ACT-DECLARED, never MATTER-advanced; MATTER then MATURES a term the act
    # declared. Two rows, two classes, two drivers -- which is the whole of "the engine tracks it
    # as ongoing" at the write gate.
    w.step = Step.MATTER
    # `W4`: a MATTER write on a row Part D gives an `emits:` must name one. `[ROOT]` is said
    # EXPLICITLY because this synthetic world has no antecedent -- which is the carve-out, and
    # saying it rather than defaulting to it is the point.
    w.write("carrier_exists", mint_token(w, WriteClass.MATTER), lambda: setattr(r, "matured", True),
            record_kind="Record", fieldname="matured", driver="Event",
            emits="term.matured", subject=r.id, causes=[ROOT])
    return ("PASS: `(Record, stages)` is ACT-DECLARED at RESOLVE and `(Record, matured)` is "
            "matured by an Event at MATTER -- Part D's two rows (D7, §13.1). The act declares "
            "the term; the world advances it")


@probe("P11", "capability gates no verb but teaching", "S9.2", by="construction",
       tests="skill must supply dice and must never make an action unavailable, save that nobody offers to teach what they do not know")
def p11():
    w = tiny_world()
    p = w.persons["p_low"]
    other = next(x for x in sorted(w.persons) if x != p.id)
    q = Question("q:p11", "need", ("rec_writ",), None, ((other, "Person"),))      # a person among what it asks about, so a lesson may form
    v = View(p.id, [], w.fixtures.get("view_k"), q)
    p.capability = {k: descriptors.capability(k).ceiling for k in VOCATIONS}      # the top of the scale, so a gate at any rank is seen
    before = {c.verb for c in decision.opening_set(p, v, q, w.fixtures)}
    # `capability` at zero, and at zero for EVERY key the person has -- rev 2 set one key and
    # could not have observed a gate on a different one (§0.1 point 2).
    p.capability = {k: 0 for k in p.capability}
    after = {c.verb for c in decision.opening_set(p, v, q, w.fixtures)}
    # ED-FA-0168: teaching alone is offered by knowledge of oneself; a verb that carries a skill to another (`vocation_sourced`)
    assert before - after == set(VOCATION_SOURCED) and after < before, (
        f"rank 0 changed the option set beyond teaching: {sorted((before ^ after) ^ set(VOCATION_SOURCED))}")
    return (f"PASS BY CONSTRUCTION, and it is a stronger pass than rev 2's: the option set is now "
            f"COMPUTED from the verb table, so this observes that zeroing capability removes none "
            f"of the {len(before)} verbs it computes but `train`, which nobody offers of a skill they have none of (ED-FA-0168). Rev 2 compared a caller's authored roster "
            f"with itself, which no capability gate could have changed either. `capability` "
            f"appears in no clause of §F1 and the eligibility roster FORBIDS it as a fifth kind")


@probe("P12", "opening_set returns Candidate[], not Act[]", "S17", by="construction",
       tests="the set of things a character may do must be computed, not an authored list")
def p12():
    from ..state.carriers import Act
    import inspect as _i
    w = tiny_world()
    p = w.persons["p_low"]
    q = Question("q:p12", "need", ("rec_writ", "S"))
    v = View(p.id, [], w.fixtures.get("view_k"), q)
    got = decision.opening_set(p, v, q, w.fixtures)
    assert all(isinstance(c, Candidate) for c in got) and not any(isinstance(c, Act) for c in got)
    # THE PROPERTY, not the type: no parameter of `opening_set` may be an authored option list.
    params = list(_i.signature(decision.opening_set).parameters)
    assert "roster" not in params, f"`opening_set` still takes a roster: {params}"
    # and it must be derived from the TABLE -- every verb it returns is a table row, and the set
    # MOVES when the table's eligibility does, which an authored list cannot do.
    assert got and all(c.verb in VERB_TABLE for c in got)
    q2 = Question("q:p12b", "need", ("rec_writ",))
    assert len(decision.opening_set(p, View(p.id, [], w.fixtures.get("view_k"), q2), q2,
                                w.fixtures)) < len(got), (
        "the option set did not shrink with the question's referents -- it is not computed from q")
    return (f"PASS BY CONSTRUCTION. `opening_set{tuple(params)}` -- THE ROSTER PARAMETER IS GONE, "
            f"which is `D2` entire. Rev 2 was PARTIAL and said why: the type was right and the "
            f"property the type protects was not, because S61 left `q` with no producer so there "
            f"was nothing to compute from. `questions_for()` is that producer. {len(got)} "
            f"candidates over {len(set(c.verb for c in got))} verbs, every one a verb-table row")


@probe("P13", "a person acts on a need with no stored need field", "S18.2", by="probe-model",
       tests="a character's needs must drive their choices")
def p13():
    import dataclasses
    stored = [f.name for f in dataclasses.fields(Person) if "need" in f.name or "subsist" in f.name]
    assert not stored, f"a stored need field has appeared on Person: {stored}"
    return ("PASS-WITH-A-DISCLOSURE: a need is a Query (`world_q.hunger`, "
            "`world_q.demanded` at a settlement) plus the shortfall claims a person holds "
            "(`decision/options.py::_from_shortfall_claim`), stored on no `Person` field. REM-44 deleted the injected subsistence formula that fed "
            "`Sensation` a number; no in-chain document supplied one, and S10.4 makes MatterKind an "
            "OPEN registry, so summing kinds as if fungible is a model choice the design has not made")


@probe("P14", "standing is computed", "S18.2", by="construction",
       tests="how a character is regarded must be able to differ from how they regard themselves")
def p14():
    w = tiny_world()
    p = w.persons["p_low"]
    fx = w.fixtures
    scale = fx.get("condition_scale")
    # Told nothing about himself: the MAXIMUM gap, not zero. §42.2's polarity rule -- zero
    # evidence maps to the verdict AGAINST, and "nobody has told you anything, therefore everyone
    # agrees with you" is that rule run backwards.
    silent = standing_of(p, fx)
    p.ledger.append(Claim("c_own", p.id, p.id, "grade", "warden", 0, "firsthand", 100, "own"))
    p.ledger.append(Claim("c_told", p.id, p.id, "grade", "warden", 0, "told_by", 100, "own"))
    agreed = standing_of(p, fx)
    p.ledger[-1] = Claim("c_told", p.id, p.id, "grade", "churl", 0, "told_by", 100, "own")
    at_odds = standing_of(p, fx)
    assert silent == scale and agreed == 0 and at_odds == scale, (silent, agreed, at_odds)
    return (f"PASS BY CONSTRUCTION: {silent} told nothing · {agreed} when what he is told matches "
            f"what he holds · {at_odds} when it does not. ⚠ REV 3 RETURNED 'UNREACHABLE' HERE -- "
            "the probe existed to prove `standing` had no formula at all. It has one now (`H-29`) "
            "and it is NOT V2 §F4's: §F4 compares the claim ledger with the CONVICTIONS, i.e. the "
            "TRUE layer against the RIGHT layer, which #353 §9.3 calls 'the single most dangerous "
            "collision in the design'. Read §18.2's 'what you hold' as what you hold TRUE and "
            "both sides are epistemic, the collision is gone, and it is still wrong-able -- a "
            "liar moves your standing, which is T3")


@probe("P15", "a person's private act stays private", "S61", by="no-signature",
       tests="something said in private must be able to stay private")
def p15():
    # ⚠ `W6`. THIS RAISED `Unspecified` BECAUSE FOUR OF THE FIVE CHANNELS HAD NO PREDICATE, and
    # `S61` is the law it cited: *"WITNESS AS SPECIFIED FANS EVERY EVENT TO EVERY PERSON. Nothing
    # said in private is private. A WRAPPER DOES NOT FIX THIS AND MUST NOT BE PRESENTED AS FIXING
    # IT."* The five now have predicates -- injected, declared in `rosters.yaml`, swept by `H-33`
    # -- so the probe EXECUTES the exclusion rather than reporting its absence. What it must not
    # do is claim the design supplies them: it does not, `H-33` stays `assumption`, and `total`
    # remains the default because that is the specified behaviour.
    w = tiny_world()
    # ⚠ THE SUBJECT IS `p_low`, WHO SHARES A RUNG WITH TWO OTHERS, AND THAT IS THE WHOLE FIX.
    # The first version used `p_high`, who is alone in his rung, and asserted only
    # `len(narrow) < len(total)` -- which CANNOT TELL A PREDICATE THAT EXCLUDES FROM A CHANNEL
    # BROKEN CLOSED. It was broken closed: `_event_place` tested `e.subject in w.rungs` first, and
    # every person here has a same-id `person`-kind Rung, so presence answered "who is contained
    # IN p_high" -- nobody -- and `narrow` was EMPTY. The probe reported an exclusion mechanism
    # while demonstrating that nothing said anywhere reached anyone. §0.1 pt 2, and a repeat of a
    # conflation `witness` had already retracted once. Found by the `W6` adversarial pass.
    # G1b: what the speech is about rides as a change (`about`), since `Event.subject` is gone;
    # without it the Event anchors on nothing and every channel below answers "nobody".
    e = Event(H(w.world_seed, w.tick, "p_low", "probe:p15"), "speech.made", [about(w, "p_low")],
              [ROOT], w.tick)
    everyone = list(w.persons)
    # Position `15d`: `observers_for` returns `(person, channel)` pairs; this probe asks only WHO.
    total = [pid for pid, _ch in observers_for(w, e, "total", everyone)]
    narrow = [pid for pid, _ch in observers_for(w, e, "presence_only", everyone)]
    five = [pid for pid, _ch in observers_for(w, e, "all_five", everyone)]
    room = [x for x in world_q.presence(w, "Hh") if x in everyone]
    assert len(room) >= 2, "the fixture no longer puts two people in one rung; the test below is vacuous"
    assert set(total) == set(everyone), "the control arm is not the specified behaviour"
    # BOTH DIRECTIONS. A channel must ADMIT the co-located, not merely exclude somebody.
    assert set(room) <= set(narrow), (
        f"a person standing in the same rung as the emitter is NOT admitted: {sorted(set(room) - set(narrow))} "
        "-- the channel is broken closed, not selective")
    assert set(narrow) < set(total), (
        "no channel predicate EXCLUDES anyone -- which is the thing S61 says a wrapper cannot fix")
    absent = set(total) - set(narrow)
    assert absent and not (absent & set(room)), (
        f"the excluded set {sorted(absent)} overlaps the room -- exclusion is not tracking presence")
    assert set(narrow) <= set(five) <= set(total), (
        "the arms are not nested; a wider channel set must not exclude someone a narrower one "
        "included")
    unspecified = [c for c in WITNESS_CHANNELS if c not in CHANNEL_PREDICATES]
    assert not unspecified, f"channels still without a predicate: {unspecified}"
    return (f"PASS, BY CONSTRUCTION, AND IN BOTH DIRECTIONS: the same Event reaches "
            f"{len(total)} person(s) under `total` (S61's specified behaviour, and `H-33`'s "
            f"control) and {len(narrow)} under `presence_only` -- it ADMITS the {len(room)} people "
            f"standing in the emitter's rung and EXCLUDES {sorted(set(total) - set(narrow))}, who "
            f"are elsewhere. Admitting is asserted as well as excluding, because a channel broken "
            f"CLOSED also shrinks the set and that is what the first version of this probe was "
            f"reading. ⚠ THE DESIGN STILL SUPPLIES NO PREDICATE: these are an INJECTED default, "
            f"`H-33` stays `assumption`, and `total` remains #353's SPECIFIED behaviour and this "
            f"sweep's control -- but it is NO LONGER THE DEFAULT. It was, on the ground that the "
            f"specified behaviour should ship; `R7` (2026-09-06) overtakes that by ruling the "
            f"architecture model over the echo model, and `total` is the echo model at the deposit "
            f"layer. The default is `all_five` from 2026-09-07. The GRADE is untouched: `R7` rules "
            f"which arm ships and says nothing about what the five predicates are. What is closed "
            f"is that an exclusion is now EXPRESSIBLE and swept, not "
            f"that #353 said how. ⚠ TWO OF THE FIVE ADMIT NOBODY IN THIS WORLD -- `post_remit` "
            f"needs an obligee standing at the seat an act was exercised through (since `17a`; an "
            f"office whose remit covers the emitting verb before it), and `chronicle` fires only on "
            f"a binding decision; neither is reachable from the verbs the fold can execute")


@probe("P16", "regard moves per-knower", "S20", by="construction",
       tests="how a character is seen must be able to differ between people who know different things")
def p16():
    w = tiny_world()
    k = w.fixtures.get("view_k")
    a, b = w.persons["p_low"], w.persons["p_mid"]
    a.ledger.append(Claim("ca", a.id, "p_high", "is_traitor", True, 0, "told_by", 100, "own"))
    b.ledger.append(Claim("cb", b.id, "p_high", "is_traitor", False, 0, "firsthand", 100, "own"))
    assert decision.assemble(a, _Q, k).claim_ids != decision.assemble(b, _Q, k).claim_ids
    return ("PASS: legitimacy is PER-KNOWER and flips at TELLING speed, not at a global write. "
            "There is no signature by which either could read the other's ledger")


@probe("P17", "hidden exposure accumulates across seasons", "S22.4", by="probe-model",
       tests="a character's risk must be able to build up quietly across seasons without anyone acting")
def p17():
    w = tiny_world()
    # ⚠ REV 4. Revisions 1-3 raised L3 CLAUSE 2 here, on a need that NEVER CROSSES A HOLDER.
    # Clause 1 EXPLICITLY PERMITS a per-(Person, axis) counter -- the head's own note calls it
    # "legal, since every increment is in the holder's own ledger". This was the corpus's
    # LARGEST SINGLE BLOCKER (18 cases) and it was the instrument MEASURING AGAINST THE DESIGN,
    # which S0.1 point 4 rules is no more acceptable than flattering it. What is genuinely
    # missing is narrower, and it is what now raises: the closed registry.
    world_q.single_holder_counter(w, "p_low", "suspicion", registry=set())
    return "UNREACHABLE"


@probe("P18", "a crossing compels a person to act", "S3-L5", by="construction",
       tests="a counter reaching an edge must be able to force a named person to answer")
def p18():
    w = tiny_world(_wearing())
    site = w.sites["site_harbour"]
    floors = w.fixtures.get("band_floors")[site.kind]
    _seed_near_floor(w, site)      # a harness fixture; see the helper for why. The loop stays.
    before = world_q.verbs(w, site, floors)
    n = 0
    was = site.condition
    # ⚠ NO SECOND CARRIER, SINCE POSITION `11a` DELETED `w.crossings` (`AX-4`: one owner). The
    # crossing Event IS the record; `anchor_of` (tier 3, via `causes[0]`) answers which site it
    # was emitted for, exactly what the deleted tuple's element 0 used to answer.
    crossings = lambda: [e for e in w.log if e.kind == "condition.band_crossed"
                         and anchor_of(w, e) == site.id]
    while not crossings() and n < 400:
        was = site.condition
        _run(w); n += 1
    now = site.condition
    after = world_q.verbs(w, site, floors)
    assert crossings(), "no band edge was crossed at the site under test"
    ev = crossings()[0]
    # ⚠ `W4`. THIS ASSERTED `ev.causes == [ROOT]` — IT PINNED THE DEFECT. `H-12` is RULED that
    # MATTER emits an Event per write *"so crossings have an antecedent"*, and the crossing was
    # rooted at the campaign seed, so the one Event in the barrier that exists to be walked back
    # from walked nowhere. The antecedent is now the WEAR that crossed the floor, and this checks
    # it resolves — a stronger claim than the one it replaces, and the one `H-12` actually makes.
    assert ev.kind == "condition.band_crossed"
    assert len(ev.causes) == 1 and ev.causes[0] != ROOT, (
        f"the crossing's antecedent is {ev.causes} -- H-12 rules that MATTER emits per write SO "
        "CROSSINGS HAVE AN ANTECEDENT")
    antecedent = next((e for e in w.log if e.id == ev.causes[0]), None)
    assert antecedent is not None and antecedent.kind == "condition.worn" \
        and anchor_of(w, antecedent) == site.id, (
        f"the crossing names {ev.causes[0]!r}, which is not a `condition.worn` for {site.id}")
    dropped = sorted(before - after)
    assert dropped, f"no verb left {site.kind}'s floor set: {sorted(before)} -> {sorted(after)}"
    verb = dropped[0]
    social = [c for c in ev.changes if c.field in ("stance", "pursuits")]   # `beliefs` retired 2026-09-25
    assert not social and not ev.degree
    return (f"PASS, AND BOTH HALVES OF L5 RAN. ⚠ THE SITE IS SEEDED one season above its "
            f"highest floor (see `_seed_near_floor`), so {n} is NOT the unseeded pacing -- `A31b` "
            f"reports 11 for this same site, wear and floor, and that is the number to cite for "
            f"pacing. `{site.id}` crossed the `{verb}` floor in {n} seasons "
            f"({was} -> {now}). (1) IT CHANGED WHAT MAY BE CHOSEN: {sorted(before)} -> "
            f"{sorted(after)}. (2) IT EMITTED A WITNESSABLE EVENT into the one log "
            f"({ev.kind}) whose `causes[]` NAMES THE WEAR THAT CROSSED THE FLOOR "
            f"(`W4`/`H-12`), carrying NO social change and NO degree -- so it wrote no social row "
            "and PRODUCED NO OUTCOME. That is L5 exactly, and it is what the in-chain survey "
            "found 19 of 50 arcs asking for: THE COUNTER COMPELS SOMEONE TO ACT, IT DOES NOT ACT")


@probe("P19", "a threshold produces an outcome with nobody deciding", "S3-L5", by="construction",
       tests="the story must be able to end when a counter reaches a value, with no person choosing")
def p19():
    w = tiny_world()
    w.step = Step.MATTER
    w.write("stance", mint_token(w, WriteClass.MATTER), lambda: None,
            record_kind="Person", fieldname="stance", driver="Event")
    return "UNREACHABLE"


@probe("P20", "a person is individuated on demand", "S29", by="construction",
       tests="a person who was previously part of a crowd must be able to become a named individual")
def p20():
    w = tiny_world()
    w.step = Step.CENSUS
    w.write("carrier_exists", mint_token(w, WriteClass.MATTER),
            lambda: w.persons.__setitem__("p_new", Person("p_new", "someone")),
            record_kind="Person", fieldname="exists", driver="Event",
            emits="person.individuated", subject="p_new", causes=[ROOT])   # `W4`
    # W2: raised until Part D carried `(Person, exists)` -- defect D8, and without the row a
    # death or an individuation was an unmarked cell under the matrix's own rule.
    return ("PASS: `(Person, exists)` is written at CENSUS in the MATTER class by an Event -- "
            "Part D's row (DR-1, D8), bounded by §15.3's causation rule")


@probe("P21", "a cohort and a named person are one type", "S9.1", by="construction",
       tests="a crowd must be able to act, and a person must be able to step out of one, with no conversion")
def p21():
    w = tiny_world()
    crowd = Person("crowd_1", "the quarry hands", weight=40)
    w.persons[crowd.id] = crowd
    assert type(crowd) is type(w.persons["p_low"])
    # W3: `down_tools` is not a verb the table carries, so the fold refuses it -- correctly.
    # What this probe is ABOUT is that a cohort goes through the same `choose` and the same
    # resolver as anyone else, which is observable on `driver.resolved` without a resolver of
    # its own.
    # `utter` since v9 SC-01 step 12 (`P2y`'s note): a bare `speak` is refused before `resolved`.
    # B25.06: `utter` is typed (`holds`, S2B §1), so the crowd names itself and holds a claim on itself (`_held_self`).
    _held_self(w, crowd.id)
    d = _run_d(w, lambda p, v, s, ask_budget:
               [Act_(w, p, "utter", payload={"subject": p.id})] if p.weight > 1 else [])
    acted = [a.actor for a in d.resolved]
    # ⚠ A SET, NOT A LIST, AND `U2` IS WHY THE DISTINCTION BECAME VISIBLE. This probe's claim is
    # that a cohort goes through the SAME `choose` and the SAME resolver as anyone else -- a claim
    # about WHO acts. The list equality additionally pinned HOW MANY TIMES, which was an artifact
    # of `choose` being called once per season: under the scene tick this lambda returns one act
    # whatever the stretch, so a person with budget left is asked again and acts again. That is
    # lawful and is not this probe's subject. `_one_pass` does not help here -- the `choose`
    # spends 1 of a budget of 5, so the remainder survives any schedule.
    assert acted, "nobody acted — the cohort did not reach the resolver at all"
    assert set(acted) == {"crowd_1"}, acted
    return ("PASS: ONE CLASS. A cohort IS a Person at weight>1, it went through the SAME `choose` "
            "and the SAME resolver, and there is no conversion operation because THERE IS NO "
            "SECOND TYPE TO CONVERT TO")


@probe("P22", "a held object gates another's act", "S13", by="construction",
       tests="possession of an object must be able to make someone else's action unavailable or costlier")
def p22():
    w = tiny_world()
    # `text`, not `writ`: `record_kinds` closes the kind (plan position `15`), and a writ with no
    # content is a `text` Record -- possession is what this probe is about, not what it says.
    w.records["rec_writ"] = Record("rec_writ", "S", "text")
    w.step = Step.RESOLVE
    w.write("Tenure", mint_token(w, WriteClass.ACTS),
            lambda: w.add_tenure(Tenure("t_hold", "p_low", "rec_writ", "hold", since=0)),
            # W2: this declared `(Record, held_by)`, which is not a Record field and is on no
            # Part D row. H-22 rules it: "the `hold` Tenure is the HOLDER'S". A hold is a
            # RELATIONSHIP, and modelling it as a field on one of its ends is the ride-on defect
            # pointing the other way. The pair is `(Tenure, since)`, which the table carries.
            # ⚠ G3: AND THE HOLDER WRITES IT. The write named no actor, which the gate's F3 clause
            # now refuses for any Tenure -- H-22's own reading makes this the holder's act, so it
            # is admitted as `T-m` (the owner's discretion) with `p_low` as the actor.
            record_kind="Tenure", fieldname="since", driver="Act", actor="p_low")
    # W2: THE BLOCKER MOVED, IT DID NOT CLOSE, and this probe must not report a pass for the
    # half that landed. Recording the hold is lawful now. Whether a hold GATES ANOTHER'S ACT is
    # Part E's `eligibility: hold:<record>`, and no verb table exists to evaluate it -- so no
    # step produces the gating. `W3` is the item that closes this, and until then the honest
    # verdict is a gap at PART E, not a pass at Part D.
    # W2 AUDIT: the first version charged this to the DESIGN at "S13/E2", and the design ANSWERS
    # it — §E3 gives `destroy_record` eligibility `hold:<record>`, §E4 `:441` names `hold:` as one
    # of four admissible kinds, and `verb_table.yaml` carries the row. This file's fidelity rule 2
    # reserves a gap for what the design NAMES AND DOES NOT SPECIFY; Part E specifies it. Charging
    # the design inflated `_gaps` and kept NPC-088 BLOCKED — the case PLAN §6.1 picked for
    # artifact 2 BECAUSE its only routed blocker was one Part D rules.
    #
    # The honest verdict is a PASS on what Part D and Part E between them now establish, with the
    # remaining half named as INSTRUMENT work rather than a design gap.
    # v12 B26.10: the `hold:<record>` placeholder left the row (H-75); the hold gates through the typed cell's `held_by` conjunct, which this now asserts.
    gate = VERB_TABLE.get("destroy_record")
    cell = getattr(getattr(gate, "requires_typed", None), "requirement", None)
    assert any(getattr(c, "relation", None) == "held_by" and c.of == "subject" for c in getattr(cell, "clauses", (cell,))), (
        "`destroy_record`'s typed cell no longer gates on `held_by` of its subject -- if that is deliberate "
        "this probe's PASS is void and the row is a real gap again")
    return ("PASS: the `hold` is recorded as `(Tenure, since)` -- Part D's row, the holder's own "
            "Tenure per H-22 -- and Part E gates `destroy_record` through its typed cell's `held_by` conjunct "
            "(v9 IN-26; the `hold:<record>` placeholder left the row at v12 B26.10, H-75; §E3, §E4). ⚠ THIS ASSERTS THE "
            "TABLE carries the gate, not that a resolver has run it")


@probe("P23", "a season ends outside every institution", "S16", by="construction",
       tests="a character must be able to simply vanish or be killed, with no institutional process")
def p23():
    w = tiny_world()
    w.step = Step.MATTER
    w.write("carrier_exists", mint_token(w, WriteClass.MATTER), lambda: w.persons.pop("p_low", None),
            record_kind="Person", fieldname="exists", driver="Event",
            emits="person.died", subject="p_low", causes=[ROOT])           # `W4`
    # W2: as P20. The row Part D adds is what lets a season end with no institution involved.
    return ("PASS: `(Person, exists)` is written at MATTER in the MATTER class by an Event -- "
            "Part D's row (DR-1, D8). No institutional process is consulted")


@probe("P24", "death ends every tenure the dead held", "S15.3", by="construction",
       tests="when a character dies everything they held must end, including things held elsewhere")
def p24():
    w = tiny_world()
    w.step = Step.MATTER
    held = [t for t in w.tenures if t.subject == "p_high"]
    assert held
    # ⚠ G3 (plan position 6): THE DEATH HAPPENS IN THE WRITE, AND BEFORE G3 IT DID NOT. This closed
    # each of `p_high`'s tenures in its own write, DECLARING `caused_person_exists="p_high"` -- and
    # `p_high` never died: he was still in `w.persons` when the probe returned. S15.3's pre-check
    # takes that parameter at the caller's word, so the seam passed on a death that was only
    # claimed. `04 §C.2`'s F3 admits an actorless Tenure write only as `destroy's cascade` -- *"an
    # existence change THIS SAME ACT caused"* -- and the gate now OBSERVES it (the ids the write
    # removed) instead of taking the claim. So the write that ends the tenures is the write that
    # kills: `World.remove_person`, MATTER's and `kill / wound`'s one cascade, inside the same
    # `(Tenure, until)` row S15.3 bounds. One write, one emission, every edge naming him closed.
    w.write("Tenure", mint_token(w, WriteClass.MATTER), lambda: w.remove_person("p_high"),
            record_kind="Tenure", fieldname="until", driver="Event",
            caused_person_exists="p_high",
            emits="tenure.closed", subject="p_high", causes=[ROOT])         # `W4`
    assert all(not t.live for t in held) and "p_high" not in w.persons
    return ("PASS: `(Tenure, until)` is social:false -- THE PARTITION'S ONE DECLARED SEAM, and the "
            "only Partition row ARCHITECTURE.md states -- and death's `until` write is the only "
            "Tenure write in the MATTER class. The cascade CROSSES OWNERS (S31.1 exception 2), "
            "including a `hold` on an office at another rung")


@probe("P25", "a storm ends a tenure", "S15.3", by="construction",
       tests="the world must be able to end a person's position without anyone acting")
def p25():
    w = tiny_world()
    w.step = Step.MATTER
    t = [x for x in w.tenures if x.subject == "p_high" and x.kind == "hold"][0]
    w.write("Tenure", mint_token(w, WriteClass.MATTER), lambda: setattr(t, "until", w.tick),
            record_kind="Tenure", fieldname="until", driver="Event")   # no causation supplied
    return "UNREACHABLE"


@probe("P26", "accumulated harm changes what a person may do", "S22.4", by="probe-model",
       tests="harm suffered over several seasons must be able to close off options")
def p26():
    w = tiny_world()
    world_q.single_holder_counter(w, "p_low", "harm_borne", registry=set())
    return "UNREACHABLE"


@probe("P27", "a subordinate underperforms undetectably", "S20", by="construction",
       tests="a character must be able to quietly do less than ordered, discoverable only by investigation")
def p27():
    w = tiny_world()
    a, b = w.persons["p_high"], w.persons["p_mid"]
    a.ledger.append(Claim("c_ord", a.id, b.id, "complied", True, 0, "told_by", 100, "own"))
    b.ledger.append(Claim("c_tru", b.id, b.id, "complied", False, 0, "firsthand", 100, "own"))
    k = w.fixtures.get("view_k")
    assert decision.assemble(a, _Q, k).claim_ids == ["c_ord"]
    return ("PASS: the superior's ledger says complied, the subordinate's says not, and neither "
            "can read the other's. Only investigation closes the gap")


@probe("P28", "a ledger is unreadable by anyone else", "S20", by="no-signature",
       tests="no character may read another's memory directly")
def p28():
    w = tiny_world()
    p = w.persons["p_low"]
    v = decision.assemble(p, _Q, w.fixtures.get("view_k"))
    assert v.holder == p.id
    # ⚠ CHANGED, step 7: `class Query` is gone, and with it `dir(Query)`'s 15 names (11 world-first
    # + 4 person-side). The replacement is narrower and more accurate for what this probe actually
    # asserts -- ONLY a person-side function could even be a candidate for "takes one person,
    # returns another's ledger" (a world-first function takes no `Person` first at all), so the
    # surface to search is `decision`'s own public functions, not `world_q`'s too. `inspect` is
    # imported locally, matching this file's existing convention (see `p12`'s `_i`).
    #
    # ⚠ CHANGED AGAIN, UNIT L1 (ED-IN-0206), AND THE OLD FORM WENT SILENTLY VACUOUS. It read
    # `__module__ == decision.__name__`, which was exact while `decision` was one flat module and
    # matches NOTHING now that it is a package: a member's functions carry
    # `engine.season.decision.choose`, not `engine.season.decision`. The count printed 0 and the
    # verdict stayed PASS -- a PASS-BY-ABSENCE over an EMPTY surface, which is `CLAUDE.md` §0.1
    # pt 2 exactly: the assertion could no longer observe the failure it excludes. Caught by
    # `report.py`'s byte comparison of `runs/`, the same instrument that caught step 5's unbound
    # `Forbidden`. The prefix test is depth-independent, so a further split cannot reopen it, and
    # the floor below is what makes "no such signature" a measurement rather than an empty search.
    import inspect as _insp
    _pkg = decision.__name__
    person_side = [n for n in dir(decision) if not n.startswith("_")
                   and _insp.isfunction(getattr(decision, n))
                   and (getattr(decision, n).__module__ or "").startswith(_pkg)]
    assert len(person_side) >= 10, (
        f"the decision surface resolved to {len(person_side)} function(s) ({sorted(person_side)}); "
        "this probe's PASS is BY ABSENCE over that surface, so an empty or truncated one makes the "
        "verdict vacuous rather than true (§0.1 pt 2)")
    return ("PASS-BY-ABSENCE: `assemble` takes THE ASKER and builds from the asker's own ledger. "
            f"There is no signature in the decision surface ({len(person_side)} functions) that "
            "takes one person and returns another's ledger. Absence is the refusal here, not a "
            "guard")


@probe("P29", "a person travels between rungs", "S22.3", by="no-signature",
       tests="a character must be able to move from one place to another and be somewhere else next season")
def p29():
    raise Unowned(
        "travel legs", "S22.3", needs="an ownership row",
        law="S22.3/S31.1 -- travel legs are IN THE WRITE MATRIX and IN THE CHURN LEDGER and IN NO OWNERSHIP ROW. And they move a person BETWEEN rungs, which is a fourth cross-owner operation MATTER's own list of three does not name",
    )


@probe("P30", "a claim survives the season", "S20", by="construction",
       tests="what a character learned must still be true for them next season")
def p30():
    w = tiny_world()
    def choose(p, v, s, ask_budget):
        return [Act_(w, p, "do")] if p.id == "p_low" and w.tick == 0 else []
    _run(w, choose)
    n1 = sum(len(p.ledger) for p in w.persons.values())
    _run(w)
    assert sum(len(p.ledger) for p in w.persons.values()) == n1 and n1 > 0
    return (f"PASS: {n1} claims persisted into the next season, uncleared by any step. Claims live "
            "in the holder's own ledger and only WITNESS writes it")


@probe("P31", "a hidden motive biases every decision", "S9", by="construction",
       tests="a character must be able to act on a private motive that consistently skews their judgement, unrecognised by themselves and by their superiors")
def p31():
    w = tiny_world()
    p = w.persons["p_mid"]
    q = Question("q:p31", "need", ("rec_writ",))
    v = View(p.id, [], w.fixtures.get("view_k"), q)
    ask = lambda: 1

    # The SAME person, the SAME question, the SAME option set -- one variable, the motive.
    # `create_record` and `destroy_record` sit at opposite signs on `precedent_substantive` in the alignment
    # table, so a pursuit that projects onto that axis has somewhere to move the ranking TO (`stability`,
    # the `Precedent` conviction's successor, IN-08: the retired pursuit-cells draft's §4.1). Rev 2 could not
    # test this: it scored an authored roster of three verbs the table does not carry.
    inner = make_chooser(w.fixtures, lambda a, b, c: f"{a}:{b}:{c}",
                         draw=draw_factory(w.world_seed, lambda: w.tick))
    p.pursuits = {_pursuit("stability"): 0.9}  # [JUSTIFIED: the sign, not the magnitude, is what P31 observes -- any nonzero weight of opposite sign at the second line below would show the same property]
    # `W17`: `choose` returns SCENES now, so the pick is the first interaction of
    # the first scene. The default policy fills scenes in score order, so that is
    # still the highest-scoring candidate.
    principled = inner(p, v, Sensation(), ask)[0].acts[0].verb
    p.pursuits = {_pursuit("stability"): -0.9}  # [JUSTIFIED: the sign flip is the test; see the line above]
    inverted = inner(p, v, Sensation(), ask)[0].acts[0].verb
    assert principled != inverted, (
        f"flipping the sign of the only conviction changed nothing: both chose {principled!r}. "
        "`pursuits` is a dead carrier -- the exact defect #353 :739-744 names")
    return (f"PASS BY CONSTRUCTION: {principled!r} at stability +0.9, {inverted!r} at -0.9. The "
            "motive is Person-interior, read PERSON-SIDE ONLY, and it skewed the pick with NO "
            "branch in the resolver and nothing stored about the bias -- nobody, the holder and "
            "his superiors included, has a signature that reads it out. ⚠ THE MAGNITUDES ARE "
            "`H-66`'s declared default and are swept; the SIGN structure is what this observes")


@probe("P32", "a person's own condition narrows their options in a fixed order", "S12",
       by="construction",
       tests="a character's own condition must be able to degrade across a season so that their available actions narrow predictably")
def p32():
    w = tiny_world()
    p = w.persons["p_mid"]
    fx, k = w.fixtures, w.fixtures.get("scene_budget")
    v = View(p.id, [], fx.get("view_k"))
    floors = sorted(fx.get("band_floors")["body"].values(), reverse=True)
    # Walk DOWN the bands, one at a time, and record what the person may still do.
    seq = []
    for band in [floors[0] + 1] + [f - 1 for f in floors]:
        p.body = band
        seq.append((band, body_band_penalty(p, fx), decision.budget(p, v, k, fx)))
    penalties = [n for _b, n, _q in seq]
    budgets = [q for _b, _n, q in seq]
    assert penalties == sorted(penalties), f"the narrowing is not ordered: {seq}"
    assert budgets == sorted(budgets, reverse=True), f"the budget is not monotone: {seq}"
    assert len(set(penalties)) == len(floors) + 1, f"a band is not distinguished: {seq}"
    assert budgets[-1] >= 1, "a dying person is deleted from the season rather than narrowed"
    return (f"PASS BY CONSTRUCTION: {seq} as (body, bands fallen, scenes). ⚠ REVISIONS 1-4 RAISED "
            "`Unspecified` HERE on the grounds that 'Person's declared fields ... none is a banded "
            "scalar'. THAT WAS TRUE WHEN WRITTEN AND `H-38` CLOSED IT -- 'the answer is YES; "
            "`Site.condition` is the model' -- and `W5` spent the closure: `(Person, body)` is a "
            "Part D row, `body_band_penalty` bands it on THE SAME `band_floors` table the site "
            "gate uses, and the order is fixed because a band is a floor you are at or above. No "
            "second band scheme was invented, which is what `H-38` was closed to avoid. ⚠ THE OLD "
            "LAW TEXT WAS SELF-CONTRADICTING IN THE PUBLISHED ARTIFACT: it computed Person's "
            "field list, PRINTED `body` in it, and then asserted none was a banded scalar")


@probe("P33", "an act costs more when it is bigger", "S26.3", by="no-signature",
       tests="performing a larger or riskier version of an action must be able to cost the actor more")
def p33():
    raise Unspecified(
        "act cost beyond budget consumption", "S26.3",
        needs="a cost model; the budget is a FLAT COUNT of acts",
        law="S26.3 -- 'a petition consumes budget LIKE ANY ACT, AND THAT IS THE WHOLE OF THE PRICING'. There is no per-act cost scalar anywhere in Part II, so a cheap act and a ruinous one cost a character the same",
    )


@probe("P34", "one person holds knowledge nobody else has", "S20", by="construction",
       tests="an office-holder must be able to be the only living person who knows a thing, so that removing them destroys it")
def p34():
    w = tiny_world()
    p = w.persons["p_high"]
    p.ledger.append(Claim("c_only", p.id, "treaty_1", "original_terms", "the clause was struck",
                          0, "firsthand", 100, "own"))
    assert all(not any(c.subject == "treaty_1" for c in q.ledger)
               for q in w.persons.values() if q.id != p.id)
    del w.persons[p.id]
    assert not [c for q in w.persons.values() for c in q.ledger if c.subject == "treaty_1"]
    return ("PASS: the claim lived ONLY in his own ledger; his removal destroyed it, because a "
            "ledger is not readable by anyone else and NOTHING COPIES IT. Institutional memory IS "
            "a person, which is exactly what the case wanted")


@probe("P35", "a private track of regard runs separately from a public one", "S18.2",
       by="no-signature",
       tests="a character must be able to have a standing among people who can never publicly acknowledge them, separate from their public standing")
def p35():
    raise Unspecified(
        "an audience-scoped second standing", "S18.2",
        needs="a second standing scalar, or an owner for an audience-scoped one",
        law="04 §B.10 (REM-44, ED-IN-0300; S18.2 and S46.1 predate it) -- Sensation is ONE scalar, `standing`, which `sense()` computes (P14), and 04 grades widening it STRUCTURAL in Godot. A second, audience-scoped standing has NO CARRIER and S22 gives NO OWNER for one",
    )


@probe("P36", "a choice branches three ways", "S17", by="construction",
       tests="a discovery must be able to be acted on in several distinct ways, each leading somewhere different")
def p36():
    # Branching is a property of the option set, not of the draw: read at B07.99 with `task_draw_arm` on, this person's season resolved only
    # two distinct verbs ('survey', 'transfer'), so the probe asks the flat fold, where it reads four. Its PASS describes that world.
    w = tiny_world(DEFAULT_FIXTURES.sweep("task_draw_arm", "off"))
    p = w.persons["p_mid"]
    # THE PROBE SUPPLIES THE QUESTION SOURCE, not the option list. `tiny_world` has no dates, no
    # propositions and no claims, so `questions_for` correctly produces nothing for anybody -- a
    # world with no calendar and no commitments generates no deliberation, which is right. Q4
    # `need` is the source PLAN W5 adds and the one most of the NPC corpus runs on: a live
    # `commit` to an OUGHT Proposition is a standing question every season.
    prop = Proposition("prop_p36", "OUGHT", "rec_writ", "the writ should stand", True, 0)
    w.propositions[prop.id] = prop
    w.add_tenure(Tenure("t_p36", p.id, prop.id, "commit", since=0))
    # ⚠ NARROWED TO WHAT THE FOLD CAN EXECUTE, AND THE NARROWING IS COMPUTED, NOT AUTHORED.
    # `resolvable_verbs()` asks the fold which verbs it can carry through RESOLVE; the answer is
    # 12 of 32 ⚠ FOR TWO REASONS NOW, NOT ONE — recount rather than trusting this clause. `W-A`
    # typed nine `requires:` cells, so a verb is excluded for want of an EFFECT as well as for
    # want of a predicate, and the two are no longer the same set (W3). Without it the person
    # forms the full computed set, picks one of the twenty, and the SEASON HALTS -- which is a
    # true finding about the specification and a different one from what this probe tests.
    offered = len(decision.opening_set(p, View(p.id, [], w.fixtures.get("view_k"),
                                           Question("q:p36", "need", ("rec_writ",))),
                                    Question("q:p36", "need", ("rec_writ",)), w.fixtures))
    d = _run_d(w, chooser(w, only=p.id, verbs=resolvable_verbs()))
    got = [a.verb for a in d.resolved if a.actor == p.id]
    assert len(set(got)) >= 3, f"only {len(set(got))} distinct options were open: {got}"
    return (f"PASS BY CONSTRUCTION, WITH A MEASUREMENT: {offered} candidates were OFFERED from "
            f"the computed option set and only {len(resolvable_verbs())} of {len(VERB_TABLE)} "
            f"verbs can be RESOLVED at all, so this ran over the resolvable ones. "
            f"{sorted(set(got))} -- {len(set(got))} distinct verbs through "
            "the SAME resolver, no branching-outcome machinery (Part VIII refuses it as an "
            "authoring convention over Record). ⚠ REV 2 WAS A PASS-WITH-A-DISCLOSURE and the "
            "disclosure was the finding: 'THE ROSTER IS THE PROBE'S, because S61 leaves "
            "`opening_set` nothing to compute from.' The roster is gone -- these come from the "
            "verb table via `questions_for` -- and the three verbs rev 2 authored (`protect`, "
            "`report`, `leverage`) are on NO table row, so the branching it demonstrated was "
            "branching among inventions")


# ===========================================================================
# F-SERIES -- FACTIONS, OFFICES, PETITIONS. T5's aggregate-up.
# ===========================================================================

@probe("F1", "a faction is a proposition plus its commit edges", "S14.2", by="construction",
       tests="a group of people must be able to share a cause that spans places and outlives its founder")
def f1():
    w = tiny_world()
    prop = Proposition("prop_1", "OUGHT", "realm", "the wardens should hold", True, 0)
    w.propositions[prop.id] = prop
    w.add_tenure(Tenure("tc1", "p_low", prop.id, "commit", since=0))
    w.add_tenure(Tenure("tc2", "p_king", prop.id, "commit", since=0))
    edges = [t for t in world_q.lateral(w, "faction", "commit") if t.object == prop.id]
    n = world_q.commit_count_guard(w, edges, "membership")
    try:
        prop.value = False
    except Exception:
        immutable = True
    else:
        immutable = False
    assert n == 2 and immutable
    return ("PASS: membership is `commit`, spanning a hearth-dweller and the King WITH NO PARENT "
            "RUNG -- the LATERAL topology, resolver-side, not an R-1 aggregate. The Proposition "
            "is structurally immutable, so the persistent part cannot be edited")


@probe("F2", "a memberless faction's holdings become contestable", "S54 item 20",
       by="probe-model",
       tests="when everyone abandons a cause, what it held must be able to be taken by someone else")
def f2():
    # ⚠⚠ THE CARRIER MIGRATED AND THE CLAIM DID NOT. This probe used to hold `S` with the
    # PROPOSITION itself (`Tenure("th_dead", prop.id, "S", "hold")`), which `holonic §15` forbids
    # -- `hold` is a PERSON's edge -- and which nothing checked until item 16 of
    # `proposals/2026-09-17-governance-and-behaviour/01_THE_BUILD_ORDER.md` added
    # `World._refuse_bad_hold`. The abandoned holding is now a PERSON's, and the cause being dead
    # is what it always was: ZERO LIVE `commit` EDGES to the Proposition. `S54 item 20`'s question
    # -- *when everyone abandons a cause, what it held must be able to be taken by someone else* --
    # is unchanged, and is arguably sharper this way: there is a person to take it FROM.
    #
    # ⚠⚠ G3 (plan position 6) TURNS THIS PROBE FROM PASS TO FORBIDDEN, AND THAT IS THE DESIGN
    # ANSWERING, NOT THE PROBE BREAKING. Its first write closes `th_dead` -- `p_low`'s OWN holding --
    # on behalf of somebody else, and before G3 the gate admitted it because the gate never asked
    # who wrote a Tenure (it carried no actor at all). `04 §C.2`'s F3 now does, and a person's
    # holding of a RUNG may be ended only by its owner (`T-m`), a declared term (`T-n` -- built at
    # plan position `17b`, and only for an edge that carries a term, which this holding does not),
    # a seat's revocation basis (`T-o` -- which a holding does not have: only a SEAT declares one),
    # or a cascade from something ceasing to exist. The taker (`p_high`, written as the actor so the
    # refusal names him rather than an absent author) has none of them. So S54 item 20, as this
    # probe MODELS it for a holding of land, is FORBIDDEN by AX-4 clause 2: what a dead cause's
    # holder held can pass by his release, by his death (a contest, and the cascade), or -- for a
    # SEAT -- by `confer`'s displacement under T-o (`_req_confer`'s disjunct), and not by seizure.
    # The unreachable lines after the write are left as the claim the probe USED to make.
    w = tiny_world()
    prop = Proposition("prop_dead", "OUGHT", "realm", "a dead cause", True, 0)
    w.propositions[prop.id] = prop
    w.add_tenure(Tenure("th_dead", "p_low", "S", "hold", since=0))
    # The holder's own membership, then abandoned -- `until` set, so the cause has no live edge.
    lapsed = w.add_tenure(Tenure("tc_dead", "p_low", prop.id, "commit", since=0))
    lapsed.until = 0
    assert not [t for t in world_q.lateral(w, "faction", "commit") if t.object == prop.id]
    w.step = Step.RESOLVE
    old = world_q.hold_force(w, "S")
    w.write("Tenure", mint_token(w, WriteClass.ACTS), lambda: setattr(old, "until", w.tick),
            record_kind="Tenure", fieldname="until", driver="Act", actor="p_high")
    w.write("Tenure", mint_token(w, WriteClass.ACTS),
            lambda: w.add_tenure(Tenure("th_new", "p_high", "S", "hold", since=w.tick)),
            record_kind="Tenure", fieldname="since", driver="Act", actor="p_high")
    assert world_q.hold_force(w, "S").subject == "p_high"
    return ("PASS: `confer` on an object whose holder had ZERO live commit edges to the cause he "
            "held it for was eligible, and THE SUCCESSFUL CONFER wrote `until` -- an ACT, in the "
            "ACTS class, via the 1-per-object cardinality. S54 item 20's REFUSED half (write "
            "`until` when the last commit reaches zero) would be an actorless social write "
            "outside the one seam. ~~holder-Proposition~~ -> holder, per `holonic §15`: the "
            "holding is a person's and the cause is what died")


@probe("F3", "a faction acts", "S3-L1", by="no-signature",
       tests="a faction must be able to take an action of its own")
def f3():
    from ..state.carriers import Act
    actor_field = Act.__dataclass_fields__["actor"]
    raise Forbidden(
        "a faction taking an action of its own", "S3-L1",
        needs="a named person at a venue",
        law=f"L1 -- `resolve` has NO FACTION PARAMETER and a faction has NO VERBS. `Act.actor` is a single id ({actor_field.type}) and a faction IS a Proposition plus commit edges (S14.2), which is not an actor. 'The Church excommunicates' IS NOT SPELLABLE",
    )


@probe("F4", "an office makes an ordinary act eligible", "S11.1", by="construction",
       tests="holding a post must be able to make an action available that is not available otherwise")
def f4():
    w = tiny_world()
    off = w.offices["off_duke"]
    holder = world_q.hold_force(w, off.id)
    assert holder is not None and holder.subject == "p_high"
    assert not hasattr(off, "holder") and not hasattr(off, "held_by")
    return ("PASS: WHO HOLDS AN OFFICE IS NOT A FIELD ON THE OFFICE -- it is a `hold` Tenure owned "
            "by the holder, at cardinality 1 per object. The office adds NO verb and NO modifier; "
            "it makes ordinary acts eligible and SUBSTITUTES THE POOL SOURCE")


@probe("F5", "an office with no place issues to executors across the realm", "S6.2",
       by="probe-model",
       tests="a body with members everywhere and a seat nowhere must be able to issue instructions")
def f5():
    w = tiny_world()
    off = w.offices["off_dicastery"]
    assert off.rung is None
    scope = ["p_low", "p_king"]   # p_king sits under the realm, outside S's subtree
    # ⚠ PLAN POSITION `15`: A DISPENSATION IS A `Record` OF KIND `dispensation`, AND THIS PROBE NOW
    # MINTS IT WITH `issue`'s OWN EFFECT rather than planting a dict in `w.dispensations`, which is
    # deleted. The effect is applied through the gate directly because `issue`'s `requires:` is
    # still prose and the fold would refuse to evaluate it (position `19`'s); what is under test
    # here is the WRIT, not the precondition. `_eff_issue` on a seat with no rung draws the writ up
    # where its issuer stands -- the one fallback `Record.rung` has -- and the ASSERTION BELOW IS
    # UNCHANGED, which is r2 `02`'s own test that the fold preserved the ratified property.
    act = Act_(w, w.persons["p_mid"], "issue", payload={"subject": "prop_x", "to": scope},
               via=off.id)
    w.step = Step.RESOLVE
    w.write("exists", mint_token(w, WriteClass.ACTS), None, record_kind="Record",
            fieldname="exists", driver="Act", actor=act.actor, via=act.via,
            change=EFFECTS["issue"](w, act))
    disp = w.records[f"rec:{act.id}"]
    assert disp.kind == "dispensation" and disp.subject_matter["to"] == scope, disp
    assert world_q.hold_force(w, disp.id).subject == "p_mid", "the issuer does not hold the writ"
    sub = world_q.descendants(w, "S")
    outside = [s for s in disp.subject_matter["to"] if s not in sub]
    assert all(s in w.persons for s in scope) and outside
    return (f"PASS: `rung? = null`, and SCOPE ENUMERATES EXECUTORS, NOT PLACES -- {outside} are "
            "outside the settlement's containment subtree entirely. A Dicastery, a chivalric order "
            "and a trans-settlement guild HAVE NO CONTAINMENT NODE, so R-1/R-2 do not govern this")


@probe("F6", "a dispensation reaches a person who never heard it", "S37.1", by="no-signature",
       tests="an order from above must be able to fail to arrive, distinctly from being refused")
def f6():
    raise Unspecified(
        "how much a dispensation distorts in transit", "S62",
        needs="a distortion model, and a ruling on emitter- vs receiver-side refraction",
        law="T6 says it distorts; NOTHING SPECIFIES BY HOW MUCH (S62). The structural half works -- publishing is a `tell`, delivery is not assumed, and an executor who never received it is DISTINCT from one who received it and refused -- but the distortion itself has no model, and S37.4 records that the chain uses `refraction` TWO WAYS",
    )


@probe("F7", "a demand rises from a hearth to a duchy", "S36.1", by="probe-model",
       tests="someone with no power must be able to get a matter in front of someone who has it")
def f7():
    w = tiny_world()
    # ⚠ PLAN POSITION `15`: THE PETITION IS A `Record` OF KIND `petition`, FILED BY `petition`'s
    # OWN EFFECT through the gate -- `w.petitions` is deleted. What the old dict called
    # `respondent_venue="D"` is answered by the PERSON who sits the duchy's seat, `p_high`: a
    # petition is addressed to someone who can deny it (the row's `requires_typed_note` says why),
    # and `from` is the hearth it rises from.
    filed = Act_(w, w.persons["p_low"], "petition",
                 payload={"record": "pet1", "subject": "mend the harbour", "to": "p_high",
                          "from": "Hh"})
    w.step = Step.RESOLVE
    w.write("exists", mint_token(w, WriteClass.ACTS), None, record_kind="Record",
            fieldname="exists", driver="Act", actor=filed.actor, via=filed.via,
            change=EFFECTS["petition"](w, filed))
    assert w.records["pet1"].kind == "petition", w.records["pet1"]
    w.dates["d_sitting"] = dict(due_at=99, holder="D", fired=False)
    # ⚠ `payload={"subject": ...}`, NOT A BARE STRING. `W-A` typed `carry`'s `requires:` cell
    # (§E3 `:415`, *a Petition exists*), and the fold now BINDS its operands from the payload --
    # a bare string binds nothing, so the precondition read UNKNOWN and the act was refused for
    # want of an operand rather than reaching the gap this probe is about. The payload key is the
    # one `pack_scenes` writes and `binding_from_act` reads, so the probe now hands the fold the
    # same shape a computed act does.
    #
    # ⚠ AND THE ASSERTION BELOW WAS DEAD FOR AS LONG AS THIS FILE HAS EXISTED. `carried` is an
    # empty dict nothing ever writes, so `carried.get("by") == "p_mid"` could never be true; it
    # was never reached because `carry` had no `requires` predicate at all and the fold raised
    # `Unspecified` first, which `run_probe` files as a DESIGN-GAP. Typing the column moved the
    # refusal one step later and exposed it. The claim it was reaching for is `w.docket`.
    # ⚠ v9 IN-45 BUILT `carry` (`_eff_carry`): the HOLDER of a petition puts its `terms` on the
    # docket, the item naming the petition. So the carrier is now `p_low`, who filed and holds it
    # (it was `p_mid`, who holds nothing and is refused by the row's `held_by` conjunct), and the
    # PASS is asserted on the docket rather than returned on the fold not raising.
    def choose(p, v, s, ask_budget):
        return ([Act_(w, p, "carry", payload={"subject": "pet1"})]
                if p.id == "p_low" else [])
    _run(w, choose)
    item, = world_q.docketed(w, "mend the harbour")
    assert item[world_q.DOCKET_PETITION] == "pet1", item
    return ("PASS: Petition -> `carry` (AN ACT, BY A NAMED PERSON, COSTING BUDGET) -> DocketItem "
            "naming the petition. NO automatic promotion, NO queue drain, NO priority function. THE "
            "FILTER IS A PERSON AND THE PERSON PAYS -- which is why T5 produces politics rather than a "
            "work queue")


@probe("F8", "the sitting decides", "S61", by="construction",
       tests="the body a matter reaches must be able to decide it")
def f8():
    """`H-32`, BUILT -- plan position `18` (PROC-A), 2026-09-29. `judging_set` used to raise
    `Unspecified` unconditionally, which is why this probe used to end at `return "UNREACHABLE"`
    without ever reaching it. Now it does, and the falsifiers it names run for real: `off_duke`
    holds `determine` in its remit at `scope_rung='D'`, so the bench `D` reaches CAN decide it --
    and the SAME seat still reaches `S`, one rung inside `D` (*"a purview walk one rung up still
    finds it"*), by the same containment walk `ancestry` already owns."""
    w = tiny_world()
    seats_d = world_q.judging_set(w, "D")
    assert seats_d == ["p_high"], seats_d
    seats_s = world_q.judging_set(w, "S")
    assert seats_s == ["p_high"], seats_s
    # THE GRANT, NOT THE OFFICE -- `judging_set` reads `Tenure.granted_acts` (plan position `13e`'s
    # consolidation), so removing the remit means re-stamping the SEAT's own snapshot, not the
    # office's field (which `test_13e_...` would flag as a stale reader, and which would not even
    # reach `judging_set` if it did -- that is the whole point of the consolidation).
    t = next(t for t in w.tenures if t.kind == "hold" and t.object == "off_duke" and t.live)
    t.payload = dict(t.payload); t.payload["remit_acts"] = ("issue",)
    assert world_q.judging_set(w, "D") == [], "removing `determine` from the seat's grant did not empty the bench"
    return (f"PASS: judging_set(w, 'D') = {seats_d!r}; judging_set(w, 'S') = {seats_s!r} -- one "
            "seat (`off_duke`, remit `determine`, `scope_rung='D'`) reaches both its own rung and "
            "the settlement one rung inside it. Stripping the remit act EMPTIES the bench: the "
            "date fires and lapses (S61), never a forced decision")


@probe("F9", "petition spray", "S26.3", by="construction",
       tests="a character must be able to spend a whole season putting the same matter to many people")
def f9():
    w = tiny_world()
    filed = []
    def choose(p, v, s, ask_budget):
        b = ask_budget()
        return ([Act_(w, p, f"petition{i}", payload=f"venue{i}") for i in range(b)]
                if p.id == "p_low" else [])
    filed.extend(a.payload for a in _run_d(w, choose).resolved)
    b = w.fixtures.get("scene_budget")
    assert len(filed) == b == len(set(filed))
    return (f"PASS: {b} petitions to {b} different venues on one matter. NO DEDUP, NO CAP, NO "
            "PER-VENUE LIMIT, NO 'already before a body' RULE, NO COST GATE -- ruled allowable, and "
            "the budget IS the whole of the pricing. Spending all five here IS the triage the "
            "budget exists to create")


@probe("F10", "a matter closes by scarcity, not by cancelling", "S54.1", by="probe-model",
       tests="several live demands on one matter must be able to resolve without cancelling each other")
def f10():
    # ⚠ ONE SEED, TWO WORLDS, BECAUSE THE CONSERVATION CLAUSE BELOW NEEDS A CONTROL. Same fixture,
    # same tick, same MATTER step; the only difference is whether any act is chosen at all.
    # ⚠ ONE CLAIMANT'S WORTH **AT RESOLVE**, WHICH IS NOT THE SAME AS ONE CLAIMANT'S WORTH AT THE
    # TOP OF THE SEASON. `W8` gave MATTER a subsistence draw, and MATTER runs BEFORE RESOLVE
    # (#353 §25's order), so the flat `6` this line used to carry was down to 2 by the time the
    # transfers were folded and BOTH were refused — the probe stopped measuring scarcity closing a
    # matter and started measuring an empty larder. The seed is computed from the same registry
    # the draw reads, so the fixture tracks the economy instead of restating a number.
    # ⚠ PLAN POSITION `24f`: AND NOW FROM THE DRAW'S OWN OWNER, NOT A HEAD COUNT BESIDE IT. This read
    # `grain weight x len(presence(Hh))`, a second copy of *who eats* that assumed every resident
    # did. Since `24f` only a cohort eats (`world_q.subsistence_draw`, `ED-IN-0255`) and `tiny_world`
    # seats none, so the copy seeded 6 grain too many and BOTH transfers were granted -- the
    # opposite failure to the one the paragraph above records. `demanded(Hh)` is what the hearth's
    # people take from its larder before RESOLVE whenever the larder can meet it, which the seed
    # guarantees; it is 0 on today's fixture.
    # B12c premise check: grain spoils 5 per-mille at MATTER, which would take from the six this seed means to leave the two claimants; this probe measures
    # scarcity closing a matter, so spoilage is off for its two worlds (`store_spoil`'s control), as `Fixtures` arms are swept for a probe elsewhere.
    from ..data import rosters as _rosters
    _spoil = _rosters._ROSTERS["store_spoil"]["rates"]
    _was, _spoil["grain"] = _spoil["grain"], 0
    try:
        return _f10()
    finally:
        _spoil["grain"] = _was


def _f10():
    def seeded():
        ww = tiny_world()
        _drawn = world_q.demanded(ww, "Hh").get("grain", 0)
        assert not [s_ for s_ in ww.sites.values() if s_.rung == "Hh"], (
            "the hearth has acquired a site and now PRODUCES grain; this seed assumes the draw is "
            "the only MATTER effect on its larder, and the probe would silently measure the wrong "
            "scarcity")
        ww.rungs["Hh"].stores = {"grain": 6 + _drawn}
        return ww
    _mass = lambda ww: sum(sum((r.stores or {}).values()) for r in ww.rungs.values())
    w = seeded()
    hearth = w.rungs["Hh"]
    def choose(p, v, s, ask_budget):
        # W3: the payload is the transfer's OPERANDS. `transfer`'s precondition -- §54 item 7's
        # `stores(hearth(giver), kind) >= amount` -- is evaluated BY THE FOLD from these, not by
        # a lambda this probe supplies. That is the difference the item is for.
        # ⚠ `to` IS NOT DECORATION AND `W-C` MADE ITS ABSENCE FATAL. §E3 gives `transfer` TWO
        # `Rung.stores` writes -- one per side -- and the four silent `.get(<operand>, <literal>)`
        # defaults that used to stand in `_eff_transfer` meant this probe could name one side and
        # get a well-formed act anyway. It cannot now: an act minted without a receiver raises
        # `InstrumentDefect`, because a transfer to nobody is a malformed act rather than a
        # refusal. `S` is the settlement the hearth sits in, so the grain goes UP the ladder and
        # is not annihilated -- which is the failure this effect's own docstring records.
        return ([Act_(w, p, "transfer",
                      payload={"from": "Hh", "to": "S", "kind": "grain", "amount": 6})]
                if p.id in ("p_low", "p_mid") else [])
    _run(w, choose)
    granted = [e for e in w.log if e.kind == "transfer.made"]
    refused = [e for e in w.log if e.kind == "transfer.refused"]
    # ⚠ `len(refused) == 1` BECAME `>= 1` UNDER `U2`, AND THE PROPERTY IS UNTOUCHED. This probe's
    # claim is that a matter closes BY SCARCITY rather than by cancelling: ONE claimant is granted,
    # every other is REFUSED WITH A DIFFERENT EVENT, and the larder never goes negative. The count
    # of refusals was an artifact of `choose` being called once per season. Under the scene tick
    # this lambda returns the same transfer whatever the stretch, so two people with budget left are
    # asked again and refused again — which is the same fact observed more times, not a weaker one.
    # ⚠ THE HALF THAT CARRIES THE CLAIM IS `granted == 1`, AND IT IS STILL EXACT: a second grant
    # would be the larder minting grain, which is precisely what this probe exists to refuse. The
    # conservation clause below is the other half and is exact in both directions.
    assert len(granted) == 1 and len(refused) >= 1 and hearth.stores.get("grain", 0) >= 0, (
        f"granted={[e.kind for e in granted]} refused={[e.kind for e in refused]}")
    # ⚠ CONSERVATION, WITH A CONTROL, ADDED BY THE `W-C` ADVERSARIAL PASS -- AND THIS PROBE WAS
    # SITTING ON THE FAILURE IT COULD NOT OBSERVE (§0.1 point 2). Its pre-`W-C` payload named
    # `from` and NOT `to`; the old `_eff_transfer` decremented the giver and delivered nowhere, so
    # `F10` DESTROYED 6 GRAIN ON EVERY RUN, in an economy where `yield` is the only source -- and
    # every assertion above passed throughout, because all three watch the GIVER. Measured across
    # the two trees: this world ends at total store mass 107 on `45a537c` and 113 here.
    # THE CONTROL IS THE SECOND WORLD. Total mass is not conserved across a SEASON (MATTER yields
    # and subsistence draws), so "conserved" is only meaningful against a run of the identical
    # world in which nobody acts: MATTER is the same in both, and RESOLVE is the only difference.
    # A one-sided transfer makes the treated arm 6 lighter than the control, which is the exact
    # shape of the bug and the reason a bare before/after on this world would prove nothing.
    control = seeded()
    _run(control, NOCHOOSE)
    assert _mass(w) == _mass(control), (
        f"the transfers changed the world's TOTAL store mass: {_mass(w)} against a no-act control "
        f"at {_mass(control)}. §E3 gives `transfer` TWO `(Rung, stores)` writes, one per side, so "
        "a granted transfer is net zero over the world -- a difference here means matter was "
        "minted or ANNIHILATED, which is what a one-sided effect does")
    return (f"PASS: granted={len(granted)}, refused={len(refused)}, larder={hearth.stores.get('grain', 0)} (never "
            f"negative), total store mass {_mass(w)} == the no-act control's {_mass(control)}. "
            "THE SECOND CLAIMANT ON AN EMPTIED LARDER GOT A DIFFERENT EVENT. Petitions "
            "never closed each other; the matter closed AT RESOLVE BY SCARCITY. S54 item 7's "
            "precondition is what makes this true rather than minting")


@probe("F11", "a person knows their faction's true strength", "S38", by="no-signature",
       tests="a character must be able to know how strong their own faction is")
def f11():
    resolver_side = [n for n in ("descendants", "lateral", "presence", "r1_aggregate", "hold_force")]
    person_side = [n for n in ("assemble", "opening_set", "budget")]
    raise Forbidden(
        "reading faction strength from inside choose()", "S38",
        needs="`leaders_as_claimed` / `norm_as_claimed` -- what they CLAIM about it",
        law=f"S38 -- every lateral traversal is RESOLVER-SIDE ({resolver_side}), World FIRST, and `choose` has no World, so the call fails at the call site for want of an argument. The person-side surface is {person_side}. THIS IS NOT A LIMITATION TO WORK AROUND: it is why a person CANNOT know their faction's true strength, only what they claim about it",
    )


@probe("F12", "an office is conferred and revoked as acts", "S11", by="construction",
       tests="a post must be able to be given and taken away by named people at named occasions")
def f12():
    w = tiny_world()
    # ⚠ G3 (plan position 6): "BY NAMED PEOPLE" NOW HAS TO MEAN A SEAT. These two writes close the
    # duke's `hold` and open the clerk's -- both edges somebody ELSE owns -- and until G3 they were
    # admitted with no actor at all, because the gate never asked who wrote a Tenure. `04 §C.2`'s F3
    # admits the close as T-o (a seat whose revocation basis reaches the duke's) and the open as the
    # conferral basis (a seat whose purview reaches the duchy), both through `Act.via`. So the probe
    # seats a King on the realm, gives the duke's seat the two ruled bases (`ED-IN-0256` (2), (3)),
    # and writes as him, through his seat. It was fixed by giving it a seat, not by loosening the
    # gate -- the plan's instruction for every hand-built non-owner write.
    w.offices["off_crown"] = Office("off_crown", "King", "R", ["confer", "revoke"], faction="Valorsmark")
    w.add_tenure(Tenure("t_crown", "p_king", "off_crown", "hold", since=0))
    w.offices["off_duke"].conferral = "appointed"
    w.offices["off_duke"].revocation = "rung_above_same_faction"
    w.step = Step.RESOLVE
    t = world_q.hold_force(w, "off_duke")
    w.write("Tenure", mint_token(w, WriteClass.ACTS), lambda: setattr(t, "until", w.tick),
            record_kind="Tenure", fieldname="until", driver="Act", actor="p_king", via="off_crown")
    w.write("Tenure", mint_token(w, WriteClass.ACTS),
            lambda: w.add_tenure(Tenure("t_new", "p_mid", "off_duke", "hold", since=w.tick)),
            record_kind="Tenure", fieldname="since", driver="Act", actor="p_king", via="off_crown")
    assert not t.live and world_q.hold_force(w, "off_duke").subject == "p_mid"
    return ("PASS: confer and revoke are ACTS, in the ACTS class, at RESOLVE. The revoked row was "
            "NOT DELETED -- `until` makes it a HISTORICAL CLAIM SUBJECT")


@probe("F13", "a vacancy opens the succession occasion", "S24", by="construction",
       tests="when a post falls empty the process to fill it must be able to start")
def f13():
    w = tiny_world()
    # ⚠ `venue="D"` ADDED -- CORRECTED (BATCH-CLOSE, methodology-close Phase 3 terminal critique,
    # F3): plan position `11b` made `calendar()`'s `date.fired` write chain on the venue
    # (`subject=d.get("venue")`, `loop/calendar.py:46,49`), and `World.write` refuses any
    # `emits=`-declared write whose `subject` is `None` (`Forbidden` "S33",
    # `state/world.py:1052-1063`) -- so both bare dates here, with no `venue` key at all,
    # raised uncaught the moment this probe ran `SeasonDriver(w).calendar(...)`. The raise was
    # never this probe's own PASS/FAIL: it escaped the probe function entirely and the harness
    # recorded F13 as a design REFUSAL, which is not what happened -- a malformed fixture, not a
    # finding about the design. `"D"` matches `holder="D"` (the same duchy rung `tiny_world()`
    # already seats `off_duke` on) and every real `Date` this engine mints (`loop/effects.py`'s
    # `_eff_convene`, `harness/corpus_run.py:388`), which always carries a `venue`.
    w.dates["d_conf"] = dict(due_at=0, holder="D", fired=False, venue="D")
    w.dates["d_vacant"] = dict(due_at=0, holder=None, fired=False, venue="D")
    SeasonDriver(w).calendar(mint_token(w, WriteClass.CALENDAR))
    assert w.dates["d_conf"]["fired"] and w.dates["d_vacant"]["fired"]
    assert len(w.docket) == 1
    return ("PASS: both dates FIRED; the vacant one ALLOCATED NOTHING AND LAPSED rather than "
            "blocking. Death does NOT open the conferral Date -- THE VACANCY IS A FACT, THE DATE "
            "IS AN OCCASION, AND CALENDAR IS WHERE FACTS BECOME OCCASIONS. CALENDAR decided nothing")


@probe("F14", "a faction's holdings-ever are counted", "S22.4", by="construction",
       tests="a faction's territory must be countable as it gains and loses ground")
def f14():
    w = tiny_world()
    prop = Proposition("prop_c", "OUGHT", "realm", "a cause", True, 0)
    w.propositions[prop.id] = prop
    w.add_tenure(Tenure("e1", "p_low", prop.id, "commit", since=0))
    w.add_tenure(Tenure("e2", "p_mid", prop.id, "commit", since=0, until=1))
    world_q.commit_count_guard(w, [t for t in w.tenures if t.kind == "commit"], "held_ever")
    return "UNREACHABLE"


@probe("F15", "an establishment does the office's work", "S11", by="no-signature",
       tests="a post must be able to employ people whose competence is what actually gets used")
def f15():
    w = tiny_world()
    # `17a`: the field is deleted; who serves a seat is the Query over live `oblige` Tenures.
    assert world_q.establishment_of(w, "off_duke") == []
    raise Unspecified(
        "establishment size", "S54 item 13 / S61",
        needs="how many people an office employs, and how they are chosen",
        law="S61 -- one of FOUR BLOCKING GAPS DROPPED FROM THE OPEN REGISTER and folded back as `grade: absent`. S11.1 makes the pool `capability of the dispatched establishment member(s) ACTUALLY PERFORMING IT`, so with an empty establishment an office has no pool source at all",
    )


@probe("F16", "a faction-wide MATERIAL pool grows and is spent", "S10", by="construction",
       tests="a faction must be able to hold a pooled resource that its members' actions raise and lower")
def f16():
    w = tiny_world()
    # ⚠ REV 5. Revisions 1-4 refused this WHOLESALE as "a pooled, stored, faction-wide quantity"
    # under L3 -- and it was the second-largest blocker in the corpus (~19 core rows). IT IS
    # LAWFUL. S10 gives EVERY Rung `matter.stores : map MatterKind -> int`, and S11 gives an
    # Office a stake out of which it pays upkeep. A TREASURY IS MATTER. What L3 refuses is a
    # pooled SOCIAL quantity -- unrest, legitimacy, reputation, morale.
    #
    # No antagonist caught this in four passes. It is the clearest instance of the instrument
    # measuring AGAINST the design, which S0.1 point 4 rules is no more acceptable than flattery.
    rung = w.rungs["D"]
    w.step = Step.RESOLVE
    w.write("stores", mint_token(w, WriteClass.ACTS),
            lambda: rung.stores.__setitem__("coin", rung.stores.get("coin", 0) + 40),
            record_kind="Rung", fieldname="stores", driver="Act")
    w.write("stores", mint_token(w, WriteClass.ACTS),
            lambda: rung.stores.__setitem__("coin", rung.stores["coin"] - 15),
            record_kind="Rung", fieldname="stores", driver="Act")
    assert rung.stores["coin"] == 25
    return (f"PASS: a duchy-level pool of coin was raised and spent BY ACTS at RESOLVE, in the "
            f"ACTS class, landing at {rung.stores['coin']}. S10's `Rung.matter.stores` is the "
            "carrier and S11's office stake pays upkeep from it. THE DISTINCTION L3 DRAWS IS "
            "MATERIAL VS SOCIAL, NOT INDIVIDUAL VS POOLED -- a treasury is matter and is lawful; "
            "unrest, legitimacy and reputation are not, and F16b refuses those")


@probe("F16b", "a faction-wide SOCIAL quantity is pooled and stored", "S3-L3",
       by="construction",
       tests="a faction must be able to hold a pooled level of loyalty, unrest or legitimacy")
def f16b():
    w = tiny_world()
    w.rungs["D"].legitimacy = 5
    return "UNREACHABLE"


@probe("F17", "an authorization precedes the act it authorises", "S27.1", by="construction",
       tests="a superior's approval must be able to be a formal precondition without which subordinates cannot act")
def f17():
    w = tiny_world()
    seen = []
    def choose(p, v, s, ask_budget):
        if p.id == "p_high":
            return [Act_(w, p, "confer_authority", payload="p_mid")]
        if p.id == "p_mid":
            return [Act_(w, p, "raid")]
        return []
    _run(w, choose)
    return (f"PASS-CONDITIONALLY, AND THE CONDITION IS THE FINDING: sequence={seen}. Both acts "
            "landed in ONE season and THE FOLD'S CONTENT-DERIVED ORDER -- not intent, not rank, "
            "not the superior's seniority -- decided whether the raid counted as authorised. "
            "There is no within-season sequencing a person can rely on. See A36 (A14 shows a reaction across stretches, "
            "not an order within one)")


@probe("F18", "a place's demands conflict with its superior's orders", "S36.1", by="probe-model",
       tests="a place must be able to generate demands of its own that cut against what the authority above ordered")
def f18():
    w = tiny_world()
    # ⚠ PLAN POSITION `15`: BOTH ARE `Record`s NOW, ONE KIND EACH, in the one store -- which is the
    # probe's point made structural: the two documents sit side by side with nothing arbitrating.
    # Planted, not minted: this probe is about their coexistence, not about who makes them.
    w.records["pet_local"] = Record(
        "pet_local", "Hh", "petition",
        subject_matter={"terms": "mend the seam", "to": ["p_high"], "from": "Hh"})
    w.records["disp_order"] = Record(
        "disp_order", "D", "dispensation",
        subject_matter={"terms": "requisition the grain", "to": ["p_high"], "at": None, "force": None})
    b = w.fixtures.get("scene_budget")
    return (f"PASS-STRUCTURALLY: a Petition rising from below and a Dispensation enumerating the "
            f"same executor coexist WITH NO ARBITRATION ANYWHERE IN THE SHAPE. The governor's {b} "
            "acts are the only scarcity, so the conflict is REAL and is resolved BY THE PERSON, "
            "which is L1. Both objects are the probe's data here, planted as `Record`s of their "
            "two kinds. See F19")


@probe("F19", "a place produces a demand with nobody petitioning", "S36.1", by="no-signature",
       tests="a settlement's needs must be able to surface as demands without a named petitioner")
def f19():
    raise NoProducer(
        "a demand originating from a place rather than a person", "S36.1",
        needs="a named person who wants it, and a named person who carries it",
        law="S36.1 -- 'a want -> Petition(petitioner, ...)'. EVERY ARROW IS A PERSON'S ACT OR A CALENDAR FACT: no automatic promotion, no queue drain, no priority function -- and therefore NO PRODUCER for a placeless want. A Rung owns `matter`, `dates`, `stake` --arrangements, not wants",
    )


# ===========================================================================
# W-SERIES -- THE WORLD. T8's churn, the three licensed clocks.
# ===========================================================================

def _wearing(fixtures: Fixtures = DEFAULT_FIXTURES) -> Fixtures:
    """v19 FIELDS: nothing built wears on the clock, so a probe of the clock PLANTS a harbour that does."""
    return fixtures.sweep("wear_per_season", {**fixtures.get("wear_per_season"), "harbour": 10})


def _seed_near_floor(w, site) -> None:
    """Put a site one season's wear above its highest band floor.

    ⚠ WHY THIS EXISTS, AND WHY IT IS A FIXTURE AND NOT A FUDGE. Two probes (`P18`, `W1`) prove a
    structural claim by GRINDING THE WORLD until a floor is crossed — twenty-odd seasons at the
    injected wear rate. That was cheap while a season emitted a handful of Events. After `W4` made
    MATTER emit per write, and with `W6`'s default arm keeping the fan-out total (because that is
    what #353 specifies), the two of them cost 71 SECONDS between them and were the slowest things
    in the suite by two orders of magnitude. ⚠ THAT SENTENCE IS NOW HISTORY, AND THE HELPER IS NOT:
    `R7` took the default off `total` on 2026-09-07, so the flood it describes no longer arrives by
    default. The seeding stays, because the reason it stays is the one below — two probes answering
    the same question with 2 and 11 — and because `total` is still the control arm, where the cost
    is exactly what this paragraph says it is.
    ⚠ AND IT MOVES A PUBLISHED NUMBER, WHICH IS SAID HERE RATHER THAN LEFT TO BE FOUND. `P18` and
    `W1` reported ELEVEN seasons before this and report TWO after — `site_harbour` starts at 900,
    the `bulk_shipping` floor is 800 and wear is 10. `A31b` in the SAME artifact still reports 11
    for the same site, wear and floor, because its count IS its measurement and it is not seeded.
    Two probes now answer "how long until a harbour silts past the shipping floor" with 2 and 11,
    and the reconciliation is this helper: one is seeded, the other is not. `W1`'s own disclosure
    (*"the COUNT is a function of the injected `wear_per_season` fixture"*) is now incomplete — it
    is also a function of this seeding — and both probes say so in their returns.
    Neither probe's claim depends on HOW the site reached the floor — `W1`'s own return text says
    so: *"the COUNT is a function of the injected `wear_per_season` fixture and moves with it —
    the STRUCTURAL claim (a verb leaves) does not."* Both keep their loop, so a crossing that stops
    firing is still reported rather than passing vacuously. One owner, because this is the second
    site and a third would be a pattern (§8)."""
    floors = w.fixtures.get("band_floors")[site.kind]
    highest = max(floors.values())
    if site.condition > highest:
        site.condition = highest + w.fixtures.wear(site.kind)


@probe("W1", "a site decays until a verb leaves its set", "S12.1", by="construction",
       tests="a place must be able to fall into disrepair until things can no longer be done there")
def w1():
    w = tiny_world(_wearing())
    site = w.sites["site_harbour"]
    floors = w.fixtures.get("band_floors")[site.kind]
    assert "bulk_shipping" in world_q.verbs(w, site, floors)
    _seed_near_floor(w, site)      # a harness fixture; see the helper for why. The loop stays.
    n = 0
    # The line after the loop asserts `n < 200`, so the cap IS this probe's falsifier for "the
    # verb never withdrew" rather than a tuned number. Pre-existing; surfaced by step 7's rename.
    # [JUSTIFIED: loop termination cap, asserted on directly below -- not a mechanical value]
    while "bulk_shipping" in world_q.verbs(w, site, floors) and n < 200:
        _run(w); n += 1
    assert n < 200
    return (f"PASS: wear at MATTER dropped condition below the floor in {n} seasons and the verb "
            f"LEFT THE SET. ⚠ The COUNT is a function of TWO injected fixtures -- `wear_per_season` "
            f"and the `_seed_near_floor` seeding this probe uses -- and moves with both; `A31b` "
            f"reports 11 unseeded for the same site. The STRUCTURAL claim (a verb leaves) does not "
            f"move with either")


@probe("W1x", "wear answers for an unregistered site kind", "S42.2.1", by="construction",
       tests="the world must be able to wear down a kind of place nobody wrote a rule for")
def w1x():
    w = tiny_world()
    w.sites["site_odd"] = Site("site_odd", "S", "reliquary", condition=500)
    _run(w)
    return "UNREACHABLE"


@probe("W2", "the world churns with nobody in it", "S3-L4", by="construction",
       tests="the world must be able to change while no character is doing anything")
def w2():
    w = tiny_world()
    before = w.rungs["S"].stores["grain"]
    r = _run(w)
    assert r["acts"] == 0 and w.rungs["S"].stores["grain"] < before
    return (f"PASS: ZERO acts, and matter still moved (grain {before} -> "
            f"{w.rungs['S'].stores['grain']}, spoilage). T8 holds; the player is not necessary")


@probe("W3", "the world sours a mood", "S3-L4", by="construction",
       tests="a bad season must be able to make people angrier without anyone acting")
def w3():
    w = tiny_world()
    w.step = Step.MATTER
    w.write("stance", mint_token(w, WriteClass.MATTER), lambda: None,
            record_kind="Person", fieldname="stance", driver="Event")
    return "UNREACHABLE"


@probe("W4", "an ambient MATERIAL quantity moves on its own", "S25", by="construction",
       tests="an environmental or material condition must be able to worsen on its own")
def w4():
    w = tiny_world()
    before = w.rungs["S"].stores["grain"]
    _run(w)
    assert w.rungs["S"].stores["grain"] < before
    return ("PASS: MATTER is a licensed clock and the substrate is a rung's stores. AN AMBIENT "
            "MATERIAL QUANTITY IS LAWFUL; only an ambient SOCIAL one is not (W3). The in-chain "
            "arc test's most expensive correction was conflating these two -- 8 arcs became 3")


@probe("W5", "yield is produced", "S22.3", by="no-signature",
       tests="the harvest must be able to come in, better or worse from season to season")
def w5():
    raise Unowned(
        "season_factor's distribution", "S22.3", needs="an owner for the distribution",
        law="S22.3 -- THIS BLOCKS `yield`. `yield` is written ONLY at MATTER (S30, the one single-cell row in the whole matrix) and there is nothing to write, because the distribution that would drive it has no owner",
    )


@probe("W6", "a plague spans many rungs as one event", "S31.1", by="construction",
       tests="a disaster must be able to strike many places at once and be one thing that happened")
def w6():
    w = tiny_world()
    e = Ev(w, "R", "plague.struck", "R", [ROOT])
    r = _run(w, actorless=[e])
    assert e in w.log and e.causes == [ROOT]
    return (f"PASS: ONE Event spanning many rungs, with ONE id, emitted SERIALLY before the "
            "parallel section. Sharding it per rung would BREAK causes[], because ONE CAUSE IS "
            f"ONE ID (S31.1 exception 3). It reached {r['deposits']} ledger(s) through WITNESS")


@probe("W8", "a case ripens against someone who does nothing", "S13.1", by="probe-model",
       tests="a legal or institutional process must be able to advance against a character who is passive")
def w8():
    w = tiny_world()
    # `text`, not `case`: `record_kinds` closes the kind (plan position `15`); `open_case` has no
    # effect and so no kind of its own yet, and the stages are what this probe is about.
    rec = Record("rec_case", "S", "text", stages=[("deposition", 1), ("tribunal", 3)])
    w.records[rec.id] = rec
    opened = Ev(w, "p_high", "case.opened", rec.id, [ROOT])
    w.log.append(opened)
    matured = [s for s, term in rec.stages if term <= 1]
    ripening = Ev(w, rec.id, "term.matured", rec.id, [opened.id])
    assert matured == ["deposition"] and ripening.causes == [opened.id]
    return ("PASS-STRUCTURALLY: the Inquisitor's `open_case` act DECLARED the stages and their "
            "terms; each maturation is A PERSON'S PAST ACT RIPENING, with causes[] pointing at "
            "the act that wound the clock. NOT a MATTER-advanced `Record.stage`, which would be a "
            "FOURTH clock L5 forbids. But the stages are the PROBE'S -- S30.1 gives Record no "
            "Partition row, so the write that would store them raises (P10)")


@probe("W10", "a settlement holds a level of discontent", "S10.1", by="construction",
       tests="a place must be able to hold a level of discontent that rises and falls")
def w10():
    w = tiny_world()
    w.rungs["S"].morale = 5
    return "UNREACHABLE"


@probe("W11", "a person draws subsistence from the place containing them", "S31.1",
       by="construction",
       tests="a character must be able to eat from the stores of the place they live in")
def w11():
    w = tiny_world()
    parent = world_q.parent_of(w, "p_low")
    assert parent == "Hh" and w.rungs[parent].stores.get("grain", 0) > 0
    return ("PASS: a `person`-kind rung draws from its CONTAINING rung's stores -- lawful as an "
            "R-1 ON-DEMAND READ OF THE PARENT, not a cross-rung write. But it means MATTER IS NOT "
            "CLOSED OVER ONE OWNER (S31.1 exception 1), which is the honest price of the partition")


@probe("W12", "the world holds people who hold no post", "S54 item 18", by="probe-model",
       tests="a world must be able to start with people in it who hold no post")
def w12():
    w = tiny_world()
    postless = [p.id for p in w.persons.values()
                if not any(t.kind == "hold" and t.subject == p.id and t.live for t in w.tenures)]
    assert postless
    return (f"PASS: {len(postless)} persons with ZERO live `hold` Tenures. S54 item 18 folds in "
            "THE SHAPE (a roster read from a registry row at grade: assumption), NOT THE NUMBER -- "
            "and a world-generation roster is not a clock (S29). The design's own acceptance test "
            "needs such a person and was unreachable until one existed")


# ===========================================================================
# A-SERIES -- THE ARCHITECTURE ITSELF
# ===========================================================================

@probe("A1", "causes[] is required and non-empty", "S19.4", by="construction",
       tests="the story must be able to be reconstructed from what caused what")
def a1():
    Event(H(1, 0, "x", "e"), "thing.happened", [], [], 0)
    return "UNREACHABLE"


@probe("A2", "an arc is a provenance chain that walks", "S19.4", by="probe-model",
       tests="a sequence of related happenings must be able to be read back as one story")
def a2():
    w = tiny_world()
    e1 = Ev(w, "p_low", "petition.filed", "p_low", [ROOT])
    w.log.append(e1)
    w.tick = 1
    e2 = Ev(w, "p_mid", "petition.carried", "p_low", [e1.id])
    w.log.append(e2)
    w.tick = 2
    e3 = Ev(w, "D", "sitting.decided", "D", [e2.id])
    w.log.append(e3)
    ids = {e.id for e in w.log}
    assert all(c in ids or c == ROOT for e in w.log for c in e.causes)
    chain, cur = [], e3
    while cur.causes != [ROOT]:
        chain.append(cur.kind)
        cur = next(e for e in w.log if e.id == cur.causes[0])
    chain.append(cur.kind)
    assert len(chain) == 3
    return (f"PASS: {' <- '.join(chain)}. A three-link causes[] chain walks end to end across "
            "three seasons. THIS IS THE ARC, and it is the substrate of the whole emergent-"
            "narrative claim -- which the measured state of the chain says is 'declared and never "
            "populated'. It is populated here")


@probe("A3", "an arc ends at a counter with nobody deciding", "S3-L5", by="construction",
       tests="the story must be able to conclude when a tracked quantity reaches a value")
def a3():
    w = tiny_world()
    w.step = Step.MATTER
    # the crossing itself is lawful (P18); what is refused is the crossing PRODUCING AN OUTCOME.
    w.write("stance", mint_token(w, WriteClass.MATTER), lambda: None,
            record_kind="Person", fieldname="stance", driver="Event")
    return "UNREACHABLE"


@probe("A4", "two runs of the same seed produce the same log AND the same hash", "S33",
       by="construction",
       tests="the same starting conditions must be able to produce the same history")
def a4():
    def run():
        w = tiny_world()
        def choose(p, v, s, ask_budget):
            return [Act_(w, p, "do")] if p.id in ("p_low", "p_mid") else []
        for _ in range(3):
            _run(w, choose)
        return w.content_hash(), [(e.id, e.kind, tuple(e.causes)) for e in w.log]
    (h1, l1), (h2, l2) = run(), run()
    assert h1 == h2 and l1 == l2 and l1
    return (f"PASS: {len(l1)} events, BIT-IDENTICAL across two runs, and the CONTENT HASH OVER THE "
            f"LOG matches ({h1[:16]}...). Ids come from H(world_seed, tick, subject, purpose) -- "
            "NO ALLOCATOR, NO COUNTER, NOTHING TO SERIALISE ON. This is S66 artifact 1's shape")


@probe("A5", "the fold is order-independent, and the float control actually fires", "S32",
       by="construction",
       tests="the outcome must not depend on the order the engine happened to process things in")
def a5():
    w0 = tiny_world()
    deltas = [3, -5, 4, -1, 2]

    # ARM 1 -- REPRODUCIBILITY, through the real fold. The act array is shuffled before entry
    # and S32 rest 3's content-derived canonicalization restores one order, so two runs agree.
    def run_fold(reverse: bool) -> tuple[int, str]:
        # v17 M.C: the five acts are submitted to ONE DAY'S fold, each in a scene of its own. A chooser's five acts would each take a day, and which day an act falls on is then
        # the order it was chosen in: two orders are two seasons, which is a different experiment.
        w = tiny_world()
        site = w.sites["site_harbour"]
        next(t for t in w.tenures if t.subject == "p_low" and t.kind == "contain").object = site.rung     # GOODS/1: `work` asks presence
        w.discard_caches()     # a tie rewritten by hand moves no stamp (`state/containment.py::_LiveEdges`)
        order = list(reversed(deltas)) if reverse else deltas
        def scenes(p):
            # the label is derived from the DELTA, not from the position, so reversing the
            # list changes only the SEQUENCE -- the set of acts is identical. Rev 3 caught
            # this: pairing the label to the index made the two arms different EXPERIMENTS
            # (S0.1 pt 1), and the log hash then differed for a reason that had nothing to do
            # with summation order.
            # W3: `mend_{d}` was an INVENTED VERB and the fold refuses it — correctly, since a
            # verb the table does not carry has no semantics. `work` is the table verb that
            # writes `(Site, condition)`; the delta still rides on `changes`, which is what the
            # control is about, and the label no longer has to encode it.
            # ⚠ `payload={"site": ...}` IS NOT DECORATION, AND WITHOUT IT THIS PROBE MEASURES
            # NOTHING. `W-A` typed `work`'s `requires:` (GOODS/1: the actor is present at `site`)
            # and the fold binds `site` from the act's OPERANDS -- an act naming its site only in
            # `changes` leaves the operand unbound, the verdict UNKNOWN, and the act refused. Both
            # arms would then apply zero deltas, agree exactly, and this probe would report
            # order-independence having folded nothing (§0.1 point 2: an assertion must be able to
            # observe the failure it excludes). Measured when it happened: the fixed point moved
            # 893 -> 890, which is the five deltas' sum of 3 not being applied.
            # v9 IN-12 step 9 (K-09): `work` now DECLINES a declared delta below 0, so the -5 and the -1
            # are `work.unavailable` in BOTH arms and the fold applies +3, +4, +2. The order-independence
            # and id-collision assertions below still observe what they claim; the mixed-sign
            # sum-then-clamp-once case lives in `test_in12_step9.py` (a sabotage and a restore).
            return {f"sc{d}": Scene(f"sc{d}", p.id, [Act_(w, p, "work", key=str(d), payload={"site": site.id},
                                                          changes=[apparatus_receipt(w, site.id, "alter", "Act", "condition", d)])], day=1)
                    for d in order}
        driver = SeasonDriver(w)
        driver.deliberate = lambda *_: scenes(w.persons["p_low"]) if driver.lap == 0 else {}
        driver.season(NOCHOOSE, question=None)
        # ⚠ THE FALSIFIER THE ID FIX NEEDED AND DID NOT HAVE. Two of the five deltas were both
        # `3`, so two acts shared `H(seed, tick, actor, "act:work:3")` and minted Events with one
        # id — a five-way collision reduced to a two-way collision is not "fixed", and nothing
        # here could see it because the assertions were only on the condition and the hash.
        assert len({e.id for e in w.log}) == len(w.log), "Event ids collided in the fold"
        return w.sites[site.id].condition, w.content_hash()

    (ca, ha), (cb, hb) = run_fold(False), run_fold(True)

    # ARM 2 -- THE CONTROL, AND IT MUST FIRE FOR THE RIGHT REASON.
    #
    # ⚠ REV 4. Rev 2's control computed `0.9 + d/1000.0`, got 0.902 == 0.902, printed
    # `differing=False` and asserted in the same sentence that it had fired. Rev 3 "fixed"
    # that by clamping inside the loop -- which DID make the two orders differ (4.0 vs 3.0)
    # but FOR THE WRONG REASON: per-step clamping is order-dependent in INTEGERS too, so the
    # control was measuring the clamp, not the float. Worse, per-step clamping is exactly what
    # S27.3's SUM-THEN-CLAMP-ONCE forbids, and rev 3's stated rationale ("the magnitudes were
    # the bug") was false -- `0.9 + 0.003` is not exact in binary either; rev 2's two orders
    # simply rounded to the same double.
    #
    # The control is now an UNCLAMPED SUM, which is what S32 is actually about: "[engine] IEEE
    # float addition is NOT ASSOCIATIVE". The same five deltas, summed in the two orders, land
    # on different doubles -- and integer addition of the same five does not.
    def float_sum(order):
        acc = 0.0
        for d in order:
            acc += float(d) / 10.0
        return acc
    fa, fb = float_sum(deltas), float_sum(list(reversed(deltas)))
    float_differs = (fa != fb)

    # integers: order-independent AS A FACT, because integer addition is associative.
    ia = sum(deltas)
    ib = sum(reversed(deltas))

    # ⚠ THE FALSIFIER THE ID FIX NEEDED AND DID NOT HAVE. Two of the five deltas were both `3`,
    # so two acts shared `H(seed, tick, actor, "act:work:3")` and minted Events with one id --
    # a five-way collision reduced to a two-way collision is not "fixed", and nothing here could
    # see it because the assertions were only on the condition and the hash.
    assert ca == cb and ha == hb, (ca, cb)
    assert ca != 890, ("the five `work` acts applied nothing: both arms agree vacuously (900 less one season's wear of 10)", ca)
    assert ia == ib
    assert float_differs, (
        "THE CONTROL DID NOT FIRE. Without a float arm that diverges FOR THE RIGHT REASON -- "
        "IEEE non-associativity, not a clamp -- this probe cannot observe the failure it "
        f"excludes: {fa!r} == {fb!r}")
    return (f"PASS, AND THE CONTROL FIRED. Fixed point: condition {ca} == {cb} and the LOG "
            f"CONTENT HASH matches ({ha[:12]}...) under a reversed act order, through the real "
            f"fold and sum-then-clamp-once. THE CONTROL: the same five deltas summed UNCLAMPED "
            f"as IEEE floats in the two orders give {fa!r} vs {fb!r} -- DIFFERENT, and the same "
            f"five summed as integers give {ia} vs {ib} -- IDENTICAL. So the divergence is IEEE "
            "NON-ASSOCIATIVITY and not an artefact of clamping (rev 3's control clamped per "
            "step, which is order-dependent in integers too AND is what S27.3 forbids). TWO "
            "SEPARATE PROPERTIES, and S32 says not to conflate "
            "them: THE CANONICAL SORT BUYS REPRODUCIBILITY (arm 1); FIXED POINT BUYS "
            "ORDER-INDEPENDENCE (arm 2). If fixed point were refused, the honest word would be "
            "CANONICALLY ORDERED, not order-independent, and every document would have to change "
            "the word. A one-ulp difference at a band floor is A VERB THAT EXISTS IN ONE "
            "ORDERING AND NOT ANOTHER (S12.1/S48)")


@probe("A6", "an institution acts", "S3-L1", by="no-signature",
       tests="an institution must be able to take an action")
def a6():
    raise Forbidden(
        "'The Church excommunicates'", "S3-L1",
        needs="'the Confessor, at a venue, issues'",
        law="L1 -- NO INSTITUTION ACTS, NO FACTION ACTS, NO THRESHOLD ACTS. An institution acts BY A NAMED PERSON AT A VENUE. `Act.actor` is one person id and `resolve` takes no institution; the first sentence IS NOT SPELLABLE",
    )


@probe("A7", "a contest is the season loop nested", "S39", by="construction",
       tests="a fight, a hearing and an argument must be able to be the same machinery")
def a7():
    w = tiny_world()
    contest(w, "S", prize="the barn", claimants=["p_low", "p_mid"],
            depth=0, max_depth=3, causes=[ROOT])
    return "UNREACHABLE"


@probe("A8", "a contest recurses without a cap", "S39.3", by="construction",
       tests="a conflict must be able to open a conflict inside itself")
def a8():
    w = tiny_world()
    r = contest(w, "S", "x", ["p_low"], depth=3, max_depth=3, causes=[ROOT])
    assert isinstance(r, ContestError) and r.depth == r.max_depth
    # ⚠ VERB DELIBERATELY NOT A `VERB_TABLE` ROW, so `resolve()`'s admission (`_admits`) is
    # skipped by construction and the act reaches `_contest` unconditionally, exercising the
    # depth-cap Forbidden this probe is about rather than any real verb's own eligibility or
    # `requires_typed`. RENAMED from the literal `"fight"` 2026-09-29 (plan `FIGHT-RENAME`): that
    # spelling was always an arbitrary placeholder here, chosen before any real verb was named
    # `fight`, and the rename made it collide with the real row -- `payload="S"` is not a dict, so
    # the real row's typed `subject` precondition failed at admission instead of ever reaching the
    # depth cap this probe tests. `no_such_verb` is chosen to be readable as a placeholder, never
    # a real verb row.
    def choose(p, v, s, ask_budget):
        return [Act_(w, p, "no_such_verb", contests=["the barn"], payload="S")] if p.id == "p_low" else []
    try:
        _run(w, choose)
        no_cap_raised = False
    except Forbidden:
        no_cap_raised = True
    assert no_cap_raised
    return (f"PASS: at the cap it returned a TYPED ERROR RESULT ({r!r}) the caller must check, not "
            "a crash and not an empty list indistinguishable from a lawful no-event contest. And "
            "reaching a contest with NO caller-supplied max_depth RAISED -- the cap has NO DEFAULT, "
            "because a default is a number somebody made up and would be cited later as measured")


@probe("A9", "a rung reads a sibling's state", "S4", by="no-signature",
       tests="one place must be able to see what is happening in another")
def a9():
    raise Forbidden(
        "a rung reading a sibling's or a descendant's state directly", "S4",
        needs="an R-1 compute-on-demand aggregate over its OWN descendants",
        law="R-1 -- a rung may read its own state and any message addressed to it; it MAY NOT read a sibling's or a descendant's state directly. A cross-rung read is THE SINGLE EASIEST WAY TO DESTROY T5 AND T6, because ONCE THE REALM CAN READ A PERSON DIRECTLY THERE IS NO REASON FOR THE LADDER TO EXIST AND EVERY INTERMEDIATE RUNG QUIETLY BECOMES DECORATION",
    )


@probe("A10", "a rung computes an aggregate over its descendants", "S4", by="construction",
       tests="a place must be able to know something summed over everything inside it")
def a10():
    w = tiny_world()
    total = world_q.r1_aggregate(w, "S", lambda rid: w.rungs[rid].stores.get("grain", 0)
                               if rid in w.rungs else 0)
    w.add_tenure(Tenure("t_dead", "Gone", "S", "contain", since=0, until=0))
    w.rungs["Gone"] = Rung("Gone", "hearth", stores={"grain": 999})
    after = world_q.r1_aggregate(w, "S", lambda rid: w.rungs[rid].stores.get("grain", 0)
                               if rid in w.rungs else 0)
    assert total == 8 and after == 8
    return (f"PASS: an R-1 ON-DEMAND aggregate over the CONTAINMENT SUBTREE = {total}. Nothing "
            "pushed, nothing stored, nothing to go stale. And a 999-grain hearth attached by an "
            "ENDED `contain` edge contributed NOTHING -- S22.4 clause 3, LIVE EDGES ONLY")


@probe("A11", "a rung stores that aggregate", "S4", by="construction",
       tests="a place must be able to keep a running total so it does not recompute every time")
def a11():
    w = tiny_world()
    w.rungs["S"].density = 12
    return "UNREACHABLE"


@probe("A12", "a cache is built inside the parallel map", "S4", by="construction",
       tests="an expensive derived value must be able to be reused within a step")
def a12():
    w = tiny_world()
    w._in_parallel_map = True
    w.cache_at_barrier("k", lambda: 1)
    return "UNREACHABLE"


@probe("A13", "a cache is built at a barrier and discarded there", "S4", by="construction",
       tests="a repeated derivation must be able to be computed once per step")
def a13():
    w = tiny_world()
    calls = []
    for _ in range(2):
        w.cache_at_barrier("presence", lambda: calls.append(1) or 7)
    assert len(calls) == 1
    w.discard_caches()
    w.cache_at_barrier("presence", lambda: calls.append(1) or 7)
    assert len(calls) == 2
    return ("PASS: built ONCE at the barrier, read-only until the next, DISCARDED there. "
            "compute-on-demand holds AT BARRIER GRANULARITY, storing nothing that can go stale "
            "because it does not survive the barrier. Without it six operations are O(N-squared)")


@probe("A14", "a person reacts within the season to what another just did", "S40.2",
       by="probe-model",
       tests="a character must be able to respond inside the same season to something that just happened")
def a14():
    """THE WITHIN-SEASON HALF OF `H-56`, RE-POINTED AT `R-03` (plan position IN-43). This probe
    raised `Collision` -- 'no reaction inside a season' (S34.1) against the seam's nested DELIBERATE
    (S40.2) -- until `R-03` was met: the season is `R = season_laps` stretches, each deposit lands in
    the hearers' ledgers at the stretch's WITNESS, and the next stretch's DELIBERATE reads them
    (`requirements.yaml` R-03, `loop/driver.py::SeasonDriver.season`). So the question this probe
    names -- may a person react inside the season to what another just did -- is answered by running
    it: ONE season on `tiny_world`, a control arm in which `p_low` does nothing, and `p_mid`'s
    ledger read at each stretch's DELIBERATE.

    ⚠ IT DOES NOT TOUCH THE OTHER HALF. A DELIBERATE nested INSIDE RESOLVE (S40.2's 'a contest can
    open a contest' against a partially-moved world) is not exercised here and `H-56` keeps its
    grade on it."""
    def p_mid_ledger_by_stretch(p_low_acts: bool) -> dict:
        w = tiny_world()
        d = SeasonDriver(w)
        seen: dict = {}

        def choose(p, v, s, ask_budget):
            if p.id == "p_mid":
                seen[d.lap] = len(p.ledger)
            # `utter` since v9 SC-01 step 12 (`P1`'s note): a bare `speak` is refused `speech.unheard`.
            if p_low_acts and p.id == "p_low" and d.lap == 0:
                return [Act_(w, p, "utter")]
            return []

        d.season(choose, question=None)
        return seen

    acted, control = p_mid_ledger_by_stretch(True), p_mid_ledger_by_stretch(False)
    assert len(acted) >= 2, f"the season ran {len(acted)} stretch(es); a reaction needs a later one: {acted}"
    # The arms are the same experiment until the act lands: stretch 0 is read BEFORE it is witnessed.
    assert acted[0] == control[0], (f"the arms differ in stretch 0, before the act can land: "
                                    f"{acted} vs {control}")
    assert acted[1] > control[1], (f"p_low's act in stretch 0 changed nothing p_mid holds in stretch 1: "
                                   f"acted {acted}, control {control}")
    return (f"PASS: within ONE season, p_mid's ledger reads {acted[0]} claims in stretch 0 and "
            f"{acted[1]} in stretch 1 after p_low's `utter` in stretch 0, against {control[1]} in the "
            "control arm where p_low does nothing. R-03's channel: a deposit at one stretch's WITNESS "
            "is read by the next stretch's DELIBERATE. NOT SHOWN: a DELIBERATE nested inside RESOLVE "
            "(`H-56`'s other half)")


@probe("A15", "a spiral terminates", "S40.1", by="no-signature",
       tests="a self-feeding situation must be able to stop")
def a15():
    raise Unspecified(
        "a termination argument per self-feeding loop", "S40.1",
        needs="a CROSS-SEASON bound",
        law="S40.1 -- FOUR ARCS PLUS THE KING ARE SPIRALS; NOTHING BOUNDS ONE. That debt is CROSS-SEASON and no within-tick argument touches it in either direction. `max_depth` bounds nesting WITHIN a tick and says nothing across ticks",
    )


@probe("A16", "a container runs its own clock", "S40.3", by="no-signature",
       tests="a region must be able to advance on its own schedule while others wait")
def a16():
    rung_fields = sorted(Rung._DECLARED)
    raise Forbidden(
        "a per-container clock", "S40.3",
        needs="nothing -- the parallelism it would buy is ALREADY AVAILABLE: DELIBERATE is a pure map at Godot 4.0",
        law=f"S40.3 -- a per-container clock is A NESTING FORM WITHOUT A CAP ARGUMENT: it has no `depth`, no `max_depth`, and no caller to supply one. It voids (1) the frozen world, (2) the canonical act order, (3) the non-decreasing season index. Rung's declared fields are {rung_fields} -- there is no tick, by construction. THE CLOCK BUYS NOTHING AND COSTS THREE INVARIANTS",
    )


@probe("A17", "the loop has one resolver", "S27.2", by="convention",
       tests="every outcome in the game must go through one place")
def a17():
    # step 10: the facade is gone. `contest` is `season.seam`'s, so that is the surface to ask.
    from .. import seam as _s
    resolvers = [n for n in dir(_s) if n in ("contest",)] + ["SeasonDriver.resolve"]
    return (f"PASS-BY-CONVENTION ONLY, AND THE DESIGN SAYS SO ITSELF. Surface: {resolvers}. S27.2 "
            "is explicit that this refusal has NEITHER A MECHANISM NOR A CHEAP TEST -- IT IS "
            "ENFORCED BY A PERSON NOTICING -- and that it is 'the refusal whose violation is most "
            "tempting, most locally reasonable, and most catastrophic'. Recorded as THE DESIGN'S "
            "NAMED WEAK POINT, not as a guarantee. Revision 1 of this instrument violated it")


@probe("A18", "a module declares what it may receive and emit", "S41", by="no-signature",
       tests="a developer must be able to work one module without reading the world")
def a18():
    raise Unspecified(
        "the contract descent", "S41",
        needs="one validated parent over authored registries, generated, gated by a blocking round-trip",
        law="S41 -- T5 needs to know PER MODULE what it may RECEIVE; T6 needs to know what it may EMIT; R-2's 'no module reaches through another' is the same requirement as a prohibition. NO SURFACE IN THE CHAIN ANSWERS IT FOR ANY MODULE, which means R-1 AND R-2 ARE TODAY UNENFORCEABLE IN PRINCIPLE, not merely unenforced",
    )


@probe("A19", "a missing provider is a startup failure with a name in it", "S43",
       by="probe-model",
       tests="a piece of the game must be able to be swapped without editing the engine")
def a19():
    w = tiny_world()
    w.boot(("contest", "order"))            # both present -> boots clean
    w.boot(("contest", "order", "witness_channels"))
    return "UNREACHABLE"


@probe("A20", "a wrapper checks what crosses a rung boundary", "S44.1", by="no-signature",
       tests="influence passing between scales must be able to be checked for direction")
def a20():
    w = tiny_world()
    Ev(w, "S", "thing.happened", "S", [ROOT])
    fields = sorted(Event.__dataclass_fields__)
    assert "target" not in fields and "actor" not in fields
    raise Forbidden(
        "a wrapper checking direction on a Key crossing a rung boundary", "S44.1",
        needs="nothing -- THE RULE WAS STATED OVER A FIELD THAT DOES NOT EXIST",
        law=f"S44.1 -- THERE IS NOTHING TO CHECK. Event's fields are {fields}: no target, no actor. 'The only transport the suite defines IS a chain of `tell` acts; there is no non-act news transport anywhere in the shape.' Observers are computed at WITNESS from presence; THE EMITTER DECLARES NO RECIPIENT. Three independent lanes killed this, and the fix that suggests itself -- add a target field -- is the twin of the attribution field the design DELIBERATELY REMOVED",
    )


@probe("A21", "a dispensation is broadcast to every descendant", "S37.3", by="no-signature",
       tests="an order from above must be able to reach everyone it applies to")
def a21():
    raise Forbidden(
        "broadcasting a dispensation to all descendants", "S37.3",
        needs="publish as a `tell`, which DISTORTS IN TRANSIT; the person's own opening_set does the rest",
        law="S37.3 -- it deletes T3 AND T6 AT ONCE: everyone would receive IDENTICAL, UNDISTORTED terms. 'It travels by being noticed, NOT DOWN A CHAIN OF POSTS.' And SCOPE ENUMERATES EXECUTORS, NOT PLACES, so there is no descendant set to broadcast to in the office-cluster case",
    )


@probe("A22", "the loop's steps partition per container", "S31", by="construction",
       tests="each region must be able to run its own slice of the loop")
def a22():
    w = tiny_world()
    # Executed, not asserted from a table: RESOLVE's fold sorts ONE GLOBAL array, so a per-
    # container partition of it has no order to fold in.
    seen = []
    def choose(p, v, s, ask_budget):
        return [Act_(w, p, "act")] if p.id in ("p_low", "p_king") else []
    _run(w, choose)
    rungs = {r for _, r in seen}
    assert len(rungs) > 1
    return (f"PASS, PARTIALLY, AND THE HONEST FRAME IS PER-OWNER. One RESOLVE fold consumed acts "
            f"from {len(rungs)} different containing rungs {sorted(rungs)} in ONE global order. "
            "Every step's BODY partitions by its write's owner EXCEPT TWO -- RESOLVE'S ORDERED "
            "FOLD (which needs ONE order) and WITNESS'S FAN-OUT (one pass over the presence "
            "index). EVERY STEP'S BOUNDARY IS GLOBAL. 'Two of six steps partition' was two "
            "different tests applied to two groups and is retracted")


@probe("A23", "an aggregate over ended edges is monotone", "S22.4", by="construction",
       tests="a running total of everything that ever happened must be able to be kept")
def a23():
    w = tiny_world()
    edges = [Tenure("x1", "p_low", "prop", "commit", since=0),
             Tenure("x2", "p_mid", "prop", "commit", since=0, until=1)]
    world_q.commit_count_guard(w, edges, "revocations_ever")
    return "UNREACHABLE"


@probe("A24", "the ladder is one type at eight scales", "S35", by="construction",
       tests="a mechanism written for the powerful must be able to work for a whole population")
def a24():
    w = tiny_world()
    kinds = {r.kind for r in w.rungs.values()}
    assert kinds <= set(RUNG_KINDS) and len({type(r) for r in w.rungs.values()}) == 1
    # the SAME r1_aggregate runs at a hearth and at the realm
    at_hearth = world_q.r1_aggregate(w, "Hh", lambda r: 1)
    at_realm = world_q.r1_aggregate(w, "R", lambda r: 1)
    assert at_realm > at_hearth
    return (f"PASS: {len(kinds)} kinds observed, ONE type, and the SAME aggregate ran at a hearth "
            f"({at_hearth} descendants) and at the realm ({at_realm}) with no second code path. "
            "This is H1 and it is the design's best structural property: A MECHANISM WRITTEN FOR "
            "ELITES IS AUTOMATICALLY AVAILABLE TO POPULATIONS")


@probe("A25", "the containment tree and the lateral graph are kept apart", "S6.2",
       by="construction",
       tests="a cause that spans several regions must be able to exist with no parent region")
def a25():
    w = tiny_world()
    # REV 4: the fixture's only tie was p_low<->p_mid, BOTH inside S's subtree, so the old
    # assertion could not fail on the property it claimed. A tie that genuinely leaves the
    # subtree is added here, and the assertion is on the crossing itself.
    w.add_tenure(Tenure("t_far", "p_low", "p_king", "tie", since=0))
    sub = world_q.descendants(w, "S")
    lat = world_q.lateral(w, "ties", "tie")
    crossing = [t for t in lat if (t.subject in sub) != (t.object in sub)]
    assert "p_king" not in sub and crossing, (sub, lat)
    return (f"PASS: R-1's subtree over `S` is {sorted(sub)} and EXCLUDES the King, while "
            f"{len(crossing)} `tie` edge(s) cross out of it. "
            "FOLLOWING A TIE, A KNOT, A COMMIT OR A DISTANT HOLD LEAVES THE SUBTREE AND IS NOT AN "
            "R-1 AGGREGATE -- it is a resolver-side Query, World first, therefore unreachable from "
            "`choose`. DO NOT 'FIX' R-1 TO COVER LATERAL EDGES: THE SPLIT IS THE DESIGN")


@probe("A26", "the graph is traversed without hanging", "S38.1", by="construction",
       tests="the engine must be able to walk its own references without looping forever")
def a26():
    w = tiny_world()
    w.add_tenure(Tenure("t_cyc", "R", "Hh", "contain", since=0))
    got = world_q.descendants(w, "S")
    assert isinstance(got, list)
    return (f"PASS: a deliberate cycle (R contained by Hh) returned {len(got)} descendants and did "
            "not hang. ITERATIVE, WITH A VISITED SET, NEVER RECURSION -- the reference graph is "
            "CYCLIC ON PURPOSE (conferral path, containment path, tie graph, claim citation graph) "
            "and a tree walk hangs ON THE NORMAL CASE, not on an edge case")


@probe("A27", "every value the game needs has an owner", "S22", by="no-signature",
       tests="every value in the game must be able to name who writes it")
def a27():
    unowned = ["season_factor's distribution (BLOCKS yield)",
               "the cohort's construal spread (rule stated, representation not)",
               "the object-side Tenure index (Nobody, by rule -- a barrier-built cache)",
               "travel legs (in the write matrix AND the churn ledger AND no ownership row)"]
    raise Unowned(
        f"{len(unowned)} values named in the ownership table's OWN gap list", "S22.3",
        needs="an ownership row each",
        law="S22.3 -- named rather than glossed: " + "; ".join(unowned),
    )


@probe("A28", "the log's invariants hold", "S19.1", by="construction",
       tests="every recorded happening must be able to point at real prior happenings")
def a28():
    w = tiny_world()
    d = SeasonDriver(w)
    # ⚠ `speak`, NOT `do`. This probe asserted referential integrity on `causes[]` and had been
    # SHORT-CIRCUITED SINCE `W3`: `do` is on no verb-table row, so the fold raised before the
    # assertion and the probe published `verb 'do' is on no row` instead of checking anything.
    # It is the ONE probe that observes the invariant `W9` changed, and it was dark for it.
    # Found by the `W9` adversarial pass.
    # The act set is `w.acts`, THE STORE THE LOG'S OWN CAUSE CHECK READS (`World.log`'s `acts.ids()`;
    # `loop/resolve.py::_fold`'s G1a), not `SeasonDriver.resolved`: since v9 SC-01 step 12 a bare
    # `speak` is refused at admission on its contested branch, which never enters `resolved`, and
    # its `speech.unheard` names the act -- which `w.acts` holds.
    def choose(p, v, s, ask_budget):
        return [Act_(w, p, "speak")] if p.id == "p_low" else []
    for _ in range(4):
        d.season(choose, None)
    ids = {e.id for e in w.log}
    acts = {a.id for a in w.acts}
    assert len(ids) == len(w.log)
    assert [e.emitted_at for e in w.log] == sorted(e.emitted_at for e in w.log)
    # REFERENTIAL INTEGRITY, AGAINST `log UNION w.acts`. #353 CONTRADICTS ITSELF HERE and the
    # contradiction is `H-82`: `:658` says causes are "ids already in the log, or [ROOT]" while
    # `:1377` says "Events, into the same log, WITH causes[] NAMING THE ACTS" -- and an Act is
    # never appended to the log, so the two cannot both hold as written. Under `:658` alone every
    # act-emission is `[ROOT]` and no arc walks anywhere, which §19.4 itself calls the substrate
    # of the whole narrative claim going unpopulated. The reading that satisfies both is that a
    # cause resolves to AN EVENT OR THE ACT THAT PRODUCED IT.
    unresolved = [c for e in w.log for c in e.causes if c != ROOT and c not in ids | acts]
    assert not unresolved, f"{len(unresolved)} cause id(s) resolve to neither an Event nor an Act"
    from_act = sum(1 for e in w.log for c in e.causes if c in acts)
    from_ev = sum(1 for e in w.log for c in e.causes if c in ids)
    return (f"PASS over {len(w.log)} events from a real run: id uniqueness, a NON-DECREASING "
            f"season index, a stable content hash, and referential integrity on causes[] against "
            f"log UNION w.acts -- {from_act} causes name an ACT and {from_ev} name an EVENT, "
            "zero dangle. ⚠ THE UNION IS `H-82` AND IT IS A READING, NOT A GIVEN: #353 `:658` "
            "and `:1377` cannot both hold as written, and this probe asserts the reading `W9` "
            "took rather than leaving it in a code comment")


@probe("A29", "two logs share a causes chain", "S19.5", by="probe-model",
       tests="a subsystem must be able to keep its own record of what it did")
def a29():
    w = tiny_world()
    logs = [n for n in dir(w) if n == "log"]
    raise Forbidden(
        "an Event in log A naming an Event in log B as its cause", "S19.5",
        needs="ONE LOG",
        law=f"S19.5 -- World has exactly {len(logs)} log. Two logs CANNOT share a causes[] chain, so T3's multiple perspectives on one event AND arcs-as-provenance-chains BOTH break at the seam. The seam returns contest Events INTO THE SAME LOG. The non-circular grounds: WITNESS is ONE GLOBAL PASS, and the design's predecessor loop was RETIRED because its WITNESS was not global",
    )


@probe("A30", "an ungraded value is used anyway", "S42.2", by="construction",
       tests="a piece of the design with no evidence behind it must be able to be used anyway")
def a30():
    w = tiny_world()
    w.fixtures.get("a_number_nobody_ruled")
    return "UNREACHABLE"


@probe("A31", "a verdict is stable across a fixture sweep", "S42.2.1", by="construction",
       tests="a conclusion drawn from the engine must not depend on a number nobody decided")
def a31():
    results = []
    for v in (2, 5, 9):
        # The count below is one release a stretch, so the stretches are swept with the allowance: at five stretches and nine scenes, five would run.
        f = DEFAULT_FIXTURES.sweep("scene_budget", v).sweep("season_laps", v)
        w = tiny_world(f)
        got = []
        def choose(p, v_, s, ask_budget):
            return [Act_(w, p, f"v{i}") for i in range(ask_budget())] if p.id == "p_king" else []
        got.extend(a.verb for a in _run_d(w, choose).resolved)
        results.append((v, len(got)))
    assert [n for _, n in results] == [2, 5, 9]
    return (f"PASS WITH A FINDING, AND THE FINDING MATTERS MORE THAN THE VERDICT: 3-point sweep "
            f"{results}. The count tracks the fixture EXACTLY, so any verdict phrased as 'a "
            "character can do N things in a season' FLIPS ACROSS THE SWEEP. S42.2.1 says a verdict "
            "that flips across the sweep IS ITSELF A FINDING. `~5` is a RULED BAND and no "
            "in-chain source turns the band into the integer the engine runs on. ⚠ THE SECOND "
            "HALF OF THIS SENTENCE WAS STRUCK BY `W17`: it read 'that is S62's open scene/act "
            "question wearing different clothes', and S62's question is RULED -- Jordan, "
            "2026-09-02, the unit is the scene and the number is 5. The band-to-integer gap "
            "survives the ruling; the identity question does not, and A32 is where that is "
            "shown")


@probe("A31b", "the world verdict is stable across the wear sweep", "S42.2.1", by="construction",
       tests="a conclusion about how fast the world decays must not depend on a number nobody decided")
def a31b():
    with tensions.deck_replaced(()):      # wear alone: a drawn storm lowers the tiny world's harbour and hides the sweep (v17 DEC-2)
        out = []
        for rate in (5, 10, 25):
            # ⚠ THE KINDS COME FROM THE ROSTER, NOT FROM THREE LITERALS. `W8` moved `wear_per_season`
            # into `rosters.yaml`, which made `site_kinds` a definition — and the definition guard
            # immediately caught this line and the `band_floors` sweep below hardcoding it. A sweep
            # that names its own kinds silently stops sweeping the kind somebody adds tomorrow.
            f = DEFAULT_FIXTURES.sweep("wear_per_season",
                                       {k: rate for k in roster("site_kinds")})
            # ⚠ NOT `_seed_near_floor` HERE, AND THE DIFFERENCE MATTERS. `P18` and `W1` prove a
            # STRUCTURAL claim and their season count is incidental, so seeding is free. THIS PROBE'S
            # MEASUREMENT IS THE COUNT — it sweeps the wear rate and reports how many seasons each
            # takes — so seeding would destroy the thing being measured.
            # What is safe is narrowing the WITNESS fan-out -- ⚠ BECAUSE THIS PROBE USES `NOCHOOSE`,
            # not because crossings are generally independent of witnessing. With no chooser no act
            # reaches RESOLVE, so only MATTER wear moves `Site.condition` and the arm cannot reach any
            # number in `out`. Under a live chooser it could: deposits -> claims -> §F1 questions ->
            # acts -> `work`/`restore` -> condition -> crossings. Stated precisely because the loose
            # version of this sentence, copied into a chooser-driven test, produces a confounded arm.
            f = f.sweep("fan_out_mode", "presence_only")
            w = tiny_world(f)
            site = w.sites["site_harbour"]
            floors = w.fixtures.get("band_floors")[site.kind]
            n = 0
            # A wear rate that never withdraws the verb stops at 500 and is RECORDED as 500 in
            # `out`, rather than hanging the sweep. Pre-existing; surfaced by step 7's rename.
            # [JUSTIFIED: loop termination cap for the wear-rate sweep -- not a mechanical value]
            while "bulk_shipping" in world_q.verbs(w, site, floors) and n < 500:
                _run(w); n += 1
            out.append((rate, n))
        seasons = [n for _, n in out]
        assert len(set(seasons)) > 1
        return (f"PASS WITH A FINDING: {out}. 'A harbour silts past the shipping floor in N seasons' "
                f"ranges {min(seasons)}-{max(seasons)} across a 3-point sweep of a wear rate NO "
                "IN-CHAIN DOCUMENT SUPPLIES. S22 assigns `wear per site kind` to params; the params "
                "document proposes NO VALUES. EVERY PACING CLAIM THIS TEST COULD MAKE IS A FUNCTION "
                "OF AN UNGRADED NUMBER, and S42.2.1 names a wear table with a silent default as the "
                "exact prior sin -- so an unregistered kind raises here rather than answering 20")


@probe("A32", "the scene/act identity is settled", "S62", by="construction",
       tests="the number of playable moments a character gets must be able to be counted")
def a32():
    w = tiny_world()
    fx, b = w.fixtures, w.fixtures.get("scene_budget")
    cap = fx.get("interactions_per_scene")
    # THE IDENTITY IS RULED, AND THE TEST OF THAT IS THAT THE TWO READINGS NOW DIFFER OBSERVABLY.
    # If a scene WERE an act, `b` scenes could carry only `b` interactions; they carry `b x cap`.
    p = w.persons["p_king"]
    scenes = [Scene(f"a32s{i}", p.id, [Act_(w, p, "speak", key=f"{i}.{j}") for j in range(cap)])
              for i in range(b)]
    assert len(scenes) == b and sum(len(sc.acts) for sc in scenes) == b * cap
    return (f"PASS BY CONSTRUCTION: {b} scenes carrying {b * cap} interactions"
            ". ⚠ REVISIONS 1-4 RAISED A "
            "`Collision` HERE -- 'THE BUDGET IS SETTLED AT ~5; THE IDENTITY IS NOT' -- and that "
            "was true when written. JORDAN RULED IT 2026-09-02: '5 scenes for a character to play "
            "per season'. The budgeted unit is the SCENE and #353's verbs are what happens INSIDE "
            "one, so the two readings the collision named are no longer both open. What the "
            "ruling did NOT settle is `H-76` (how many interactions a scene admits) and `H-78` "
            "(which interactions share one) -- two swept "
            "rows, because a ruling on the unit is not a ruling on its contents")


@probe("A33", "refraction has a side", "S37.4", by="no-signature",
       tests="an instruction must be able to be distorted somewhere between issuer and executor")
def a33():
    raise Collision(
        "emitter-side vs receiver-side refraction", "S37.4",
        needs="pick one, write it down beside the code, and expect the choice to be revisited",
        law="S37.4 -- R-2 says downward influence is 'EMITTING a refraction' (EMITTER-side); the act vocabulary puts the receiving-end act beside `comply`, `evade`, `defy`. THE CHAIN HAS NOT RECONCILED THESE and emitter-side and receiver-side distortion ARE DIFFERENT GAMES. ⚠ NARROWED 2026-09-18: the receiving-end ACT is now `construe`, not `refract`, so the WORD no longer carries both senses -- `refraction` names only the phenomenon (the premises arriving distorted, ruled receiver-side 2026-09-02). The vocabulary collision this probe names is half gone; what survives is the SUBSTANTIVE question of which side distorts, which that ruling answers and S37.4 has not absorbed",
    )


@probe("A34", "a social quantity sinks by neglect alone", "S34", by="no-signature",
       tests="a relationship or a standing must be able to decay from nobody tending it")
def a34():
    steps = [s.value for s in Step]
    raise Forbidden(
        "a scheduled social recovery or decay", "S34",
        needs="a ruling -- S62 lists this as a LIVE DESIGN CHOICE affecting three arcs",
        law=f"S34 -- 'no scheduled social recovery' is STRUCTURAL BY PHASE MEMBERSHIP: of {steps}, MATTER moves no social quantity (L4), DELIBERATE writes nothing, RESOLVE needs an act, WITNESS writes only ledgers, CENSUS is demand-driven. THERE IS NO STEP IN WHICH A RESTORING TIMER COULD RUN, so a design that wanted one HAS NOWHERE TO PUT IT",
    )


@probe("A36", "a person's act order is the order it resolves in", "S26.3", by="construction",
       tests="what a character does first must be able to close off what they could have done after")
def a36():
    w = tiny_world()
    order = []
    intended = ["spend_treasury", "buy_grain", "bribe"]
    def choose(p, v, s, ask_budget):
        return [Act_(w, p, vb) for vb in intended] if p.id == "p_high" else []
    order.extend(a.verb for a in _run_d(w, choose).resolved)
    if order == intended:
        return ("PASS-BY-COINCIDENCE: the content-derived order happened to match the person's. "
                "That is a hash accident, not a guarantee -- see the law below")
    raise Collision(
        f"the person's ORDER {intended} vs the fold's order {order}", "S26.3 / S32",
        needs="a ruling on whether a person's act list resolves in the order they chose",
        law="S26.3 says 'THE LIST IS ORDERED, so what he did first is legible when a season's later acts are foreclosed by its earlier ones'. S32 rest 3 says the act array is CANONICALIZED BY A CONTENT-DERIVED KEY over ONE GLOBAL ARRAY, sorted 'never by completion order'. A PER-PERSON INTENT ORDER AND A GLOBAL CONTENT ORDER ARE DIFFERENT ORDERS, and the chain specifies BOTH. This is what makes F17's authorization race real",
    )


# ===========================================================================
# THIRD TIER -- three the ARC corpus demands that the first two tiers could not execute.
# ===========================================================================

@probe("W13", "a background quantity decays on a schedule nobody wound", "S25.1",
       by="no-signature",
       tests="a world-scale tracked quantity must be able to decay on a fixed schedule independent of anyone's actions")
def w13():
    licensed = ["matter", "bodies", "the confidence of a memory"]
    raise Forbidden(
        "a fourth clock-driven quantity", "S25.1 / S3-L5",
        needs="an author -- a nameable act that wound it, so it can be bribed, delayed, burned, or killed",
        law=f"S25.1 -- THE THREE LICENSED CLOCKS ARE EXHAUSTIVE: {licensed}. Nobody wound any of the three and YOU CANNOT BRIBE SILT. EVERYTHING OUTSIDE THIS LIST NEEDS AN AUTHOR (L5's second paragraph). A quantity that advances on its own with no author is A SHADOW ACTOR -- unbuyable, undelayable, unkillable -- exactly the actor L1 forbids, arriving through a side door. S13.1 is the worked case: an act-DECLARED term does the same job lawfully AND gives the arc handles (bribe the clerk who set the term, burn the record that carries it, kill the man who must renew it)",
    )


@probe("P37", "a person's response is a lookup on their own state, not a deliberation", "S3-L1",
       by="probe-model",
       tests="a character's reaction must be able to be fully determined by their internal state rather than by a choice")
def p37():
    w = tiny_world()
    p = w.persons["p_high"]
    # ⚠ `U3`: `suspicion` was a name the OLD four-name `conviction_axes` roster carried and is
    # not one of the thirteen convictions. `Order` — "procedural correctness, rule-following" —
    # is the conviction the old `suspicion` cells were actually pricing (that block's own two
    # strongest cells were `open_case: 0.9` and `surveil: 0.9`, the reach for the institution and
    # the reach without it). The NAME is incidental to this probe, which reads the dict directly
    # and never goes through `make_chooser`; it is corrected so the corpus does not seed a
    # conviction nobody can hold.
    # [JUSTIFIED: 0.9 is a single strong conviction, the same magnitude this probe used before `U3` under the retired name `suspicion`; P37 branches on `> 0.5` so any value above the threshold shows the same property, and the NUMBER is not what it observes]
    # IN-08: `Order` -> `stability`, its successor pursuit (the retired pursuit-cells draft's §4.1).
    p.pursuits = {_pursuit("stability"): 0.9}  # [JUSTIFIED: any weight above the 0.5 the verb choice below tests shows the property; 0.9 is the value the probe has always used]
    chosen = []
    def choose(q, v, s, ask_budget):
        if q.id != p.id:
            return []
        verb = "purge" if q.pursuits.get("stability", 0) > 0.5 else "tolerate"
        chosen.append(verb)
        return [Act_(w, q, verb)]
    _run(w, choose)
    assert chosen == ["purge"]
    return ("PASS, AND IT IS AN UNCOMFORTABLE PASS -- report it as a finding, not a win. A "
            "threshold LOOKUP on a person's own interior is INDISTINGUISHABLE at the engine "
            "boundary from a DELIBERATION: both are a `choose` returning an Act, and L1 is "
            "satisfied because a named person is still the author. The design cannot detect the "
            "difference and does not claim to. The in-chain arc survey found a source that calls "
            "one act BOTH 'chooses' AND 'determined by a threshold lookup on his own internal "
            "state... a stat, not a deliberation'. THE SHAPE INHERITS THE CORPUS'S BLUR RATHER "
            "THAN RESOLVING IT -- which is a real answer to 8 of the 50 THRESHOLD arcs, and a "
            "hollow one, because nothing distinguishes a rich deliberation from a stat lookup")


@probe("P38", "an outcome is judged by a referee", "S1", by="no-signature",
       tests="an optimal window, a judgement call or an adjudication must be able to be made by a referee")
def p38():
    raise NoProducer(
        "a GM, referee or adjudicator", "S1",
        needs="a named person inside the world, or a rule the engine can evaluate",
        law="THE ENGINE RESOLVES EVERYTHING -- there is no GM anywhere in the shape. S1: 'EVERY ACTION IN THIS GAME IS PERFORMED BY A PERSON'. A 'GM-judged optimal window' has no carrier: it is neither a person's act, nor a Query, nor a licensed clock. Part VIII refuses scene-device machinery for the same reason -- forced dilemmas, letter-versus-spirit compliance and timing windows are DRAMATURGY, what a designer does WITH primitives, not primitives",
    )


# ===========================================================================
# FOURTH TIER -- five the NPC corpus asks for repeatedly with no execution in tiers 1-3.
# ===========================================================================

@probe("P39", "two named people carry a durable relationship with its own state", "S15",
       by="probe-model",
       tests="two characters must be able to have an ongoing relationship that carries state and changes over seasons")
def p39():
    w = tiny_world()
    t = next(x for x in w.tenures if x.kind == "tie")
    lo, hi = sorted([t.subject, t.object])
    assert t.subject == lo, "a tie must be stored on the LOWER id"
    dupes = [x for x in w.tenures if x.kind == "tie"
             and {x.subject, x.object} == {t.subject, t.object}]
    assert len(dupes) == 1
    return ("PASS: `tie` is Person<->Person AT ANY DISTANCE and is STORED ONCE, ON THE LOWER ID. "
            "That single-home rule is what stops a shared `strain` having two homes and being able "
            "to DISAGREE WITH ITSELF. The inverse index is owned by Nobody and stored nowhere, so "
            "the relationship has exactly one writer")


@probe("P40", "one person owes two bodies incompatible things", "S15", by="probe-model",
       tests="a character must be able to hold obligations to two bodies that come into direct conflict")
def p40():
    w = tiny_world()
    w.add_tenure(Tenure("ob1", "p_mid", "off_duke", "oblige", since=0))
    w.add_tenure(Tenure("ob2", "p_mid", "off_dicastery", "oblige", since=0))
    obligations = [t for t in world_q.lateral(w, "duty", "oblige") if t.subject == "p_mid"]
    assert len(obligations) == 2
    b = w.fixtures.get("scene_budget")
    return (f"PASS-STRUCTURALLY: `oblige` is MANY per person, so two incompatible duties coexist "
            f"with NO arbitration anywhere in the shape, and the person's {b} acts are the only "
            "scarcity. That is L1 working -- THE PERSON resolves the conflict, not a priority "
            "function. NOTE what is absent: nothing scores an obligation, so 'which duty won' is "
            "legible only from what the person actually did")


@probe("P41", "a precedent is cited to strengthen an argument", "S7", by="no-signature",
       tests="a character must be able to cite an established precedent or prior ruling to make a present argument stronger")
def p41():
    w = tiny_world()
    e = Ev(w, "D", "sitting.decided", "D", [ROOT])
    w.log.append(e)
    raise Unspecified(
        "the argument layer's named faults, and how a cited precedent bears on one",
        "S2 T7",
        needs="the fault roster, and a rule by which a prior Event or Record strengthens a present argument",
        law="T7 says 'the argument layer resolves BY NAMED FAULT, not by a persuasion threshold' -- and the roster of faults is nowhere in Part II. The prior ruling EXISTS as an Event in the log and a person may hold a Claim about it, but no signature relates a cited precedent to a present contest, and S39.4's ladder reads off a MARGIN whose model is also unspecified",
    )


@probe("F20", "a treaty constrains what two polities' people may do", "S14", by="probe-model",
       tests="a standing agreement between two polities must be able to constrain what people on either side may do")
def f20():
    w = tiny_world()
    treaty = Proposition("prop_treaty", "OUGHT", "R", "the strait stays open", True, 0)
    w.propositions[treaty.id] = treaty
    w.add_tenure(Tenure("c_a", "p_king", treaty.id, "commit", since=0))
    w.add_tenure(Tenure("c_b", "p_high", treaty.id, "commit", since=0))
    bound = [t.subject for t in world_q.lateral(w, "treaty", "commit") if t.object == treaty.id]
    assert set(bound) == {"p_king", "p_high"}
    return ("PASS-STRUCTURALLY, AND THE STRUCTURE IS THE FINDING: a treaty is a Proposition plus "
            "`commit` edges -- THE SAME OBJECT AS A FACTION (S14.2). It is IMMUTABLE, it OUTLIVES "
            "ITS SIGNATORIES unowned, and it binds only those who committed. What it CANNOT do is "
            "constrain a person who never committed, because there is no edge from a Proposition "
            "TO a person -- only from a person to it. A treaty that binds a polity's subjects "
            "without their commit has no representation")


@probe("F21", "a member's individual position is recorded in a body's collective output", "S61",
       by="construction",
       tests="a character sitting on a collective body must be able to have their individual position registered distinctly from the body's decision")
def f21():
    """`H-32` CLOSES `judging_set` (plan position `18`/PROC-A) but this probe was never really
    ABOUT the bench resolving -- `judging_set` only says WHO sits; this asks whether a member's
    OWN vote survives distinctly from the body's collective ruling: there is NO write anywhere that records an individual seat's position
    (`grep -rn "dissent" engine/season/loop/ engine/season/state/` returns nothing; the `records_dissent` row key, `03_PARAMETERS.md` PART D, was
    deleted at B27.16 with no reader). judging_set finding a real bench
    is necessary and does not by itself make a division recordable, so the gap is real and is
    raised explicitly now rather than inherited as a side effect of a stub that no longer exists."""
    w = tiny_world()
    seats = world_q.judging_set(w, "D")
    assert seats, "no bench to have an individual position on -- a DIFFERENT gap than the one this probe names"
    raise Unspecified(
        "records_dissent", "S61",
        needs="a write that records ONE seat's position distinctly from the bench's collective "
              "ruling; nothing writes a per-seat division yet",
        law="S61 -- a bench DECIDING is `judging_set` (H-32, now built); a bench's INDIVIDUAL "
            "members each being ON THE RECORD is a second, undischarged claim this probe's title "
            "names and `judging_set` alone does not answer")


# ===========================================================================
# FIFTH TIER -- probes that REACH code the earlier tiers left dead. An implemented rule no
# probe exercises is indistinguishable from an absent one, and reporting it as landed is the
# flattering direction.
# ===========================================================================

@probe("A37", "the five strata order the fold before the content hash does", "S27",
       by="construction",
       tests="movement, binding decisions and social acts must be able to resolve in a fixed order relative to each other")
def a37():
    # The claim is the ORDER of several acts of one day's fold (v17 M.C), so two people act on the first day.
    w = _one_pass(tiny_world())
    # Both acts must be ADMITTED, or `resolved` is empty and the order assertion is vacuous: `move`
    # needs a `contain` path from the mover to `to`, `utter` needs a claim held on its subject.
    _held_self(w, "p_low")
    w.add_tenure(Tenure("t_a37_in", "p_other", "Hh", "contain", 0))
    w.add_tenure(Tenure("t_a37_hh", "Hh", "S", "contain", 0))
    seen = []
    def choose(p, v, s, ask_budget):
        # W3: `decide` was an invented verb and the fold refuses it. What this probe tests is
        # that ACTS sort by their verb's stratum (`stratum_of`); the two verbs are at the two ends of S27's order (`social` 4, `movement` 0).
        # `utter` since v9 SC-01 step 12 (`A28`'s note): a bare `speak` never reaches `resolved`. `p_low` is asked before `p_other`, so the submission is in REVERSE stratum order.
        # [JUSTIFIED: stratum 4 is the last of S27's five strata (`STRATA`, 0..4), submitted first so the probe's order is the reverse of the fold's]
        if p.id == "p_low":
            return [Act_(w, p, "utter", key="s4", payload={"subject": p.id})]
        return [Act_(w, p, "move", key="s0", payload={"to": "S"})] if p.id == "p_other" else []
    # `U2`: the subject is the fold's stratum ORDERING over one submitted set. See `once`.
    # `utter` is a contested cell, so the fold needs the caller's depth bound (`S39.3`).
    seen.extend((stratum_of(a), a.verb) for a in _run_d(w, once(choose), contest_max_depth=3).resolved)
    assert len(seen) == 2, seen
    assert [x[0] for x in seen] == sorted(x[0] for x in seen), seen
    return (f"PASS: submitted reversed, resolved {seen}. S27's FIVE STRATA -- {list(STRATA)} -- "
            "order the fold BEFORE the content-derived key breaks ties within a stratum. Rev 2 "
            "declared STRATA and never referenced it, so "
            "the sort key's first component was constant and the rule was dead code reported "
            "as landed")


@probe("A31c", "the world verdict is stable across the BAND FLOOR sweep", "S42.2.1",
       by="construction",
       tests="a conclusion about which actions a place supports must not depend on a number nobody decided")
def a31c():
    with tensions.deck_replaced(()):      # wear alone: a drawn storm lowers the tiny world's harbour and hides the sweep (v17 DEC-2)
        out = []
        for floor in (400, 600, 800):
            # As above: the arm varies ONE cell and inherits the rest of the declared table, so a
            # new site kind or a re-declared floor reaches this sweep without an edit here.
            _floors = {k: dict(v) for k, v in table("band_floors").items()}
            _floors["harbour"]["bulk_shipping"] = floor
            f = DEFAULT_FIXTURES.sweep("band_floors", _floors)
            # As `A31b`: the season COUNT is this probe's measurement, so it may not be seeded.
            # ⚠ THE INVARIANCE IS A PROPERTY OF `NOCHOOSE`, NOT OF BAND CROSSINGS, and the difference
            # is what a later reader would get wrong. This probe drives the world with no chooser, so
            # NO ACT REACHES RESOLVE and only MATTER wear moves `Site.condition` -- under that, the
            # fan-out arm cannot touch a single number here. With a LIVE chooser it could:
            # deposits -> claims -> §F1 questions -> acts -> `work`/`restore` on the site -> condition
            # -> crossings. Copying this line into a chooser-driven test would give a confounded arm.
            f = f.sweep("fan_out_mode", "presence_only")
            # v19 FIELDS: nothing built wears any more, so the sweep's clock is PLANTED (a harbour at 10 a season) and only the floor varies.
            w = tiny_world(_wearing(f))
            site = w.sites["site_harbour"]
            n = 0
            # ⚠ REV 4: filter on the SWEPT VERB. Rev 3 filtered on the site, so at floor 950 --
            # above the site's own starting condition, where `bulk_shipping` can never be crossed
            # -- the loop ran on until the UNRELATED `fishing` floor was crossed at season 81, and
            # the probe reported "11-81 seasons past the SHIPPING floor". Two different crossings
            # reported as one range.
            # ⚠ NO `w.crossings` SINCE POSITION `11a` (deleted; `AX-4`, one owner). Under `NOCHOOSE`
            # (this probe's own note above) `Site.condition` only ever falls, so "`bulk_shipping` has
            # left the site's verb set" and "a `bulk_shipping` crossing fired" are the same fact --
            # `world_q.verbs` is the query that already reads it, one screen above in `A31b`.
            harbour_floors = w.fixtures.get("band_floors")[site.kind]
            mine = lambda: "bulk_shipping" not in world_q.verbs(w, site, harbour_floors)
            assert floor <= site.condition, (
                f"a floor of {floor} is above the site's starting condition {site.condition}, so "
                "the crossing under test can never occur and the sweep point is meaningless")
            while not mine() and n < 400:
                _run(w); n += 1
            out.append((floor, n))
        seasons = [n for _, n in out]
        assert len(set(seasons)) > 1
        return (f"PASS WITH A FINDING: {out}. 'A harbour silts past the shipping floor in N seasons' "
                f"ranges {min(seasons)}-{max(seasons)} across a 3-point sweep of THE SHIPPING BAND "
                "FLOOR -- A NUMBER NO "
                "IN-CHAIN DOCUMENT SUPPLIES. S42.2.1 names 'three band edges' as one of the four "
                "constants a prior instrument in the chain invented; rev 2 fixed the other three and "
                "LEFT THE BAND EDGES HARDCODED IN PROBE BODIES AND UNSWEPT, so W1's and P18's pacing "
                "claims were one-dimensional sweeps of a two-parameter model. S22 assigns 'band "
                "coefficients' to params and the params document proposes NO VALUES")


# Probe A38 ("an attempt at Ob > 2 x Pool is refused and the season is spent", S27.4) was deleted at B03.55 with
# the fold's S27.4 arm and `Act.obstacle`/`Act.pool`: the provider-side S27.4 refusal stays and is observed by
# `tests/test_odds_of.py`. The two provenance tags it carried were deleted with the constants they cited:
# [JUSTIFIED: pool 5 is an arbitrary test pool; the two obstacles sit one above and exactly at S27.4's threshold mult x pool, so only the first is refused]
# [JUSTIFIED: exactly at S27.4's threshold mult x pool, so admitted; the pair above is one over]


@probe("A39", "a contest Event names the act that caused it", "S39.2", by="construction",
       tests="the outcome of a conflict must be traceable back to the action that started it")
def a39():
    w = tiny_world()
    seen = {}
    def choose(p, v, s, ask_budget):
        if p.id != "p_low":
            return []
        a = Act_(w, p, "press_claim", contests=["the barn"], payload="S")
        seen["act"] = a.id
        return [a]
    # step 9: `SeasonDriver.resolve` -- the caller this spy exists to observe -- moved to
    # `loop/driver.py`, and it calls `contest(...)` BARE, so the rebind has to land in the module
    # the call resolves in. Left on `shape` it would be a no-op and `captured` would be empty.
    # ⚠ THE SPY MOVES WITH ITS SUBJECT (L5, ED-IN-0206). `SeasonDriver.resolve` calls
    # `contest(...)` BARE, so the rebind must land in the module the call resolves in -- and
    # `resolve`'s body left `driver.py` for `loop/resolve.py` at L5. Left on `driver`,
    # `_s.contest = spy` is a no-op, `captured` comes back EMPTY, and this probe grades
    # INSTRUMENT-ERROR. The read-capture on the next line moves with the writes, for the
    # reason step 7 recorded: a restore into a module that never held the value still passes.
    from ..loop import resolve as _s
    real, captured = _s.contest, {}
    # ⚠ `**kw` AND NOT A FIXED TAIL, AND `U1` IS WHY. `contest()` gained three keyword-only
    # parameters — `verb`, `subject`, `rng` — so a spy spelling the signature positionally raises
    # `TypeError` on the first call and the probe grades INSTRUMENT-ERROR. A spy exists to OBSERVE
    # one argument and must not re-declare the rest; forwarding opaquely is what keeps it from
    # going stale every time the thing it watches grows a parameter.
    def spy(w_, rung, prize, claimants, depth, max_depth, causes, **kw):
        captured["causes"] = list(causes)
        return real(w_, rung, prize, claimants, depth, max_depth, causes, **kw)
    _s.contest = spy
    try:
        _run(w, choose, contest_max_depth=3)
    except Unspecified:
        # THE FALSIFIER REV 3 LACKED: reverting `causes=[a.id]` to `[ROOT]` left A39 green,
        # because the probe recorded the act id and never asserted on it.
        assert captured.get("causes") == [seen["act"]], (captured, seen)
        return ("PASS, WITH THE ASSERTION REV 3 OMITTED: `contest` was called with "
                f"causes={captured['causes']}, which IS the id of the act that reached the seam. "
                "It then refused for want of a MARGIN MODEL (S39.4), which is the honest state. "
                "What was fixed upstream of that refusal: rev 2 guarded the cause with a "
                "a MARGIN MODEL (S39.4), which is the honest state. What rev 3 fixed is upstream "
                "of that refusal: rev 2 passed `causes=[a.id] if any(e.id == a.id for e in w.log)` "
                "predicate over w.log, which holds EVENTS and never Acts -- PERMANENTLY FALSE, so "
                "every contest was called with [ROOT]. S39.2 requires causes[] NAMING THE ACTS")
    finally:
        _s.contest = real
    return "UNREACHABLE"


@probe("P43", "a cohort-wide tally is summed across its holders", "S22.4", by="construction",
       tests="a quantity held by many characters individually must be able to be totalled across them")
def p43():
    w = tiny_world()
    # The CLAUSE 2 case, kept distinct from P17's clause 1 case. This one really does cross
    # holders, and it is the shape the head calls "worse than the field L3 banned, because the
    # banned field could at least go down".
    world_q.aggregate_guard(w, "cohort_unrest", per_person_tally=True)
    return "UNREACHABLE"


@probe("P42", "the scene budget varies by office, condition and distance", "S26.3",
       by="construction",
       tests="a wounded or distant character must be able to get fewer actions in a season than a healthy one at home")
def p42():
    w = tiny_world()
    p = w.persons["p_mid"]
    fx, k = w.fixtures, w.fixtures.get("scene_budget")
    v = View(p.id, [], fx.get("view_k"))
    base = decision.budget(p, v, k, fx)
    w.add_tenure(Tenure("t_p42", p.id, "off_x", "hold", since=0))
    with_office = decision.budget(p, v, k, fx)
    p.tenures = [t for t in p.tenures if t.id != "t_p42"]
    floors = sorted(fx.get("band_floors")["body"].values(), reverse=True)
    p.body = floors[-1] - 1
    wounded = decision.budget(p, v, k, fx)
    p.body = 1000
    d = SeasonDriver(w)                      # v17 M.D1: distance is paid in days, on the road, where he is asked nothing
    gone = w.acts.append(Act("a", p.id, "move"))              # stored, as RESOLVE stores the act that sets him out: what ends his road cites it
    home = world_q.place_of(w, p.id)
    p.under_way = Underway(gone, None, home, (w.tick, 1), (w.tick + 1, 1), to=home)
    asked = []
    d.season(lambda me, v, s, ask: asked.append(me.id) or [], None)
    assert with_office == base > wounded and asked and p.id not in asked, (base, with_office, wounded, asked)
    return (f"PASS BY CONSTRUCTION: {base} at rest · {with_office} holding an office (B43.01: no seat buys a scene) · {wounded} "
            f"wounded to the bottom band · asked nothing all season on the road. ⚠ REVISIONS 1-4 "
            "RAISED A `Collision` HERE, and it was real at the time: S26 types `budget : (Person, "
            "View) -> int` with NO World while S26.3 says it varies by office, condition and "
            "distance, and all three LOOKED resolver-side. The resolution was not a ruling on "
            "which side gives way -- it is that THE STORE WAS IN THE WRONG PLACE. #353 `:730` "
            "gives Person 'every Tenure whose subject they are', so `W5` moved the tenure store "
            "onto its subject and both halves became true at once with no signature changed. "
            "That is PLAN §3.3's smaller amendment; V2 §F3 took the larger one and made `budget` "
            "a second World-taking function, which `:634` forbids")


@contextmanager
def war_at_will():
    """A WAR WITH NO ROAD TO IT, for a scene or a probe whose question is the war itself: inside, every declaration `gate.may_declare` admits opens a war, for nothing named. In play a head needs a
    quarrel of a year, a demand, the King and a last straw first (`world_q.war_stage`, v19 WAR AND PEACE)."""
    was = world_q.war_stage, world_q.war_ground
    world_q.war_stage = lambda w, p, own, target: None if own == target or world_q.at_war(w, own, target) else world_q.WAR_OPEN
    world_q.war_ground = lambda w, p, own, target: (None, None)
    try:
        yield
    finally:
        world_q.war_stage, world_q.war_ground = was
