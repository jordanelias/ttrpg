"""IN-37 -- `harness/chronicle.py`, a chronicle render OUTSIDE the simulation. These tests pin the
OBSERVER's contract, never a run's numbers (those move whenever the game does).

The falsifier the plan names -- *the render writes to `World`, or a carrier for arcs appears inside
the simulation* -- observed rather than assumed:
  * the World's content hash, log length and write list are identical before and after a render;
  * the module's AST imports no write-token constructor and calls no `write`/`add_tenure`/
    `mint_token` -- and the same checker is run over a planted source that DOES, to show it can fail;
  * a real seeded render names >= 2 distinct actors and each non-first line cites an antecedent that
    is an earlier line AND a real cross-person antecedent in the cause graph;
  * a hand-made log with a known 3-act cross-person chain, a shallower decoy logged FIRST and an
    equal-depth rival logged LATER renders the chain, in causal order, first-logged on the tie.

CR-68 (the default pick is over CONSEQUENCE ACTS, `arc.consequence_acts`; `--all-acts` is the old pick):
  * a planted depth-3 chain of acts that wrote outranks a planted depth-5 chain of acts that wrote nothing,
    through `chronicle.main`; the same predicate returning every act (the mutation) puts the depth-5 chain
    back, so the check can fail;
  * a planted graded loss that writes is a consequence act and a planted refusal that writes nothing is not;
  * an act that wrote nothing in the middle of a chain is cut, its edges with it, and depth is recomputed;
  * `--all-acts` over the same plant reproduces the old default (body lines and the header's old fields);
  * the no-write test calls the consequence reader and the cut as well as the render.

B36.06 (the chronicle names what each act was about, starts from a close, and can be focalized):
  * a line with a subject names it, through `carriers.subject_of` and the `_name` the actor uses;
  * `--pick close` ends on an act whose own Event writes a closing cell and walks back through the rarer verb;
  * `--focus <pid>` keeps the acts `pid`'s own ledger holds a claim of and tags each `saw` or `inferred`.

B38.76 (a line carries the era of its act, the story it belongs to and what it left; `telling.yaml` names the first two):
  * `lines` carries `era`, `story` and `left` from `tell`, as `render` prints them, over a real one-season realm (`left` is `storybar.durable_writes`, which a planted bystander's sighting
    alone does not fill); a focalizer who has heard of no head seat names the era `unknown`;
  * no template of `telling.yaml` names a person, seat or faction of the built realm, and the same check reads a planted template that does.
"""

from __future__ import annotations

import ast
import re
from pathlib import Path
from types import SimpleNamespace as NS

import pytest

from ..data.fixtures import DEFAULT_FIXTURES
from ..harness import arc as ARC
from ..harness import chronicle as CH
from ..harness import storybar as SB
from ..harness.corpus_run import closed_by
from ..data.rosters import FACTIONS, FOREIGN_FACTION_IDS, HEAD_SEAT, HEAD_SEATS
from ..queries.person_q import account, era_known
from ..state.carriers import Claim, Question, Receipt

SEED, SEASONS, CAP = 0, 2, 10


@pytest.fixture(scope="module")
def driven():
    return SB.drive(SEED, SEASONS, "off", CAP)


# ---- (1) the render writes nothing to the World --------------------------------------------------

def _case_the_render_changes_nothing_in_the_world(driven):
    """The render AND its selection (CR-68: `arc.consequence_acts`, the cut handed to `storybar.read`, the
    pick over the cut rows) change nothing: content hash, log length and write list are equal after."""
    w, d, bounds = driven
    before = (w.content_hash(), len(w.log), list(w.writes))
    res = SB.read(w.log, d.act_of, bounds)
    text = CH.render(w.log, d.act_of, res["acts"], w.persons, w.acts, w.propositions)   # B36.03: the reads of Scene and Proposition too
    consequence = ARC.consequence_acts(w, d.act_of)
    cut = frozenset(a for a in res["acts"] if a not in consequence)
    cres = SB.read(w.log, d.act_of, bounds, cut)
    ctext = CH.render(w.log, d.act_of, cres["executed"], w.persons, w.acts, w.propositions)
    after = (w.content_hash(), len(w.log), list(w.writes))
    assert text and "nothing to chronicle" not in text, "the render read no acts; the check is vacuous"
    assert consequence and cut and ctext and "nothing to chronicle" not in ctext, \
        "the consequence reader and the cut read nothing; the check is vacuous"
    assert before == after


# ---- (2) the module is a reader: no write call, no token constructor -----------------------------

_FORBIDDEN = {"write", "add_tenure", "mint_token", "Token"}


def _writes_found(source: str) -> list:
    """Every forbidden call or import in `source`."""
    found = []
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Call):
            f = node.func
            name = f.id if isinstance(f, ast.Name) else f.attr if isinstance(f, ast.Attribute) else None
            if name in _FORBIDDEN:
                found.append(("call", name))
        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            mod = getattr(node, "module", None) or ""
            for a in node.names:
                if a.name.split(".")[-1] in _FORBIDDEN or mod.split(".")[-1] in ("gate",):
                    found.append(("import", a.name))
    return found


def _case_the_module_imports_no_write_constructor_and_calls_no_write():
    planted = "from ..state.gate import Token\nw.write('x', Token(), None)\nw.add_tenure(t)\n"
    assert len(_writes_found(planted)) >= 3, "the checker cannot see a planted write; it is absent"
    src = Path(CH.__file__).read_text(encoding="utf-8")
    assert _writes_found(src) == []


def test_the_chronicle_reads_and_writes_nothing(driven):
    """The render and its selection change nothing, and the module holds no write call or token."""
    failures = []
    try:
        _case_the_render_changes_nothing_in_the_world(driven)
    except (AssertionError, pytest.fail.Exception) as e:
        failures.append(("the_render_changes_nothing_in_the_world", str(e)))
    try:
        _case_the_module_imports_no_write_constructor_and_calls_no_write()
    except (AssertionError, pytest.fail.Exception) as e:
        failures.append(("the_module_imports_no_write_constructor_and_calls_no_write", str(e)))
    assert not failures, failures


# ---- (3) a real seeded render is followable ------------------------------------------------------

_LINE = re.compile(r"^(\d+)\. season (\d+) \| (.+?) (\S+) \| emitted (.+?) \| (opens the chain|"
                   r"answers (\d+)\. (.+?) (\S+))$")


