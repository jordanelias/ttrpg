"""v14 B48.03 -- THE OCCASION TERM: a person weighs answering a named occasion on the same ladder he weighs people.

`decision/choose.py::occasion_term` is `score_terms`' seventh element, read at `Fixtures.occasion_steps` valence steps (4.5 ships since B49.08, and
nothing is read at 0.0). Each test walks one occasion to the act that answers it on a hand-built world, one season, the real chooser
(`boot/chooser.py`) narrowed to the one person, with its control at `occasion_steps` 0:

  WT-1  a conferrer whose own ledger names a seat vacant attempts `confer` through his seat (`Act.via` set), and no seat is conferred
        twice through one seat of his in one scene; controls: steps 0 -> `confer` ranks below the top (read by rank, R08.in/1: the draw control it once was no longer exists); a seat truly vacant in the World that his ledger does not
        name -> no `vacancy` occasion, no `confer`.
  WT-3  a person holding a writ addressed to him attempts `comply` or `evade / defy`; control: steps 0 -> neither.
  WT-4  an officer a warrant is addressed to and has heard of ranks `arrest` on the man it names second on his slate at 8.0 (133rd at the control); a
        third man's warrant forms none for him. By rank and not by draw (his `comply` with the same paper outranks it by 0.2).

`occasion_steps` is swept to 8.0, `EV o1.md` X1's arm that clears a stance-led top. The seat and the writ are the shapes of
`test_in53_vacancy_need.py` and `test_fa_decree_binds.py`. THE DRAW IS PART OF THE WORLD: on these small worlds a person with a handful of
options draws `confer` or an answer to the writ at the control under some chooser draw seeds, so the term is read over `DRAW_SEEDS` (the
chooser's own seam, `boot/chooser.py`'s `draw_seed`): attempted under every one at 8.0; and, for the writ (WT-3), under `CONTROL_SEED`, whose draw
attempts neither answer at 0.0, the same seed at 0.0 against 8.0 differs in `occasion_steps` alone.
"""
from __future__ import annotations

from collections import Counter

import pytest

from ..harness import probes as P
from ..loop.driver import resolvable_verbs
from ..queries import world_q
from ..state.gate import held_by_name
from ._gov_fixtures import see
from ._seat_at_success import seat_at_success, writ_at_success  # noqa: F401  (the fixtures; their reason is in their module)
from .test_fa_decree_binds import _issue_scene
from .test_g3_not_yours import _gov_world
from .test_in12_covenant import OTHER
from .test_in53_vacancy_need import _heard_world

pytestmark = pytest.mark.usefixtures("seat_at_success", "writ_at_success")   # the fold of a seat and of a writ is not the question here: the choice is

KING, SEAT = "p_king", "off_reeve"
STEPS = 8.0
DRAW_SEEDS = range(6)
CONTROL_SEED = 2        # at 0.0 this draw attempts neither answer to the writ (WT-3's control; the `confer` half is read by rank, R08.in/1); read off the six, and re-read if the fixtures move
WRIT_ANSWERS = {"comply", "evade / defy"}


def _season(mk, pid, steps, draw_seed):
    """One season of a fresh `mk()` world with only `pid` choosing, `occasion_steps` at `steps`, the chooser's draw at `draw_seed`; the acts formed for him."""
    w, _ = mk()
    w.fixtures = w.fixtures.sweep("occasion_steps", steps)
    w.named = {name for q in world_q.questions_for(w, w.persons[pid]) for _, name in q.occasions}      # the occasions his question carries at the season's open
    P._run_d(w, P.chooser(w, only=pid, verbs=resolvable_verbs(), draw_seed=draw_seed), contest_max_depth=w.fixtures.get("contest_max_depth"))
    return w, [a for a in w.acts if a.actor == pid]


def _confers(acts):
    return [a for a in acts if a.verb == "confer" and a.payload.get("subject") == SEAT]


def _answers(w, acts):
    return [a for a in acts if a.verb in WRIT_ANSWERS and a.payload.get("subject") == w.records["rec:fa_is"].id]


