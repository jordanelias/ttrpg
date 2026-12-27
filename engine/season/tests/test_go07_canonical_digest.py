"""GO-07 (batch B10-03b, the port gate's first position): THE PORTABLE DIGEST.

`World.content_hash` and `_entity_digest` fold a canonical, language-neutral byte encoding (the
table above `_OBJECT_HEADS` in `state/world.py`) under the same `blake2b`-128, no longer Python's
`repr()` and f-string formatting. Two halves:

  * THE VECTORS. Fixture entities whose encodings are committed byte strings, generated once from
    the encoder and pasted in: the port is built against them, so a change here is a declared
    format move that re-builds every pin. MUTATION, run 2026-10-28 and reverted: `_object_head`
    made to drop a dataclass's last field turns the Tenure vector test RED and the one-field test
    RED on `term`.
  * THE CONTROL. For seeds 0, 1 and 2 after one season: the hash, the act count, the census and the
    length of the Event log equal the shipped world's literals, which `_realm_goldens.py` owns
    (the one owner of every realm hash; this file's control is the one test that reads the shipped
    pin). AFTER GO-07 THIS CONTROL IS A CHANGE DETECTOR: a batch that moves the world re-records the
    owner, in its own commit, and names the mover there.
"""

from __future__ import annotations

import copy
import hashlib
import json
import os
import subprocess
import sys
import types
from dataclasses import fields, replace
from enum import Enum
from fractions import Fraction
from pathlib import Path
from typing import NamedTuple

import pytest

from ..data.requires import UNKNOWN, Observation
from ..harness import populated as POP
from ..boot.realm import build_realm
from ..state.carriers import Event, Rung, Site, StateChange, Tenure, Term
from ..state.gate import Subject
from ..data.fixtures import DEFAULT_FIXTURES
from ..state.world import SnapshotRefused, World, canonical, _entity_digest, decode, encode
from ._realm_goldens import BUILD, CENSUS, SHIPPED

ROOT = Path(__file__).resolve().parents[3]


# --- THE VECTORS -----------------------------------------------------------------------------------

def _tenure() -> Tenure:
    """Str (a non-ASCII one, so a length is a BYTE count), int (a negative one), None, True, float,
    list, tuple, mapping and a nested dataclass (`Term`). `F` and `U` are pinned directly below."""
    return Tenure("t_fix", "p_rené", "set_town", "hold", 3, None, "Partial",
                  {"remit_acts": ("issue", "dispatch"), "w": 0.1, "n": -2, "ok": True,
                   "none": None, "l": [1, "x"]},
                  Term(7, "act:x"))


TENURE_VECTOR = (
    b"os6:Tenure9:"
    b"s2:ids5:t_fix"
    b"s7:subjects7:p_ren\xc3\xa9"
    b"s6:objects8:set_town"
    b"s4:kinds4:hold"
    b"s5:sincei3;"
    b"s5:untilN"
    b"s6:degrees7:Partial"
    b"s7:payloadm6:s10:remit_actst2:s5:issues8:dispatchs1:ll2:i1;s1:xs1:ni-2;"
    b"s1:wf3fb999999999999as2:okTs4:noneN"
    b"s4:termos4:Term2:s10:matures_ati7;s11:declared_bys5:act:x")
TENURE_VECTOR_HASH = "2bbf9687ea938a411784490f75428672"

# `Rung` is not a dataclass: its `_DECLARED` fields, sorted by name.
RUNG_VECTOR = (b"os4:Rung7:s5:datesl0:s2:ids5:r_fixs4:kinds10:settlement"
               b"s7:recordsl0:s5:sitesl0:s6:storesm1:s5:graini3;s5:yieldm0:")
OBSERVATION_VECTOR = b"os11:Observation3:s7:subjects3:p_xs9:predicates9:conditions5:valueU"