def test_a_real_render_names_distinct_actors_and_every_answer_is_a_real_earlier_antecedent(driven):
    w, d, bounds = driven
    res = SB.read(w.log, d.act_of, bounds)
    rows = res["acts"]
    ls = CH.lines(w.log, d.act_of, rows, w.persons)
    text = CH.render(w.log, d.act_of, rows, w.persons)
    out = text.splitlines()
    assert len(ls) >= 2, "the seeded run holds no cross-person chain; nothing to follow"
    assert len(out) == len(ls)
    assert len({l["actor"] for l in ls}) >= 2

    chain = CH.deepest_chain(rows)
    assert [rows[a]["depth"] for a in chain] == list(range(1, len(chain) + 1)), "a step skipped a depth"
    checked = 0
    for i, (l, line) in enumerate(zip(ls, out)):
        m = _LINE.match(line)
        assert m, f"line does not parse: {line!r}"
        assert int(m.group(1)) == i + 1
        if i == 0:
            assert m.group(6) == "opens the chain"
            continue
        cited = int(m.group(7))
        assert cited < i + 1, line                       # an antecedent appears EARLIER in the output
        assert ls[cited - 1]["act"] in rows[l["act"]]["cross"], line   # and is a real cross edge
        # a verb may hold spaces (`evade / defy`, `tie / knot`), which `_LINE` cannot split from the actor, so the
        # cited antecedent is compared as the joined `<actor> <verb>` text, which a wrong antecedent still fails
        assert f"{m.group(8)} {m.group(9)}" == f'{ls[cited - 1]["actor"]} {ls[cited - 1]["verb"]}'
        checked += 1
    assert checked >= 1, "no non-first line was checked"


# ---- (4) PLANT: a known chain, a shallower decoy before it, an equal rival after it ---------------

def _planted():
    chain = [("a1", "p1", "speak"), ("a2", "p2", "answer"), ("a3", "p3", "accept")]
    decoy = [("d1", "p4", "speak"), ("d2", "p5", "answer")]
    rival = [("r1", "p6", "speak"), ("r2", "p7", "answer"), ("r3", "p8", "accept")]
    acts = {i: NS(id=i, actor=p, verb=v) for grp in (decoy, chain, rival) for i, p, v in grp}
    ev = lambda i, kind, causes: NS(id=i, kind=kind, causes=causes)
    log = [ev("ed1", "k.d1", ["d1"]), ev("ed2", "k.d2", ["d2", "ed1"]),                  # decoy, first
           ev("e1", "k.one", ["a1"]), ev("e2", "k.two", ["a2", "e1"]),
           ev("e2b", "k.two_b", ["a2", "e1"]), ev("e3", "k.three", ["a3", "e2"]),       # the chain
           ev("er1", "k.r1", ["r1"]), ev("er2", "k.r2", ["r2", "er1"]),
           ev("er3", "k.r3", ["r3", "er2"])]                                             # rival, later
    act_of = {e.id: acts[e.causes[0]] for e in log}
    persons = {"p1": NS(name="Ada"), "p2": NS(name="Bo"), "p3": NS(name=""), "p4": NS(name="Dee")}
    return log, act_of, persons


def test_the_render_picks_the_deepest_chain_and_orders_it():
    log, act_of, persons = _planted()
    rows = SB.read(log, act_of, [0])["acts"]
    assert rows["d2"]["depth"] == 2 and rows["a3"]["depth"] == 3 and rows["r3"]["depth"] == 3
    assert CH.deepest_chain(rows) == ["a1", "a2", "a3"]            # not the decoy, not the later rival
    assert CH.render(log, act_of, rows, persons).splitlines() == [
        "1. season 0 | Ada speak | emitted k.one | opens the chain",
        "2. season 0 | Bo answer | emitted k.two, k.two_b | answers 1. Ada speak",
        "3. season 0 | p3 accept | emitted k.three | answers 2. Bo answer",    # no name -> the id
    ]


def test_a_line_for_a_need_act_says_what_it_pursued():
    """B36.03: a line says WHY. Over `_planted()`'s chain, the Scene the act store keeps for `a2` answered a `need` question about
    Proposition `pr1` (the store holds it: its predicate is named) and `a3`'s a `claim_landed` question about Ada's claim `c1`
    (a claim about `p4`, whom the persons table names Dee). `a1` has no Scene and says nothing. The controls are the same plant with
    no question in the Scene, and with no act store, which gain no `why`."""
    log, act_of, persons = _planted()
    rows = SB.read(log, act_of, [0])["acts"]
    persons["p2"].ledger = []
    persons["p3"].ledger = [NS(id="c1", subject="p4", predicate="is_dead")]
    props = {"pr1": NS(id="pr1", predicate="holds_seat")}
    asked = {"a2": Question("q:need:pr1", "need", ("p9",), "pr1"),
             "a3": Question("q:claim:c1", "claim_landed", ("p4",), "c1")}
    store = lambda qs: NS(scene_of=lambda aid: NS(occasion=qs[aid], decided="") if aid in qs else None)
    ls = CH.lines(log, act_of, rows, persons, store(asked), props)
    assert [l["why"] for l in ls] == ["", "pursuing pr1 (holds_seat)", "on learning is_dead about Dee"]
    out = CH.render(log, act_of, rows, persons, store(asked), props).splitlines()
    assert "pursuing pr1 (holds_seat)" in out[1] and "on learning is_dead about Dee" in out[2] and "pursuing" not in out[0]
    assert CH.lines(log, act_of, rows, persons, store(asked))[1]["why"] == "pursuing pr1"      # no store of Propositions: the id alone
    quiet = {"a2": None, "a3": None}                       # a Scene that carried no question says nothing
    assert [l["why"] for l in CH.lines(log, act_of, rows, persons, store(quiet), props)] == ["", "", ""]
    assert [l["why"] for l in CH.lines(log, act_of, rows, persons, None, props)] == ["", "", ""]    # and no act store, nothing


def _case_the_walk_back_takes_the_antecedent_one_level_shallower_not_the_first_sorted():
    """An end act with TWO cross antecedents: `b0` (depth 1) sorts before `c2` (depth 2). The walk back
    must take `c2`, the one at depth d - 1, so the chain is three acts long and not two."""
    acts = {i: NS(id=i, actor=p, verb="speak") for i, p in
            (("c1", "p1"), ("c2", "p2"), ("b0", "p3"), ("x", "p4"))}
    ev = lambda i, causes: NS(id=i, kind=f"k.{i}", causes=causes)
    log = [ev("eb0", ["b0"]), ev("ec1", ["c1"]), ev("ec2", ["c2", "ec1"]), ev("ex", ["x", "eb0", "ec2"])]
    act_of = {e.id: acts[e.causes[0]] for e in log}
    rows = SB.read(log, act_of, [0])["acts"]
    assert rows["x"]["cross"] == ["b0", "c2"] and rows["x"]["depth"] == 3, rows["x"]   # the shallower sorts first
    assert CH.deepest_chain(rows) == ["c1", "c2", "x"]


