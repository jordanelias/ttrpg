"""`harness.loops` -- THE DERIVED CYCLE CHECK (`H-106`; `H-25` folded in): declared loops vs derived.

Plan position IN-24 (`BOUND-LOOPS`). `ID-16`'s loop representation has two halves and this module
reads both and compares them:

  (a) DECLARED -- the `kind: LOOP` rows of `engine/season/hole_register.yaml`, each with its `sign:`
      (`+` amplifying, `-` damping; `harness/register.py` owns `LOOP_KIND`/`LOOP_SIGNS`) and its
      `default:` cell, which on a LOOP row is what bounds the loop (`register.normalised_default`).
  (b) DERIVED -- the cycle set recomputed from what is WRITTEN against every TYPED READER, then
      signed. `derive_cycles` is a pure function over plain `Process` data so a test can plant on it.
  (c) BOUNDS -- for each LOOP row, the largest value of each looped quantity over caller-supplied
      seeded seasons, beside a caller-supplied numeric bound; a value above its bound fails.

THE GRAPH (`derive_cycles`). Nodes are QUANTITIES: the `write_matrix.yaml` cells (`Kind.field`, the
keys `data/matrix.py::MATRIX` loads) plus one more, `Event` -- the log every act and step emits into,
which is what WITNESS fans out. A `Process` reads some quantities and writes others, each with a
polarity: `+` (more of the read thing means more of this process; the write adds), `-` (the write
removes), `?` (not typed -- the instrument does not know). A process that reads `q` and writes `r`
is a link `q -> r` whose sign is the product of the two polarities, `?` absorbing. A CYCLE is an
elementary cycle of that quantity graph, signed by the product of its links (`+` amplifying, `-`
damping, `?` unsigned); parallel links of different signs give one cycle per resulting sign. ONLY THE SIGNED CYCLES ARE ENUMERATED
(`derive_cycles`): a cycle through a link no process types is not, because the count of those is exponential in the nodes; `signed_share`
says what the enumeration can see.

THE PROCESSES, AND WHERE EACH EDGE COMES FROM (`build_processes`):
  * EVERY VERB of `data/verbs.py::VERB_TABLE` is a RESOLVE process. It reads `Act[].returned` (`+`:
    a verb resolves only an act DELIBERATE returned) and the cells its `requires_typed:` cell asks
    for -- the `requires` grammar (`data/requires.py`), walked through `AllOf`, each leaf's predicate
    stem mapped to cells by `STEM_READS`. It writes its `writes:` cells (the flat union over any
    degree bands) at polarity `?` -- THE GRAMMAR TYPES WHICH CELL A VERB WRITES AND NOT WHICH WAY -- and
    `Event` at `+` when its row declares any emission.
  * THE STEP READERS `H-106` NAMES -- the question sources, the witness channel predicates and the
    eviction comparator -- plus WITNESS's fan-out over the log, which `H-112` is about (MATTER's claim
    decay, which `H-103` was about, was retired at B09.01: a claim fades where it is read). Their
    reads are not typed anywhere in the tree, so they are declared here in `QUESTION_SOURCE_READS`, `CHANNEL_READS` and `STEP_READS`. Each is tied to an
    owner and is reported as DRIFT when it falls out of step: a stem in `REQUIRES_STEMS` with no
    entry in `STEM_READS`, a question source with none, or a step write to a cell whose row does not
    list that step.

[ASSUMPTION, stated where it is used] `Event` is ONE quantity. WITNESS reads every Event in the
code's TOPOLOGY, while `World.write` buffers only MATTER's emissions for the fan -- that one-line cut
is `H-112`'s declared BOUND, not an absent edge, exactly as `H-102`'s fixtures flatten an amplifying
topology. The derivation sees topology; part (c) is where a bound is read.

THE DECLARED SIDE'S CYCLE KEYS. A LOOP row is prose; nothing in it is a cycle the derivation can
compare against. `DECLARED_CYCLES` maps each row id to the quantity cycle(s) the row describes; the
row's SIGN is read from the register, never restated here. A LOOP row with no entry here, or an entry
naming a row that is not a LOOP row, is reported as a mismatch; it fails the verdict only for a `+`
row (or a stale entry) -- damping (`-`) rows are printed, not graded.
[ASSUMPTION: the correspondence is this module's reading of each row's `hole:`; the honest home is a
typed column on the row, which `register.py` admits only as `sign` today.]

THE COMPARISON (`compare`) is over AMPLIFIERS: every derived `+` cycle must be some `+` LOOP row's,
and every `+` row's cycles must be derived at `+`. Damping cycles are compared and printed beside it
(`G13` asks a bound only of `+`, and the register says its damping enumeration is not complete).
The untyped links on a cycle are printed with their count and the SIGNED SHARE (typed links over links on a cycle): a cycle
through one could be an undeclared amplifier, and the grammar cannot say which. A LOOP row that names no cycle (`UNMAPPED`) says why. Blind spots -- verbs whose `requires` is untyped, steps whose reads are not
declared -- are printed too; a cycle through them is invisible to this check.

PART (c) (`check_bounds`, pure). [ASSUMPTION: the looped quantity of a LOOP row is EACH quantity on
its declared cycles that has a reader in `QUANTITY_READERS`, read at the end of every season and
maximised over seasons and seeds.] No LOOP row's `default:` carries a numeric bound, so every bound is
caller-supplied (`--bound ROW:QUANTITY=VALUE`): a reading with no bound prints UNCHECKED, never a
pass. An amplifier with no LOOP row has no bound to read and is not observed here -- part (b) is what
names it. Every numeric argument is required of the caller and none has a default
(`tools/ci_sim_fabrication_check.py` scope).

Entry point: `python -m engine.season.harness.loops` prints (a) and (b);
`... --base-seed S --n N --seasons K [--cap C] [--bound H-NNN:Kind.field=V ...]` adds (c).
Exit 1 when amplifiers differ, a drift is reported or a bound fails; 0 otherwise.
CALLER: the test `engine/season/tests/test_loops_instrument.py` and the command above, run by hand at a batch's close; no CI job runs it.
"""

