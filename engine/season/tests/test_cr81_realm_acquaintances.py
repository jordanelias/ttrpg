"""CR-81 (B10-09 close two, `ED-IN-0318`) -- THE REALM STARTS WITH ACQUAINTANCES. Jordan, 2026-11-04: "many
characters should already know each other based on faction belonging, and high status characters will know
each other (eg Duke Duchess king queen)". The build step is `harness/populated.py::acquaintance_pairs` and
`seed_acquaintances`, run last in `build_realm`; `acquaintances=False` is its control arm.

MEASURED (`PYTHONHASHSEED=0`, this commit's tree against its parent, 67f5b086), the same on seeds 0, 1 and 2:

    persons who know no one at build            83 of 83  ->  41 of 83
    `exists:Person` claims written              236 (226 faction co-member pairs, 10 high-status pairs not
                                                already co-members), the longest ledger at build 12 of `ledger_cap` 200
    persons for whom `tell` forms at build      0  ->  37 (42 at v12 B11.08)   (CR-03's reader: every question `questions_for`
                                                delivers him, `opening_set` over `assemble(p, q, 12)`)

THE 41 WHO STILL KNOW NO ONE are the 37 cohorts (no `commit` to a faction, no seat), the 3 cast members
`build_realm` places in no faction (`w._unplaced_cast`), and the one member of the one-member faction
(Schoenland's). Read, not targeted: the test below derives the figure from the two sources and asserts the
pin agrees with it.

[ASSUMPTION; medium; Jordan to correct; revert: delete the build step] each of: "know one another" is mutual
and complete within a faction; the duchy seats are the high-status set with the throne and its consort; the
added claims evict no claim the base keeps. At build every base ledger is empty and none is evicted (the
control test below). ⚠ IN PLAY THE THIRD IS MEASURED FALSE, AND BOUNDED (`seed_acquaintances`' docstring has
the figures): ledgers reach `ledger_cap` in season 1 and a base claim ranking below an acquaintance claim is
evicted while it stays. Against a shadow ledger (the same stream less the acquaintance claims; 0 on the step-off
arm), the base claims displaced at once peak at 93, 142 and 152 on seeds 0-2, never above the 236 written, and
season-1 evictions rise by 90, 139 and 226. The acquaintance claims fade as any build-time claim does: 0, 11 and
0 of 236 still held at season 4. A durable acquaintance would need a carrier eviction does not reach: not ruled,
not built. Not asserted here (a play-time reading, not a build property).
⚠ EVERY PLAY-TIME FIGURE ABOVE IS AT `ledger_cap` 200, NOW THE CONTROL ARM: CR-82 raised the cap to 3200, and
the fade at 200 is re-read there (`test_cr82_ledger_retention.py`; 6 of 236 at season 4 on seed 1 at CR-82's
parent, where this commit read 11). The build-time pins below do not read the cap (12 claims at most per
ledger at build) and do not move.
"""

from __future__ import annotations

import pytest

from ._gov_fixtures import see
from ..data.matrix import Step, WriteClass
from ..data.rosters import OFFICES_SEATS, roster_map
from ..decision import assemble
from ..decision.options import opening_set
from ..boot.realm import _first_holder
from ..boot.realm import build_realm
from ..loop.driver import mint_token
from ..loop.witness import settled_in
from ..queries import world_q
from ..queries.person_q import KNOWN_PERSON_CLAIM, known_persons
from ..queries.world_q import faction_holding