def test_a_conferrer_whose_ledger_names_a_seat_vacant_attempts_confer():
    checked = 0
    for ds in DRAW_SEEDS:
        w, acts = _season(_heard_world, KING, STEPS, ds)
        assert "vacancy" in w.named, "fixture: his own ledger names the seat vacant, so his question carries the occasion"
        confers = _confers(acts)
        assert confers, f"draw {ds}: no confer on {SEAT} attempted; he did {sorted(Counter(a.verb for a in acts).items())}"
        assert all(a.via for a in confers), "a conferral is exercised through his seat"
        per_scene = Counter((a.scene, a.via) for a in confers)   # one confer per seat of his per scene, whoever the conferee: `opportunity_key` adds `to`, so a second conferee through one seat would be a second act (failure mode (g))
        assert max(per_scene.values()) == 1, f"draw {ds}: one seat of his conferred through more than once in one scene: {per_scene}"
        checked += 1
    assert checked == len(DRAW_SEEDS)


def _confer_rank(w, pid, seat):
    """The 0-based rank of `confer` on `seat` among the candidates the person's first question opens, by `score_total`; `None` where none is formed."""
    from ..decision import choose as CH, options as O
    from ..decision.questions import assemble
    p = w.persons[pid]
    q = next(q for q in world_q.questions_for(w, p) if (seat, "Office") in q.classes)      # the question that carries the seat, not whichever comes first
    cands = O.opening_set(p, assemble(p, q, w.fixtures.get("view_k")), q, w.fixtures)
    memo = CH.deliberation_memo(p, w.fixtures)
    ranked = sorted(((CH.score_total(CH.score_terms(p, c, w.fixtures, memo, None, q)), c.verb, c.subject) for c in cands), reverse=True)
    at = [i for i, (_, verb, subject) in enumerate(ranked) if verb == "confer" and subject == seat]
    return at[0] if at else None


def test_wt1_control_at_zero_steps_the_vacancy_does_not_lift_confer():
    """WT-1's control, re-read by RANK (R08.in/1). It was a draw: a `CONTROL_SEED` at which the king attempts no `confer` at 0.0 and does at 8.0. That draw is gone, because the slate
    repair thins his slate (`oblige` forms only on a faction's seats), so under every one of 40 draws he attempts `confer` at 0.0 too. The premise it observed, that the occasion
    term and nothing else lifts `confer` on a seat he heard empty, is read where a draw cannot hide it: his rank for it at 0.0 and at 8.0 (`_arrest_rank`'s method, WT-4)."""
    ranks = {}
    for steps in (0.0, STEPS):
        w, _ = _heard_world()
        w.fixtures = w.fixtures.sweep("occasion_steps", steps).sweep("gap_cost_steps", 0.0)      # a dismissal at its old price stands above it at 0.0
        ranks[steps] = _confer_rank(w, KING, SEAT)
    assert ranks[STEPS] == 0, ranks
    assert ranks[0.0] is not None and ranks[0.0] > ranks[STEPS], ranks


def test_wt1_control_a_seat_vacant_in_the_world_his_ledger_does_not_name_carries_no_occasion():
    checked = 0
    for ds in DRAW_SEEDS:
        w, acts = _season(_gov_world, KING, STEPS, ds)   # `off_reeve` is unheld in the World; nobody has heard it empty
        assert SEAT in w.offices and not held_by_name(w, SEAT), "fixture: nobody of name holds it"      # ED-FA-0126: a stand-in may
        assert "vacancy" not in w.named
        assert not _confers(acts), f"draw {ds}: he conferred a seat his ledger never named"
        checked += 1
    assert checked == len(DRAW_SEEDS)


def _formed(w, pid, verb, subject):
    """The candidates of `verb` on `subject` that `opening_set` forms for `pid` over every question `questions_for` gives him."""
    from ..decision import assemble
    from ..decision.options import opening_set
    p = w.persons[pid]
    return [c for q in world_q.questions_for(w, p) for c in opening_set(p, assemble(p, q, 12), q, w.fixtures) if c.verb == verb and c.subject == subject]


