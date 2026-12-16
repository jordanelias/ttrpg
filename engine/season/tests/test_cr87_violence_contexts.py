"""v11 CR-87 -- VIOLENCE MADE EXCEPTIONAL (ED-IN-0335 to ED-IN-0337, ED-IN-0340; commit `c7145842`).

Six parts, each read here through the code that carries it:
  (1) `rosters.yaml: violence_contexts` -- a person-side formation decline: `fight` forms on a subject only where the actor
      holds a context against him (`decision/options.py::violence_context_of`: war, crime, duel, defence, enmity (B37.13));
  (2) `fight`'s alignment cells -0.3 on all seven axes, `accept` takes `fight`'s, `challenge` keeps its own;
  (3) the grudge's bound: `decision/choose.py::stance_term` reads `Fixtures hostile_stance_gain` on a violent opponent row;
  (4) a computed duel is fought to `blood` (`rosters.yaml: duel_terms`' `accept` line), and `challenge` asks a DISPUTE
      (`data/requires.py`'s `dispute` stem, `person_q.holds_dispute`);
  (5) build-time loyalty writes toward the creed, never its head person, no lower than the member band;
  (6) the coercion rows keep their gates (`capture` is not declined).

  FALSIFIER: seed 0, season 1, read through `harness/interactions.py`'s own run: `fight` formations on same-faction persons
  at stance >= -3 are 0 (read on the base, PC-10b's tree: 110 `fight` formations, 68 same-faction, 65 of them at stance
  >= -3; the plan's 104 / 74 were read on an earlier tree), and the Cardinal->Senior-Inquisitor and
  Spymaster->King formations are 0; hand-built war, crime (a warrant addressed to him; a detainee), duel and defence
  contexts each form a `fight`, and with none it does not.
  MUTATION: the decline emptied (`VIOLENCE_CONTEXTS` = {}), the realm forms `fight` on same-faction persons again.
  CONTROL: `revert_cr87` (the block empty and every value at its revert), which other files' reverts call; the build at
  the revert reads another hash than the shipped one. The realm hashes are `_realm_goldens.py`'s.
"""
from __future__ import annotations

import dataclasses

import pytest

from ..data import verbs as V
from ..data.cast import MEMBER_BAND, loyalty_in_band
from ..data.fixtures import DEFAULT_FIXTURES
from ..data.requires import WORLD_ONLY_STEMS, AllOf, TypedRequires
from ..data.rosters import PURSUIT_AXES, SUCCESSIONS, roster_map
from ..decision import choose as CH
from ..decision import options as O
from ..decision.options import opening_set
from ..epistemic import Seen
from ..harness import interactions as I
from ..boot import realm as boot_realm
from ..boot.realm import build_realm
from ..harness import probes as P
from ..loop.witness import content_value
from ..queries import person_q, world_q
from ..queries.person_q import SEEN_PREDICATE
from ..seam.wrappers import combat
from ..data.matrix import WriteClass
from ..loop.driver import SeasonDriver, mint_token
from ..state import gate
from ..state.carriers import DETERMINED_BY, Act, Claim, Proposition, Question, Tenure, View

A, B = "p_mid", "p_low"          # `probes.tiny_world`: both at the hearth `Hh`
CARDINALS = {"off_cardinal_fortitude", "off_cardinal_justice", "off_cardinal_prudence", "off_cardinal_temperance"}


# ------------------------------------------------------------------------------------------------
# (1) THE DECLINE, ON A HAND-BUILT WORLD


def _q(*classes) -> Question:
    return Question("q:cr87", "need", (B,), B, classes=tuple(classes))


def _fights(w, q) -> list:
    p = w.persons[A]
    v = View(A, [], w.fixtures.get("view_k"), q)
    return [c for c in opening_set(p, v, q, w.fixtures) if c.verb == "fight" and c.subject == B]


def _hold(w, holder: str, rid: str, kind: str, content: dict) -> None:
    """A held Record as `held_record_claims` reads it: the holder's live `hold` and his content claim."""
    w.add_tenure(Tenure(f"t_{rid}", holder, rid, "hold", since=0))
    w.persons[holder].ledger.append(Claim(f"c_{rid}", holder, rid, f"content:{kind}", content_value(content), 0,
                                          "firsthand", 100, "own"))