SEEDS = (0, 1, 2)
PERSONS_AT_BUILD = 130           # ED-WR-0130: 31 more named people, 99 -> 130; ED-SE-0119: two cohorts fewer (the two villages of Halvardshelm have one each) and its priest more. B11F1.04: 51 authored cohort rows (the guard cohorts make 54 cohorts), 86 -> 100 persons; the 14 added cohorts know no one
KNOW_NONE_AT_BUILD = 52          # every cohort and nobody of name: neighbours know one another, and two people of name had known no one. ED-SE-0119: the same two cohorts fewer. Of 100 before that, every seed (read, see the docstring; 44 + the 14 cohorts B11F1.04 adds, less the two Wardens, who know each other since they are a body (ED-IN-0611): a cohort, like the 37, knows no one)
JORDANS_EXAMPLE = frozenset({"King", "Queen", "Duke", "Duchess"})   # his words, an independent pin on the floor


@pytest.fixture(scope="module")
def worlds():
    return {s: (build_realm(s), build_realm(s, acquaintances=False)) for s in SEEDS}


def _know_none(w) -> int:
    return sum(1 for pid, p in w.persons.items() if not known_persons(p.ledger, pid))


HIDDEN = "fac_restoration_movement"


def _expected_pairs(w) -> set:
    """THE PAIRS BY A SECOND ROUTE: faction from the PERSON's end (`faction_holding`, where the build reads
    `members` from the faction's), and the high seats by Jordan's four words over `offices.yaml`'s rows."""
    by_fac: dict = {}
    for pid in w.persons:
        f = faction_holding(w, pid)
        if f is not None and f != HIDDEN:
            by_fac.setdefault(f, []).append(pid)
    high = {next(t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object == row["id"])
            for row in OFFICES_SEATS if row["post"] in JORDANS_EXAMPLE}
    towns: dict = {}         # neighbours, by the place's own ancestors and not by the build's reader
    for pid, p in w.persons.items():
        town = None if p.is_cohort else next((r for r in world_q.ancestry(w, world_q.place_of(w, pid)) if w.rungs[r].kind == "settlement"), None)
        if town is not None:
            towns.setdefault(town, []).append(pid)
    circles = [[f"p_{x.lower().replace('-', '_')}" for x in pair] for pair in roster_map("factions", "circles")["Restoration Movement"]]      # ED-IN-0660: of a hidden house, only the written pairs beside neighbours
    groups = list(by_fac.values()) + [sorted(high)] + list(towns.values()) + circles
    return {(a, b) for g in groups for a in g for b in g if a != b}


def _assert_acquainted(w) -> int:
    """Every expected pair is known, and the know-no-one count is the pin. Returns the pairs checked."""
    pairs = _expected_pairs(w)
    for a, b in sorted(pairs):
        assert b in known_persons(w.persons[a].ledger, a), (a, b)
    # WANTS: whoever wants something of a person is made to know them (`_want_acquaintances`), faction or none: NPC-118 of her father (ED-WR-0130)
    reached = {a for a, _ in pairs} | {p for p, x in w.persons.items() for c in x.ledger if c.id in w._want_acquaintances}
    assert _know_none(w) == len(w.persons) - len(reached) == KNOW_NONE_AT_BUILD, _know_none(w)
    return len(pairs)


def _tell_formers(w) -> int:
    n = 0
    for p in w.persons.values():
        n += any(c.verb == "tell" for q in world_q.questions_for(w, p)
                 for c in opening_set(p, assemble(p, q, 12), q, w.fixtures))
    return n


def _seeing_those_they_know(w):
    """B49.04 shipped `telling_hearers` at `seen_since_move`: a teller addresses only a person he has SEEN since he moved, and a build knows without
    having seen. Each person is given a firsthand sighting of everyone he knows, so `tell` forms on the acquaintance (the premise below)."""
    for pid, p in w.persons.items():
        for k in known_persons(p.ledger, pid):
            see(w, pid, k)
    return w


def _oath_knowers(w) -> set:
    """The persons the B21.55 repair's build step (`boot/realm.py::seed_command_knowledge`) tells of the men sworn to their seats,
    in BOTH arms (an oath is not CR-81's ruling): each holds a `duty.taken` claim and knows those men exist."""
    return {pid for pid, p in w.persons.items() if any(c.predicate == "duty.taken" for c in p.ledger)}