# A whole world, frame by frame, in `content_hash`'s order: collections, tenures, then the log.
#
# THE THREE ORDERS DISAGREE HERE, ON PURPOSE, so a port that sorts everything by encoded bytes fails
# this vector: collection keys sort by raw `str` (`r_aaaaaa` before `r_fix`, though `s5:r_fix` precedes
# `s8:r_aaaaaa` as bytes), Tenure ids by raw `str` (`t_aaaaa` before `t_in`), and a mapping's entries by
# encoded bytes (`s2:bb` before `s3:aaa`, though `aaa` precedes `bb` as a `str`).
WORLD_FRAMES = (
    b"t3:s5:rungss8:r_aaaaaaos4:Rung7:s5:datesl0:s2:ids8:r_aaaaaas4:kinds10:settlement"
    b"s7:recordsl0:s5:sitesl0:s6:storesm2:s2:bbi1;s3:aaai2;s5:yieldm0:",
    b"t3:s5:rungss5:r_fixos4:Rung7:s5:datesl0:s2:ids5:r_fixs4:kinds10:settlement"
    b"s7:recordsl0:s5:sitesl0:s6:storesm1:s5:graini3;s5:yieldm0:",
    b"t3:s5:sitess5:s_fixos4:Site4:s2:ids5:s_fixs4:rungs5:r_fixs4:kinds7:harbours9:conditioni4;",
    b"t3:s6:docketi0;m1:s4:openF",
    b"t3:s1:Ts7:t_aaaaaos6:Tenure9:s2:ids7:t_aaaaas7:subjects8:r_aaaaaas6:objects7:r_realm"
    b"s4:kinds7:contains5:sincei0;s5:untilNs6:degreeNs7:payloadNs4:termN",
    b"t3:s1:Ts4:t_inos6:Tenure9:s2:ids4:t_ins7:subjects5:r_fixs6:objects7:r_realms4:kinds7:contain"
    b"s5:sincei0;s5:untilNs6:degreeNs7:payloadNs4:termN",
    b"t7:s1:Es4:ev_1s11:site.workedi2;i9;s7:Partialt2:s5:act:xs5:act:y",
    b"t6:s1:~s5:s_fixs5:writes5:act:xs9:conditioni-1;",
    b"t2:s1:^os11:Observation3:s7:subjects5:s_fixs9:predicates9:conditions5:valuei4;",
)
# RE-DERIVED (v17 M.C): an Event's frame holds the day it happened on, after its season (`e.day`). Was `34224716fe583b71b7f9c38a7b40dec4`, over six fields.
WORLD_VECTOR_HASH = "ab1576197005b4a1194c199c97a38cc5"


def _tiny_world() -> World:
    w = World(0)
    w.rungs["r_fix"] = Rung("r_fix", "settlement", stores={"grain": 3})
    w.rungs["r_aaaaaa"] = Rung("r_aaaaaa", "settlement", stores={"bb": 1, "aaa": 2})
    w.sites["s_fix"] = Site("s_fix", "r_fix", "harbour", condition=4)
    w.add_tenure(Tenure("t_in", "r_fix", "r_realm", "contain", 0))
    w.add_tenure(Tenure("t_aaaaa", "r_aaaaaa", "r_realm", "contain", 0))
    w.docket = [{"open": False}]
    # A hand-built log, as `test_wb_the_carrier_moves_the_seeded_hash` strips one: the format of the
    # Event, change and observed frames is what is pinned, not how an Event reaches the log.
    w.log = [Event("ev_1", "site.worked",
                   [StateChange("s_fix", "write", "act:x", "condition", -1)],
                   ["act:x", "act:y"], 2, "Partial", (Observation("s_fix", "condition", 4),), day=9)]
    return w


def test_go07_the_fixture_entities_encode_to_the_committed_vectors():
    enc = _entity_digest(_tenure())
    assert enc == TENURE_VECTOR, enc
    assert hashlib.blake2b(enc, digest_size=16).hexdigest() == TENURE_VECTOR_HASH
    assert _entity_digest(Rung("r_fix", "settlement", stores={"grain": 3})) == RUNG_VECTOR
    assert _entity_digest(Observation("p_x", "condition", UNKNOWN)) == OBSERVATION_VECTOR


def test_go07_a_copied_unknown_is_still_unknown():
    """`UNKNOWN` is the one instance of a plain class with no `__deepcopy__`, so `copy.deepcopy` makes a
    SECOND instance and an identity test misses it. A world copied after a run (`test_person_projection`,
    `storybar.fork`) must hash as the original, and its UNKNOWN-valued observations must not raise."""
    assert copy.deepcopy(UNKNOWN) is not UNKNOWN, "the premise: a deep copy is a second instance"
    assert canonical(copy.deepcopy(UNKNOWN)) == b"U"
    assert _entity_digest(copy.deepcopy(Observation("p_x", "condition", UNKNOWN))) == OBSERVATION_VECTOR
    w = _tiny_world()
    w.log[0].observed = (Observation("s_fix", "condition", UNKNOWN),)
    assert copy.deepcopy(w).content_hash() == w.content_hash()
    assert w.content_hash() != _tiny_world().content_hash(), "the UNKNOWN observation was not hashed"