def test_a_held_seat_merely_told_of_forms_no_confer():
    """WT-1's third control (v14 B49.02): a seat his ledger says is HELD (a `tenure.opened` he was told of, its holder alive and seated) rides his question as an `Office`
    he was told of, not as a `vacancy`, so `confer` forms on it no more (it still formed one before the narrowing: `confer` does not declare `referent_named`); `oblige`, which
    answers no occasion, still forms on it. Control: the same ledger once he hears it empty, `confer` forms on it again, and the question then carries the `vacancy`."""
    from .test_fi_referents import hears_of
    from ..state.carriers import Tenure
    w, _ = _gov_world()
    w.add_tenure(Tenure("t_reeve_held", "p_other", SEAT, "hold", 0))
    assert any(t.live and t.object == SEAT for t in w.tenures), "fixture: the seat is held in the World"
    king = w.persons[KING]
    hears_of(king, SEAT, "p_other", kind="tenure.opened", when=-2)
    named = {name for q in world_q.questions_for(w, king) for _, name in q.occasions}
    assert any((SEAT, "Office") in q.classes for q in world_q.questions_for(w, king)), "fixture: the told-of seat is a referent of his question"
    assert "vacancy" not in named, named
    assert not _formed(w, KING, "confer", SEAT), "a held seat he was merely told of formed a confer"
    from .test_in10a_oblige_formable import _of_its_faction
    _of_its_faction(w, KING, SEAT)      # R08.in/1: `oblige` forms only on a told-of seat of a faction he is in
    assert _formed(w, KING, "oblige", SEAT), "control: a verb that answers no occasion forms on the told-of seat as before"
    hears_of(king, SEAT, "p_other", kind="tenure.closed", when=-1)
    assert "vacancy" in {name for q in world_q.questions_for(w, king) for _, name in q.occasions}, "control: heard empty, the question carries the vacancy"
    assert _formed(w, KING, "confer", SEAT), "control: a seat he has heard empty forms a confer"


def test_succeed_forms_only_on_a_seat_his_ledger_names_vacant():
    """v14 B49.02 (`EV c_succ.md` L3): a titled claimant (the heir, holding `off_heir`) whose ledger says the throne is HELD forms no `succeed` on it (the throne is held in the World
    too); once his own ledger names it vacant he forms the claim. His ledger and not the World decides: the control hears the throne empty while it is still held in the World, and
    forms (the fold refuses it)."""
    from .test_fi_referents import hears_of
    from .test_in61_succession import THRONE, _holder, _realm
    w, _, king, heir = _realm()
    heir_p = w.persons[heir]
    hears_of(heir_p, THRONE, king, kind="tenure.opened", when=1)
    assert _holder(w, THRONE) == king, "fixture: the throne is held"
    assert any((THRONE, "Office") in q.classes for q in world_q.questions_for(w, heir_p)), "fixture: the throne is a referent of his question"
    assert not _formed(w, heir, "succeed", THRONE), "a titled claimant formed a claim on a throne his ledger names held"
    hears_of(heir_p, THRONE, king, kind="tenure.closed", when=2)
    assert _formed(w, heir, "succeed", THRONE), "control: he has heard the throne empty, so he forms the claim (the fold decides it)"
    assert _holder(w, THRONE) == king, "control: the World still holds it: his ledger, not the World, decided"


def test_an_addressed_writ_is_answered():
    checked = 0
    for ds in DRAW_SEEDS:
        w, acts = _season(_issue_scene, OTHER, STEPS, ds)
        assert "writ" in w.named, "fixture: the addressee's question carries the writ occasion"
        assert _answers(w, acts), f"draw {ds}: the writ was not answered; he did {sorted(Counter(a.verb for a in acts).items())}"
        checked += 1
    assert checked == len(DRAW_SEEDS)


def test_wt3_control_at_zero_steps_neither_answer_is_attempted():
    w, off = _season(_issue_scene, OTHER, 0.0, CONTROL_SEED)
    assert not _answers(w, off), "the control answered the writ: this draw is no control, re-read CONTROL_SEED"
    w, on = _season(_issue_scene, OTHER, STEPS, CONTROL_SEED)
    assert _answers(w, on), "the same draw at 8.0 answered nothing: the term did not move his choice"