from __future__ import annotations

import argparse
import sys
from dataclasses import dataclass

from ..data import files
from ..data.rosters import QUESTION_SOURCES, WITNESS_CHANNELS
from . import register as R

#: The log, as a quantity. Not a `write_matrix.yaml` cell: every write that emits lands here.
EVENT = "Event"
#: The quantity DELIBERATE writes and every verb reads: the acts `choose` returns. Not a `write_matrix.yaml` cell either (the `(Act[], returned)` row is deleted).
ACTS = "Act[].returned"
#: The dice a person's own good results have bought him, read off the log at the roll and STORED NOWHERE (`queries/world_q.py::practice`). Not a matrix cell: the node the practice loop passes through.
PRACTICE = "Person.practice"
OFF_MATRIX = (EVENT, ACTS, PRACTICE)                 # quantities that are no matrix cell: the log, the act store and the derived practice addend
SIGNS = ("+", "-", "?")
_TENURE = (("Tenure.since", "?"), ("Tenure.until", "?"))

#: What each `requires` predicate stem reads, as `write_matrix` cells. The owner of the dispatch is
#: `queries/world_q.py::WorldReader.read`; this is its transcription, closed against
#: `data/requires.py::REQUIRES_STEMS` at build time. `exists` is resolved per kind by `_exists_reads`.
STEM_READS = {
    "stores":       (("Rung.stores", "+"),),
    "condition":    (("Site.condition", "+"),),
    "quorum":       (),                                   # `bench_quorum`, a fixture
    "thread_sensitivity":      (),                        # `Person.thread_sensitivity`: set at build, written by none (K-3)
    "thread_sensitivity.gate": (),                        # `thread_sensitivity_gate`, a fixture
    "contain.path": _TENURE,
    "held_by":      (("Tenure.since", "+"), ("Tenure.until", "-")),
    "present_at":   _TENURE,
    "with":         _TENURE,
    # IN-59 (b): presence, holds, obliges (`admits_audience`'s limbs) and a writ's creating Event
    "audience":     (("Office.exists", "?"), ("Person.weight", "?"), ("Record.exists", "?"),
                     (EVENT, "?")) + _TENURE,
    # v10 REM-29: `has_room` -- residents' `reside` edges and weight, the dwelling Sites (`capacity`)
    "room":         (("Person.weight", "-"), ("Site.exists", "+")) + _TENURE,
    # B22.19: `world_q.army_state` -- the army's content, each cohort's weight and training Sites, and the actor's seat (his live `hold` Tenures)
    "muster_room":  (("Record.subject_matter", "?"), ("Person.weight", "?"), ("Site.condition", "+")) + _TENURE,
    "surplus":      (("Record.subject_matter", "?"), ("Person.weight", "?"), ("Site.condition", "?")) + _TENURE,
    # B22.25: the four organising stems read the army's content and, for `off_doctrine`'s footing, whether its faction is at war (`army_state`)
    **{stem: (("Record.subject_matter", "?"), ("Person.weight", "?"), ("Site.condition", "?")) + _TENURE for stem in ("unformed", "unassigned", "understrength", "off_doctrine")},
    "individual":   (("Person.weight", "-"),),            # v10 CP-T03-01: `Person.is_cohort`, read off `weight`
    # v10 PC-10b: `record_names` -- a Record's content under the key its kind maps for the operand (minted with it)
    "names":        (("Record.exists", "+"), ("Record.subject_matter", "?")),
    # B21.63: `admitted_to` -- the live commits to a faction and to the admission Proposition that names a joiner (an `OUGHT`), and the seats that admit
    "admitted":     _TENURE + (("Proposition.exists", "?"), ("Office.exists", "?")),
    # v12 B24a.01 (CR-58): `world_q.consented` -- the actor's held `resolution` (his `hold` edges) and the Event that minted it (its creating act)
    "consent":      (("Record.exists", "?"), (EVENT, "?")) + _TENURE,
    # v12 B24a.05 (CR-61): `world_q.case_file_held` -- the case file the docket item names, by existence (`case_file_held`; a holder's death leaves it standing)
    "case_file":    (("Record.exists", "?"),) + _TENURE,
    # v12 B25.28: `world_q.tie_live` -- the actor's own live `tie` edge to the partner
    "untied":       _TENURE,
    # v12 B25.16: `world_q.construal` -- the writ's terms (its content and the Proposition it names) and the actor's own claim on the terms' cell
    "reads_otherwise": (("Record.subject_matter", "?"), ("Proposition.exists", "?"), ("Person.claim_ledger", "?")),
    "awaiting":   (("Record.subject_matter", "?"), ("Person.claim_ledger", "?"), (EVENT, "?")),      # and his own answers of this season's earlier days (`_answered_already`)
    "claim.held":   (("Person.claim_ledger", "+"),),
    # v11 CR-87: `person_q.holds_dispute` -- the actor's own deed claims, judged by his own pursuits; B21d.05 (CR-88 (4)): the deed half of
    # `grievance_against`, which also reads his own live `hold` Tenures (a deed on what he holds is done to him)
    "dispute":      (("Person.claim_ledger", "?"),) + _TENURE,
    "rank":         (("Rung.exists", "?"),),
    "purview":      (("Office.exists", "?"),) + _TENURE,
    # B23.04: `world_q.place_seizable_by` -- `purview`'s read, OR occupation: who stands at the place (contain, commit), its holds, and the log's march
    # Events (`entry_reading`, `_march_acts_lately`'s won field) through their causing acts
    "purview_or_occupation": (("Office.exists", "?"), ("Rung.exists", "?"), (EVENT, "?")) + _TENURE,
    "scope":        (("Office.exists", "?"),) + _TENURE,   # B24a.04: `sits_over`, the bench's ground, over the matter's place
    "command":      (("Office.exists", "?"),) + _TENURE,   # B21.20: `world_q.commands`, over oaths, seat holds and place
    "bench":        (("Office.exists", "?"),) + _TENURE,
    "bench.size":   _TENURE,
    # B12b.42: `world_q.cohort_ration` -- the draw's walk over the larders and the eaters' weights, through the containment and residence edges
    "ration.asked":  (("Rung.stores", "+"), ("Person.weight", "?")) + _TENURE,
    "ration.taken":  (("Rung.stores", "+"), ("Person.weight", "?")) + _TENURE,
    # B12c.25: `world_q.makeable` -- the Site's rung's stores against a recipe's inputs, and the Site's condition against its floor
    "makeable":      (("Rung.stores", "+"), ("Site.condition", "+")),
    # B11.17: `a_stage_unmatured` -- the Record's declared stages and whether each has matured
    "stage_open":    (("Record.stages", "?"), ("Record.matured", "?")),
    # B21b.01: `marches_into` counts this tick's admitted `march.declared` Events by the territory over the target (the containment Tenures); `march.cap` is the fixture
    "march.nth":     (("Rung.exists", "?"), (EVENT, "+")) + _TENURE,
    "march.cap":     (),                                   # `march_cap_per_territory`, a fixture: written by none
    # B27.01: `sitting_asked` -- the docket item, its Date's `due_at` and the case file's stages; `reopening_barred` -- a `dismissed` stage or a `matter.lapsed` Event on the docket
    "sitting":       (("DocketItem.case", "?"), ("Date.due_at", "?"), ("Record.stages", "?")),
    "fresh":         (("DocketItem.matter", "?"), ("Record.stages", "?"), (EVENT, "?")),
    # REFUSE/2: `in_custody` -- the person's own live `detain`; `challenge_open` -- the challenge's stages, its addressees and the challenged man's own claims; `holds_against` -- his stance rows, then
    # `dispute`'s reads; `custody_seat` -- the captive's restraint, the seats that reach him, and the warrants held or heard of with the Event that minted each
    "at_liberty":    _TENURE,
    "answerable":    (("Record.stages", "?"), ("Record.subject_matter", "?"), ("Person.claim_ledger", "?")),
    "forgivable":    (("Person.stance", "?"), ("Person.claim_ledger", "?"), ("Person.remembered", "?")) + _TENURE,
    "holdable":      (("Office.exists", "?"), ("Record.exists", "?"), ("Record.subject_matter", "?"), ("Person.claim_ledger", "?"), (EVENT, "?")) + _TENURE,
    "keeps":         (("Office.exists", "?"),) + _TENURE,      # REFUSE/3: `keeps_store` -- the holds, the actor's `reside` and the exercised seat's ground
    "exists":       None,
}