def test_with_no_context_fight_does_not_form_and_the_question_still_forms_other_acts():
    w = P.tiny_world()
    assert not _fights(w, _q())
    p = w.persons[A]
    q = _q()
    others = opening_set(p, View(A, [], w.fixtures.get("view_k"), q), q, w.fixtures)
    assert others, "the question formed nothing at all: the decline's absence-of-fight would read nothing"


def test_war_context_an_enemy_stamp_forms_fight():
    w = P.tiny_world()
    assert _fights(w, _q((B, V.ENEMY_CLASS)))


def test_crime_context_a_warrant_addressed_to_him_forms_fight_and_one_he_only_made_does_not():
    w = P.tiny_world()
    kind = next(iter(set(V.WARRANT_SOURCED.values())))
    _hold(w, A, "rec:w1", kind, {"terms": B, "to": (B,), "at": None, "force": None})       # he made it; it charges B's addressee
    assert not _fights(w, _q()), "the maker of a writ about B is not charged with it (the addressee test)"
    _hold(w, A, "rec:w2", kind, {"terms": B, "to": (A,), "at": None, "force": None})
    assert _fights(w, _q())


def test_crime_context_a_detainee_stamp_forms_fight():
    w = P.tiny_world()
    assert _fights(w, _q((B, V.DETAINEE_CLASS)))


def test_duel_context_a_held_challenge_naming_both_forms_fight_and_one_naming_a_third_does_not(monkeypatch):
    """The `duel` READER, read with `duel` on the line (B11 lane A dropped it from `fight`'s shipped line: a duel is
    `accept`'s, `test_b11a_duel_reach.py`); the shipped line forms no `fight` on a held challenge."""
    w = P.tiny_world()
    _hold(w, A, "rec:c1", "challenge", {"terms": B, "to": (B,), "stakes": None, "challenger": A})
    assert not _fights(w, _q()), "the shipped line: a challenger forms no `fight` on the man he called out"
    monkeypatch.setattr(O, "VIOLENCE_CONTEXTS", {**O.VIOLENCE_CONTEXTS, "fight": ("war", "crime", "duel", "defence")})
    w = P.tiny_world()
    _hold(w, A, "rec:c0", "challenge", {"terms": "p_other", "to": ("p_other",), "stakes": None, "challenger": A})
    assert not _fights(w, _q())
    _hold(w, A, "rec:c1", "challenge", {"terms": B, "to": (B,), "stakes": None, "challenger": A})
    assert _fights(w, _q())


def _attacked(w, when: int, doer: str = B) -> None:
    """What WITNESS deposits when `doer` wounds A where A sees it: the deed claim on its patient and the sighting."""
    led = w.persons[A].ledger
    led.append(Claim(f"c_wound_{when}", A, A, "body.changed", True, when, "firsthand", 100, "own"))
    led.append(Claim(f"c_seen_{when}", A, A, SEEN_PREDICATE, Seen(stratum="contested_physical", who=doer), when,
                     "firsthand", 100, "own"))


def test_a_kind_a_benefit_shares_with_a_blow_is_no_attack_unless_the_doer_was_seen_at_a_violent_stratum():
    """B05.99: `capability.raised` is emitted by `fight` (contested_physical) and by `train` (uncontested_material). A deed of that kind whose
    doer was seen training is no attack; seen fighting him it is; seen fighting somebody else in that lap and training him it is still none
    (the stratum is read ON THE PATIENT). FALSIFIER: `strata=None` reads all three as attacks."""
    kind = "capability.raised"
    for stratum, who_on_a, expect in (("uncontested_material", B, set()), ("contested_physical", B, {B})):
        w = P.tiny_world()
        led = w.persons[A].ledger
        led.append(Claim("c_raised", A, A, kind, True, 0, "firsthand", 100, "own"))
        led.append(Claim("c_seen_a", A, A, SEEN_PREDICATE, Seen(stratum=stratum, who=who_on_a), 0, "firsthand", 100, "own"))
        assert person_q.attackers_of(led, A, {kind}, strata=O._OPPONENT_STRATA) == expect, stratum
        assert person_q.attackers_of(led, A, {kind}) == {B}, "the unfiltered read cannot tell them apart"
    w = P.tiny_world()
    led = w.persons[A].ledger
    led.append(Claim("c_raised", A, A, kind, True, 0, "firsthand", 100, "own"))
    led.append(Claim("c_seen_a", A, A, SEEN_PREDICATE, Seen(stratum="uncontested_material", who=B), 0, "firsthand", 100, "own"))
    led.append(Claim("c_seen_y", A, "p_other", SEEN_PREDICATE, Seen(stratum="contested_physical", who=B), 0, "firsthand", 100, "own"))
    assert person_q.attackers_of(led, A, {kind}, strata=O._OPPONENT_STRATA) == set(), "a blow on somebody else is no blow on him"


