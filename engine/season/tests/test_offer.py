"""B10.59 -- WHAT THE ACTOR CAN READ OFF HIMSELF IS DECLINED AT FORMATION (`decision/options.py::opening_set`, the K-3 branch
widened; `queries/person_q.py::OwnStateReader`).

The reader answers, of the person himself and from his own state alone: his Thread Sensitivity (the K-3 pair), whether he
holds an object (`held_by`: his own live `hold` Tenures), whether his own judgement scores a man's deeds against him
(`dispute`: `person_q.holds_dispute`) and whether he is an individual (`individual`, asked of the actor). A conjunct it
answers False declines the Candidate; a conjunct it cannot answer is UNKNOWN and the Candidate forms (clause 4's belief
polarity is untouched). Skill is never a requirement, so no stem for it is answered.

B10.60 adds `relation: individual` of `actor` to eight rows (`challenge` already carried it), so a cohort forms none of them
and the fold refuses a hand-built one.

GAME STATE, lane `season_loop` (`engine/season/tests/`). B10.61 deleted `own_hold_declines`, the one roster the reader made redundant; its reading (the candidate sets
with and without each decline roster) is in its commit, not kept here."""
from __future__ import annotations

from ..data.requires import REQUIRES_STEMS, UNKNOWN, Existence
from ..data.rosters import ARMY_VERBS, COHORT_MOVES, collection_class, roster_map
from ..data.verbs import ARMY_ASKS, VERB_TABLE
from ..decision import assemble
from ..decision.options import opening_set
from ..harness import probes as P
from ..loop.driver import SeasonDriver
from ..queries import world_q
from ..queries.person_q import OwnStateReader
from ..state.carriers import Act, Claim, Question, Record, Tenure

A, B = "p_mid", "p_low"            # `tiny_world`: both stand at the hearth


def _challenges_on(w, pid, referent):
    """`pid`'s `challenge` Candidates on one question that carries `referent` as a `Disputant` -- the stamp
    `world_q.disputes_held` would give a man he holds a grievance with, here hand-built so that it is carried WHETHER OR
    NOT the person holds one (the stamp's own filter is not what this observes)."""
    p = w.persons[pid]
    cls = VERB_TABLE["challenge"].referent_class
    q = Question(f"q:challenge:{referent}", "claim_landed", (referent,), None, ((referent, cls),))
    return [c for c in opening_set(p, assemble(p, q, 12), q, w.fixtures) if c.verb == "challenge"]


def test_a_person_with_no_dispute_forms_no_challenge_and_one_with_it_does():
    w = P.tiny_world()
    assert not _challenges_on(w, A, B), "he holds no dispute against his man and still formed the challenge"
    p = w.persons[A]
    p.ledger.append(Claim("c_offer_at", A, A, "fight.declared", True, w.tick, "firsthand", 100, "own"))     # it was done to him (part 11 §2 step 6: a challenge needs a wrong done to him or his)
    p.ledger.append(Claim("c_offer_deed", A, B, "fight.declared", True, w.tick, "firsthand", 100, "own"))
    p.pursuits = {"liberty": 1.0}              # the deed is judged against its doer (`test_b11a_duel_reach._grievance`)
    assert {c.subject for c in _challenges_on(w, A, B)} == {B}          # B28.06: one Candidate per stakes term, all on him


def test_the_reader_answers_what_a_person_holds_and_is_of_himself_and_nobody_elses():
    w = P.tiny_world()
    P.plant_cohort(w, "p_folk", "Hh")
    duke, folk = w.persons["p_high"], w.persons["p_folk"]
    # `held_by`: his own live `hold` Tenure, asked of the actor only
    assert OwnStateReader(duke, w.fixtures).read("off_duke", f"held_by:{duke.id}") is True
    assert OwnStateReader(w.persons[A], w.fixtures).read("off_duke", f"held_by:{A}") is False
    assert OwnStateReader(w.persons[A], w.fixtures).read("off_duke", f"held_by:{duke.id}") is UNKNOWN
    # `individual`: asked of the actor, a cohort is not one; of anybody else it is the world's
    assert OwnStateReader(duke, w.fixtures).read(duke.id, f"individual:{duke.id}") is True
    assert OwnStateReader(folk, w.fixtures).read(folk.id, f"individual:{folk.id}") is False
    assert OwnStateReader(duke, w.fixtures).read(folk.id, f"individual:{duke.id}") is UNKNOWN