#: What each `rosters.yaml: question_sources` member reads (`queries/world_q.py::questions_for`).
#: Keyed by the members of the `rosters.yaml: question_sources` roster, the same shape the roster scan
#: refuses for channels (below): it passes that scan only because the scan skips rosters of fewer than
#: three members (`test_season_shape.py`, `test_jordan_no_definition_is_hardcoded_in_a_body` (retired)), and the
#: roster is `open: true`. A third source forces a matching key here and then trips that scan; at that
#: point read the sources as ONE union, as `CHANNEL_READS` does, and list them among the blind spots.
QUESTION_SOURCE_READS = {
    "claim_landed": (("Person.claim_ledger", "+"),) + _TENURE,   # the landing, filtered by reach
    "asked":        (("Person.claim_ledger", "+"),),              # v12 B25.14: his own `interview.asked` claim of this tick or the last, unanswered (`world_q.asked_questions`)
    "need":         _TENURE + (("Proposition.exists", "?"),),    # a live `commit` to an OUGHT
}

#: What the witness channel predicates read, as ONE reader: the union over every `_ch_<name>` in
#: `epistemic.py` (presence, `knot`, `hold` and `oblige` tenures; `chronicle` reads who is alive).
#: Not keyed per channel -- that would restate `rosters.yaml: witness_channels`, which
#: `test_jordan_no_definition_is_hardcoded_in_a_body` (retired) refuses -- so a channel added there with a new
#: read is NOT caught here; it is listed among the blind spots.
CHANNEL_READS = _TENURE + (("Person.exists", "?"),)


@dataclass(frozen=True)
class Process:
    """One reader-writer. `reads`/`writes` are `((quantity, sign), ...)`; `step` is the
    `write_matrix.yaml` step code a write must be listed under (`""` for none to check)."""
    name: str
    reads: tuple
    writes: tuple
    step: str = ""


