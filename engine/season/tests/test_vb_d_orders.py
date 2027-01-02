"""B21.54 (`14_VERBS_BINDING_D` commit D1; A-21, A-22): WHAT A WRIT ORDERS IS A PROPOSITION.

`issue` declares `referent_class: Proposition`, and `queries/world_q.py::questions_for` stamps the Propositions a person
is committed to as an OUGHT (`ambitions`, the one owner) beside the ones he has heard of, so `issue`'s `subject` -- the
writ's `terms` -- binds a Proposition and never a person. The writ's `terms` was a person before this (a warrant read off
it would have the holder arrest himself); the declared widening is that `argue` forms on the same ids, and `commit` does not
(`rosters.yaml: held_edge_declines`).

Each function reads the formed set of `build_realm(1)`'s whole cast through the real `questions_for` and `opening_set`
(seconds, no season run); the seeded two-season readings are commit-body readings (`aperture 2 0` and `2 1`), never here.
The ambition Propositions are given a claim in their holder's ledger (`issue`'s `terms` conjunct forms only on a
Proposition its issuer holds a claim of), the deposit a heard utterance leaves.
"""
import pytest

from engine.season.boot.realm import build_realm
from engine.season.decision import assemble
from engine.season.decision.options import opening_set
from engine.season.queries import world_q
from engine.season.queries.person_q import commanded_read
from engine.season.queries.person_q import known_persons
from engine.season.tests._gov_fixtures import see
from engine.season.state.carriers import Claim

import pytest

pytestmark = pytest.mark.notice_off      # R07.fi B98.18: `notice_arm` ships `on`; this file reads what a bystander deposits


@pytest.fixture
def realm():
    return build_realm(1)


def _formed(w, verbs, hold_claims, seen=False):
    """`(verb, class of subject, subject is one of his ambitions)` for each formed Candidate of `verbs`, over every person of
    `w`; `hold_claims` gives each person a heard claim of each of his ambitions first, `seen` a firsthand sighting of every person he knows
    (B49.04 shipped `telling_hearers` at `seen_since_move`: a teller addresses only a man he has seen since he moved)."""
    out = []
    for pid, p in w.persons.items():
        ambs = world_q.ambitions(w, p)
        if seen:
            for other in list(known_persons(p.ledger, pid)):
                see(w, pid, other, when=w.tick)
        if hold_claims:
            # B21.55: `issue` fans over the persons he reads as commanded (`commanded_read`), so he reads every other person as sworn
            # here -- D1 observes the writ's `terms`, not whom the seat may address.
            for j, other in enumerate(w.persons):
                p.ledger.append(Claim(f"c_d1_sworn_{pid}_{j}", pid, other, "duty.taken", True, w.tick, "firsthand", 100, "own"))
            for i, a in enumerate(ambs):
                p.ledger.append(Claim(f"c_d1_{pid}_{i}", pid, a, "proposition.uttered", True, w.tick, "firsthand",
                                      100, "own", doer="p_not_himself"))
        for q in world_q.questions_for(w, p):
            for c in opening_set(p, assemble(p, q, 12), q, w.fixtures):
                if c.verb in verbs:
                    out.append((c.verb, w.class_of(c.subject), c.subject in ambs))
    return out


def test_d1_no_writ_terms_name_a_person(realm):
    """G D1: every `issue` the cast can form has a Proposition as its `terms`; and the ones formed are on ambitions."""
    formed = [f for f in _formed(realm, {"issue"}, hold_claims=True)]
    assert len(formed) >= 1, "`issue` formed for nobody: the assertion below observed nothing"
    assert [f for f in formed if f[1] != "Proposition"] == []
    assert any(f[2] for f in formed), "no writ is formed on an ambition: the stamp reaches nothing"


def test_d1_argue_gains_the_ambitions_and_commit_does_not(realm):
    """The declared widening and its control: `argue` forms on a held ambition; `commit` is declined on it
    (`held_edge_declines`), so its formed count on them is unchanged (zero)."""
    formed = _formed(realm, {"argue", "commit"}, hold_claims=False, seen=True)
    argues = [f for f in formed if f[0] == "argue" and f[2]]
    assert len(argues) >= 1, "`argue` formed on no ambition: the widening is not observed"
    assert [f for f in formed if f[0] == "commit" and f[2]] == []