def test_the_realm_starts_with_acquaintances_on_every_seed(worlds):
    """EXIT: every faction co-member pair and every pair among the high-status seats is known, at build, on
    seeds 0-2; the count of persons who know no one falls from every person (the control, less the oath knowers) to the pin (B21b.02: 83 + the three guard cohorts, B11F1.04: 14 more cohorts)."""
    checked = 0
    for s, (on, off) in worlds.items():
        assert len(on.persons) == len(off.persons) == PERSONS_AT_BUILD
        knowers = _oath_knowers(off)
        assert knowers, "the step-off arm holds no oath claim: the subtraction below observes nothing"
        assert _know_none(off) == PERSONS_AT_BUILD - len(knowers), (_know_none(off), sorted(knowers))
        checked += _assert_acquainted(on)
        assert sorted(on._acquaintances) == sorted(f"c_acq_{a}_{b}" for a, b in _expected_pairs(on))
    assert checked == 3 * 1290, checked          # Gustav Linder in the capital knows it and is known there: 1,262 -> 1,290; ED-IN-0660: 1,270 -> 1,262, the people of a hidden house who have not heard of one another; ED-WR-0130: 400 -> 1,270, each new person knowing and known by their own faction and their town; 252 before neighbours knew one another; ED-SE-0119: fourteen more, the seven of the Church and the priest at Halvardshelm; ED-IN-0611: the two Wardens know each other


def test_the_high_status_set_is_the_throne_its_consort_and_the_duchy_seats(worlds):
    """The floor (`HIGH_STATUS_FLOOR`, by rung kind and title) picks exactly the seats Jordan named."""
    on, _ = worlds[0]
    rows = [r for r in OFFICES_SEATS if r["post"] in JORDANS_EXAMPLE]
    assert {r["post"] for r in rows} == JORDANS_EXAMPLE and len(rows) == 5   # two Dukes (Valorsmark, Varfell)
    holders = {_first_holder(on, r["id"]) for r in rows}
    assert len(holders) == 4                     # the King also holds Valorsmark's ducal seat
    for a in holders:
        assert holders - {a} <= set(known_persons(on.persons[a].ledger, a)), a


def test_tell_forms_for_persons_it_formed_for_none():
    """CR-03's base: `tell` forms at build for none but the oath step's knowers (`_oath_knowers`: the King, who knows his
    sworn men, forms it, and so does the one other man who holds a `duty.taken` claim; the measured 2). With the step it forms for the
    measured 42. RE-RECORDED AT THE B11 MERGE WITH MAIN (said plainly): off 1 -> 2 (derived now from `_oath_knowers`, so a third knower moves both
    sides of it), on 37 -> 42: every person is told of every seat of his realm (`seed_seat_news`, B11.08), which gives five more of them something
    to tell; B21's oath step is unmoved."""
    # fresh builds, not the shared `worlds` (their hash is pinned elsewhere): the sightings go on these two arms only
    on, off = _seeing_those_they_know(build_realm(0)), _seeing_those_they_know(build_realm(0, acquaintances=False))
    # B21b.02: the guards' oaths give the King, the Duchess and the Duke a `duty.taken` claim each, 2 -> 4 (the test's own derivation)
    # v19 OFFICIALS: the cardinals are sworn to the Confessor, so he too is told of men sworn to him, 4 -> 5
    # v19 small offices: the Riskbreakers are sworn to the Grand Master, who is told of them, 5 -> 6
    # ED-IN-0611: Orm is sworn to the Warden-Chief, who is told of him, 6 -> 7; ED-IN-0660: nobody is sworn to Vossen, 7 -> 6
    assert _tell_formers(off) == len(_oath_knowers(off)) == 6, (_tell_formers(off), sorted(_oath_knowers(off)))
    assert _tell_formers(on) == 78          # ED-WR-0130: and the 31, 47 -> 78; everybody of name, 45 before neighbours knew one another; ED-SE-0119: and Halvardshelm's priest has the Church's people; ED-IN-0611: the two Wardens, a body now, have each other to tell of