def test_the_cli_runs_and_prints_its_header(capsys):
    assert CH.main(["--seed", "0", "--seasons", "1", "--cap", "5", "--trace"]) == 0
    head = capsys.readouterr().out.splitlines()[0]
    assert head.startswith("chronicle seed=0 seasons=1 arm=off cap=5 ") and "PYTHONHASHSEED=" in head, head
    assert " acts=" in head and head.rsplit(" ", 1)[1].startswith("consequence_acts="), head


def _rc(subject, field="capability"):
    """A Receipt writing `(Person, field)`; `capability` is in `ARC_SELF`, `body` in `ARC_WORLD`."""
    return Receipt(subject=subject, mode="set", driver="plant", field=field, delta=1)


def _world(log):
    """The slice of `World` that `arc.consequence_acts` and `chronicle.main` read."""
    return NS(log=log, persons={}, tenures=[], offices={}, acts=NS(scene_of=lambda act_id: None, get=lambda act_id: None), rungs={}, fixtures=DEFAULT_FIXTURES,
              class_of=lambda sub: "Person" if sub.startswith("p") else None)


def _chain(ids, wrote, first_actor, kind="k"):
    """`(events, act_of)` for one chain: act `ids[i]` by person `p<first_actor + i>`, each answering the one
    before. `wrote[i]` False = the act's Event carries no Receipt (an act that wrote nothing)."""
    events = []
    for i, aid in enumerate(ids):
        causes = [aid] + ([f"e{ids[i - 1]}"] if i else [])
        events.append(NS(id=f"e{aid}", kind=f"{kind}.{aid}", causes=causes,
                         changes=[_rc(f"p{first_actor + i}")] if wrote[i] else [], emitted_at=0))
    acts = {aid: NS(id=aid, actor=f"p{first_actor + i}", verb="speak") for i, aid in enumerate(ids)}
    return events, {e.id: acts[e.causes[0]] for e in events}


def _joined(*chains):
    return [e for ev, _ in chains for e in ev], {k: v for _, ao in chains for k, v in ao.items()}


def _depth5_refusals_then_depth3_writes():
    """A depth-5 chain whose acts wrote nothing, logged FIRST; a depth-3 chain whose acts wrote, after it."""
    return _joined(_chain(["f1", "f2", "f3", "f4", "f5"], [False] * 5, 1, "refused"),
                   _chain(["w1", "w2", "w3"], [True] * 3, 6))


def _through_a_nothing_writing_act():
    """The deepest ALL-ACTS chain is `c1 -> c2 -> c3 -> c4` and runs through `c2`, an act that wrote
    nothing. A shorter rival `r1 -> r2 -> r3`, all writing, is logged after it. Cut at `c2`, `c3` is a first
    act and `c4` stands at depth 2, so the deepest consequence chain is the rival (3)."""
    return _joined(_chain(["c1", "c2", "c3", "c4"], [True, False, True, True], 1),
                   _chain(["r1", "r2", "r3"], [True] * 3, 5))


def _plant_drive(monkeypatch, world, act_of):
    """`chronicle.main` over a planted world: `drive` hands it back. `tell` (B38.76) reads the strands and eras of a real world, which a planted log of thin Events is not, so it answers nothing
    here; a real world is where it is observed (`test_a_chronicle_line_carries_era_story_and_left`)."""
    monkeypatch.setattr(SB, "drive", lambda *a, **k: (world, NS(act_of=act_of), [0]))
    monkeypatch.setattr(CH, "tell", lambda *a, **k: {})


def _run_main_over(monkeypatch, capsys, plant, *flags):
    """`chronicle.main` over a planted log: `drive` is replaced, nothing else (the consequence reader is real)."""
    log, act_of = plant()
    world = _world(log)
    world.acts = _acts(act_of)
    _plant_drive(monkeypatch, world, act_of)
    assert CH.main(["--seed", "0", "--seasons", "1", "--trace", *flags]) == 0
    return capsys.readouterr().out.splitlines()


def _actors(lines):
    return [l.split("|")[1].strip().split()[0] for l in lines]


def _case_a_depth_3_consequence_chain_outranks_a_depth_5_chain_of_refusals(monkeypatch, capsys):
    out = _run_main_over(monkeypatch, capsys, _depth5_refusals_then_depth3_writes)
    assert " acts=8 depth=3 " in out[0] and out[0].endswith("consequence_acts=3"), out[0]
    assert _actors(out[1:]) == ["p6", "p7", "p8"]                  # the writers, not the deeper refusals
    allacts = _run_main_over(monkeypatch, capsys, _depth5_refusals_then_depth3_writes, "--all-acts")
    assert " depth=5 " in allacts[0] and _actors(allacts[1:]) == ["p1", "p2", "p3", "p4", "p5"]


def _case_the_mutation_that_counts_every_act_a_consequence_act_puts_the_deeper_refusals_back(monkeypatch, capsys):
    """PLANTED FAILURE for the test above: with `consequence_acts` returning every act (the mutation), the
    depth-5 chain of refusals is picked again, so the assertion of the test above can fail."""
    monkeypatch.setattr(ARC, "consequence_acts",
                        lambda w, act_of, log=None: frozenset(a.id for a in act_of.values()))
    out = _run_main_over(monkeypatch, capsys, _depth5_refusals_then_depth3_writes)
    assert _actors(out[1:]) == ["p1", "p2", "p3", "p4", "p5"], out
    assert not (" acts=8 depth=3 " in out[0] and _actors(out[1:]) == ["p6", "p7", "p8"])


def test_a_shorter_chain_of_consequences_outranks_a_longer_chain_of_refusals(monkeypatch, capsys):
    """The default pick takes the chain that wrote something over a deeper chain of refusals."""
    failures = []
    try:
        with monkeypatch.context() as m:
            _case_a_depth_3_consequence_chain_outranks_a_depth_5_chain_of_refusals(m, capsys)
    except (AssertionError, pytest.fail.Exception) as e:
        failures.append(("a_depth_3_consequence_chain_outranks_a_depth_5_chain_of_refusals", str(e)))
    try:
        with monkeypatch.context() as m:
            _case_the_mutation_that_counts_every_act_a_consequence_act_puts_the_deeper_refusals_back(m, capsys)
    except (AssertionError, pytest.fail.Exception) as e:
        failures.append(("the_mutation_that_counts_every_act_a_consequence_act_puts_the_deeper_refusals_back", str(e)))
    assert not failures, failures