# ---------------------------------------------------------------------------------------------------------------------
# D2 (B21.55; A-22): `issue` and `dispatch` form only on those the seat commands.
# ---------------------------------------------------------------------------------------------------------------------

def _orders(w, pid, held_claims=()):
    """`[(verb, addressee)]` for every `issue` (its `to`) and `dispatch` (its `subject`) person `pid` forms over his
    whole `questions_for`, after `held_claims` (`(subject, predicate)`) join his ledger as untold, firsthand claims. Each of
    his ambitions is also given as a heard claim, so `issue`'s `terms` conjunct is not what narrows the set (the D1 deposit)."""
    p = w.persons[pid]
    for i, a in enumerate(world_q.ambitions(w, p)):
        p.ledger.append(Claim(f"c_d2_amb_{pid}_{i}", pid, a, "proposition.uttered", True, w.tick, "firsthand", 100, "own",
                              doer="p_not_himself"))
    for i, (subject, predicate) in enumerate(held_claims):
        p.ledger.append(Claim(f"c_d2_{pid}_{i}", pid, subject, predicate, True, w.tick, "firsthand", 100, "own"))
    out = []
    for q in world_q.questions_for(w, p):
        for c in opening_set(p, assemble(p, q, 12), q, w.fixtures):
            if c.verb == "issue":
                out.append(("issue", c.operands["to"]))
            elif c.verb == "dispatch":
                out.append(("dispatch", c.subject))
    return out


def _commanded_by_a_seat(w, pid, person):
    return any(world_q.commands(w, pid, t.object, person) for t in w.seat_holds(pid))


def test_d2_a_two_seat_lord_writes_to_a_seated_man_through_the_seat_that_commands_him():
    """B43.04 (H-615 part (1)): THE SEAT A WRIT IS FORMED THROUGH IS ONE THAT COMMANDS ITS ADDRESSEE. The built King of `build_realm(1)`
    holds `off_king` (the realm) and `off_duke_valorsmark` (the duchy), and the build tells him who sits in the seats he may dismiss
    (`seed_command_knowledge`): `p_npc_035` (`off_guard_captain`), on `terr_T1`, sworn to nobody, whom the Duke's seat may dismiss and
    the King's may not (`rung_above_same_faction`). His `issue` Candidates formed through `off_king` (`VIA`) do not
    name him, those through `off_duke_valorsmark` do, and each such pair is one the fold's command basis admits; the men sworn to
    `off_king` are still offered through it (the sworn class is unchanged). RED with the filter reverted: the realm seat's writs name him,
    and the fold refuses them at `clause:authority` (the seed-1 season's refused writs)."""
    w = build_realm(1)
    king = w.persons["p_npc_020"]
    for i, a in enumerate(world_q.ambitions(w, king)):
        king.ledger.append(Claim(f"c_b4304_amb_{i}", king.id, a, "proposition.uttered", True, w.tick, "firsthand", 100, "own",
                                 doer="p_not_himself"))
    pairs = set()
    for q in world_q.questions_for(w, king):
        for c in opening_set(king, assemble(king, q, 12), q, w.fixtures):
            if c.verb == "issue":
                pairs.add((c.operands.get("via"), c.operands["to"]))
    through = {s: {to for via, to in pairs if via == s} for s in ("off_king", "off_duke_valorsmark")}
    assert through["off_king"] and through["off_duke_valorsmark"], f"a seat formed no writ: the assertions below observe nothing {through}"
    seated = {"p_npc_035"}     # v19 OFFICIALS: the steward and the clerk are sworn to him now, so the realm seat commands them
    assert not any(t.kind == "oblige" and t.live and t.subject in seated and t.object == "off_king" for t in w.tenures)
    assert through["off_king"] & seated == set(), through["off_king"]
    assert seated <= through["off_duke_valorsmark"], through["off_duke_valorsmark"]
    assert all(world_q.commands(w, king.id, via, to) for via, to in pairs if to in seated), sorted(pairs)
    # ED-FA-0144: a paper of land or trade names a place, so over an aim of state the writ left is a commission, and that goes to officers: these are sworn to him and hold posts
    assert {"p_npc_008", "p_npc_009"} <= through["off_king"], through["off_king"]