def test_go07_the_world_hash_is_blake2b_over_the_committed_frames():
    w = _tiny_world()
    assert w.content_hash() == hashlib.blake2b(b"".join(WORLD_FRAMES), digest_size=16).hexdigest()
    assert w.content_hash() == WORLD_VECTOR_HASH


def test_go07_a_float_encodes_as_its_ieee754_bit_pattern():
    assert canonical(0.1) == b"f3fb999999999999a"
    assert canonical(1.0) == b"f3ff0000000000000"
    # `repr` would write `0.0` and `-0.0`; the bit patterns differ in the sign bit, and neither is text.
    assert canonical(-0.0) == b"f8000000000000000" and canonical(0.0) == b"f" + b"0" * 16
    enc = _entity_digest(_tenure())
    assert b"s1:wf3fb999999999999a" in enc, "the fixture's float field is not its bit pattern"
    assert repr(0.1).encode() not in enc, "a float reached the encoding as its `repr`"
    assert canonical(0.1 + 0.2) != canonical(0.3)


def test_go07_length_prefixing_separates_adjacent_strings():
    assert canonical(("ab", "c")) == b"t2:s2:abs1:c"
    assert canonical(("a", "bc")) == b"t2:s1:as2:bc"
    # The old log fold wrote `causes` as `','.join(e.causes)`, so these two cause lists collided.
    assert ",".join(("a,b",)) == ",".join(("a", "b"))
    assert canonical(("a,b",)) != canonical(("a", "b"))
    assert len({canonical(("",)), canonical(()), canonical([])}) == 3


def test_go07_mapping_and_set_order_cannot_reach_the_encoding():
    assert canonical({"b": 1, "a": 2, 3: None}) == canonical({3: None, "a": 2, "b": 1})
    assert canonical({"b": 1, "a": 2}) == b"m2:s1:ai2;s1:bi1;"
    assert canonical({"x", "y", "z"}) == b"u3:s1:xs1:ys1:z"
    assert canonical(frozenset({"y", "x"})) == b"z2:s1:xs1:y" != canonical({"x", "y"})
    # A set sorts by its ENCODED items (`s1:b` before `s2:aa`), not by the raw `str` (`aa` before `b`).
    assert canonical({"b", "aa"}) == b"u2:s1:bs2:aa"
    assert len({canonical(1), canonical(True), canonical(1.0)}) == 3
    assert canonical((True, False)) == b"t2:TF"

    class _E(Enum):
        A = "a"
    assert canonical(_E.A) == b"es1:a"
    # A set of strings iterates in a per-process order; its encoding must not.
    prog = ("import sys; sys.path.insert(0, sys.argv[1]); "
            "from engine.season.state.world import canonical; "
            "s = {f'id_{i}' for i in range(40)}; print(list(s)[:3], canonical(s).hex())")
    outs = [subprocess.run([sys.executable, "-c", prog, str(ROOT)], capture_output=True,
                           text=True, check=True,
                           env={**os.environ, "PYTHONHASHSEED": seed}).stdout.strip()
            for seed in ("0", "1")]
    (order0, enc0), (order1, enc1) = (o.rsplit(" ", 1) for o in outs)
    assert order0 != order1, "the two processes iterated the set alike: this leg observed nothing"
    assert enc0 == enc1, "a set's encoding moved with PYTHONHASHSEED"


def test_go07_a_named_tuple_encodes_as_an_object_in_field_order():
    class _P(NamedTuple):
        x: int
        y: str
    assert canonical(_P(1, "a")) == b"os2:_P2:s1:xi1;s1:ys1:a"
    assert canonical(_P(1, "a")) != canonical((1, "a"))


def test_go07_a_subclass_of_a_scalar_or_sequence_encodes_as_its_base():
    """`_encode_into` takes the exact-type branch for the hot types and a subclass fallback for the
    rest; a subclass instance (a `SeatId`, a numpy-style float, an int or sequence subclass) encodes
    byte-for-byte as its base type, so there is one encoding per type and not two."""
    class _I(int): pass
    class _F(float): pass
    class _S(str): pass
    class _L(list): pass
    class _T(tuple): pass
    for sub, base in ((_I(-7), -7), (_F(0.1), 0.1), (_S("p_a"), "p_a"),
                      (_L([1, "x"]), [1, "x"]), (_T((1, "x")), (1, "x"))):
        assert canonical(sub) == canonical(base), (type(sub), canonical(sub), canonical(base))
    assert canonical(_L([1])) != canonical(_T((1,))), "list and tuple must stay distinct"