# --- B10.60: a population does not take an individual's acts --------------------------------------------------------

#: item 5's set, each with the payload on which the CAST person is admitted at a hearth `Hh` in `tiny_world`.
_INDIVIDUAL_ROWS = {"challenge": {"subject": B}, "forge": {"to": B}, "sabotage": {"site": "site_harbour"},
                    "train": {"subject": B}, "create_record": {}, "conceal": {}, "interview": {"subject": B},
                    "surveil": {"subject": "Hh"}, "tie": {"to": B}}      # B25.28: `tie` carries the conjunct too (the ninth row)


def _admitted(w, pid, verb):
    """`(ok, refusal kinds)` the fold's own admission gives `pid` a hand-built `verb` act on `_INDIVIDUAL_ROWS`'s payload."""
    d = SeasonDriver(w)
    payload = {**_INDIVIDUAL_ROWS[verb], **({"subject": f"rec:paper_{pid}"} if verb == "forge" else {})}
    ok, kinds, _verdict = d._admits(w, Act(f"act:{verb}:{pid}", pid, verb, payload=payload),
                                    VERB_TABLE[verb])
    return ok, tuple(kinds)


def _equipped(pid, w):
    """What the eight rows' OTHER conjuncts ask of `pid`: a deed claim his pursuits judge (`challenge`'s dispute) and a
    claim held on a faction (`forge`'s own-ledger cell). A cohort is handed the same, so the cast person and the
    cohort differ only in being one."""
    p = w.persons[pid]
    p.ledger.append(Claim(f"c_{pid}_at", pid, pid, "fight.declared", True, w.tick, "firsthand", 100, "own"))     # it was done to him (part 11 §2 step 6: a challenge needs a wrong done to him or his)
    p.ledger.append(Claim(f"c_{pid}_deed", pid, B, "fight.declared", True, w.tick, "firsthand", 100, "own"))
    p.ledger.append(Claim(f"c_{pid}_seat", pid, "Valorsmark", "faction.head", "x", w.tick, "firsthand", 100, "own"))
    p.pursuits = {"liberty": 1.0}
    w.records[f"rec:paper_{pid}"] = Record(f"rec:paper_{pid}", "Hh", "petition", subject_matter={"terms": B, "to": [B], "from": pid}, stages=[])      # B26.09: `forge`'s exemplar, held
    w.add_tenure(Tenure(f"t_hold_paper_{pid}", pid, f"rec:paper_{pid}", "hold", since=0))


def test_a_cohort_forms_none_of_the_individual_rows():
    """A cohort and a cast person handed the same act, at the same hearth with the same ledger, differ by exactly the
    rows carrying the actor's `individual` conjunct: the cast person is admitted on all eight, the cohort on none."""
    w = P.tiny_world()
    P.plant_cohort(w, "p_folk", "Hh")
    P.plant_cohort(w, "p_town", "S")                     # `sabotage` asks the actor at the site's own rung, `S`
    for pid in (A, "p_high", "p_folk", "p_town"):
        _equipped(pid, w)
        w.persons[pid].capability = {"argue": 1}         # ED-FA-0168: each has something to teach
    at_hearth = {v: (A, "p_folk") for v in _INDIVIDUAL_ROWS}
    at_hearth["sabotage"] = ("p_high", "p_town")
    admitted_cast = {v for v, (cast, _) in at_hearth.items() if _admitted(w, cast, v)[0]}
    admitted_cohort = {v for v, (_, cohort) in at_hearth.items() if _admitted(w, cohort, v)[0]}
    assert admitted_cast == set(_INDIVIDUAL_ROWS), set(_INDIVIDUAL_ROWS) - admitted_cast
    assert admitted_cohort == set(), admitted_cohort
    # and at formation (B10.59's reader): handed one question about a person, the two differ by exactly the rows
    # carrying the conjunct -- `challenge` is formed only on a `Disputant` referent and (B11.59) `sabotage` only on a `Site`
    # one, so neither is on this question (B26.09: nor is `forge`, formed only on a `Paper` the forger holds); their `individual` conjunct is read by the admission half above
    q = Question("q:offer", "claim_landed", (B,), None, ((B, "Person"),))
    formed = {pid: {c.verb for c in opening_set(w.persons[pid], assemble(w.persons[pid], q, 12), q, w.fixtures)}
              for pid in (A, "p_folk")}
    rows = set(_INDIVIDUAL_ROWS) - {"challenge", "sabotage", "forge", "surveil"}   # B26.15 (R04.c7): nor is `surveil`, formed only on a `Vantage` (the place its asker stands in)
    assert rows <= formed[A], rows - formed[A]
    assert not rows & formed["p_folk"], rows & formed["p_folk"]
    # B38.88 (`cohort_moves_on` shipped): a cohort forms only the roster `COHORT_MOVES`, so beside the rows the conjunct refuses it also forms none of the cast's verbs outside that roster
    assert formed[A] - formed["p_folk"] == rows | (formed[A] - set(COHORT_MOVES)), (formed[A] - formed["p_folk"]) ^ (rows | (formed[A] - set(COHORT_MOVES)))


