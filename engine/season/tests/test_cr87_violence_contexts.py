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

  FALSIFIER: seed 2, a short season, read through `harness/interactions.py`'s own run: `fight` formations on same-faction persons
  at stance >= -3 are 0 (first read at seed 0 on the base, PC-10b's tree: 110 `fight` formations, 68 same-faction, 65 of them at stance
  >= -3; the plan's 104 / 74 were read on an earlier tree), and the Cardinal->Senior-Inquisitor and
  Spymaster->King formations are 0; hand-built war, crime (a warrant addressed to him; a detainee), duel and defence
  contexts each form a `fight`, and with none it does not.
  MUTATION: the decline emptied (`VIOLENCE_CONTEXTS` = {}), the realm forms `fight` on same-faction persons again.
  CONTROL: `revert_cr87` (the block empty and every value at its revert), which other files' reverts call; the build at
  the revert reads another hash than the shipped one. The realm hashes are `_realm_goldens.py`'s.
"""
from __future__ import annotations

from engine.season.tests._seat_at_success import war_at_will  # noqa: F401  (v19 WAR AND PEACE: the war is the question here, not the road to it)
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
    _hold(w, A, "rec:w1", kind, {"terms": B, "to": (B,), "at": None, "force": None, "warrant": True})       # he made it; it charges B's addressee
    assert not _fights(w, _q()), "the maker of a writ about B is not charged with it (the addressee test)"
    _hold(w, A, "rec:w2", kind, {"terms": B, "to": (A,), "at": None, "force": None, "warrant": True})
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


def test_enemies_heard_stamps_the_other_faction_only_once_he_knows_of_a_live_war(war_at_will):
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
    p.ledger.append(Claim("c_at", A, A, "fight.declared", True, 0, "firsthand", 100, "own"))     # it was done to him (part 11 §2 step 6: a challenge needs a wrong done to him or his)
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
    key = (seed, seasons, bool(O.VIOLENCE_CONTEXTS), DEFAULT_FIXTURES.get("season_laps"))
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


@pytest.mark.stretches(2)
def test_the_decline_keeps_a_fight_in_ones_own_faction_off_the_realm(monkeypatch):
    """Seed 2, one season of two stretches: at the shipped roster no man forms a `fight` on one of his own faction whom he does not hate past -3. THE CONTROL IS PLANTED, so it
    does not hang on what play happens to form (v19 OFFICIALS, when seed 2 stopped forming one with the roster emptied): two men of one faction form no `fight` on each other,
    and with the roster emptied one does. It shows the decline does the refusing; it does not show that this seed's realm would have formed one without it."""
    in_house = lambda forms: [f for f in forms if f[2] and f[3] >= -3]
    assert in_house(_realm_fights(2)) == []
    w = P.tiny_world()
    faction = "fac_valorsmark"
    w.propositions[faction] = Proposition(faction, A, "faction", "OUGHT", True, when=0)
    for pid in (A, B):
        w.add_tenure(Tenure(f"t_in_{pid}", pid, faction, "commit", 0))
    assert I.same_faction(w, A, B) and person_q.stance_toward(w.persons[A], B) >= -3
    assert not _fights(w, _q())
    monkeypatch.setattr(O, "VIOLENCE_CONTEXTS", {})
    assert _fights(w, _q()), "with the decline off a man of his own faction is still not turned on: the planted case observes nothing"


@pytest.mark.stretches(1)
@pytest.mark.parametrize("seed", [0, 1, 2])
def test_the_cardinal_inquisitor_and_spymaster_king_cases_do_not_form_on_seeds_0_to_2(seed):
    """The plan's exit reads seeds 0-2 for the two named cases, whom the build once set against one another: each chooses once."""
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
    order), and a sentenced man (an imposed `oblige`, no oath). The King's steward and marshal, sworn at build and present, hold seats of their own and are no guard (v19 OFFICIALS).
    FALSIFIER: a person counted twice, or an order other than `sworn_to`'s, reads red."""
    w = build_realm(0, guards=True)
    court, guard = "b_s_001_court", "cohort_guard_off_king"
    w.add_tenure(Tenure("t_b3711_twice", guard, "off_princess", "oblige", 0))
    # THE SENTENCED MAN holds no seat, so only the oath test keeps him out: an imposed `oblige` makes no guard, and his own oath on top of it does.
    w.add_tenure(Tenure("t_b3711_sentenced", "p_npc_085", "off_princess", "oblige", 0, payload={DETERMINED_BY: "a_b3711"}))
    assert world_q.guards_at(w, court) == [guard]
    w.add_tenure(Tenure("t_b3711_sworn", "p_npc_085", "off_king", "oblige", 0))
    assert world_q.guards_at(w, court) == [guard, "p_npc_085"]
    assert world_q.guard_weight(w, court) == w.persons[guard].weight + w.persons["p_npc_085"].weight
    # THE ATTACKER'S OWN SEAT: against the King, a man sworn only to his seat is his retainer, not a guard; his guard stays on
    # the roster by his second oath, standing for the Princess's seat. FALSIFIER: walk `besides`'s own seats and p_npc_085 is listed.
    king = next(t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object == "off_king")
    assert world_q.guards_at(w, court, besides=king) == [guard]
    assert world_q.guard_post(w, court, guard, besides=king) == "off_princess"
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
    """`Fixtures enmity_floor` planted at `floor` (independent of the shipped value, B98.50's -0.08): `tiny_world`'s
    fixtures are `DEFAULT_FIXTURES`, which `opening_set` hands the reader."""
    monkeypatch.setitem(DEFAULT_FIXTURES._v, "enmity_floor", floor)