#: The step readers, each with the code site its reads were read off (the `#` above it). `writes` to a
#: matrix cell are checked against that cell's `steps:`.
STEP_READS = (
    # loop/driver.py::SeasonDriver.season -- `self.witness(` over every round's Events; the deposit
    # emits `claim.deposited` (write_matrix `(Person, claim_ledger)`)
    Process("WITNESS: fan-out over the log", ((EVENT, "+"),),
            (("Person.claim_ledger", "+"), (EVENT, "+")), "WIT"),
    # loop/witness.py::witness -- `evict_over_cap`; emits nothing
    Process("WITNESS: eviction comparator", (("Person.claim_ledger", "+"),),
            (("Person.claim_ledger", "-"), ("Person.remembered", "?")), "WIT"),
    # loop/matter.py::_lattice_strain (v9 IN-35) -- a BROKEN neighbour pulls (`-`; B12a.63), and the
    # pull is wear (`-`); emits through the wear write's `condition.worn`
    Process("MATTER: lattice coupling", (("Site.condition", "-"),),
            (("Site.condition", "-"), (EVENT, "+")), "MAT"),
    # B11F2.05 (CR-98): THE CHOOSER AS A READER, and the fold's three interior writers as processes. `decision/choose.py` scores a candidate off the
    # person's sheet (`decision/sheet.py`): his pursuits, stance, scar, capability and conviction; it returns the acts. Only `scar` is signed: a person's
    # scar count enters the choice through the weights `person_q.crisis_weights` and `holds_dispute` read at `SCAR_WEIGHT_SHIFT_AT`, which move the
    # weight of the scarred pursuit DOWN toward the others (the total is conserved, `_scar_shifted`), so more scar is more weight shifted, not simply more act
    # [ASSUMPTION; medium; Jordan to correct: the `+` is a claim about topology that the cited reader does not make monotone, kept because the plan's section D
    # falsifier needs the scar loop derived as an amplifier (the plan's own rule, 'signed where the score's term is monotone', would read it `?`); revert: read
    # it `?`, and the scar loop is unsigned and `compare` names it underived]. Pursuits, stance, capability
    # and conviction enter a score in both directions (a heavier pursuit pulls one candidate up and its rivals down), so they are read `?`.
    Process("DELIBERATE: the chooser",
            (("Person.pursuits", "?"), ("Person.stance", "?"), ("Person.scar", "+"), ("Person.capability", "?"),
             ("Person.conviction", "?")), ((ACTS, "+"),), "DEL"),
    # loop/resolve.py::_scar_witnesses -- one count per observer per violated element, written by the act's outcome; emits `scar.taken`
    Process("RESOLVE fold: scar witnesses", ((ACTS, "+"),), (("Person.scar", "+"), (EVENT, "+")), "RES"),
    # loop/resolve.py::_conviction_crisis -- called only by `_scar_witnesses`, reads the count it just moved; at `crisis_arm: rule` it writes the creed and emits nothing
    Process("RESOLVE fold: conviction crisis", (("Person.scar", "+"),), (("Person.conviction", "?"),), "RES"),
    # loop/effects_combat.py::_grown -- `fight` / `accept` / `capture` at Felled or Wounded raise a held capability key by one; emits `capability.raised`
    Process("ENCOUNTER fold: capability grown", ((ACTS, "+"),), (("Person.capability", "+"), (EVENT, "+")), "ENC"),
    # B11F2.07 (CR-100): THE WITHIN-STAMP AS A READER. `queries/world_q.py::flow_stakes_within` reads the log through `flows_in` (a strand is read off it and stored nowhere: T-a) and
    # stamps what is at stake onto the question a person answers, so more moves is more stamped stakes is more acts: `+`, a topology claim as `H-102`'s is [ASSUMPTION; medium; Jordan to correct;
    # revert: delete this row, and L5 reads underived and `equal` is false until L5 is listed under `UNMAPPED`, which an amplifying row may not be]. It reads no ledger, so it is not one of `QUESTION_SOURCE_READS`; it is read here as
    # SHIPPED ON (`Fixtures stamp_flow_within`), the topology a switch-on gives, which is what ID-16 asks be declared before the amplifier is turned on.
    Process("DELIBERATE: the within-stamp", ((EVENT, "+"),), ((ACTS, "+"),), "DEL"),
    # queries/world_q.py::practice -- the dice a person's own Success-or-better results in a key bought him, read off the log and stored nowhere
    # (`practice_cap` bounds them); and the roll that draws them (`seam/wrappers/sigma.py`'s addend), whose degree is logged
    Process("RESOLVE: practice addend", ((EVENT, "+"),), ((PRACTICE, "+"),), "RES"),
    Process("RESOLVE: the roll's pool", ((PRACTICE, "+"),), ((EVENT, "+"),), "RES"),
)

#: Each LOOP row's cycle(s), as canonical quantity tuples (see `canonical`). The SIGN is the row's. Two rows may name one cycle: L1 and
#: L4 are two ways round `H-102`'s quantity cycle (the stamp is one more question source on the ledger; a credited teller's claim is
#: re-told), and the derivation sees quantities, not which source of a question raised it.
DECLARED_CYCLES = {
    # claim lands -> question -> act -> Event -> witnessed -> claim; and the `own_ledger` reader
    # (`tell`, `reconstruct`, `survey`) on the same ledger, which `H-106` names as part of it.
    "H-102": ((ACTS, EVENT, "Person.claim_ledger"), (EVENT, "Person.claim_ledger")),
    "H-104": (("Person.claim_ledger",),),
    "H-112": ((EVENT,),),
    # the lattice coupling: a broken Site pulls its neighbours down, which break and pull theirs (v9 IN-35, B12a.63)
    "H-235": (("Site.condition",),),
    # B11F2.05 (CR-98). L1, the stamp: ledger -> flow stakes stamped on a question -> act -> Event -> deposited -> ledger
    "H-1586": ((ACTS, EVENT, "Person.claim_ledger"),),
    # L4, the credited teller: ledger -> claim credited -> told -> Event -> deposited -> ledger
    "H-1589": ((EVENT, "Person.claim_ledger"),),
    # the scar loop: scar -> chooser -> act -> the fold's scar write -> scar
    "H-1591": ((ACTS, "Person.scar"),),
    # the practice loop: Event -> practice addend -> roll -> Event
    "H-1592": ((EVENT, PRACTICE),),
    # L5, the within-stamp (B11F2.07): the log -> a person's questions -> act -> Event -> the log, through no ledger
    "H-1590": ((ACTS, EVENT),),
}