def test_one_ladder_occasion_and_stance_scale_together():
    """WT-8 (v14 B49.01, D-7): a man's regard for a person and the worth of answering a rostered occasion are ONE quantity on ONE ladder, so a `stance_scale` retune
    rescales both and the ratio occasion / stance does not move. A hand-built person holds a stored regard of 10 toward `B` (`polarity regard`, no sign, so the term is
    `regard x share x (1 + stance_gain)`), and a `confer` candidate on a seat his question names a `vacancy` carries the occasion; `occasion_steps` is swept inside the
    test. The failure it excludes is a missing scaler, a factor of 25 / 0.8, not rounding. Control: at `stance_scale` 25 the term is
    `(1 + stance_gain) x VALENCE_STEP x steps x odds x admission` exactly."""
    from ..decision import choose as CH
    from ..state.carriers import Candidate, Question
    w = P.tiny_world()
    p, B, seat = w.persons["p_mid"], "p_low", "off_wt8"
    p.stance.append((B, 2, 5))                                  # regard 10: inside STANCE_MAX, so the clamp and the unit leave it as it is
    q = Question("q:wt8", "need", (B,), B, classes=((seat, "Office"),), occasions=((seat, "vacancy"),))
    on_occasion, on_person = Candidate("confer", seat), Candidate("speak", B)
    assert on_person.verb not in CH.VIOLENT_OPPONENT_VERBS, "fixture: the hostile gain would replace `1 + g` on a violent row"
    checked = 0
    for steps in (1.0, 4.5, 8.0):
        read = {}
        for scale in (0.8, float(CH.STANCE_MAX)):
            fx = w.fixtures.sweep("occasion_steps", steps).sweep("stance_scale", scale).sweep("stance_polarity", "regard")
            memo = CH.deliberation_memo(p, fx)
            occasion = CH.occasion_term(p, on_occasion, fx, memo, None, q)
            stance = CH.stance_term(p, on_person, fx, memo)
            assert occasion > 0.0 and stance > 0.0, f"steps {steps} scale {scale}: occasion {occasion}, stance {stance}"
            read[scale] = (occasion, stance)
            checked += 1
        ratios = [o / s for o, s in read.values()]
        assert ratios[0] == pytest.approx(ratios[1], rel=1e-12), f"steps {steps}: occasion / stance moved with `stance_scale` {ratios}: the two are not on one ladder"
        occasion_at_control = read[float(CH.STANCE_MAX)][0]
        assert occasion_at_control == (1.0 + fx.get("stance_gain")) * CH.VALENCE_STEP * steps * CH.odds_weight(p, on_occasion, fx, None) * CH.admission_weight(p, on_occasion, fx), (
            f"steps {steps}: at `stance_scale` {CH.STANCE_MAX} the term is not (1 + stance_gain) x VALENCE_STEP x steps x odds x admission")
    assert checked == 6