def _enmity_fights(w, q) -> list:
    return [c for c in _fights(w, q) if c.operands.get(O.CONTEXT_KEY) == "enmity"]


def _dispute(w) -> None:
    """A wrong B did A, by A's own pursuits (`test_the_dispute_is_a_world_only_stem_answered_off_the_actors_own_judgement`'s deed)."""
    p = w.persons[A]
    p.ledger.append(Claim("c_b3713_at", A, A, "fight.declared", True, 0, "firsthand", 100, "own"))     # it was done to him (part 11 §2 step 6)
    p.ledger.append(Claim("c_b3713_deed", A, B, "fight.declared", True, 0, "firsthand", 100, "own"))
    p.pursuits = {"liberty": 1.0}


def test_enmity_forms_only_with_both_conjuncts(monkeypatch):
    """A dispute joined to a hostile stance at or below the floor forms `fight` on its subject under `enmity`; the dispute alone,
    the hostile stance alone, and a stance above the floor each form none. At the control floor (-2.0, the revert) the same man forms none.
    FALSIFIER: drop either conjunct from the reader and the matching negative arm reads red.
    THE CONTEXT IS ALIVE AT THE SHIPPED FLOOR (`HAP_C` "Gate", its lower half; -0.16, `H-1321`; nothing planted): a man with a reason whose rows read -4 of 25 forms the fight and
    one whose rows read -3 does not. The realm's own lower bound is a reading, not a test (`H-1321`)."""
    for weight, formed in ((4, 1), (3, 0)):
        w = P.tiny_world()
        _dispute(w)
        _grudge(w, valence=-1, weight=weight)
        assert len(_enmity_fights(w, _q())) == formed, (weight, DEFAULT_FIXTURES.get("enmity_floor"))
    w = P.tiny_world()
    _dispute(w)
    assert person_q.holds_dispute(w.persons[A], B)
    _reachable_floor(monkeypatch)
    assert not _fights(w, _q()), "a dispute with no hostile stance is no enmity"
    _grudge(w, valence=-1, weight=4)                                  # -4 of STANCE_MAX 25: above the planted -0.5
    assert not _fights(w, _q()), "a hostile stance above the floor is no enmity"
    _grudge(w, valence=-5, weight=5)                                  # the rows sum below the floor
    assert len(_enmity_fights(w, _q())) == 1
    _reachable_floor(monkeypatch, -2.0)
    assert not _fights(w, _q()), "the control: at -2.0 no stance reaches the floor, so a dispute and a grudge form nothing"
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


# ------------------------------------------------------------------------------------------------
# B37.14 (HAP_C edits 4, 6; A-16, A-96): GETTING TO THE TARGET IS A DRAW; A FAILURE FORMS THE GUARD'S CAPTURE


_TARGET_SEAT = "off_king"