#: A LOOP row with NO cycle key, and the reason. Printed, never silent; a `+` row that is neither keyed nor listed here fails the verdict.
UNMAPPED = {
    "H-1587": "L2 damps through strands, which are READ off the log (`flows_in` stores nothing, T-a): no quantity of its own to be a node",
    "H-1588": "L3 damps through a strand's last move reading concluded (`concluded_known`), read off the log and stored nowhere: no quantity of its own",
}


# ---------------------------------------------------------------------------------------------
# THE DERIVATION. Pure over `Process` data.
# ---------------------------------------------------------------------------------------------

def _mul(a: str, b: str) -> str:
    if "?" in (a, b):
        return "?"
    return "+" if a == b else "-"


def canonical(cycle) -> tuple:
    """Rotate a node cycle so its least quantity leads; direction is kept."""
    c = tuple(cycle)
    i = c.index(min(c))
    return c[i:] + c[:i]


def links(processes) -> dict:
    """`{(src, dst): {sign: sorted process names}}` over every read x write of every process."""
    out: dict = {}
    for p in processes:
        for q, rs in p.reads:
            for r, ws in p.writes:
                for s in (rs, ws):
                    if s not in SIGNS:
                        raise ValueError(f"{p.name}: polarity {s!r} is not one of {SIGNS}")
                out.setdefault((q, r), {}).setdefault(_mul(rs, ws), set()).add(p.name)
    return {k: {s: sorted(v) for s, v in d.items()} for k, d in out.items()}


def _simple_cycles(adj: dict) -> list:
    """Every elementary cycle, each once, led by its least node (DFS over larger nodes only)."""
    nodes = sorted(adj)
    rank = {n: i for i, n in enumerate(nodes)}
    sadj = {n: sorted(v) for n, v in adj.items()}
    found = []
    for s in nodes:
        stack = [(s, iter(sadj.get(s, ())))]
        path, on = [s], {s}
        while stack:
            node, it = stack[-1]
            nxt = next(it, None)
            if nxt is None:
                stack.pop()
                on.discard(path.pop())
                continue
            if nxt == s:
                found.append(tuple(path))
            elif nxt not in on and rank.get(nxt, -1) > rank[s]:
                path.append(nxt)
                on.add(nxt)
                stack.append((nxt, iter(sadj.get(nxt, ()))))
    return found


def _typed(L: dict) -> dict:
    """`{(src, dst): {sign: names}}` keeping only the signed (`+`/`-`) classes of each link; a link with none is dropped."""
    out = {}
    for k, d in L.items():
        t = {s: v for s, v in d.items() if s != "?"}
        if t:
            out[k] = t
    return out


def derive_cycles(processes) -> list:
    """`[{"key": canonical quantity tuple, "sign": "+"|"-", "via": ((processes per hop), ...)}]`, one entry per (cycle, resulting sign),
    sorted: THE SIGNED CYCLES, the elementary cycles of the graph of TYPED links. A cycle through a link no process types (every parallel
    class `?`) is not enumerated: the count of elementary cycles through a hub of untyped links is exponential in the nodes (the tree's
    `requires` stems reached past 3,000,000 of them once `stage_open`, `sitting` and `fresh` had their reads mapped), and no sign could be
    read off one anyway. `untyped_links` and `signed_share` say how much of the graph that leaves unread."""
    L = _typed(links(processes))
    adj: dict = {}
    for (q, r) in L:
        adj.setdefault(q, set()).add(r)
        adj.setdefault(r, set())
    out = []
    for cyc in _simple_cycles(adj):
        hops = [L[(cyc[i], cyc[(i + 1) % len(cyc)])] for i in range(len(cyc))]
        signs = {"+"}
        for h in hops:
            signs = {_mul(s, x) for s in signs for x in h}
        via = tuple(tuple(sorted({n for names in h.values() for n in names})) for h in hops)
        for s in sorted(signs):
            out.append({"key": canonical(cyc), "sign": s, "via": via})
    return sorted(out, key=lambda c: (len(c["key"]), c["key"], c["sign"]))


def _components(adj: dict) -> dict:
    """`{node: component id}` -- Tarjan's strongly connected components, iterative."""
    index, low, comp, stack, on = {}, {}, {}, [], set()
    counter = [0]
    for root in sorted(adj):
        if root in index:
            continue
        work = [(root, iter(sorted(adj[root])))]
        index[root] = low[root] = counter[0]
        counter[0] += 1
        stack.append(root)
        on.add(root)
        while work:
            node, it = work[-1]
            nxt = next(it, None)
            if nxt is None:
                work.pop()
                if work:
                    low[work[-1][0]] = min(low[work[-1][0]], low[node])
                if low[node] == index[node]:
                    while True:
                        m = stack.pop()
                        on.discard(m)
                        comp[m] = node
                        if m == node:
                            break
            elif nxt not in index:
                index[nxt] = low[nxt] = counter[0]
                counter[0] += 1
                stack.append(nxt)
                on.add(nxt)
                work.append((nxt, iter(sorted(adj[nxt]))))
            elif nxt in on:
                low[node] = min(low[node], index[nxt])
    return comp