def test_defence_context_an_attack_he_saw_this_season_forms_fight_and_an_older_one_does_not():
    w = P.tiny_world()
    _attacked(w, when=0)
    w.persons[A].ledger.append(Claim("c_later", A, "Hh", "stores:grain", 8, 1, "firsthand", 100, "own"))
    assert not _fights(w, _q()), "an attack in an older season than his newest claim is no defence"
    w = P.tiny_world()
    _attacked(w, when=0)
    assert _fights(w, _q())
    assert person_q.attackers_of(w.persons[A].ledger, A, O._OPPONENT_DEED_KINDS) == {B}


def test_the_roster_is_refused_at_import_for_an_unknown_verb_and_the_reader_set_is_closed():
    from ..gaps import Forbidden
    with pytest.raises(Forbidden):
        V._load_violence_contexts({"no such verb": ["war"]})
    with pytest.raises(Forbidden):
        V._load_violence_contexts({"fight": []})
    assert set(V.VIOLENCE_CONTEXTS["fight"]) <= set(O.VIOLENCE_CONTEXT_READERS)
    assert V.VIOLENT_VERBS == {v for v, r in V.VERB_TABLE.items() if r.contests in set(V.roster("violent_prizes"))}


# ------------------------------------------------------------------------------------------------
# (1) THE WAR STAMP, ON THE REALM, DRIVEN BY A WAR PROPOSITION AND A LIVE COMMIT


def test_enemies_heard_stamps_the_other_faction_only_once_he_knows_of_a_live_war():
    w = build_realm(0)
    me = "p_npc_033"                                    # the Spymaster (a Valorsmark officer)
    mine = world_q.faction_holding(w, me)
    other = next(f for f in sorted({world_q.faction_holding(w, x) for x in w.persons} - {None, mine}))
    assert world_q.enemies_heard(w, w.persons[me]) == ()
    # B21b.11: the war is minted through `declare` (a hand-planted WAR Proposition is no war: `at_war` asks that a `declare` made it) by a seated muster-holder of `mine`.
    declarer, seat = next((p, t.object) for p in sorted(world_q.members(w, mine)) for t in w.persons[p].tenures
                          if t.kind == "hold" and t.live and t.object in w.offices and gate.MUSTER_ACT in t.granted_acts
                          and gate.seat_faction(w, t.object) == mine)
    out = SeasonDriver(w).resolve(mint_token(w, WriteClass.ACTS), [Act(id="c_war_declare", actor=declarer, verb="declare", via=seat, payload={"subject": other})],
                                  contest_max_depth=w.fixtures.get("contest_max_depth"))
    assert [e.kind for e in out] == ["war.declared"], [e.kind for e in out]
    w.log.extend(out)
    assert world_q.enemies_heard(w, w.persons[me]) == (), "a live war he has not heard of is no context"
    w.persons[me].ledger.append(Claim("c_war_heard", me, "prop:c_war_declare", "proposition.uttered", True, 0,
                                      "firsthand", 100, "own"))
    foes = world_q.enemies_heard(w, w.persons[me])
    assert foes and all(world_q.faction_holding(w, f) == other for f in foes)
    q = world_q.questions_for(w, w.persons[me])[0]
    assert set(q.referents_for(V.ENEMY_CLASS)) == set(foes)


# ------------------------------------------------------------------------------------------------
# (2) A COST ON EVERY AXIS; (3) THE GRUDGE'S BOUND; (4) BLOOD AND THE DISPUTE


def test_fight_and_accept_cost_on_every_axis_and_challenge_keeps_its_own_cells():
    for ax in PURSUIT_AXES:
        assert V.ALIGNMENT[ax].get("fight") == -0.3, ax
        assert V.ALIGNMENT[ax].get("accept") == -0.3, ax
    assert V.ALIGNMENT["grandiose_humble"]["challenge"] == -0.6
    assert V.ALIGNMENT["deontological_instrumental"]["challenge"] == -0.3