# --- B10.61: the holding rows are declined by the reader, not by a roster ---------------------------------------------

def test_a_person_forms_a_holding_row_only_on_a_record_he_holds():
    """Every row whose cell asks the actor to hold its `Record` subject (`carry`, `found`, `build`) forms on the document he
    holds and on none he does not, handed one question that carries both. The decline is the cell's own `held_by` read
    (`OwnStateReader`); the roster that did it before B10.61 is gone."""
    w = P.tiny_world()
    rows = {v: next(c.kind for c in r.requires_typed.requirement.clauses if isinstance(c, Existence))
            for v, r in VERB_TABLE.items()
            if collection_class(r.referent_class) == "Record" and r.requires_typed is not None and "held_by" in r.requires_typed.stems()
            and v not in set(w.fixtures.get("withheld_verbs") or ())}
    assert set(rows) == {"carry", "found", "build", *ARMY_VERBS}, rows            # the rows the cell reading is asked of (B22.23, B22.27: the six army verbs left `withheld_verbs`)
    sm = {kind: {k: "x" for k in roster_map("record_kinds", "values")[kind]} for kind in set(rows.values())}
    held, other = {}, {}
    for kind in sm:
        held[kind], other[kind] = f"rec_held_{kind}", f"rec_other_{kind}"
        for rid in (held[kind], other[kind]):
            w.records[rid] = Record(rid, "S", kind, subject_matter=sm[kind])
        w.add_tenure(Tenure(f"t_{held[kind]}", A, held[kind], "hold", since=0))
        w.add_tenure(Tenure(f"t_{other[kind]}", B, other[kind], "hold", since=0))
    ids = [rid for kind in sm for rid in (held[kind], other[kind])]
    p = w.persons[A]
    # the kind is the fold's (`existence`), so `carry` forms on every document he holds and on none another holds. RE-RECORDED AT B12c.19 (`rosters.yaml: works_verbs`): `found` and
    # `build` form only on a works the question STAMPS (`Question.works`: here BOTH works, so the `held_by` decline is what is asked) whose plan is their own family -- so the
    # same question is read twice, once with a Rung plan stamped (`found` forms on the works he holds) and once with a Site plan (`build` does); the petitions are formed on by neither.
    # RE-RECORDED AT B25.15 (S2A edit 2): `carry` declares `Record.petition`, so it forms on the held PETITION and no longer on the held works (a wrong-kind formation the fold refused on
    # `exists:petition`); `found` and `build` declare `Record.works`. The held-by decline (the cell's own, `OwnStateReader`) is asked as before: none of another's document forms.
    for plan, verb in (("hearth", "found"), ("dwelling", "build")):
        q = Question("q:holding", "need", tuple(ids), None, tuple(pair for rid in ids for pair in world_q._class_pairs(w, rid)), works=tuple((rid, plan) for rid in (held["works"], other["works"])),
                     # an army order forms where the army has something for it to do (`world_q.army_needs`'s stamp): said here of BOTH armies, so the `held_by` decline is what is asked
                     occasions=tuple((rid, stem) for rid in (held["army"], other["army"]) for stem in sorted(set(ARMY_ASKS.values()))))
        formed = {(c.verb, c.subject) for c in opening_set(p, assemble(p, q, 12), q, w.fixtures)}
        # B22.23, B22.27: and the army verbs he may do as himself (`own`: the four organising ones; `recruit` and `discharge_troops` go through a seat he does not sit in) form on the army he holds, never on another's
        army = {(v, held["army"]) for v in ARMY_VERBS if "own" in VERB_TABLE[v].eligibility}
        assert len(army) == 4, "vacuous unless the four organising verbs are own-eligible"
        assert {(v, s) for v, s in formed if v in rows} == {("carry", held["petition"]), (verb, held["works"])} | army, (plan, formed)