def _guarded(guard_ob: str = "routine"):
    """The guarded realm (`build_realm(0)`, its guard cohorts seated) at `guard_ob`, with an individual from elsewhere planted where
    the King stands, and a driver built (the registrar fills the roll's entry) with its tick-0 MATTER run. Returns
    `(w, d, attacker, king, place)`."""
    w = build_realm(0, guards=True, fixtures=DEFAULT_FIXTURES.sweep("guard_ob", guard_ob))
    king = next(t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object == _TARGET_SEAT)
    place = world_q.place_of(w, king)
    attacker = next(p.id for p in w.persons.values()
                    if p.weight == 1 and p.id != king and world_q.place_of(w, p.id) != place)
    for t in w.tenures:
        if t.kind == "contain" and t.subject == attacker and t.live:
            t.until = 0
    w.add_tenure(Tenure("t_b3714_at", attacker, place, "contain", since=0))
    w.discard_caches()
    assert world_q.place_of(w, attacker) == place and world_q.guard_weight(w, place) > 0
    d = SeasonDriver(w)
    d.matter(mint_token(w, WriteClass.MATTER), [])
    return w, d, attacker, king, place


def _attack(i, attacker: str, king: str) -> Act:
    return Act(id=f"b3714_{i}", actor=attacker, verb="fight", payload={"subject": king, O.CONTEXT_KEY: "enmity"})


def _band_of(w, a: Act, place: str) -> str:
    """The band the act's keyed access draw lands at, read through the one roll (`sigma.access_margin`) on the world as it stands."""
    from engine.dice_engine.dice_engine import DEGREE_LABEL, degree_from_net
    from ..seam.wrappers.sigma import access_margin
    from ..state.ids import draw_factory
    m = access_margin(w, a.actor, place, draw_factory(w.world_seed, lambda: w.tick)(a.actor, f"access:{a.id}"))
    return DEGREE_LABEL[degree_from_net(m.net, m.ob)]


def _encounter(w, d, a: Act) -> list:
    """RESOLVE (the fight is declared) then ENCOUNTER, logged as a season logs them."""
    from ..data.matrix import Step
    depth = w.fixtures.get("contest_max_depth")
    w.step, w.frozen = Step.RESOLVE, False
    out = d.resolve(mint_token(w, WriteClass.ACTS), [a], depth)
    out = out + d.encounter(mint_token(w, WriteClass.ACTS), out, depth)
    w.log.extend(out)
    return out


def test_access_roll_has_three_outcomes_at_200_attempts(monkeypatch):
    """200 keyed attacks under `enmity` on the King at his guarded place, each through ENCOUNTER's access site: the draw lands Failure,
    Partial and a reaching band (Success or Overwhelming), and each Failure, and only a Failure, ends its act with `fight.stopped`.
    With the guard's oath ended (`guard_weight` 0) the same attacks take no draw.
    FALSIFIER: remove the access roll and no attempt shows `fight.stopped`."""
    from ..loop import encounter as E
    w, d, attacker, king, place = _guarded()
    bands, drawn = [], []
    real = E.access_margin
    monkeypatch.setattr(E, "access_margin", lambda *a, **k: drawn.append(1) or real(*a, **k))
    w.step, w.frozen = E.Step.ENCOUNTER, False
    token, row = mint_token(w, WriteClass.ACTS), V.VERB_TABLE["fight"]
    for i in range(200):
        a = _attack(i, attacker, king)
        bands.append(_band_of(w, a, place))
        w.acts.append(a)
        out = E._access(d, w, token, a, row)
        assert ([e.kind for e in out if e.kind == "fight.stopped"] == ["fight.stopped"]) == (bands[-1] == "Failure")
    assert len(drawn) == 200
    assert {"Failure", "Partial"} <= set(bands) and {"Success", "Overwhelming"} & set(bands)
    for t in w.tenures:
        if t.kind == "oblige" and t.live and t.subject in world_q.guards_at(w, place):
            t.until = w.tick
    w.discard_caches()
    assert world_q.guard_weight(w, place) == 0
    checked = 0
    for i in range(200, 220):
        a = _attack(i, attacker, king)
        w.acts.append(a)
        assert E._access(d, w, token, a, row) == []
        checked += 1
    assert checked == 20 and len(drawn) == 200, "an unguarded place took a draw"


def _scan(w, attacker, king, place, want) -> Act:
    """The first keyed attack whose access draw lands in `want` (the draw is the act's own key, so it is read before the act runs)."""
    for i in range(400):
        a = _attack(i, attacker, king)
        if _band_of(w, a, place) in want:
            return a
    raise AssertionError(f"no attack in 400 drew {want}")