def _grudge(w, valence=-1, weight=4):
    w.persons[A].stance.append((B, valence, weight))


def test_the_grudge_on_a_violent_row_reads_hostile_stance_gain_and_on_any_other_row_one_plus_stance_gain():
    w = P.tiny_world()
    _grudge(w)
    p = w.persons[A]
    from ..state.carriers import Candidate
    fx = DEFAULT_FIXTURES.sweep("hostile_stance_gain", 0.5)
    fight = Candidate("fight", B)
    arm = CH._stance_arm(p, fight, fx, None)
    assert arm > 0, "a grudge pulls `fight` up under `declared` (CR-16's sign kept)"
    assert CH.stance_term(p, fight, fx) == 0.5 * arm
    revert = DEFAULT_FIXTURES.sweep("hostile_stance_gain", None)
    assert CH.stance_term(p, fight, revert) == (1.0 + revert.get("stance_gain")) * arm
    speak = Candidate("speak", B)                      # an opponent row, not violent: untouched
    assert CH.stance_term(p, speak, fx) == (1.0 + fx.get("stance_gain")) * CH._stance_arm(p, speak, fx, None)


def test_a_grudge_in_a_war_context_still_ranks_fight_first_at_the_shipped_bound():
    """The reading rule's second arm: at the shipped `hostile_stance_gain`, a -4 grudge in a war context still makes
    `fight` the person's best-scored act on the question about his enemy."""
    w = P.tiny_world()
    _grudge(w)
    p, q = w.persons[A], _q((B, V.ENEMY_CLASS))
    fx = w.fixtures
    cands = opening_set(p, View(A, [], fx.get("view_k"), q), q, fx)
    memo = CH.deliberation_memo(p, fx)
    scores = {id(c): CH.score_total(CH.score_terms(p, c, fx, memo, None)) for c in cands}
    best = max(cands, key=lambda c: scores[id(c)])
    assert best.verb == "fight" and best.subject == B, [(c.verb, c.subject, scores[id(c)]) for c in cands]


def test_a_computed_duel_is_fought_to_blood_and_named_stakes_still_govern():
    assert combat.duel_terms_of("accept", None) == "blood"
    assert combat.duel_terms_of("accept", "death") == "death"
    assert combat.duel_terms_of("fight", None) is None, "an unchallenged fight keeps the engine's lethal default"


def test_the_dispute_is_a_world_only_stem_answered_off_the_actors_own_judgement():
    """A deed claim of B's that A's own pursuits score against him is a dispute; one they score for him is not.
    `fight.declared` names its doer as its subject (no pairing), and `liberty` judges it -0.33, `honour` +0.93."""
    assert "dispute" in WORLD_ONLY_STEMS
    w = P.tiny_world()
    rd = world_q.WorldReader(w, A)
    assert rd.read(B, f"dispute:{A}") is False, "no deed claim of B's: no dispute"
    assert rd.read(B, f"dispute:{B}") is world_q.UNKNOWN, "the stem is asked of the actor's own ledger only"
    p = w.persons[A]
    p.ledger.append(Claim("c_deed", A, B, "fight.declared", True, 0, "firsthand", 100, "own"))
    p.pursuits = {"honour": 1.0}
    assert rd.read(B, f"dispute:{A}") is False
    p.pursuits = {"liberty": 1.0}
    assert sum(person_q.deeds_judged(p, B)[:2]) < 0
    assert rd.read(B, f"dispute:{A}") is True


# ------------------------------------------------------------------------------------------------
# (5) LOYALTY AT BUILD


def test_loyalty_in_band_cuts_a_negative_row_to_the_member_band_and_passes_a_positive_one():
    assert loyalty_in_band((-1, 4)) == (-1, 1) and -1 * 1 == MEMBER_BAND
    assert loyalty_in_band((1, 4)) == (1, 4) and loyalty_in_band(None) is None