def _case_consequence_is_classified_by_ownership_as_read_arcs_does():
    """The Phase 1 close (CR-68's plan: ownership decides self from world). `ARC_SELF` counts only on the actor's OWN
    record and `ARC_WORLD` only on someone else's: a self-tend (the actor's own `body`) and a pupil's `capability`
    (another's, and `capability` is no world pair) are not consequences; another's `body` and the actor's own
    `capability` are. The planted failure is the pair-only reading, which counts all four."""
    cases = {  # act id -> (actor, receipt)
        "self_body": ("p1", _rc("p1", "body")),            # (Person, body) is world-only, the record is his own
        "other_body": ("p2", _rc("p9", "body")),           # world pair, another's record
        "own_capability": ("p3", _rc("p3")),               # self pair, his own record
        "pupil_capability": ("p4", _rc("p9")),             # self-only pair on another's record
    }
    log = [NS(id=f"e{k}", kind="k", causes=[k], changes=[rc]) for k, (_a, rc) in cases.items()]
    act_of = {e.id: NS(id=e.causes[0], actor=cases[e.causes[0]][0], verb="tend") for e in log}
    assert ("Person", "body") not in ARC.ARC_SELF and ("Person", "capability") not in ARC.ARC_WORLD
    assert ARC.consequence_acts(_world(log), act_of) == frozenset({"other_body", "own_capability"})


def _case_a_graded_loss_that_writes_counts_and_a_refusal_that_writes_nothing_does_not():
    loss = NS(id="el", kind="field.lost", causes=["loss"], changes=[_rc("p2", "body")])   # ARC_WORLD
    refusal = NS(id="er", kind="act.refused", causes=["refusal"], changes=[])
    noise = NS(id="en", kind="claim.deposited", causes=["noise"],
               changes=[_rc("p3", "claim_ledger"), _rc("p3", "under_way")])   # neither is on a roster
    log = [loss, refusal, noise]
    act_of = {e.id: NS(id=e.causes[0], actor=f"p{i + 1}", verb="fight") for i, e in enumerate(log)}
    assert ("Person", "body") in ARC.ARC_WORLD and ("Person", "claim_ledger") not in ARC.ARC_WORLD
    assert ARC.consequence_acts(_world(log), act_of) == frozenset({"loss"})
    # the control: the same refusal given a roster write becomes a consequence act, so the reader can say yes
    refusal.changes = [_rc("p2")]
    assert ARC.consequence_acts(_world(log), act_of) == frozenset({"loss", "refusal"})


def _case_the_seat_receipt_a_death_mints_is_no_write_of_a_record():
    seat = NS(id="et", kind=ARC.TENURE_CLOSED, causes=["slay"], changes=[_rc("office1")])
    world = _world([seat])
    world.offices = {"office1": object()}
    act_of = {"et": NS(id="slay", actor="p1", verb="fight")}
    assert ARC.consequence_acts(world, act_of) == frozenset()
    world.offices = {}                                       # the control: not an Office, the same Receipt is read as a
    act_of["et"] = NS(id="slay", actor="office1", verb="fight")   # record write, and the owner's own (a self pair) counts
    assert ARC.consequence_acts(world, act_of) == frozenset({"slay"})


def test_only_an_act_that_wrote_a_world_record_is_a_consequence():
    """Ownership and the written record decide which acts the chronicle counts as consequences."""
    failures = []
    try:
        _case_consequence_is_classified_by_ownership_as_read_arcs_does()
    except (AssertionError, pytest.fail.Exception) as e:
        failures.append(("consequence_is_classified_by_ownership_as_read_arcs_does", str(e)))
    try:
        _case_a_graded_loss_that_writes_counts_and_a_refusal_that_writes_nothing_does_not()
    except (AssertionError, pytest.fail.Exception) as e:
        failures.append(("a_graded_loss_that_writes_counts_and_a_refusal_that_writes_nothing_does_not", str(e)))
    try:
        _case_the_seat_receipt_a_death_mints_is_no_write_of_a_record()
    except (AssertionError, pytest.fail.Exception) as e:
        failures.append(("the_seat_receipt_a_death_mints_is_no_write_of_a_record", str(e)))
    assert not failures, failures


def test_an_act_that_wrote_nothing_is_cut_with_its_edges_and_depth_is_recomputed(monkeypatch, capsys):
    """RE-RECORDED PIN (CR-68). OLD default: header `acts=7 depth=4`, the chain p1..p4 through the refused
    `c2`, no `executed-only`. NEW default: `acts=7 depth=3 ... consequence_acts=6`, the rival p5..p7 (`c2` is
    cut, `c3` is a first act, `c4` depth 2). `--all-acts` reproduces the OLD default's body and fields."""
    default = _run_main_over(monkeypatch, capsys, _through_a_nothing_writing_act)
    assert default[0].split(" PYTHONHASHSEED=")[0].endswith("acts=7 depth=3")
    assert default[0].endswith("consequence_acts=6") and "executed-only" not in default[0]
    assert _actors(default[1:]) == ["p5", "p6", "p7"]

    old = _run_main_over(monkeypatch, capsys, _through_a_nothing_writing_act, "--all-acts")
    assert old[0].split(" PYTHONHASHSEED=")[0].endswith("acts=7 depth=4")           # the old pin
    assert _actors(old[1:]) == ["p1", "p2", "p3", "p4"]
    assert old[0].endswith("consequence_acts=6"), "the header lost its added field under --all-acts"


def _case_with_every_act_writing_the_consequence_pick_is_the_all_acts_pick(monkeypatch, capsys):
    """The cut's control: nothing cut, and the default renders exactly what `--all-acts` does."""
    plant = lambda: _joined(_chain(["c1", "c2", "c3", "c4"], [True] * 4, 1))
    default = _run_main_over(monkeypatch, capsys, plant)
    allacts = _run_main_over(monkeypatch, capsys, plant, "--all-acts")
    assert default == allacts and len(default) == 5 and default[0].endswith("consequence_acts=4")


def _case_a_log_with_no_consequence_act_says_so_and_does_not_fall_back(monkeypatch, capsys):
    plant = lambda: _joined(_chain(["f1", "f2"], [False, False], 1))
    out = _run_main_over(monkeypatch, capsys, plant)
    assert out[0].endswith("consequence_acts=0") and " depth=0 " in out[0]
    assert out[1:] == ["no consequence act in the log; --all-acts renders over every act"]