def test_failure_forms_the_guards_capture_on_the_attacker(monkeypatch):
    """`HAP_C` "Gate": at the hardest `guard_ob` the first attack whose keyed draw is a Failure is stopped -- (a) `fight.stopped`
    for his act; (b) he is detained, his one live `detain` running to the seat the first of `guards_at` guards there, and
    `person.captured` emitted; (c) the formed act's actor is that guard; (d, e) no wound and no death, his own fight writing no
    `body` or `exists`; (f) after WITNESS the guard holds a claim of `fight.stopped`; (g) `may_warrant` is False for that guard,
    and the gate's basis for the opened edge is `detention` with `stopped={attacker}`; (h) `person.captured` cites the formed act, then
    the failed one (`04` PART D row 52). SWORN-ATTACKER ARM: an attacker sworn to a seat present there, listed first by `guards_at`, is
    caught by the next guard and detained to his seat. WARRANT ARM: a guard holding another court's warrant on the attacker still
    detains him to `via` (the seat `detention` reaches).
    CONTRARY ARM: the guard's oath ended before the draw: no `fight.stopped`, no custody, the scene fought.
    CONTROL ARM: the easiest `guard_ob` and an attack whose draw reaches him: no `fight.stopped`, no custody, the scene fought,
    the opener carrying `surprise_level`. PARTIAL ARM: an attack whose draw lands Partial reaches him seen coming: the scene is
    fought and the opener carries no edge (`opener_edge` `None`).
    FALSIFIERS: remove the formed `capture`, or the gate's `detention` clause, and (b) fails; drop the Partial's `SEEN_COMING_KEY`
    (`encounter._access`) or its reading (`combat.resolve`) and the Partial arm carries the edge; `_fold` citing no `formed` cause fails
    (a) and (h); `guards_at` without `besides` in `_access` leaves the sworn attacker capturing himself (no `person.captured`); the
    stopped man's custody read off the warrant sends it to the other court, `capture.refused`."""
    edges = []
    real = combat.combat_input
    monkeypatch.setattr(combat, "combat_input", lambda *a, **k: (lambda inp: edges.append(inp.opener_edge) or inp)(real(*a, **k)))
    w, d, attacker, king, place = _guarded("hard")
    guard = world_q.guards_at(w, place)[0]
    via = world_q.guard_post(w, place, guard)
    body = (w.persons[attacker].body, w.persons[king].body)
    a = _scan(w, attacker, king, place, {"Failure"})
    out = _encounter(w, d, a)
    kinds = [e.kind for e in out]
    assert [e.kind for e in out if a.id in e.causes and e.kind != "fight.declared"] == ["fight.stopped", "person.captured"]   # (a), (e)
    detains = [t for t in w.tenures if t.kind == "detain" and t.subject == attacker and t.live]
    assert world_q.restrained(w, attacker, "detain") and [t.object for t in detains] == [via]                  # (b)
    captured = [e for e in out if e.kind == "person.captured"]
    assert len(captured) == 1
    formed = w.acts.get(captured[0].causes[0])
    assert formed.actor == guard and formed.verb == "capture" and formed.via == via                           # (c)
    assert captured[0].causes[:2] == [formed.id, a.id]                                                      # (h)
    assert (w.persons[attacker].body, w.persons[king].body) == body                                         # (d)
    assert not {"person.died", "body.changed", "contest.undecided"} & set(kinds)                              # (e)
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    assert any(c.predicate == "fight.stopped" for c in w.persons[guard].ledger)                              # (f)
    assert not gate.may_warrant(w, guard, via, attacker)                                                    # (g)
    assert gate.tenure_write_basis(w, detains[0], None, guard, via, frozenset(), stopped=frozenset({attacker})) == gate.DETENTION
    assert gate.tenure_write_basis(w, detains[0], None, guard, via, frozenset()) is None
    # THE SWORN-ATTACKER ARM: the attacker sworn to a seat whose holder stands there and whose hold edge runs before the King's, so the
    # roster lists him first. He is no guard against himself: the capture is the King's guard's, and he is detained to that guard's seat.
    w, d, attacker, king, place = _guarded("hard")
    holder, seat = next((t.subject, t.object) for t in w.tenures if t.kind == "hold" and t.live and t.object in w.offices
                        and t.subject not in (king, attacker) and w.persons[t.subject].weight == 1)
    for t in w.tenures:
        if t.kind == "contain" and t.subject == holder and t.live:
            t.until = 0
    w.add_tenure(Tenure("t_b3714_holder_at", holder, place, "contain", since=0))
    w.add_tenure(Tenure("t_b3714_attacker_sworn", attacker, seat, "oblige", since=0))
    w.discard_caches()
    assert world_q.guards_at(w, place) == [attacker, guard] and world_q.guards_at(w, place, besides=attacker) == [guard]
    a = _scan(w, attacker, king, place, {"Failure"})
    out = _encounter(w, d, a)
    captured = [e for e in out if e.kind == "person.captured"]
    assert len(captured) == 1 and w.acts.get(captured[0].causes[0]).actor == guard
    assert [t.object for t in w.tenures if t.kind == "detain" and t.subject == attacker and t.live] == [via]
    # THE WARRANT ARM: the guard holds a warrant naming the attacker that another seat issued (its holder could close the custody). The
    # stopped man is still held for `via`, the one seat the gate's `detention` basis reaches, not for the warrant's court.
    from ..queries.world_q import _may_close_custody, _warrant_custody_seat
    from ..state.carriers import Record
    w, d, attacker, king, place = _guarded("hard")
    court = next(s for s in sorted(w.offices) if s != via and _may_close_custody(w, s, attacker))
    w.records["rec_b3714_w"] = Record("rec_b3714_w", place, "dispensation", subject_matter={"terms": attacker, "to": (guard,), "at": None, "force": None, "warrant": True})
    w.add_tenure(Tenure("t_b3714_w_held", guard, "rec_b3714_w", "hold", since=0))
    monkeypatch.setattr(world_q, "_creating_act", lambda _w, rid: Act(id="x", actor=king, verb="issue", via=court) if rid == "rec_b3714_w" else None)
    w.discard_caches()
    assert _warrant_custody_seat(w, guard, attacker) == court != via
    out = _encounter(w, d, _scan(w, attacker, king, place, {"Failure"}))
    assert [e.kind for e in out if e.kind in ("person.captured", "capture.refused")] == ["person.captured"]
    assert [t.object for t in w.tenures if t.kind == "detain" and t.subject == attacker and t.live] == [via]
    # THE CONTRARY ARM: no guard, no draw, no capture -- the scene is fought.
    w, d, attacker, king, place = _guarded("hard")
    for t in w.tenures:
        if t.kind == "oblige" and t.live and t.subject in world_q.guards_at(w, place):
            t.until = w.tick
    w.discard_caches()
    out = _encounter(w, d, _attack(0, attacker, king))
    assert "fight.stopped" not in [e.kind for e in out] and not world_q.restrained(w, attacker, "detain")
    assert {e.kind for e in out} & set(V.VERB_TABLE["fight"].emits) - {"fight.declared"}
    # THE CONTROL ARM: the draw reaches him -- the scene is fought as `fight`.
    w, d, attacker, king, place = _guarded("plain")
    a = _scan(w, attacker, king, place, {"Success", "Overwhelming"})
    edges.clear()
    out = _encounter(w, d, a)
    checked = 0
    assert not {"fight.stopped", "person.captured"} & {e.kind for e in out}
    assert not world_q.restrained(w, attacker, "detain")
    checked += bool({e.kind for e in out if a.id in e.causes} & set(V.VERB_TABLE["fight"].emits) - {"fight.declared"})
    assert checked >= 1, "the reached attack fought no scene"
    level = w.fixtures.get("surprise_level")
    assert level is not None and edges and set(edges) == {level}, (level, edges)     # reached unseen: the opener's edge stands
    # THE PARTIAL ARM: reached, seen coming -- the scene is fought, and the target fights at no disadvantage.
    w, d, attacker, king, place = _guarded("plain")
    a = _scan(w, attacker, king, place, {"Partial"})
    edges.clear()
    out = _encounter(w, d, a)
    assert not {"fight.stopped", "person.captured"} & {e.kind for e in out}
    assert {e.kind for e in out if a.id in e.causes} & set(V.VERB_TABLE["fight"].emits) - {"fight.declared"}
    assert edges and set(edges) == {None}, edges