def test_at_build_no_loyalty_row_names_a_faction_head_below_the_band_and_the_revert_does(monkeypatch):
    w = build_realm(0)
    heads = I.faction_heads(w)
    spy, king = "p_npc_033", "p_npc_020"
    assert king in heads.values()
    assert person_q.stance_toward(w.persons[spy], king) >= 0, w.persons[spy].stance
    creed_rows = [r for p in w.persons.values() for r in p.stance if r[0] in w.propositions]
    assert creed_rows and all(float(r[1]) * float(r[2]) >= MEMBER_BAND for r in creed_rows)
    # THE REVERT, OBSERVED (batch close B3): the same Spymaster, with the fixture at its revert, holds the grudge toward the
    # King the audit found -- so the `>= 0` above is the fix and not an absent row.
    monkeypatch.setattr(boot_realm, "DEFAULT_FIXTURES", DEFAULT_FIXTURES.sweep("loyalty_toward_creed", False))
    reverted = build_realm(0)
    assert person_q.stance_toward(reverted.persons[spy], king) < 0, reverted.persons[spy].stance


# ------------------------------------------------------------------------------------------------
# THE REALM READING (the falsifier), THE MUTATION AND THE CONTROL


_FIGHTS: dict = {}


def _realm_fights(seed: int, seasons: int = 1) -> list:
    """`_run_realm_fights`, once per (seed, seasons, decline on or off): the exit tests and their mutation controls
    read the same realm, and a realm run is the cost of this file (batch close, accretion pass)."""
    key = (seed, seasons, bool(O.VIOLENCE_CONTEXTS))
    if key not in _FIGHTS:
        _FIGHTS[key] = _run_realm_fights(seed, seasons)
    return _FIGHTS[key]


def _run_realm_fights(seed: int, seasons: int = 1) -> list:
    """Every `fight` Candidate formed, through the audit's own run: (actor, subject, same faction, stance, seats)."""
    box, forms = {}, []
    # B09.13: the audit's run no longer re-forms the opening set (it reads the chooser's own table through `make_chooser(watch=...)`),
    # so the formation is observed where the chooser forms it: `decision.choose.opening_set`, which `make_ranker` reads by bare name.
    rb, ro = I.build_realm, CH.opening_set

    def build(*a, **k):
        box["w"] = rb(*a, **k)
        return box["w"]

    def opening(p, v, q, fx):
        out = ro(p, v, q, fx)
        w = box["w"]
        forms.extend((p.id, c.subject, I.same_faction(w, p.id, c.subject), person_q.stance_toward(p, c.subject),
                      set(I.held_offices(w, p.id)), set(I.held_offices(w, c.subject)))
                     for c in out if c.verb == "fight" and c.subject in w.persons)
        return out

    I.build_realm, CH.opening_set = build, opening
    try:
        I.run(seed, seasons)
    finally:
        I.build_realm, CH.opening_set = rb, ro
    return forms


def _named_cases(forms) -> tuple:
    """(Cardinal -> Senior Inquisitor formations, Spymaster -> King formations), the audit's two cases."""
    return ([f for f in forms if f[4] & CARDINALS and "off_senior_inquisitor" in f[5]],
            [f for f in forms if "off_spymaster" in f[4] and "off_king" in f[5]])


def test_seed_0_season_1_no_same_faction_fight_forms_at_stance_at_or_above_minus_3():
    forms = _realm_fights(0)
    assert [f for f in forms if f[2] and f[3] >= -3] == []


@pytest.mark.parametrize("seed", [0, 1, 2])
def test_the_cardinal_inquisitor_and_spymaster_king_cases_do_not_form_on_seeds_0_to_2(seed):
    """The plan's exit reads seeds 0-2 for the two named cases; the same-faction reading above is seed 0, as the plan
    words it."""
    cardinal, spymaster = _named_cases(_realm_fights(seed))
    assert cardinal == [] and spymaster == []


def _old_cells(monkeypatch):
    table = {ax: dict(row) for ax, row in V.ALIGNMENT.items()}
    # TODAY'S (PRE-CR-87) CELLS, one value at a time: these are the cells' old VALUES, not a roster of axes, so no
    # literal here holds two axis names (`tests/valoria/test_axis_roster_single_owner.py` reads that as a second roster).
    old: dict = {"fight": {}, "accept": {}}
    old["fight"]["grandiose_humble"] = -0.3
    old["fight"]["deontological_instrumental"] = 0.3
    old["accept"]["rigid_flexible"] = -0.3
    old["accept"]["grandiose_humble"] = -0.2
    old["accept"]["deontological_instrumental"] = -0.4
    for verb, cells in old.items():
        for ax in table:
            table[ax].pop(verb, None)
            if ax in cells:
                table[ax][verb] = cells[ax]
    monkeypatch.setattr(V, "ALIGNMENT", table)