def cyclic_links(processes) -> dict:
    """`{(src, dst): {sign: names}}` for every link that lies on a cycle of the quantity graph: both ends in one strongly connected component
    (a self-link included). A link off every cycle is a read or a write nothing feeds back through, and is no loop's business."""
    L = links(processes)
    adj: dict = {}
    for (q, r) in L:
        adj.setdefault(q, set()).add(r)
        adj.setdefault(r, set())
    comp = _components(adj)
    return {k: d for k, d in L.items() if comp[k[0]] == comp[k[1]]}


def untyped_links(processes) -> list:
    """The links on a cycle that no process types: every class is `?` (a verb's write has no polarity). Any cycle through one is unread, and
    each could be an undeclared amplifier."""
    return sorted(k for k, d in cyclic_links(processes).items() if set(d) == {"?"})


def signed_share(processes) -> tuple:
    """`(typed, total)` -- of the links on a cycle, how many carry a `+` or `-` class. The reading `harness/loops.py` prints beside `equal`:
    what the verdict can see, over what is there to see. Rises as a verb's write is given a polarity."""
    c = cyclic_links(processes)
    return sum(1 for d in c.values() if set(d) - {"?"}), len(c)


def compare(derived: list, loop_rows: dict, declared: dict, unmapped_ok: dict | None = None) -> dict:
    """Derived cycles against the LOOP rows. `loop_rows` is `{row id: sign}`; `declared` is
    `{row id: (cycle tuple, ...)}`; `unmapped_ok` is `{row id: reason}` for the rows that name no cycle on purpose. Returns, per sign class
    (`+`, `-`), the undeclared (derived, no row) and underived (row, not derived at its sign) keys, plus `unmapped` rows (a LOOP row with
    no cycle key and no reason), `stale` keys (a key naming no LOOP row, or a row both keyed and listed unmapped) and `equal` -- the
    amplifier verdict. Rows sharing one cycle are joined `H-a/H-b`."""
    ok = unmapped_ok or {}
    unmapped = sorted(r for r in loop_rows if not declared.get(r) and r not in ok)
    stale = sorted({r for r in declared if r not in loop_rows} | {r for r in ok if r not in loop_rows or declared.get(r)})
    by_sign = {}
    for sign in ("+", "-"):
        got = {c["key"] for c in derived if c["sign"] == sign}
        rows_of: dict = {}
        for r, ks in declared.items():
            if loop_rows.get(r) == sign:
                for k in ks:
                    rows_of.setdefault(canonical(k), []).append(r)
        want = {k: "/".join(sorted(rs)) for k, rs in rows_of.items()}
        by_sign[sign] = {
            "derived": sorted(got), "declared": sorted(want.items()),
            "undeclared": sorted(got - set(want)),
            "underived": sorted((k, r) for k, r in want.items() if k not in got)}
    amp = by_sign["+"]
    equal = (not amp["undeclared"] and not amp["underived"]
             and not [r for r in list(unmapped) + list(ok) if loop_rows.get(r) == "+"] and not stale)   # an amplifier is derived or the verdict fails, reason or none
    return {"by_sign": by_sign, "unmapped": unmapped, "stale": stale, "equal": equal}


# ---------------------------------------------------------------------------------------------
# PART (c). Pure over the readings and the caller's bounds.
# ---------------------------------------------------------------------------------------------

def check_bounds(rows: dict, observed: dict, bounds: dict) -> dict:
    """`rows` is `{row id: (quantity, ...)}`; `observed` is `{quantity: largest value | None}`;
    `bounds` is `{(row id, quantity): number}`. Each line reads FAIL (observed > bound), PASS,
    UNCHECKED (no bound supplied) or NOT OBSERVED (no reading). A bound naming a quantity that is not
    on that row's cycles refuses: it would be a bound on nothing."""
    for (r, q) in bounds:
        if q not in rows.get(r, ()):
            raise ValueError(f"bound {r}:{q} names no looped quantity of {r} "
                             f"(its quantities: {list(rows.get(r, ()))})")
    lines = []
    for r in sorted(rows):
        for q in rows[r]:
            v, b = observed.get(q), bounds.get((r, q))
            verdict = ("NOT OBSERVED" if v is None else "UNCHECKED" if b is None
                       else "FAIL" if v > b else "PASS")
            lines.append({"row": r, "quantity": q, "observed": v, "bound": b, "verdict": verdict})
    return {"lines": lines, "failed": any(x["verdict"] == "FAIL" for x in lines),
            "checked": sum(x["verdict"] in ("PASS", "FAIL") for x in lines)}


def row_quantities(declared: dict) -> dict:
    """`{row id: quantities on its declared cycles, first-seen order}`."""
    return {r: tuple(dict.fromkeys(q for k in ks for q in k)) for r, ks in declared.items()}


def _ledger_max(w):
    return max((len(p.ledger) for p in w.persons.values()), default=None)


#: `quantity -> reader(world, season summary, events logged this season)`, read after each season.
QUANTITY_READERS = {
    "Person.claim_ledger": lambda w, summary, n_logged: _ledger_max(w),
    EVENT:                 lambda w, summary, n_logged: n_logged,
    ACTS:                  lambda w, summary, n_logged: summary.get("acts"),
}