def _case_with_no_cross_person_answer_the_first_logged_act_is_rendered_alone():
    a = NS(id="a1", actor="p1", verb="speak")
    log = [NS(id="e1", kind="k", causes=["a1"])]
    rows = SB.read(log, {"e1": a}, [0])["acts"]
    text = CH.render(log, {"e1": a}, rows, {})
    assert text.splitlines()[0].startswith("no act answered another person's act")
    assert "1. season 0 | p1 speak | emitted k | opens the chain" in text
    assert CH.render([], {}, {}, {}) == "no acts in the log; nothing to chronicle"


def test_the_consequence_cut_at_its_edges(monkeypatch, capsys):
    """With nothing to cut, nothing to pick or nothing answered, the chronicle renders what it says it does."""
    failures = []
    try:
        with monkeypatch.context() as m:
            _case_with_every_act_writing_the_consequence_pick_is_the_all_acts_pick(m, capsys)
    except (AssertionError, pytest.fail.Exception) as e:
        failures.append(("with_every_act_writing_the_consequence_pick_is_the_all_acts_pick", str(e)))
    try:
        with monkeypatch.context() as m:
            _case_a_log_with_no_consequence_act_says_so_and_does_not_fall_back(m, capsys)
    except (AssertionError, pytest.fail.Exception) as e:
        failures.append(("a_log_with_no_consequence_act_says_so_and_does_not_fall_back", str(e)))
    try:
        _case_with_no_cross_person_answer_the_first_logged_act_is_rendered_alone()
    except (AssertionError, pytest.fail.Exception) as e:
        failures.append(("with_no_cross_person_answer_the_first_logged_act_is_rendered_alone", str(e)))
    assert not failures, failures


def test_a_matured_term_is_read_term_and_a_same_tick_close_is_not():
    """MATTER closes a matured term with `causes=[term.declared_by]`, the declaring act's id, so the act
    names it; only its tick tells it from a close the act made itself. Planted, on a stub world."""
    acts = {"a_oblige": NS(id="a_oblige", verb="oblige"), "a_revoke": NS(id="a_revoke", verb="revoke"),
            "a_release": NS(id="a_release", verb="release")}
    log = [
        NS(id="e1", kind="tenure.opened", causes=["a_oblige"], emitted_at=3),
        NS(id="e2", kind="tenure.closed", causes=["a_oblige"], emitted_at=9),     # matured: later than the act
        NS(id="e3", kind="tenure.closed", causes=["a_revoke"], emitted_at=4),     # the act's own verb
        NS(id="e4", kind="tenure.opened", causes=["a_release"], emitted_at=5),
        NS(id="e5", kind="tenure.closed", causes=["a_release"], emitted_at=5),    # closed by the act, same tick
        NS(id="e6", kind="tenure.closed", causes=[], emitted_at=6),               # no act at all
    ]
    got = CH.tenure_changes_by_cause(NS(log=log, acts=acts))
    assert got["term"] == 2 and got["revocation"] == 1 and got["other"] == 3 and sum(got.values()) == 6, got


# ---- B36.06: what each act was about, a pick that starts from a close, a focalized telling ----------

def _act(i, actor, verb, subject=None):
    return NS(id=i, actor=actor, verb=verb, payload={} if subject is None else {"subject": subject})


def _death_chain():
    """`detain -> determine -> fight`, three persons, the fight's own Event a death (a `person.died` writing `(Person, exists)` with
    mode `delete`); logged AFTER a deeper chain of four `utter`s that closes nothing. Subjects: a person, a matter id, a person."""
    acts = {a.id: a for a in (_act("u1", "p6", "utter"), _act("u2", "p7", "utter"), _act("u3", "p8", "utter"), _act("u4", "p9", "utter"),
                              _act("dt", "p1", "detain", "p2"), _act("dm", "p3", "determine", "m1"), _act("ft", "p4", "fight", "p5"))}
    ev = lambda i, kind, causes, changes=(): NS(id=i, kind=kind, causes=causes, changes=list(changes), emitted_at=0)
    log = [ev("eu1", "speech.made", ["u1"]), ev("eu2", "speech.made", ["u2", "eu1"]), ev("eu3", "speech.made", ["u3", "eu2"]),
           ev("eu4", "speech.made", ["u4", "eu3"]),
           ev("edt", "act.detained", ["dt"]), ev("edm", "matter.determined", ["dm", "edt"]),
           ev("eft", "field.lost", ["ft", "edm"]),
           ev("edead", "person.died", ["ft", "eft"], [Receipt(subject="p5", mode="delete", driver="plant", field="exists")])]
    act_of = {e.id: acts[e.causes[0]] for e in log}
    persons = {"p1": NS(name="Ada"), "p2": NS(name="Bo"), "p4": NS(name="Dee"), "p5": NS(name="Eli")}
    return log, act_of, persons


def _acts(act_of):
    """The act store's slice `corpus_run.closed_by` reads (`attribution.causing_act`: `acts.get`) beside the one `_world` plants."""
    return NS(scene_of=lambda act_id: None, get={a.id: a for a in act_of.values()}.get)


def _closed(log, act_of):
    w = _world(log)
    w.acts = _acts(act_of)
    return closed_by(w, log)


def test_every_line_with_a_subject_names_it():
    """Gate (1): a line names its act's `subject` operand, a person by name and a matter by its id; a subject-less act's line gains nothing.
    Planted, so the subject is known; the real seed's run is read in the receipt."""
    log, act_of, persons = _death_chain()
    rows = SB.read(log, act_of, [0])["acts"]
    chain = ["u1", "u2", "u3", "u4"]
    ls = CH.lines(log, act_of, rows, persons, chain=["dt", "dm", "ft"])
    assert [l["about"] for l in ls] == ["Bo", "m1", "Eli"]
    assert CH.render(log, act_of, rows, persons, chain=["dt", "dm", "ft"]).splitlines() == [
        "1. season 0 | Ada detain Bo | emitted act.detained | opens the chain",
        "2. season 0 | p3 determine m1 | emitted matter.determined | answers 1. Ada detain",
        "3. season 0 | Dee fight Eli | emitted field.lost, person.died | answers 2. p3 determine"]
    assert [l["about"] for l in CH.lines(log, act_of, rows, persons, chain=chain)] == ["", "", "", ""]   # an act with no subject says nothing more
    assert " | emitted" in CH.render(log, act_of, rows, persons, chain=chain).splitlines()[0]
    assert not any(l["about"] and l["about"] == l["actor"] for l in ls), "the about read the actor: the second reading of subject crept in"