def test_go07_a_fields_reading_is_the_canonical_encoding_not_repr():
    """G4 has one notion of "moved". A `fields=` subject reads its attributes through the same
    encoding as an `entity` subject, so a write that only re-orders a named mapping reads as
    unmoved (`before == after` on a dict), while `1`, `1.0` and `True` stay apart and the reading is
    a snapshot, not a reference."""
    w = _tiny_world()
    rung = w.rungs["r_fix"]
    sub = Subject.entity("rungs", "r_fix", fields=("stores",))
    whole = Subject.entity("rungs", "r_fix")
    rung.stores = {"grain": 3, "salt": 1}
    fields_a, whole_a = w.state_of(sub), w.state_of(whole)
    rung.stores = {"salt": 1, "grain": 3}
    assert w.state_of(sub) == fields_a, "a pure re-order of a named mapping read as moved"
    assert w.state_of(whole) == whole_a, "the two readings disagree about the same re-order"
    for other in ({"salt": 1, "grain": 3.0}, {"salt": 1, "grain": True}, {"salt": 1, "grain": 4}):
        rung.stores = other
        assert w.state_of(sub) != fields_a, other
        assert w.state_of(whole) != whole_a, other
    rung.stores = {"grain": 3, "salt": 1}
    held = w.state_of(sub)
    rung.stores["grain"] = 4                       # an in-place mutation of the same dict object
    assert w.state_of(sub) != held, "the reading held a reference, not a snapshot"
    assert all(isinstance(x, bytes) for x in w.state_of(sub)[1:]), "a fields reading is not canonical"


def test_go07_one_field_of_one_entity_moves_the_digest():
    """H-118's falsifier, field by field: every declared field of the fixture, changed alone, moves
    the entity's encoding; and one Site field changed in one of two otherwise identical worlds moves
    the world's hash."""
    base = _tenure()
    other = {"id": "t_other", "subject": "p_other", "object": "set_other", "kind": "contain",
             "since": 4, "until": 9, "degree": None, "payload": None, "term": Term(7, "act:y")}
    checked = 0
    for f in fields(Tenure):
        assert _entity_digest(replace(base, **{f.name: other[f.name]})) != _entity_digest(base), (
            f"`Tenure.{f.name}` changed alone and the digest did not move")
        checked += 1
    assert checked == len(other) == 9
    rung = Rung("r_fix", "settlement", stores={"grain": 3})
    for name in sorted(vars(rung)):
        alt = Rung("r_fix", "settlement", stores={"grain": 3})
        object.__setattr__(alt, name, "changed")
        assert _entity_digest(alt) != _entity_digest(rung), f"`Rung.{name}` did not move the digest"
        checked += 1
    assert checked == 9 + 7
    w1, w2 = _tiny_world(), _tiny_world()
    assert w1.content_hash() == w2.content_hash()
    w2.sites["s_fix"].condition = 3
    assert w1.content_hash() != w2.content_hash()


def test_go07_a_type_with_no_rule_raises_rather_than_guessing():
    class _Plain:
        def __init__(self):
            self.a = 1

    # The last three HAVE a `__dict__` (a function, a namespace, a plain instance): a generic
    # `vars()` rule would encode them silently, and `lambda: 0` and `lambda: 1` would collide.
    probes = (object(), Fraction(1, 3), 1j, lambda: 0, types.SimpleNamespace(a=1), _Plain())
    for v in probes:
        with pytest.raises(TypeError, match="GO-07: no canonical encoding"):
            canonical(v)
    assert len(probes) == 6


# --- THE CONTROL -----------------------------------------------------------------------------------

#: The control reads the shipped world only: `BUILD`, `SHIPPED` and `CENSUS` are `_realm_goldens.py`'s, the one
#: owner of every realm literal. A world move re-records them there, in its own commit, with the mover named in the
#: message; a revert-stacked control is not kept as a test (that owner's docstring).


def test_go07_control_the_build_world_old_digest_is_unmoved():
    """The build world, before a single act, reads the owner's pin."""
    assert build_realm(0).content_hash() == BUILD[0]