def test_an_oath_to_a_seat_is_weighed_by_its_believed_holder():
    """v14 B49.03 (H-195; `EV o1.md` A18): `oblige` binds a man to a SEAT, and the regard that weighs it is the regard of the man his OWN ledger names as holding that seat, not of the
    seat id (which read 0.0, so the seat was chosen by noise). A person regards the believed holder of seat A at +25 and of seat B at -25 (`stance_toward`'s `(who, valence, weight)`
    rows, `STANCE_MAX` 25): `oblige` on A reads above `oblige` on B in the stance term, and swapping the two regards swaps the ranks. Controls: a seat his ledger names no holder of reads
    0.0 as before; a PERSON subject reads his own regard, whether or not the ledger also names him a holder (the edit touches Office subjects only)."""
    from .test_fi_referents import hears_of
    from ..decision import choose as CH
    from ..state.carriers import Candidate
    A, B, C, ha, hb = "off_wt_a", "off_wt_b", "off_wt_c", "p_holder_a", "p_holder_b"
    w = P.tiny_world()
    fx = w.fixtures
    assert fx.get("stance_polarity") == "declared" and CH.VERB_TABLE["oblige"].referent_class == "Office", "fixture: the shipped arm, and `oblige`'s subject is a seat"

    def person(regard_a, regard_b):
        p = w.persons["p_mid"]
        p.stance[:] = [(ha, regard_a // 5, 5), (hb, regard_b // 5, 5)]
        p.ledger[:] = []
        hears_of(p, A, ha, when=1)
        hears_of(p, B, hb, when=2)
        return p

    p = person(25, -25)
    assert CH.holders_named(p.ledger, A)[:1] == (ha,) and CH.holders_named(p.ledger, B)[:1] == (hb,) and not CH.holders_named(p.ledger, C), "fixture: his ledger names each holder and none for C"
    arm = {s: CH._stance_arm(p, Candidate("oblige", s), fx, None) for s in (A, B, C)}
    assert arm == {A: 25.0, B: -25.0, C: 0.0}, f"each seat reads its believed holder's regard, a seat with no named holder 0.0: {arm}"
    assert CH.stance_term(p, Candidate("oblige", A), fx) > CH.stance_term(p, Candidate("oblige", B), fx), "the seat of a man he regards outranks the seat of a man he does not"
    swapped = person(-25, 25)
    assert CH.stance_term(swapped, Candidate("oblige", A), fx) < CH.stance_term(swapped, Candidate("oblige", B), fx), "swapping the two regards did not swap the ranks"
    p = person(25, -25)
    sign = CH.VERB_TABLE["retain"].regard_sign
    assert sign != 0 and CH.VERB_TABLE["retain"].referent_class != "Office", "fixture: a signed row that declares no Office class"
    assert CH._stance_arm(p, Candidate("retain", ha), fx, None) == sign * 25.0 and CH._stance_arm(p, Candidate("retain", hb), fx, None) == sign * -25.0, "control: a person subject reads his own regard"
    assert CH._stance_arm(p, Candidate("retain", A), fx, None) == 0.0, "control: a row that declares no Office class reads the seat id, as before"


def _arrest_rank(w, pid, prisoner, sizes=None):
    """The 0-based rank of `arrest` on `prisoner` among the candidates the officer's first question opens, by `score_total`; `None` where none is formed."""
    from ..decision import choose as CH, options as O
    from ..decision.questions import assemble
    p = w.persons[pid]
    q = world_q.questions_for(w, p)[0]
    cands = O.opening_set(p, assemble(p, q, w.fixtures.get("view_k")), q, w.fixtures)
    memo = CH.deliberation_memo(p, w.fixtures)
    ranked = sorted(((CH.score_total(CH.score_terms(p, c, w.fixtures, memo, None, q)), c.verb, c.subject) for c in cands), reverse=True)
    if sizes is not None:
        sizes.append(len(ranked))
    at = [i for i, (_, verb, subject) in enumerate(ranked) if verb == "arrest" and subject == prisoner]
    return at[0] if at else None


def test_a_warrant_addressed_to_an_officer_lifts_arrest_on_its_man_to_the_top_of_his_slate(monkeypatch):
    """WT-4 (B48.03; the warrant row, Jordan 2026-12-07): the officer a warrant is addressed to and has heard of ranks `arrest` on the man it names at the top of what
    his question opens once the occasion is worth a step (second, behind `comply` with the same paper, which the writ occasion lifts too), and in its second half at the control;
    the officer a warrant is NOT addressed to forms no `arrest` on him. Rank, not a drawn attempt: over draws 6 to 21 the officer attempts no `arrest` at either worth, because the
    chooser takes `comply` (0.2 ahead) every time. Whether an officer who holds both occasions ever arrests is B49's reading."""
    from .test_vm_phy_a_custody import _warrant_world, OFFICER, PRISONER, THIRD
    ranks, sizes = {}, []
    for steps in (0.0, STEPS):
        w, _ = _warrant_world(OFFICER, monkeypatch)
        see(w, OFFICER, PRISONER)           # he knows him as a neighbour (FIELDWORK), so he has to have seen him about
        w.fixtures = w.fixtures.sweep("occasion_steps", steps)
        assert "warrant" in {name for q in world_q.questions_for(w, w.persons[OFFICER]) for _, name in q.occasions}, "fixture: the heard warrant stamps its occasion"
        ranks[steps] = _arrest_rank(w, OFFICER, PRISONER, sizes)
    assert ranks[STEPS] is not None and ranks[STEPS] <= 2, ranks
    # AT THE CONTROL IT IS IN THE SLATE'S SECOND HALF, on a slate long enough for that to mean something (v19 FORMS: it was "past 50th", which the padding of unreasoned forms set).
    assert min(sizes) > 30 and ranks[0.0] is not None and ranks[0.0] > sizes[0] // 2, (ranks, sizes)
    w, _ = _warrant_world(THIRD, monkeypatch)
    w.fixtures = w.fixtures.sweep("occasion_steps", STEPS)
    assert _arrest_rank(w, OFFICER, PRISONER) is None, "a warrant addressed to a third man forms no arrest for the officer"
    assert _arrest_rank(w, THIRD, PRISONER) is not None and _arrest_rank(w, THIRD, PRISONER) <= 2


def test_a_tie_inside_a_group_is_not_the_alphabet():
    """B49.04 (`EV o1.md` A10): candidates of one `(verb, subject)` that differ only in their counterparty share the group's Gumbel, so they tie EXACTLY, and the order inside
    the tie was formation order, the sorted person id: `argue`'s head hearer was the alphabetical minimum every time. The tail now draws a second key on
    `choice:{verb}:{subject}:{counterparty}`. Over twenty keyed seeds the head is not the minimum in every seed (the pre-item ordering takes it in 20 of 20); the control is a
    group with no counterparty, whose second key is the constant, so it keeps formation order in every seed."""
    from ..decision.choose import _sample_order
    from ..state.carriers import Candidate
    from ..state.ids import draw_factory
    w = P.tiny_world()
    p, fx = w.persons["p_mid"], w.fixtures
    assert fx.get("choice_temperature") > 0, "fixture: a sampled order is the thing under test"
    hearers = ["p_a", "p_b", "p_c", "p_d", "p_e"]
    fanned = [Candidate("argue", "claim:x", {"to": h}) for h in hearers]          # one group: the same (verb, subject), the counterparty `to` the only difference
    bare = [Candidate("speak", "claim:x", {"k": i}) for i in range(5)]            # the control: a row with no `counterparty:`, so the second key is the constant
    flat = lambda c: 0.0                                                          # every score equal: the whole list is one exact tie
    heads, kept_order = [], 0
    for seed in range(20):
        draw = draw_factory(seed, lambda: 0)
        heads.append(_sample_order(list(fanned), flat, p, fx, draw)[0].operands["to"])
        assert sorted(c.operands["to"] for c in _sample_order(list(fanned), flat, p, fx, draw)) == hearers
        kept_order += _sample_order(list(bare), flat, p, fx, draw) == bare
    assert kept_order == 20, "the control group keeps its formation order in every seed"
    assert any(h != hearers[0] for h in heads), f"the head hearer is the alphabetical minimum in every one of twenty seeds: {heads}"
    assert len(set(heads)) >= 3, heads


def test_a_refused_act_led_by_stance_is_retried_less():
    """v14 B49.05: a remembered refusal (`admission_weight`) prices the `stance` term of a candidate. `p_mid` holds a stance of +10 toward `p_low` and a
    firsthand refusal of `give` on him, so `give` on him is led by `stance`; the other terms read 0.0 for this candidate (`fit` and `duty` need a seating
    row or a seat, `aim` and `risk` ship at gain 0), so this observes `stance` alone. CONTROL: at `refusal_memory` 0.0 the term is the owner's own, exactly."""
    from ..data.verbs import VERB_TABLE
    from ..decision import choose as CH
    from ..state.carriers import Candidate, Claim

    me, him = "p_mid", "p_low"
    cand = Candidate("give", him)
    kind = VERB_TABLE["give"].emits_on_refusal[0]
    got = {}
    for memory in (0.0, 0.5):
        w = P.tiny_world()
        p, fx = w.persons[me], w.fixtures.sweep("refusal_memory", memory)
        p.stance.append((him, 2, 5))
        p.ledger.append(Claim("c_refused", me, him, kind, True, 0, "firsthand", fx.get("confidence_default"), "own", 0, doer=me))
        memo = CH.deliberation_memo(p, fx)
        terms = dict(zip(CH.TERM_NAMES, CH.score_terms(p, cand, fx, memo, None)))
        own = CH.stance_term(p, cand, fx, memo)
        assert own != 0.0, "the candidate is not stance-led: the test has nothing to price"
        assert CH.admission_weight(p, cand, fx) == (1.0 if memory == 0.0 else 0.5)      # a refusal remembered at full confidence: 1 - memory
        assert terms["stance"] == own * CH.admission_weight(p, cand, fx), (memory, terms["stance"], own)
        got[memory] = terms
    assert got[0.5]["stance"] < got[0.0]["stance"], got        # the remembered refusal lowers the stance-led score


def test_the_conferee_is_not_the_alphabet():
    """WT-9 (v14 B49.07, `EV x1.md` `confer_fit_weight`): a conferrer whose ledger names `off_reeve` vacant, knowing `p_low` and `p_mid` (and himself), seats the
    one he regards better, and swapping the two regards swaps the result. The trials are keyed draws of the chooser's own sampler (`make_ranker`'s `draw`, seeds 0 to 19)
    at the SHIPPED `confer_fit_weight`; the conferee is the `to` of the first `confer` on the seat in his order. SHARE: the better-regarded is first in at least
    `SHARE` of the trials `[ASSUMPTION; content; Jordan to correct; revert: any share the shipped weight meets]`. CONTROL: at `confer_fit_weight` 0 and no draw
    (`choice_temperature` 0, the score order) the lowest id he knows is seated whoever he regards, formation order, so the swap does not swap the result; at 0 and
    the shipped temperature the draw alone breaks the tie, and the better-regarded does not lead in the share."""
    from .test_fa_office_capabilities import _vacancy_world
    from ..decision import assemble
    from ..decision import choose as CH
    from ..state.ids import draw_factory
    SHARE, TRIALS = 0.9, 20

    def heads(regarded, **sweeps):
        w = _vacancy_world()                                    # his stance row of +4 weight 2 is on `p_mid`; put it on whom the trial names
        w.persons["p_king"].stance[:] = [(regarded, 4, 2)]
        fx = w.fixtures
        for key, value in sweeps.items():
            fx = fx.sweep(key, value)
        p = w.persons["p_king"]
        q = world_q.questions_for(w, p)[0]
        out = []
        for seed in range(TRIALS):
            ranked = CH.make_ranker(fx, verbs=frozenset({"confer"}), draw=draw_factory(seed, lambda: 0))(p, assemble(p, q, 12))
            out.append([c.operands["to"] for c in ranked if c.subject == SEAT][0])
        return out

    for regarded, other in (("p_mid", "p_low"), ("p_low", "p_mid")):
        led = heads(regarded)
        assert led.count(regarded) >= SHARE * TRIALS, f"the better-regarded {regarded} led {led.count(regarded)} of {TRIALS} keyed trials: {led}"
        assert other not in led and "p_king" not in led, led
    for regarded in ("p_mid", "p_low"):
        assert set(heads(regarded, confer_fit_weight=0.0, choice_temperature=0.0)) == {"p_low"}, "control: at weight 0 and no draw the lowest id he knows is seated, whoever he regards"
    drawn = heads("p_mid", confer_fit_weight=0.0)
    assert drawn.count("p_mid") < SHARE * TRIALS, f"control: at weight 0 the draw alone led p_mid in {drawn.count('p_mid')} of {TRIALS}: the shipped weight is no cause: {drawn}"