def test_a_planted_detain_determine_fight_reads_back_from_the_death():
    """Gate (2): the default pick ends on the death, three lines, three subjects, though a deeper chain of `utter`s closes nothing;
    `--pick depth`'s function still picks that deeper chain."""
    log, act_of, persons = _death_chain()
    rows = SB.read(log, act_of, [0])["acts"]
    assert CH.deepest_chain(rows) == ["u1", "u2", "u3", "u4"]
    closed = _closed(log, act_of)
    assert closed == {"edead": "act"}, closed
    assert CH.closing_chain(rows, log, act_of, closed) == ["dt", "dm", "ft"]
    ls = CH.lines(log, act_of, rows, persons, chain=CH.closing_chain(rows, log, act_of, closed))
    assert [(l["actor"], l["verb"], l["about"]) for l in ls] == [("Ada", "detain", "Bo"), ("p3", "determine", "m1"), ("Dee", "fight", "Eli")]
    assert CH.closing_chain(rows, log, act_of, {}) == CH.deepest_chain(rows)          # nothing closed: today's depth rule


def test_main_starts_from_a_close_by_default_and_says_when_none_closed(monkeypatch, capsys):
    log, act_of, persons = _death_chain()
    world = _world(log)
    world.persons = persons
    world.tenures, world.offices = [], {}
    world.acts = _acts(act_of)
    _plant_drive(monkeypatch, world, act_of)
    monkeypatch.setattr(ARC, "consequence_acts", lambda w, act_of, log=None: frozenset(a.id for a in act_of.values()))
    assert CH.main(["--seed", "0", "--seasons", "1", "--all-acts"]) == 0
    out = capsys.readouterr().out.splitlines()
    assert " pick=close " in out[0] and [l.split("|")[1].strip() for l in out[1:]] == ["Ada detain Bo", "p3 determine m1", "Dee fight Eli"], out
    assert CH.main(["--seed", "0", "--seasons", "1", "--all-acts", "--pick", "depth"]) == 0
    out = capsys.readouterr().out.splitlines()
    assert " pick=depth " in out[0] and len(out) == 5 and "p6 utter" in out[1], out
    world.log = [e for e in log if e.kind != "person.died"]                     # the control: no close in the log
    assert CH.main(["--seed", "0", "--seasons", "1", "--all-acts"]) == 0
    out = capsys.readouterr().out.splitlines()
    assert " pick=depth(no-act-closed-anything) " in out[0] and "p6 utter" in out[1], out


def test_the_end_is_the_rarest_closing_kind_then_the_latest_season_then_log_order():
    """Two acts each write a closing Event. Rarity of the Event kind in the log decides first (the later season does not rescue the common
    kind), then the later season, then the first logged."""
    acts = {a.id: a for a in (_act("x", "p1", "fight"), _act("y", "p2", "fight"), _act("z", "p3", "fight"), _act("n", "p4", "utter"))}
    ev = lambda i, kind, a: NS(id=i, kind=kind, causes=[a], changes=[])
    def pick(kinds, bounds):
        log = [ev("ex", kinds[0], "x"), ev("ey", kinds[1], "y"), ev("ez", kinds[2], "z"), ev("en1", "k.common", "n"), ev("en2", "k.common", "n")]
        act_of = {e.id: acts[e.causes[0]] for e in log}
        rows = SB.read(log, act_of, bounds)["acts"]
        return CH.closing_chain(rows, log, act_of, {"ex": "act", "ey": "act", "ez": "act"})
    assert pick(["k.common", "k.rare", "k.common"], [0]) == ["y"]                 # the rare kind, though x and z come first and last
    assert pick(["k.same", "k.same", "k.same"], [0, 2]) == ["z"]                  # equal rarity: z is season 1, the latest
    assert pick(["k.same", "k.same", "k.other"], [0]) == ["z"]                    # z's kind is seen once, x and y's twice
    assert pick(["k.same", "k.same", "k.same"], [0]) == ["x"]                     # all equal: log order


def _case_equal_depth_walk_back_takes_the_rare_verb():
    """Gate (4): the end `x` answers two depth-1 acts, `b` (verb `utter`, seen fifty times in the seed) and `c` (verb `tend`, seen once).
    `b` is logged first and sorts first; the walk back goes through `c`. The control swaps the counts and the walk goes through `b`."""
    def chain_for(b_verb, c_verb):
        acts = {"b": _act("b", "p1", b_verb), "c": _act("c", "p2", c_verb), "x": _act("x", "p3", "fight")}
        acts.update({f"f{i}": _act(f"f{i}", f"q{i}", "utter") for i in range(49)})            # `utter` fifty times in the seed in all (b or the 49)
        log = [NS(id="eb", kind="k.b", causes=["b"], changes=[]), NS(id="ec", kind="k.c", causes=["c"], changes=[]),
               NS(id="ex", kind="k.x", causes=["x", "eb", "ec"], changes=[])]
        log += [NS(id=f"ef{i}", kind="k.f", causes=[f"f{i}"], changes=[]) for i in range(49)]
        act_of = {e.id: acts[e.causes[0]] for e in log}
        rows = SB.read(log, act_of, [0])["acts"]
        assert rows["x"]["cross"] == ["b", "c"] and rows["b"]["depth"] == rows["c"]["depth"] == 1
        return CH.closing_chain(rows, log, act_of, {"ex": "act"})
    assert chain_for("utter", "tend") == ["c", "x"]                                       # b's verb is the common one: take c
    assert chain_for("tend", "utter") == ["b", "x"]                                       # the control: b's verb is the rare one
    assert chain_for("tend", "tend") == ["b", "x"]                                        # equal rarity: log order


def test_the_walk_back_takes_the_shallower_antecedent_then_the_rarer_verb():
    """The walk back takes the antecedent one level shallower, and among equals the rarer verb."""
    failures = []
    try:
        _case_the_walk_back_takes_the_antecedent_one_level_shallower_not_the_first_sorted()
    except (AssertionError, pytest.fail.Exception) as e:
        failures.append(("the_walk_back_takes_the_antecedent_one_level_shallower_not_the_first_sorted", str(e)))
    try:
        _case_equal_depth_walk_back_takes_the_rare_verb()
    except (AssertionError, pytest.fail.Exception) as e:
        failures.append(("equal_depth_walk_back_takes_the_rare_verb", str(e)))
    assert not failures, failures