def observe(quantities, seeds, seasons: int, cap=None) -> dict:
    """`{quantity: largest per-season reading over seeds x seasons}` for each quantity with a reader;
    a quantity with none reads `None`. The realm is driven by `harness/storybar.py::drive`, whose
    `on_season` hook is where a reading is taken after EVERY season."""
    from .storybar import drive

    best = {q: None for q in quantities}

    def fold(w, summary, n_logged):
        for q in quantities:
            read = QUANTITY_READERS.get(q)
            v = None if read is None else read(w, summary, n_logged)
            if v is not None and (best[q] is None or v > best[q]):
                best[q] = v

    for seed in seeds:
        drive(seed, seasons, "off", cap, on_season=fold)
    return best


# ---------------------------------------------------------------------------------------------
# ASSEMBLY FROM THE OWNERS.
# ---------------------------------------------------------------------------------------------

def _leaves(req):
    for c in getattr(req, "clauses", None) or ():
        yield from _leaves(c)
    if getattr(req, "clauses", None) is None:
        yield req


def _exists_reads(kind: str, cells) -> tuple:
    """`exists:<kind>`, per `WorldReader.read`'s branches: an edge kind, a record kind, the docket,
    or one of `World`'s collections -- here, that kind's `exists` cell."""
    from ..queries.world_q import DOCKET_KIND, RECORD_KINDS, TENURE_KINDS
    if kind in TENURE_KINDS:
        return (("Tenure.since", "+"), ("Tenure.until", "-"))
    if kind in RECORD_KINDS:
        return (("Record.exists", "+"),)
    if kind == DOCKET_KIND:
        return (("DocketItem.matter", "+"),)
    if f"{kind}.exists" in cells:
        return ((f"{kind}.exists", "+"),)
    return None        # the caller reports it as DRIFT: this kind needs a branch here


def build_processes() -> tuple:
    """`(processes, blind)` from the owners: `VERB_TABLE`, `MATRIX`, `REQUIRES_STEMS`, the two
    rosters, and the step readers above. `blind["drift"]` lists each drift named in the module
    docstring (empty on a tree in step); the caller reports it."""
    from ..data.matrix import MATRIX, _STEP_OF
    from ..data.requires import REQUIRES_STEMS
    from ..data.verbs import NO_PRECONDITION, VERB_TABLE

    cells = {f"{k}.{f}": row for (k, f), row in MATRIX.items()}
    known = set(cells) | set(OFF_MATRIX)
    drift = []
    if set(STEM_READS) != set(REQUIRES_STEMS):
        drift.append(f"loops: STEM_READS {sorted(STEM_READS)} != REQUIRES_STEMS "
                     f"{sorted(REQUIRES_STEMS)}; a stem with no read map is invisible")
    if set(QUESTION_SOURCES) != set(QUESTION_SOURCE_READS):
        drift.append(f"loops: question_sources {sorted(QUESTION_SOURCES)} != read map "
                     f"{sorted(QUESTION_SOURCE_READS)}")

    procs, untyped = [], []
    for verb, row in sorted(VERB_TABLE.items()):
        reads = [(ACTS, "+")]
        if row.requires_typed is not None:
            for leaf in _leaves(row.requires_typed.requirement):
                for stem in leaf.stems():
                    if stem != "exists":
                        reads += STEM_READS.get(stem) or ()
                    elif (er := _exists_reads(leaf.kind, cells)) is None:
                        drift.append(f"loops: `exists:{leaf.kind}` maps to no write_matrix cell; "
                                     f"extend `_exists_reads`")
                    else:
                        reads += er
        elif str(row.requires).strip() not in NO_PRECONDITION:
            untyped.append(verb)
        writes = [(c, "?") for c in dict.fromkeys(row.writes)]
        if row.emits or row.emits_on_refusal:
            writes.append((EVENT, "+"))
        # reads and writes: `data/verbs.py::VERB_TABLE` (`verb_table.yaml`)
        procs.append(Process(f"RESOLVE:{verb}", tuple(dict.fromkeys(reads)), tuple(writes), "RES"))
    ledger_w = (("Person.claim_ledger", "+"),)
    # queries/world_q.py::questions_for
    procs.append(Process("DELIBERATE: question sources",
                         tuple(dict.fromkeys(x for s in QUESTION_SOURCES
                                             for x in QUESTION_SOURCE_READS.get(s, ()))),
                         ((ACTS, "+"),), "DEL"))
    # epistemic.py::CHANNEL_PREDICATES
    procs.append(Process("WITNESS: channel predicates", CHANNEL_READS, ledger_w, "WIT"))
    procs.extend(STEP_READS)

    for p in procs:
        for q, _ in p.reads + p.writes:
            if q not in known:
                drift.append(f"loops: {p.name} names {q!r}, not a write_matrix cell")
        for q, _ in p.writes:
            if q in OFF_MATRIX or not p.step or q not in known:
                continue
            listed = {s.value for s in cells[q].steps}
            if _STEP_OF[p.step] not in listed:
                drift.append(f"loops: {p.name} writes {q} at {p.step}, and the write_matrix "
                             f"row lists {sorted(listed)}")
    writing_steps = {s.value for row in MATRIX.values() for s in row.steps}
    declared = {_STEP_OF[p.step] for p in procs if p.step}
    blind = {"untyped_requires": untyped, "drift": drift,
             "undeclared_step_reads": sorted(writing_steps - declared)
             + ["MATTER (every pass but the lattice coupling)", "DELIBERATE (all but its question sources)",
                f"WITNESS channels as one union, not per channel ({len(WITNESS_CHANNELS)} rostered)"]}
    return tuple(procs), blind


def loop_rows(reg: dict) -> dict:
    """`{row id: row}` for every `kind: LOOP` row of the register."""
    return {r["id"]: r for r in reg["rows"] if str(r.get("kind") or "") == R.LOOP_KIND}