def revert_cr87(monkeypatch) -> None:
    """EVERY PART OF CR-87 AT ITS REVERT, for the life of one test: the block empty, today's cells, the reverts of both
    fixtures (`populated.DEFAULT_FIXTURES`, which `build_realm` hands its World), `accept` fought at `death`, and the
    `dispute` conjunct stripped from `challenge`'s cell. The `Enemy` stamp needs no revert: no war, no stamp. A test whose
    subject is an earlier position's realm reading (CP-T03-01's cohort control) calls it to read that position on the
    world it was measured on."""
    monkeypatch.setattr(O, "VIOLENCE_CONTEXTS", {})                                     # (1) the block empty
    _old_cells(monkeypatch)                                                            # (2) today's cells
    monkeypatch.setattr(boot_realm, "DEFAULT_FIXTURES",                                 # (3), (5) the reverts
                        DEFAULT_FIXTURES.sweep("hostile_stance_gain", None).sweep("loyalty_toward_creed", False))
    monkeypatch.delitem(V.DUEL_TERMS_BY_VERB, "accept")                                # (4) death duels
    row = V.VERB_TABLE["challenge"]
    req = row.requires_typed
    kept = tuple(c for c in req.requirement.clauses if getattr(c, "relation", None) != "dispute")
    assert len(kept) == len(req.requirement.clauses) - 1
    monkeypatch.setitem(V.VERB_TABLE, "challenge",
                        dataclasses.replace(row, requires_typed=TypedRequires(AllOf(kept), req.names)))


def test_the_build_moves_under_the_item_so_its_revert_is_not_vacuous(monkeypatch):
    """CR-87 moves the build (the build-time loyalty rows name the creed, never its head): the same build at the revert
    reads another hash. The shipped build hash is `_realm_goldens.py`'s."""
    shipped = build_realm(0).content_hash()
    revert_cr87(monkeypatch)
    assert build_realm(0).content_hash() != shipped


# ------------------------------------------------------------------------------------------------
# B37.11 (HAP_C edit 7): ONE ROSTER OF WHO GUARDS A PLACE


def test_guard_weight_is_the_sum_over_guards_at():
    """`world_q.guards_at` is the one roster `guard_weight` sums (the value `sigma.py`'s `watch` term reads): on the guarded
    realm, at every rung, the weight is the summed `Person.weight` over the roster, nobody is listed twice, and the roster
    runs in `gate.sworn_to`'s order (the present seats in `w.tenures` order, each seat's oaths as `sworn_to` returns them).
    The shipped realm stands one guard at each guarded rung, so the court is given more on top of it: a second swearer
    to the Duchess's seat (after her guard), the guard sworn also to the Princess's seat (a present seat earlier in hold
    order), and a sentenced man (an imposed `oblige`, no oath).
    FALSIFIER: a person counted twice, or an order other than `sworn_to`'s, reads red."""
    w = build_realm(0, guards=True)
    court, guard = "b_s_001_court", "cohort_guard_off_duchess_hafenmark"
    w.add_tenure(Tenure("t_b3711_sworn", "p_npc_083", "off_duchess_hafenmark", "oblige", 0))
    w.add_tenure(Tenure("t_b3711_twice", guard, "off_princess", "oblige", 0))
    w.add_tenure(Tenure("t_b3711_sentenced", "p_npc_085", "off_duchess_hafenmark", "oblige", 0,
                        payload={DETERMINED_BY: "a_b3711"}))
    assert world_q.guards_at(w, court) == [guard, "p_npc_083"]
    assert world_q.guard_weight(w, court) == w.persons[guard].weight + w.persons["p_npc_083"].weight
    checked = 0
    for r in w.rungs:
        guards = world_q.guards_at(w, r)
        assert world_q.guard_weight(w, r) == sum(w.persons[p].weight for p in guards)
        assert len(guards) == len(set(guards))
        if not guards:
            continue
        here = set(world_q.presence(w, r))
        seats = list(dict.fromkeys(t.object for t in w.tenures
                                   if t.kind == "hold" and t.live and t.subject in here and t.object in w.offices))
        walk = [t.subject for s in seats for t in gate.sworn_to(w, s)]
        first = [walk.index(p) for p in guards]
        assert first == sorted(first)
        checked += 1
    assert checked >= 1