# THE SHIPPED `enmity_floor` (B98.50, H-1321; `HAP_C` "Gate", A-16), read on `build_realm(seed)` at `REALM_FIXTURES`: a flip of either is what these two tests observe. The band reads one
# whole season on two seeds, the upper bound only; the deaths are read over one season.
BAND_SEEDS = (0, 1)


def _seated(w) -> set:
    return {t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object in w.offices}


def test_the_realm_has_not_returned_to_slaughter():
    """`HAP_C` "Gate", its upper half, at the shipped floor: over one whole season on two seeds, fewer than one `fight` attempted under `enmity` per seed-season (one a season means the
    old regicide has returned). ZERO IS EXPECTED AND ALLOWED HERE: at -0.16 no first season holds one at seeds 0 to 7. That the context can fire at all is
    `test_enmity_forms_only_with_both_conjuncts`; the realm's two-season band, its lower bound included, is a reading in `H-1321`."""
    from ..harness import populated
    counts = []
    for seed in BAND_SEEDS:
        w = build_realm(seed)
        populated.run(1, seed, w=w)
        counts.append(sum(1 for a in w.acts if a.verb == "fight" and combat.context_of(a) == "enmity"))
    assert len(counts) == len(BAND_SEEDS) and sum(counts) < len(BAND_SEEDS), counts