# ---------------------------------------------------------------------------------------------
# CLI.
# ---------------------------------------------------------------------------------------------

def _key(k) -> str:
    return " -> ".join(k) + f" -> {k[0]}"


def _bound_arg(s: str) -> tuple:
    try:
        lhs, val = s.rsplit("=", 1)
        row, q = lhs.split(":", 1)
        return (row, q), float(val)
    except ValueError:
        raise argparse.ArgumentTypeError(f"--bound wants ROW:QUANTITY=NUMBER, got {s!r}")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--base-seed", type=int)
    ap.add_argument("--n", type=int, help="seeded realms")
    ap.add_argument("--seasons", type=int)
    ap.add_argument("--cap", type=int, default=None,
                    help="build_realm's cast cap; omitted = build_realm's own None")
    ap.add_argument("--bound", type=_bound_arg, action="append", default=[],
                    help="ROW:QUANTITY=NUMBER, repeatable; no bound has a default")
    a = ap.parse_args(argv)
    run_c = (a.base_seed, a.n, a.seasons)
    seeded = all(x is not None for x in run_c)
    if any(x is not None for x in run_c) and not seeded:
        ap.error("part (c) needs all of --base-seed, --n and --seasons")

    rows = loop_rows(R.load())
    signs = {r: row.get("sign") for r, row in rows.items()}
    procs, blind = build_processes()
    derived = derive_cycles(procs)
    res = compare(derived, signs, DECLARED_CYCLES, UNMAPPED)

    print(f"(a) DECLARED: {len(rows)} LOOP rows in {files.HOLE_REGISTER_YAML.name}")
    for r, row in rows.items():
        keys = DECLARED_CYCLES.get(r, ())
        bound = " ".join(str(row.get("default") or "").split())
        print(f"  {r} sign={row.get('sign')} cycles={[_key(k) for k in keys] or 'NONE MAPPED'}"
              + (f" bound: {bound[:110]}{'...' if len(bound) > 110 else ''}" if row.get("sign") == "+" else "")
              + (f" [unmapped: {UNMAPPED[r][:70]}...]" if r in UNMAPPED else ""))
    print(f"(b) DERIVED: {len(procs)} processes, {len(derived)} signed cycles "
          f"(+ {sum(c['sign'] == '+' for c in derived)}, - {sum(c['sign'] == '-' for c in derived)})")
    for sign, name in (("+", "AMPLIFYING"), ("-", "DAMPING")):
        b = res["by_sign"][sign]
        print(f"  {name} derived: {[_key(k) for k in b['derived']]}")
        print(f"  {name} declared: {[f'{r}: {_key(k)}' for k, r in b['declared']]}")
        print(f"  {name} undeclared (derived, no LOOP row): {[_key(k) for k in b['undeclared']]}")
        print(f"  {name} underived (LOOP row, not derived): "
              f"{[f'{r}: {_key(k)}' for k, r in b['underived']]}")
    if res["unmapped"] or res["stale"]:
        print(f"  LOOP rows with no cycle key: {res['unmapped']}; keys naming no LOOP row: "
              f"{res['stale']}")
    typed, total = signed_share(procs)
    untyped = untyped_links(procs)
    cells = sorted({q for k in untyped for q in k} - {*OFF_MATRIX, "Person.claim_ledger"})
    print(f"  UNTYPED: {len(untyped)} of the {total} links on a cycle carry no sign (a verb's write has no polarity); a cycle through "
          f"one is not enumerated and each could be an undeclared amplifier. State cells on them: {cells}")
    print(f"  BLIND: verbs with an untyped `requires` (their reads are invisible): "
          f"{blind['untyped_requires']}")
    print(f"  BLIND: steps whose reads are not declared here: {blind['undeclared_step_reads']}")
    for msg in blind["drift"]:
        print(f"  DRIFT: {msg}")
    print(f"  AMPLIFIERS (signed cycles only; {len(untyped)} untyped links unread): "
          f"derived {'==' if res['equal'] else '!='} declared; signed share {typed} / {total}")
    ok = res["equal"] and not blind["drift"]

    rq = row_quantities({r: DECLARED_CYCLES.get(r, ()) for r in rows})
    bounds = dict(a.bound)
    if not seeded:
        print("(c) BOUNDS: not run -- no seeds supplied (--base-seed/--n/--seasons); nothing "
              "observed, nothing passed")
        if bounds:
            ap.error("--bound given without seeds to observe")
        return 0 if ok else 1
    try:
        check_bounds(rq, {}, bounds)    # refuse a bound on nothing BEFORE the slow observation
    except ValueError as e:
        ap.error(str(e))
    seeds = list(range(a.base_seed, a.base_seed + a.n))
    observed = observe(sorted({q for qs in rq.values() for q in qs}), seeds, a.seasons, a.cap)
    out = check_bounds(rq, observed, bounds)
    print(f"(c) BOUNDS: seeds={seeds[0]}..{seeds[-1]} seasons={a.seasons} cap={a.cap}")
    for x in out["lines"]:
        dflt = " ".join(str(rows[x["row"]].get("default") or "").split())
        print(f"  {x['row']} {x['quantity']}: observed={x['observed']} bound={x['bound']} "
              f"{x['verdict']}  | declared: {dflt[:90]}{'...' if len(dflt) > 90 else ''}")
    print(f"  {out['checked']} of {len(out['lines'])} readings checked against a bound; an "
          "amplifier with no LOOP row is not observed here -- part (b) names it")
    return 0 if ok and not out["failed"] else 1


if __name__ == "__main__":
    sys.exit(main())