# ------------------------------------------------------------------------------------------------
# B37.13 (HAP_C edits 1, 2, 3, 5; A-16): THE `enmity` CONTEXT -- A REASON JOINED TO HOSTILITY


def _reachable_floor(monkeypatch, floor: float = -0.5) -> None:
    """`Fixtures enmity_floor` planted reachable (the shipped value is the control, which no stance reaches): `tiny_world`'s
    fixtures are `DEFAULT_FIXTURES`, which `opening_set` hands the reader."""
    monkeypatch.setitem(DEFAULT_FIXTURES._v, "enmity_floor", floor)


def _enmity_fights(w, q) -> list:
    return [c for c in _fights(w, q) if c.operands.get(O.CONTEXT_KEY) == "enmity"]


def _dispute(w) -> None:
    """A wrong B did A, by A's own pursuits (`test_the_dispute_is_a_world_only_stem_answered_off_the_actors_own_judgement`'s deed)."""
    p = w.persons[A]
    p.ledger.append(Claim("c_b3713_deed", A, B, "fight.declared", True, 0, "firsthand", 100, "own"))
    p.pursuits = {"liberty": 1.0}


def test_enmity_forms_only_with_both_conjuncts(monkeypatch):
    """A dispute joined to a hostile stance at or below the floor forms `fight` on its subject under `enmity`; the dispute alone,
    the hostile stance alone, and a stance above the floor each form none. At the SHIPPED floor (the control) the same man forms none.
    FALSIFIER: drop either conjunct from the reader and the matching negative arm reads red."""
    w = P.tiny_world()
    _dispute(w)
    assert person_q.holds_dispute(w.persons[A], B)
    assert not _fights(w, _q()), "the control: at the shipped floor no stance reaches it, so a dispute and a grudge form nothing"
    _reachable_floor(monkeypatch)
    assert not _fights(w, _q()), "a dispute with no hostile stance is no enmity"
    _grudge(w, valence=-1, weight=4)                                  # -4 of STANCE_MAX 25: above the planted -0.5
    assert not _fights(w, _q()), "a hostile stance above the floor is no enmity"
    _grudge(w, valence=-5, weight=5)                                  # the rows sum below the floor
    assert len(_enmity_fights(w, _q())) == 1
    w2 = P.tiny_world()
    _grudge(w2, valence=-5, weight=5)
    assert person_q.held_against(w2.persons[A], B) and not person_q.holds_dispute(w2.persons[A], B)
    assert not _fights(w2, _q()), "a hostile stance with no reason is no enmity"


def _rival(w) -> None:
    """A holds one of the titles that may claim a seat (`SUCCESSIONS`' list form, its last listed title), and his own ledger
    names B holding the seat (`person_q.holders_named`)."""
    seat = next(s for s, titles in SUCCESSIONS.items() if len(titles) > 1)
    w.add_tenure(Tenure("t_b3713_title", A, SUCCESSIONS[seat][-1], "hold", since=0))
    led = w.persons[A].ledger
    led.append(Claim("c_b3713_seat", A, seat, "tenure.opened", True, 0, "firsthand", 100, "own"))
    led.append(Claim("c_b3713_holder", A, B, "tenure.opened", True, 0, "firsthand", 100, "own"))
    assert person_q.holders_named(led, seat) == (B,)


def test_rival_title_holder_with_hostile_stance_forms_it(monkeypatch):
    """A man holding a title that may claim the seat his ledger names B holding, hostile to B at or below the floor, forms `fight`
    on B under `enmity` with no dispute; the same man with no stance row toward B forms none."""
    _reachable_floor(monkeypatch)
    w = P.tiny_world()
    _rival(w)
    assert not person_q.holds_dispute(w.persons[A], B)
    assert not _fights(w, _q()), "a rival with no hostile stance is no enmity"
    _grudge(w, valence=-5, weight=5)
    assert len(_enmity_fights(w, _q())) == 1