def test_no_seat_holder_dies_in_season_zero():
    """At the same shipped floor, over the whole shipped season at seed 0, no person holding a seat at build dies."""
    from ..harness import populated
    w = build_realm(0)
    seated = _seated(w)
    populated.run(1, 0, w=w)
    died = sorted({c.subject for e in w.log if e.kind == "person.died" for c in e.changes if c.subject in seated})
    assert len(seated) >= 20 and not died, died


def test_his_own_failure_on_a_man_is_no_wrong_the_man_did_him():
    """v19 (H-192 narrowed): A's claim of his OWN act on B, a person he knows, is not B's deed. CONTROL, one change: the same claim with no doer on it (what H-192 reads as B's) is a dispute.
    His own act on a thing stays filed under the thing."""
    for kind, pursuit in (("survey.failed", "honour"), ("interview.declined", "liberty"), ("training.fruitless", "wealth")):
        for doer, disputed in ((A, False), (None, True)):
            w = P.tiny_world()
            p = w.persons[A]
            p.pursuits = {pursuit: 1.0}
            p.ledger.append(Claim("c_knows", A, B, "exists:Person", 1, 0, "firsthand", 100, "own"))
            p.ledger.append(Claim("c_own", A, B, kind, True, 0, "firsthand", 100, "own", doer=doer))
            p.ledger.append(Claim("c_thing", A, "rec_x", kind, True, 0, "firsthand", 100, "own", doer=A))
            assert person_q.holds_dispute(p, B) is disputed, (kind, doer)
            assert any(person_q.deeds_judged(p, B)) is disputed, (kind, doer)
            assert [c.id for c in person_q.attributed_deeds(p.ledger, "rec_x")] == ["c_thing"]


def test_a_commitment_given_up_wrongs_only_those_it_touches():
    """NEWS (v19): a man lets go of a pledge. One who holds that same pledge is wronged; one to whom it was nothing hears it and holds no wrong."""
    for shares, disputed in ((True, True), (False, False)):
        w = P.tiny_world()
        p = w.persons[A]
        if shares:
            w.add_tenure(Tenure("t_mine", A, "their_house", "commit", since=0))
        p.ledger.append(Claim("c_who", A, B, person_q.RELEASE_KIND, True, 0, "told_by", 100, "own", 3))
        p.ledger.append(Claim("c_what", A, "their_house", person_q.RELEASE_KIND, True, 0, "told_by", 100, "own", 3))
        p.pursuits = {"honour": 1.0}
        assert bool(person_q.dispute_grounds(p, B)) is disputed, (shares, person_q.dispute_grounds(p, B))


def test_what_was_let_go_is_named_only_to_one_it_touches():
    """NEWS (v19): a release tells what was let go to a hearer committed to it too, and to no one else."""
    w = P.tiny_world()
    w.propositions["prop_test"] = Proposition("prop_test", "OUGHT", B, "ambition", True, w.tick)
    for pid in (B, A):
        w.add_tenure(Tenure(f"t_{pid}", pid, "prop_test", "commit", since=w.tick))
    d = SeasonDriver(w)
    d.matter(mint_token(d.w, WriteClass.MATTER), [])
    out = d.resolve(mint_token(d.w, WriteClass.ACTS), [Act("rel", B, "release", payload={"subject": "prop_test"})], contest_max_depth=w.fixtures.get("contest_max_depth"))
    w.log.extend(out)
    d.witness(mint_token(d.w, WriteClass.INTERIOR), out)
    named = {pid for pid, p in w.persons.items() if any(c.subject == "prop_test" and c.predicate == person_q.RELEASE_KIND for c in p.ledger)}
    assert A in named and named <= {A, B}, named