def test_control_the_step_off_is_the_parent_realm_and_no_base_claim_is_pushed_out(worlds):
    """CONTROL: `acquaintances=False` is a different realm from the shipped one (its hash differs); and on every person the arm's ledger, less the claims the step wrote,
    equals the control's claim by claim (none pushed out, none altered), every added claim is a truthy
    `exists:Person` reading, and no ledger exceeds `ledger_cap`."""
    persons = 0
    for s, (on, off) in worlds.items():
        assert on.content_hash() != off.content_hash(), s
        cap = on.fixtures.get("ledger_cap")
        added = set(on._acquaintances) | set(on._want_acquaintances)      # v19 WANTS: its own step, in the arm that takes CR-81's
        for pid, p in on.persons.items():
            # the oath step (B21.55 repair, `seed_command_knowledge`) runs in both arms and registers the same
            # `c_acq_<knower>_<sworn>` ids in the on arm's `_acquaintances`: a claim the control also holds is not the
            # step's addition
            held_off = {c.id for c in off.persons[pid].ledger}
            base = [c for c in p.ledger if c.id not in added or c.id in held_off]
            # claim by claim, order aside: the oath step writes the same `exists:Person` claim at a different point of
            # the build in the arm that did not already hold it from the acquaintance step
            assert sorted(base, key=lambda c: c.id) == sorted(off.persons[pid].ledger, key=lambda c: c.id), pid
            assert len(p.ledger) <= cap, (pid, len(p.ledger))
            for c in p.ledger:
                if c.id in added and c.id not in held_off:
                    assert c.holder == pid and c.predicate == KNOWN_PERSON_CLAIM["predicate"] and c.value
            persons += 1
    assert persons == 3 * PERSONS_AT_BUILD


def _interior(w):
    w.step = Step.WITNESS
    return mint_token(w, WriteClass.INTERIOR)


def test_neighbours_know_one_another_and_whoever_comes_later():
    """FIELDWORK. Gransol's clerk knows the other person of name who lives there, so a day in town has somebody in it; and somebody brought into play there is known to the town's people of name, and
    knows them, once they have lived there a season. CONTROL: with no acquaintances seeded he can call on nobody."""
    from ..loop import census
    from ..state.carriers import Tenure
    clerk, adviser = "p_npc_008", "p_npc_071"
    w = build_realm(0)
    assert adviser in world_q.about_town(w, clerk)
    assert not world_q.about_town(build_realm(0, acquaintances=False), clerk)
    census._individuate(w, "p_newcomer", world_q.place_of(w, clerk))
    knows = lambda a, b: b in known_persons(w.persons[a].ledger, a)
    both = lambda: (knows(clerk, "p_newcomer"), knows("p_newcomer", adviser))
    settled_in(w, _interior(w))
    assert both() == (False, False), "nobody is known for having just come"
    w.tick += 1
    settled_in(w, _interior(w))
    assert both() == (True, True), "and after a season they are"
    held = len(w.persons[clerk].ledger)
    settled_in(w, _interior(w))
    assert len(w.persons[clerk].ledger) == held, "who is known is not learned again"
    for x in (clerk, adviser):                  # whoever keeps a post there is known as the next stretch ends, and no season is waited
        census._individuate(w, f"p_{x}_kin", world_q.place_of(w, clerk))
    w.add_tenure(Tenure("t_post", f"p_{clerk}_kin", "off_legal_advisor_hm", "hold", w.tick))
    settled_in(w, _interior(w), season_over=False)
    assert knows(adviser, f"p_{clerk}_kin") and knows(f"p_{clerk}_kin", adviser) and not knows(adviser, f"p_{adviser}_kin")