def _forget_commands(w, pid, strangers=False):
    """Strip what the build told `pid` of whom his seats command (`boot/realm.py::seed_command_knowledge`'s `duty.taken` and
    `hold` claims), so a test reads the narrowing on the claims it plants alone. `strangers`: and everyone he has met or been told of
    (`known_persons`), for an order may go to anyone he knows of whom his seat commands (`world_q.men_to_order`)."""
    p = w.persons[pid]
    met = set(known_persons(p.ledger, pid)) if strangers else set()
    p.ledger[:] = [c for c in p.ledger if c.predicate not in ("duty.taken", "hold", "held_by") and c.subject not in met and getattr(c.value, "who", None) not in met and not met & set(c.chain)]
    return w


def test_d2_no_writ_or_order_to_a_person_the_seat_does_not_command(monkeypatch):
    """G D2: a writ or an order is formed only on a man the sender reads as commanded, and the ones read here are commanded.
    The King reads p_npc_008 as sworn (`duty.taken`; the realm seeds the oath to `off_king`) and is offered a writ to no one
    else he knows; the Katepano reads p_npc_011, who holds no post, and is offered no commission for him. Control: with nothing read neither forms a thing (the
    realm's strangers, whom every unnarrowed writ addressed); and nobody orders himself. The King's built command claims are
    stripped first (`_forget_commands`), so what he reads is what this test plants."""
    w = _forget_commands(build_realm(1), "p_npc_020")
    assert "p_npc_008" in world_q.establishment_of(w, "off_king")
    assert _orders(_forget_commands(build_realm(1), "p_npc_020", strangers=True), "p_npc_020") == [], \
        "a writ formed on a man the King reads nothing of"
    # CONTROL: it is the knowing that was stripped. With a neighbour to fear, a reason to have his commanders drill, the King as built may order those he knows
    built = build_realm(1)
    with monkeypatch.context() as m:
        m.setattr(world_q, "unfriendly_near", lambda *_a: True)
        may = {x for x, *_ in world_q.drills_due(built, built.persons["p_npc_020"])}
        assert may and may <= {a for v, a in _orders(built, "p_npc_020") if v == "dispatch"} and all(_commanded_by_a_seat(built, "p_npc_020", x) for x in may)
        assert _orders(_forget_commands(build_realm(1), "p_npc_020", strangers=True), "p_npc_020") == []
    king = _orders(w, "p_npc_020", [("p_npc_008", "duty.taken")])
    assert [a for v, a in king if v == "issue"], "no writ formed to the man the King reads as sworn: the assertions below observe nothing"
    assert {a for v, a in king if v == "issue"} == {"p_npc_008"}      # an order may also go to those he only knows of, and every one is commanded (below)
    assert all(_commanded_by_a_seat(w, "p_npc_020", a) for _, a in king)

    w2 = build_realm(1)
    w2.fixtures = w2.fixtures.sweep("own_wants", ())     # v19 WANTS: the man he commands heads his season again, not whom he wants something of
    kat = _orders(w2, "p_npc_089", [("p_npc_011", "duty.taken")])
    # v19 ORDERS: a bare journey orders nobody, and the Katepano's man stands in the only place of his purview, so no order (`dispatch`) has a cause; nor a commission, for he holds no post
    assert ("issue", "p_npc_011") not in kat, "a commission to a man with no post"      # ED-FA-0144; that a writ does form is read of the King, above
    assert all(_commanded_by_a_seat(w2, "p_npc_089", a) for _, a in kat)

    own = _orders(build_realm(1), "p_npc_050", [("p_npc_050", "duty.taken")])
    assert [a for _, a in own if a == "p_npc_050"] == [], "a man ordered himself"