def _witnessed():
    """`a1 -> a2 -> a3`, three persons. `w1` holds a firsthand claim deposited from a1's Event and an `inferred` one deposited beside a
    finding (two causes: the finding's Event, then the trail Event of a2); nothing of a3."""
    acts = {a.id: a for a in (_act("a1", "p1", "speak"), _act("a2", "p2", "answer"), _act("a3", "p3", "accept"), _act("fd", "w1", "research"))}
    ev = lambda i, kind, causes, changes=(): NS(id=i, kind=kind, causes=causes, changes=list(changes), emitted_at=0)
    log = [ev("e1", "k.one", ["a1"], [_rc("p1")]), ev("e2", "k.two", ["a2", "e1"], [_rc("p2")]), ev("e3", "k.three", ["a3", "e2"], [_rc("p3")]),
           ev("efd", "finding.made", ["fd"]),
           ev("d1", "claim.deposited", ["e1"], [_rc("c1", "claim_ledger")]),
           ev("d2", "claim.deposited", ["efd", "e2"], [_rc("c2", "claim_ledger")])]
    act_of = {e.id: acts[e.causes[0]] for e in log[:4]}
    claims = [Claim("c1", "w1", "p1", "k.one", True, 0, "firsthand", 5, "own"), Claim("c2", "w1", "p2", "k.two", True, 0, "inferred", 5, "own")]
    return log, act_of, NS(id="w1", ledger=claims)


def _case_focus_tags_saw_and_inferred():
    """Gate (5): through `account(w.persons[pid], since=(0, 0))`, a claim deposited by a witnessing channel is `saw`, one deposited beside
    a finding is `inferred`; an act none of whose Events the person holds a claim of is not in the telling. `main --focus` renders only those."""
    log, act_of, w1 = _witnessed()
    tags = CH.focus_tags(log, act_of, account(w1, since=(0, 0)))
    assert tags == {"a1": "saw", "a2": "inferred"}, tags
    assert CH.focus_tags(log, act_of, account(NS(id="w1", ledger=[]), since=(0, 0))) == {}      # holding nothing, tags nothing
    assert CH.focus_tags(log, act_of, account(w1, since=(1, 0))) == {}                          # `since` is `(tick, lap)`: both claims landed at tick 0


def _case_main_focus_renders_only_what_the_focalizer_holds(monkeypatch, capsys):
    log, act_of, w1 = _witnessed()
    world = _world(log)
    world.persons = {"w1": w1}
    world.tenures, world.offices = [], {}
    world.acts = _acts(act_of)
    _plant_drive(monkeypatch, world, act_of)
    assert CH.main(["--seed", "0", "--seasons", "1", "--focus", "w1"]) == 0
    out = capsys.readouterr().out.splitlines()
    assert out[0].endswith(" focus=w1"), out[0]
    body = out[1:]
    assert [l.split("|")[1].strip() for l in body] == ["p1 speak", "p2 answer"] and "[saw]" in body[0] and "[inferred]" in body[1], body
    assert not any("accept" in l for l in body), "the render holds an act the focalizer holds no deposit for"
    assert CH.main(["--seed", "0", "--seasons", "1", "--trace"]) == 0
    whole = capsys.readouterr().out.splitlines()
    assert len(whole) == 4 and "focus=" not in whole[0] and not any("[saw]" in l for l in whole), whole       # the omniscient render is unchanged


def test_a_focalizer_is_told_only_what_they_hold(monkeypatch, capsys):
    """A focused render holds only the acts the person holds a claim of, tagged saw or inferred."""
    failures = []
    try:
        _case_focus_tags_saw_and_inferred()
    except (AssertionError, pytest.fail.Exception) as e:
        failures.append(("focus_tags_saw_and_inferred", str(e)))
    try:
        with monkeypatch.context() as m:
            _case_main_focus_renders_only_what_the_focalizer_holds(m, capsys)
    except (AssertionError, pytest.fail.Exception) as e:
        failures.append(("main_focus_renders_only_what_the_focalizer_holds", str(e)))
    assert not failures, failures


# ---- B36.07: the case thread ---------------------------------------------------------------------

def test_case_thread_render_moves_no_hash():
    """B36.07 (game-state, `season_loop`), on `build_hearing`'s real fold over ten seeds: the accuser's own `speak` cites a claim he holds (the deed claim `c_deed`, planted, and
    the `case.opened` claim the opening deposited), and a Record; his `determine` follows, whatever band either draws. `case_thread` of the file names the Event that ended the
    matter and the act that caused it, has one line for EACH `filed` stage the file holds, and for each filed claim the claim and where it walks back to (a deposited claim: the deed
    Event, `open_case` here; the planted one: that no Event deposited it). The content hash, log length and write list are equal after the render, and so is B36.06's render of the
    same world (the control). `--focus`'s telling is a subset of the thread, each act line tagged."""
    from ..queries.inputs import is_filed
    from ..state.carriers import Act
    from .test_sc_hearing_admission import G, cite, fold_and_witness, hearing, records_of
    from .test_u7_remit import _fold
    checked = filed_total = walked = 0
    for seed in range(10):
        w, d, case = hearing(seed, "case_file")
        opened = next(c for p in w.persons.values() for c in p.ledger if c.predicate == "case.opened" and c.subject == case)
        if opened not in w.persons[G.ACCUSER].ledger:                      # the opening is deposited to the bench, not the accuser (a tender is service): he holds it as he holds `c_deed`, planted
            w.persons[G.ACCUSER].ledger.append(opened)
        fold_and_witness(w, d, cite(w, ("c_deed", opened.id, records_of(w, G.ACCUSER)[0])))
        ended = [e.kind for e in _fold(w, d, Act(id="dt", actor=G.ACCUSER, verb="determine", via=G.ACCUSER_SEAT, payload={"subject": G.ACCUSED})) if e.kind.startswith("matter.")]
        act_of = CH._act_of(w)
        rendered = lambda: CH.render(w.log, act_of, SB.read(w.log, act_of, [0])["acts"], w.persons, w.acts, w.propositions)
        before, control = (w.content_hash(), len(w.log), list(w.writes)), rendered()
        thread = CH.case_thread(w, case)
        told = CH.case_thread(w, case, focus=G.ACCUSER)
        assert (w.content_hash(), len(w.log), list(w.writes)) == before and rendered() == control, seed
        filed = [(i, st) for i, st in enumerate(w.records[case].stages) if is_filed(st)]
        held = [l for l in thread if l.startswith("held")]
        assert len(ended) == 1 and len(held) == 1 and "determine the accused" in held[0] and ended[0] in held[0], (seed, ended, held)
        assert [l.split(" filed ")[0].strip() for l in thread if " filed on the " in l] == [f"{i}." for i, _ in reversed(filed)], (seed, thread)
        for _i, st in filed:
            if hasattr(st[4], "predicate"):
                assert any(l.strip().startswith("item: ") and st[4].predicate in l for l in thread), (seed, st[4], thread)
        deed = [l for l in thread if "first deed" in l]
        assert all("case.opened" in l and "open_case" in l for l in deed), (seed, deed)
        assert told[0].endswith(f"focus={G.ACCUSER}") and all(l.rsplit(" [", 1)[0] in thread for l in told[1:-1]) and told[-1].endswith(f"not held by {G.ACCUSER})"), (seed, told)
        filed_total, walked, checked = filed_total + len(filed), walked + len(deed), checked + 1
    assert checked == 10 and filed_total >= 10 and walked >= 1, (checked, filed_total, walked)