def test_go07_control_the_world_did_not_move_only_its_digest():
    """The shipped realm at seeds 0, 1 and 2, after one season and after two (the batch gate's reading, B05.99):
    its hash, its act count, its census digest and the length of its Event log read the owner's literals. Nothing
    is reverted: this is the shipped world."""
    checked = 0
    for (seed, seasons), want in SHIPPED.items():
        w = build_realm(seed)
        out = POP.run(seasons, seed, w=w)
        got = {"acts": out["acts"],
               "census": hashlib.sha256(json.dumps(out, sort_keys=True, default=repr)
                                        .encode()).hexdigest(),
               "log": len(w.log)}
        assert got == CENSUS[(seed, seasons)], f"seed {seed}: {got}"
        assert w.content_hash() == want, f"seed {seed}: {w.content_hash()}"
        checked += 1
    assert checked >= 6


# --- THE SNAPSHOT (B06.06: a save is a state snapshot) -----------------------------------------------
# `encode` and `decode` in `state/world.py` sit beside the GO-07 encoder. These tests compare a world with
# its own decoded copy and read no pin, so they hold whatever the seeded pins read.

def _after_a_season(seed: int, cap: "int | None" = None) -> World:
    w = build_realm(seed, cap)
    POP.run(1, seed, w=w)
    return w


@pytest.mark.stretches(2)
def test_snapshot_round_trip_hash_equal_and_the_decoded_world_runs_the_same_next_season():
    """`decode(encode(w), w.fixtures)` hashes as `w` does, after a season of two stretches at seeds 0 and 1: between them they hold all but two of the 256 (field, type, empty or not) states the
    entities of a full ninety-day season hold at seed 0 (a Proposition whose value is 0, a Question naming a works); seed 0 has the letters on the road and seed 1 the docket. The control that the act
    store and the tick came back: one more season on a decoded world equals the same season on the original, read on a realm of twenty households, where a season is seconds."""
    checked = 0
    for seed, cap in ((0, None), (1, None), (0, 20)):
        w = _after_a_season(seed, cap)
        back, named = decode(encode(w), w.fixtures)       # the shipped realm is built under `REALM_FIXTURES`, not `decode`'s default (B12b.47)
        assert isinstance(back, World) and named is None, f"seed {seed}: the snapshot did not decode: {back!r}"
        assert back.content_hash() == w.content_hash(), f"seed {seed}: a field of state did not round-trip"
        assert back.world_seed == w.world_seed and back.tick == w.tick and len(back.acts) == len(w.acts) > 0
        if cap is not None:
            out_w, out_back = POP.run(1, seed, w=w), POP.run(1, seed, w=back)
            assert out_back["acts"] == out_w["acts"] > 0, "the control season did nothing: it observed nothing"
            assert back.tick == w.tick and len(back.log) == len(w.log) and len(back.acts) == len(w.acts)
            assert back.content_hash() == w.content_hash(), "the decoded world's next season diverged from the original's"
            assert decode(encode(w), w.fixtures).world.content_hash() == w.content_hash(), "a field first written in the second season did not round-trip"
        checked += 1
    assert checked == 3


def test_decode_refuses_a_foreign_fixtures_digest():
    """A snapshot written under other fixtures is REFUSED BY VALUE, not by a raise: the port loads saves,
    so `decode` hands back a typed `SnapshotRefused` it can read. The control: the same world under the
    running build's fixtures decodes."""
    foreign = DEFAULT_FIXTURES.sweep("scene_budget", int(DEFAULT_FIXTURES.get("scene_budget")) + 1)
    assert foreign.get("scene_budget") != DEFAULT_FIXTURES.get("scene_budget")
    refused = decode(encode(World(0, foreign)))
    assert isinstance(refused, SnapshotRefused) and refused.reason == "fixtures_digest", repr(refused)
    assert refused.found != refused.expected
    assert isinstance(decode(encode(World(0, DEFAULT_FIXTURES))).world, World), "the running build's own snapshot was refused"


def test_go07_the_realm_hash_is_the_same_in_two_fresh_processes_under_two_hash_seeds():
    """The replacement for the stored realm pins while they wait for B99 (Jordan, 2026-11-26, `proposals/2026-11-26-defer-pins.md`): the one
    thing a literal in a file told that two runs in ONE process cannot, namely that the seed-0 realm after one season hashes the same in
    separate interpreters under different `PYTHONHASHSEED`s (CI sets none). It stores nothing, so no batch re-records it; it fails only if the
    season depends on set or dict order or on a process-level source. Two cold subprocesses, one season each."""
    probe = ("from engine.season.boot.realm import build_realm\n"
             "import engine.season.harness.populated as P\n"
             "w = build_realm(0)\n"
             "w.fixtures = w.fixtures.sweep('season_laps', 3)\n"          # of the shipped 5: two whole seasons cost over three processor minutes
             "P.run(1, 0, w=w)\n"
             "print(w.content_hash())\n")
    root = ROOT
    got = []
    for hash_seed in ("0", "1"):
        proc = subprocess.run([sys.executable, "-c", probe], capture_output=True, text=True, timeout=600, cwd=str(root),
                              env=dict(os.environ, PYTHONHASHSEED=hash_seed))
        assert proc.returncode == 0, proc.stderr[-2000:]
        got.append(proc.stdout.strip().splitlines()[-1])
    assert len(got[0]) == 32 and got[0] == got[1], f"PYTHONHASHSEED 0 gave {got[0]}, 1 gave {got[1]}"