def test_d2_the_built_realm_tells_a_lord_who_is_sworn_to_him():
    """B21.55 repair: the built King holds a firsthand `duty.taken` claim for every man sworn to one of his seats (the seeded
    oaths, `world_q.establishment_of`), and with only his ambitions heard (the D1 deposit, nothing planted about anyone) his
    formed writs and orders go to exactly the persons he reads as commanded -- every one of whom `world_q.commands` admits from
    one of his seats -- and to each of the men sworn to him. Control: a person with no seat holds no such claim and forms neither."""
    w = build_realm(1)
    king = w.persons["p_npc_020"]
    sworn = {m for t in w.seat_holds("p_npc_020") for m in world_q.establishment_of(w, t.object)} - {"p_npc_020"}
    assert sworn >= {"p_npc_050", "p_npc_052", "p_npc_070"}, sworn
    held = {c.subject for c in king.ledger if c.predicate == "duty.taken" and c.value is True and not c.chain
            and c.source == "firsthand"}
    assert held == sworn, (held, sworn)
    orders = _orders(w, "p_npc_020")
    to = {a for _, a in orders}
    officers = sworn & set(world_q.members(w, "fac_valorsmark"))     # ED-FA-0144: a commission goes to an officer of his own house, and the heads of other houses sworn to him are written none
    assert officers and {a for v, a in orders if v == "issue"} >= officers, "an officer sworn to the King is offered no writ"
    assert to == commanded_read(king) - (sworn - officers), (to, commanded_read(king))
    assert all(_commanded_by_a_seat(w, "p_npc_020", a) for a in to), [a for a in to if not _commanded_by_a_seat(w, "p_npc_020", a)]

    seatless = next(pid for pid in sorted(w.persons) if pid.startswith("p_npc_") and not w.seat_holds(pid)
                    and world_q.ambitions(w, w.persons[pid]))
    assert [c for c in w.persons[seatless].ledger if c.predicate == "duty.taken"] == [], seatless
    assert _orders(w, seatless) == [], seatless


# ---------------------------------------------------------------------------------------------------------------------
# D3 (B21.56; A-21, A-30, A-81): the draw on `issue` -- a writ at every band, its `force` written.
# ---------------------------------------------------------------------------------------------------------------------

def test_d3_a_writ_is_minted_at_every_band_with_its_force():
    """G D3: an `issue` contests `a standing` against its executor, and whatever band the draw reaches the writ is minted, its
    content's `force` the band; a Failure emits `dispensation.ignored`, and the dead letter is itself remembered -- the executor,
    who did not make it, holds a claim of the issue and of its content, `force` and all (A-81; proclaimed, A-21).

    `test_u7_remit._world` (`p_high` on `off_duke`, whose remit grants `issue`, ordering `p_mid`, an unseated man in its land),
    the issuer at Presence and Reason 5 (the two an order is given by, ED-FA-0158) so each band carries some of the 40 world seeds; one act a seed through the shipped
    `SeasonDriver.resolve` (the seam's draw, key `roll:a standing:<act id>`). The share by band is read here (Failure 24, Partial 6, Success 9, Overwhelming 1 at landing). CONTROL: a covenant's
    instrument carries `force` None (`test_in12_covenant.py`). FALSIFIER (run once, not kept): the roll pinned to Success
    collapses the band count to one."""
    from engine.season.data.matrix import WriteClass
    from engine.season.loop.driver import mint_token
    from .test_u7_remit import DUKE, PARTY, _fold, _issue, _world

    bands: dict = {}
    checked = 0
    for seed in range(40):
        w, d = _world()
        w.world_seed = seed
        w.persons[DUKE].attributes = {**(w.persons[DUKE].attributes or {}), "attr.social.charisma": 5, "attr.mind.acuity": 5}
        out = _fold(w, d, _issue(f"d3_{seed}"))
        band, kinds = out[0].degree, [e.kind for e in out]
        bands[band] = bands.get(band, 0) + 1
        recs = [w.records[c.subject] for c in out[0].changes if c.subject in w.records]
        assert len(recs) == 1 and recs[0].kind == "dispensation", (band, kinds, out[0].changes)   # the writ exists at every band
        assert recs[0].subject_matter["force"] == band, (band, recs[0].subject_matter)
        assert kinds == (["dispensation.ignored"] if band == "Failure" else ["dispensation.issued"]), (band, kinds)
        if band == "Failure":
            d.witness(mint_token(w, WriteClass.INTERIOR), list(out))
            held = {(c.predicate, c.value) for c in w.persons[PARTY].ledger if c.subject == recs[0].id}
            assert ("dispensation.ignored", True) in held, "the dead letter is no remembered deed"
            assert any(p == "content:dispensation" and ("force", "Failure") in v for p, v in held), held
        checked += 1
    assert checked >= 40, checked
    assert set(bands) == {"Overwhelming", "Success", "Partial", "Failure"}, bands