# ---- B38.76: the era, the story and what the act left -------------------------------------------

@pytest.fixture(scope="module")
def one_season():
    """A real realm run for one season at seed 0 (`cap=None`): the smallest run in which an act sits in a strand and persons hold a belief about the head seat."""
    return SB.drive(SEED, 1, "off", None)


def test_a_chronicle_line_carries_era_story_and_left(one_season):
    """B38.76 (game-state, `season_loop`), over a real one-season realm. `tell` names, for each act of a chain, the era of its first Event, the strand it belongs to and what it left; `lines`
    carries them as `era`, `story` and `left` and `render` prints each that holds something. The three are read off the finished world: its content hash, log length and write list are equal after.
    A line printed with no `told` carries `""`, `""` and `[]` and prints none of them (the render before B38.76). `left` is `storybar.durable_writes`, the definition `null_scenes` counts by: a
    planted act whose only claim deposits are in a BYSTANDER's ledger leaves nothing, and the same act with a deposit in its actor's ledger leaves it (the control that `left` can be empty and not).
    Under `focus`, the era is the focalizer's own: one who holds no `held_by` claim on a head seat names it `unknown`, while one who does names the holder he believes."""
    w, d, bounds = one_season
    before = (w.content_hash(), len(w.log), list(w.writes))
    rows = SB.read(w.log, d.act_of, bounds)["acts"]
    told = CH.tell(w, d.act_of, list(rows))
    storied = [a for a, v in told.items() if v["story"]]
    assert len(told) == len(rows) and storied, f"{len(told)} acts told, {len(storied)} in a story: the check is vacuous"
    chain = storied[:1] + [a for a in rows if a not in storied][:1]
    ls = CH.lines(w.log, d.act_of, rows, w.persons, w.acts, w.propositions, chain, None, told)
    assert [l["act"] for l in ls] == chain
    for l in ls:
        assert (l["era"], l["story"], l["left"]) == (told[l["act"]]["era"], told[l["act"]]["story"], told[l["act"]]["left"])
        assert l["era"] and "year" in l["era"] and all(":" in x for x in l["left"]), l
    text = CH.render(w.log, d.act_of, rows, w.persons, w.acts, w.propositions, chain, None, told)
    assert f"| era {ls[0]['era']} | story {ls[0]['story']} | " in text.splitlines()[0] and "| story " not in text.splitlines()[1], text
    bare = CH.lines(w.log, d.act_of, rows, w.persons, w.acts, w.propositions, chain)
    assert [(l["era"], l["story"], l["left"]) for l in bare] == [("", "", [])] * 2
    assert "| era " not in CH.render(w.log, d.act_of, rows, w.persons, w.acts, w.propositions, chain)
    # under a viewpoint: the era he holds, from his own ledger
    seats = set(HEAD_SEAT.values())
    knows = lambda p: any(c.subject in seats and c.predicate == "held_by" for c in p.ledger)
    blind = next((p.id for p in w.persons.values() if not knows(p)), None)
    seeing = next(p.id for p in w.persons.values() if knows(p) and era_known(p, HEAD_SEATS)[0] is not None)
    assert blind is not None, "every person holds a belief about a head seat: the unknown reading is unobserved"
    first = chain[0]
    assert CH.tell(w, d.act_of, [first], blind)[first]["era"].startswith("an era not yet heard of")
    era = CH.tell(w, d.act_of, [first], seeing)[first]["era"]
    assert "an era not yet heard of" not in era
    holder = era_known(w.persons[seeing], HEAD_SEATS)[0]
    assert holder is not None and w.persons[holder].name in era, (holder, era)       # he names the holder HE believes, not "no one"
    assert (w.content_hash(), len(w.log), list(w.writes)) == before


def test_left_is_the_durable_write_and_not_a_bystanders_sighting():
    """B38.76 (game-state, `season_loop`): the control of `left`. On `test_storybar`'s planted act, a deposit in a bystander's ledger alone leaves `[]`, a deposit in the actor's ledger leaves a
    `kind:subject` pair: `tell` reads `null_scenes`'s predicate and not a second one."""
    from .test_storybar import _leave_only, _uttered
    seen = {}
    for holders in (set(), {"p_mid", "p_other"}, {"p_low"}):
        w, act = _uttered("p_high")
        _leave_only(w, act, holders)
        told = CH.tell(w, CH._act_of(w), [act.id])
        seen[frozenset(holders)] = told[act.id]["left"]
        assert told[act.id]["era"] and (bool(told[act.id]["left"]) is bool(holders & {"p_low"})), (holders, told)
        assert bool(SB.null_scenes(w, 1)["null"]) is (not told[act.id]["left"]), holders
    assert seen[frozenset()] == [] and seen[frozenset({"p_mid", "p_other"})] == [] and len(seen[frozenset({"p_low"})]) >= 1, seen


def _names_in(text: str, names) -> list:
    """The names of `names` that `text` holds as a whole word, any case."""
    return [n for n in names if re.search(rf"(?<!\w){re.escape(n)}(?!\w)", text, re.IGNORECASE)]


def test_no_telling_template_names_a_person_seat_or_faction():
    """B38.76 (game-state, `season_loop`), the rename falsifier: over the built realm's persons (id and name), seats (id and post) and factions, no template of `telling.yaml` holds one as a word, so
    renaming a person or a seat changes no row of it. The same check reads a planted template that names the realm's first person, so it can fail."""
    from ..boot.realm import build_realm
    w = build_realm(SEED, None)
    names = {x for p in w.persons.values() for x in (p.id, p.name) if x}
    names |= {x for o in w.offices.values() for x in (o.id, o.post) if x}
    names |= set(FACTIONS) | set(FOREIGN_FACTION_IDS) | set(HEAD_SEAT) | set(HEAD_SEAT.values())
    t = CH.telling()
    texts = [*t.era.values(), *t.named.values(), *t.story.values()]
    assert len(names) > 100 and len(texts) > 20, (len(names), len(texts))
    assert [(x, _names_in(x, names)) for x in texts if _names_in(x, names)] == []
    planted = f"the reign of {next(iter(w.persons.values())).name}, year {{year}}"
    assert _names_in(planted, names), "the check cannot see a planted name; it is absent"