# --- THE SNAPSHOT NAMES ITS SCENARIO (B34.21, `IS-B3-GO-03`) --------------------------------------------------
# The cheapest registered row that reaches an ending is `season` (two seasons, 0.1 s; the `hearing` row ends at its first sitting, in one
# season, and the `inquiry` row's reader does not name one inside two). `season` is a Carin-case world, so a resumed run is a real season.

def test_a_snapshot_names_its_scenario_and_resume_refuses_an_unknown_one():
    """`encode(w, name)` writes the fifth extra; `decode` hands the name back with the world and looks nothing up (a name no row holds
    decodes as written); `scenarios.resume` refuses a name that is not a key of `SCENARIOS`, and a world no scenario built, BY VALUE.
    Control: §1's own round trip with `scenario` `None` (`encode(w)`) names none and still decodes to the world's hash."""
    from ..harness import scenarios as SC
    w = SC.SCENARIOS["season"].build(0)
    named, bare = decode(encode(w, "season")), decode(encode(w))
    assert isinstance(named.world, World) and named.scenario == "season" and named.world.content_hash() == w.content_hash()
    assert isinstance(bare.world, World) and bare.scenario is None and bare.world.content_hash() == w.content_hash()
    assert decode(encode(w, "no_such_row")).scenario == "no_such_row", "`decode` must not look the name up"
    for snap in (encode(w, "no_such_row"), encode(w)):
        refused = SC.resume(snap, 1)
        assert isinstance(refused, SnapshotRefused) and refused.reason == "scenario", repr(refused)
    assert SC.resume(encode(w, "season"), 1)["ending"] == "time", "a registered name was refused"


def test_a_resumed_run_reaches_the_ending_the_unbroken_run_reaches():
    """`run('season', 0, 2)` against `run('season', 0, 1)`, its world saved under its name, then `resume(snapshot, 1)`: one hash, one ending
    (`time`, reached at the second season's boundary on both routes), one tick, one season count past the save. The two routes must have played
    something (`acts` grew over the resumed season), or the equality observes nothing."""
    from ..harness import scenarios as SC
    whole = SC.run("season", 0, 2)
    half = SC.run("season", 0, 1)
    acts_at_save = len(half["world"].acts)
    got = SC.resume(encode(half["world"], "season"), 1)
    assert isinstance(got, dict), repr(got)
    assert len(got["world"].acts) > acts_at_save, "the resumed season played no act: the equality below observes nothing"
    assert (got["hash"], got["ending"], got["kind"], got["tick"]) == (whole["hash"], whole["ending"], whole["kind"], whole["tick"])
    assert whole["ending"] == "time" and got["seasons"] == 1


def test_the_shipped_realms_saved_game_resumes_without_the_client_naming_its_fixtures():
    """A `life` save is the headline scenario's, built by `build_realm(seed)` under `REALM_FIXTURES` (the supply arm on); `resume` tries the two fixtures a row builds
    under, so the port's load path need not know which row it saved. The refusal it excludes is `SnapshotRefused("fixtures_digest")` (a save the port could not load);
    the control is a world saved under `REALM_FIXTURES` and read under other fixtures, which still refuses."""
    from ..data.fixtures import DEFAULT_FIXTURES
    from ..harness import scenarios as SC
    w = SC.SCENARIOS["life"].build(0)
    assert w.fixtures is not DEFAULT_FIXTURES and w.fixtures.get("field_provisioning") is False, "the shipped realm is not built under REALM_FIXTURES (B22.36: the supply arm off)"
    got = SC.resume(encode(w, "life"), 0, person="p_npc_001")
    assert not isinstance(got, SnapshotRefused), repr(got)
    assert isinstance(decode(encode(w, "life")), SnapshotRefused), "the control: the default `decode` must still refuse a world built under other fixtures"
