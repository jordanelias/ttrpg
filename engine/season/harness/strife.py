"""`harness.strife` -- WHICH OF THE STUDY'S 40 STRIFE MOVES THE SEASON LOOP CAN REACH, AND WHICH IT DID.

An INSTRUMENT, like `harness/aperture.py`: it reads the Event log and writes nothing, so it moves no
hash. The vocabulary is `strife_moves.yaml` (loaded by `harness/strife_data.py`), a reading of the study
"Mechanics of Strife to c. 1600". Each code is graded on separate things, because one number would
hide which owner closed it:

    route      STATIC. A verb the loop can resolve (`resolvable_verbs()`) whose row `emits:` a kind the
               code names. No route means a CONDITION OF POSSIBILITY IS MISSING (a verb, an effect, a
               seat, a switch): it is a build item, and the observed arm cannot be read for that code
    observed   DYNAMIC. Events in the log of a populated realm run through `populated.run`, pooled
               over the seeds given. A 0 is a finding about default play, never proof of absence
    act-level  an Event matched by a SIGNATURE: the Event's kind AND the verb of the act that caused it
               AND, for a march, the side of the marching faction. Side is read against the factions
               that govern the rung marched on, nearest first: the attacker is the authority (A) when
               it is the nearest governor or a governor above it, a challenger (R) when it governs
               nothing up that chain, and an outside power (O) when it is a foreign faction. An Event matching no signature is not guessed at

A code with a signature is graded on signature matches alone. A code with a `dark` switch and no
signature is DARK: its kinds are shared with other codes (`march.declared` is also an ordinary march),
so a kind count cannot show the switch has been thrown. A code whose row says it needs side, office
or context and has no signature is KIND-ONLY: the count is an UPPER BOUND. A code with no kind is GAP, unless its row states a
`reading` (SH: `natural_shocks`), which is graded on that reading's count alone. A signature may carry `via` (CH, B21s.02): the role template of the
seat the causing act was exercised through (`act_template`); an arrest through a seat of another template is residue, labelled as such in the report.

THE STRANDS BLOCK (CR-76, behind `--strands`; off, the report is byte-identical to the one before it). It reads
`world_q.flows_in` with this module's code-level terminal test (`terminal_for`: a kind with signatures is
terminal when a matched code is, any other kind when every code it maps to is), and prints strands per rung,
the eras and the opening kinds open beneath the last, conclusions, per strand whether an incompatible pair
spans its parties (A5), the opening-to-terminal route check (`opening_routes`), and each strand's code
sequence's adjacent pairs against a shuffled-order control, then the study's 16 drawn links (`strife_moves.yaml:
links`, `[UNVERIFIED]`) and the leave-and-rejoin profile. A reading, never a bar (V2).

THE LINKS AND THE FLOW (`link_profile`, `flow_profile`). One strand is the unit, corresponding to the study's case. Its
move sequence is each move's codes; a move with no code is skipped, as the study skips NOTE and OTH. A link (a, b) counts
for a strand when some move carrying a is followed by a move carrying b within the next `LINK_WINDOW` (3) coded moves,
and is read against the same strands with their coded-move order shuffled (seeded). `move_codes` yields BASE codes only,
so a side-suffixed link (`CA-R`, `KL-A`) is read at its base (`CA`, `KL`): that link's count is an UPPER BOUND, as is any
link whose end code needs side, office or context (the KIND-ONLY grade above), and the header line says so. A link with an
end no strand move can carry (`_REACHABLE`; of the links' codes, DR, DA and FA are not) reads 0 whatever the order, so it prints UNREACHABLE and not a
control comparison; a link no strand shows at all prints that, not `does not beat its control`. ON THE FLOW is an operational rule that DIFFERS from the study's flow definition [ASSUMPTION; medium;
Jordan to correct; revert: delete `flow_profile` and its lines]: a coded move is on the flow when it is the second move of
a drawn-link instance or the first; otherwise off. A strand LEAVES when an on-flow move is followed by an off-flow run and
REJOINS when an on-flow move follows that run. The study works move by move: a move is on the flow when it starts it, follows
the LAST on-flow move by a drawn link within 3 moves, or, after a departure, is linked from the departure move or starts a
drawn link within 3 moves. This rule applies the last two clauses everywhere, with no requirement that a move continue from the
last on-flow move, and it has no start: the study starts the flow at a first move with no drawn-link partner (its panel A: A-1 and
A-2 each hold one on-flow move of that kind). So the two rules differ in both directions and neither bounds the other; the study's
figures are printed beside this realm's as a reference and not as a bar.

    python -m engine.season.harness.strife <seasons> <seed> [seed ...] [--strands]
"""
from __future__ import annotations

import random
import sys
from collections import Counter
from typing import Callable, NamedTuple

from ..data.matrix import MATRIX
from ..data.requires import SHORTFALL_PREDICATE
from ..data.rosters import (BAN_KIND, DETAIN_KIND, FLOW_STAKE_CLASSES, GRADED_TASKS, ROLE_TEMPLATE_OF, RUNG_KINDS,
                            office_faction)
from ..data.verbs import VERB_TABLE
from ..decision.sheet import opened_on                  # the kind a strand opened on: the one reading (`decision/sheet.py::opened_on`)
from ..loop.driver import resolvable_verbs
from ..queries import faction_q, world_q
from ..state.attribution import causing_act
from ..state.carriers import Receipt
from ..state.gate import TENURE_CLOSED
from . import arc as ARC
from . import chronicle as CH
from . import populated
from . import storybar as SB
from .corpus_run import _Records, _reach, attempts, closed_by, death_seats, shuffled_causes
from ..boot.realm import build_realm
from .strife_data import LINKS, MOVES, SIGNATURES, STUDY_FLOW, base_code


class Readers(NamedTuple):
    """What a signature needs to know about an Event, as functions, so a planted test can stand in
    for a World. `cause_verb` is the verb of the act that caused the Event, or `None` when no act did.
    `attacker_side` is `A`, `R` or `O` (a foreign faction) for a march and `None` otherwise or when it cannot be told.
    `victim_held` is true when the person the Event reports dead held a live `detain` tenure at its tick.
    `via_template` is the role template of the seat the causing act was exercised through (`act_template`), or `None`.
    `seat_held` is true when the death the Event reports emptied a seat (B21s.04: DN is a LEADER dying), read off the log (`corpus_run.death_seats`)."""
    cause_verb: Callable
    attacker_side: Callable
    victim_held: Callable = staticmethod(lambda e: False)
    via_template: Callable = staticmethod(lambda e: None)
    seat_held: Callable = staticmethod(lambda e: False)


def act_template(w, a):
    """B21s.02 (CR-74): THE ROLE TEMPLATE OF THE SEAT THE ACT `a` WAS EXERCISED THROUGH, or `None` (no act, no seat, a seat of a faction with no template):
    `ROLE_TEMPLATE_OF` of the seat's faction (`office_faction`, the one owner of seat -> faction). A church seat is one whose template is `ecclesiastical`,
    so a second church is covered by its roster row and a signature never names a faction."""
    seat = w.offices.get(a.via) if a is not None and a.via else None
    return ROLE_TEMPLATE_OF.get(office_faction(seat.body, seat.faction)) if seat is not None else None


def readers_for(w) -> Readers:
    def cause_verb(e):
        a = causing_act(w, e)
        return a.verb if a is not None else None

    def attacker_side(e):
        return world_q.march_side(w, causing_act(w, e))     # the side read's one owner (CR-76)

    def held(e, kind):
        victims = {c.subject for c in e.changes if c.field in ("exists", "body")}
        return any(t.kind == kind and t.subject in victims and t.since <= e.emitted_at
                   and (t.until is None or t.until >= e.emitted_at) for t in w.tenures)

    def victim_held(e):
        return held(e, DETAIN_KIND)

    seats: dict = {}

    def seat_held(e):
        # B21s.04: read off the LOG (`corpus_run.death_seats`), never `w.tenures`: a death pops the dead man and his seat `hold`s
        # with him (`World.remove_person`), so after a real death no live or closed seat of his is left in the store to find.
        if seats.get("n") != len(w.log):
            seats.update(n=len(w.log), by=death_seats(w))
        return bool(seats["by"].get(e.id))

    def via_template(e):
        return act_template(w, causing_act(w, e))

    return Readers(cause_verb, attacker_side, victim_held, via_template, seat_held)


def classify(e, rd: Readers, signatures=SIGNATURES) -> list:
    """The codes `e` matches, as `(code, side)`; `side` is the march's `A`/`R` or `None`."""
    out = []
    verb = side = None
    seen = False
    for g in signatures:
        if g["kind"] != e.kind:
            continue
        if not seen:
            verb, side, seen = rd.cause_verb(e), rd.attacker_side(e), True
        cv = g.get("cause_verb")
        if cv == "none" and verb is not None:
            continue
        if cv not in (None, "none") and verb != cv:
            continue
        if "attacker" in g and side != g["attacker"]:
            continue
        if "victim_held" in g and bool(rd.victim_held(e)) != g["victim_held"]:
            continue
        if "via" in g and rd.via_template(e) != g["via"]:
            continue
        if "office" in g and bool(rd.seat_held(e)) != g["office"]:
            continue
        out.append((g["code"], side))
    return out


def route(row: dict, resolvable=None) -> list:
    """Static routes for a row: `(verb, kinds)` for each verb the loop can resolve whose row emits a
    kind the code names. Empty means a condition of possibility is missing."""
    ok = resolvable_verbs() if resolvable is None else resolvable
    out = []
    for v in row["verbs"]:
        if v in ok:
            ks = sorted(set(VERB_TABLE[v].emits) & set(row["kinds"]))
            if ks:
                out.append((v, ks))
    return out


def natural_shocks(w) -> frozenset:
    """B21s.01 (SH, CR-73): THE `(territory, tick)` PAIRS OF `w`'S LOG THAT ARE A NATURAL SHOCK, A LOW DRAW THAT BITES. A pair is one when the larder
    pass logged a `shortfall:<kind>` Observation (`SHORTFALL_PREDICATE`) at a `settlement` rung of that territory at `tick`, AND the territory's weather
    draw of the season BEFORE (`world_q.season_band_of(w, territory, tick - 1)`, recomputed from its key: nothing was recorded during the run) is among
    the lowest bands of `world_q.SEASON_BAND_FACTORS`. THE LAG IS MATTER'S ORDER (`loop/matter.py`, "LARDERS, THEN YIELD"): a season's larder is drawn
    against last season's stores and the yield replenishes afterwards, so a shortfall at `tick` is what the draw of `tick - 1` (and earlier) left, never
    `tick`'s own. [ASSUMPTION; Jordan to correct; revert: same-tick reading, the draw at `tick` itself, which is the row's literal text]. A shortfall
    after a middle or high draw is a bad season with no shock, and a low draw with a fed larder is weather alone. Bands tied at the lowest factor all
    count; with every band at one factor (or no draw: `season_factor_draw` at `()`) nothing is low, so nothing is a shock. Reads the log and the draw and
    writes nothing, so it moves no hash and adds no Event kind."""
    factors = world_q.SEASON_BAND_FACTORS
    low = {b for b, f in factors.items() if f == min(factors.values())} if len(set(factors.values())) > 1 else set()
    if not low:
        return frozenset()
    seen = {(world_q.enclosing_territory(w, o.subject), e.emitted_at)
            for e in w.log for o in e.observed
            if str(o.predicate).partition(":")[0] == SHORTFALL_PREDICATE
            and o.subject in w.rungs and w.rungs[o.subject].kind == "settlement"}
    return frozenset(p for p in seen if p[1] >= 1 and world_q.season_band_of(w, p[0], p[1] - 1) in low)


def grade(row: dict, seen: Counter, act: Counter, has_sig: bool) -> tuple:
    """`(status, count)` for one row. See the module docstring for the five cases (`has_sig` is also true for a row with a `reading`)."""
    if has_sig:
        n = sum(v for (c, _), v in act.items() if c == row["code"])
        return ("OBSERVED" if n else "UNOBSERVED"), n
    if not row["kinds"]:
        return "GAP", 0
    if row.get("dark"):
        return "DARK", 0
    n = sum(seen[k] for k in row["kinds"])
    if row.get("needs"):
        return "KIND-ONLY", n
    return ("OBSERVED" if n else "UNOBSERVED"), n


def terminal_codes(rows) -> frozenset:
    """Codes a case can END on: `ends > 0` and `terminal` not false (XP is the study's mark of later linked trouble)."""
    return frozenset(r["code"] for r in rows if r.get("ends", 0) > 0 and r.get("terminal", True))


def routeless_terminals(rows, resolvable=None) -> list:
    """Terminal codes with no static route, in file order: the per-code half of master section 7's check. The
    per-pair half, opening kind to terminal code, is `opening_routes`/`routeless_pairs`."""
    term = terminal_codes(rows)
    return [r["code"] for r in rows if r["code"] in term and not route(r, resolvable)]


def opening_kinds() -> tuple:
    """The kinds a strand can open on in the world reading: `world_q.OPENING_KINDS`, their one list."""
    return world_q.OPENING_KINDS


def opening_producers(kind: str, resolvable=None) -> list:
    """Resolvable verbs whose row emits `kind`; for a death, only `world_q.OPENING_DEATH_VERBS` (the opener is a
    death by those)."""
    ok = resolvable_verbs() if resolvable is None else resolvable
    verbs = sorted(v for v in ok if v in VERB_TABLE and kind in VERB_TABLE[v].emits)
    if kind == world_q.OPENING_DEATH_KIND:
        verbs = [v for v in verbs if v in world_q.OPENING_DEATH_VERBS]
    return verbs


def opening_routes(rows, resolvable=None) -> dict:
    """THE ROUTE CHECK (`strife-00` §7, "a conclusion from every opening"; CR-76): for each opening kind and each
    terminal code, `(opening verbs, terminal verbs)` -- the resolvable verbs that produce the opening, and `route`'s
    verbs for the code. A pair with either side empty has NO ACT ROUTE: a defect in the loop, reported by name
    (`routeless_pairs`), never a state the design accepts. STATIC, AND ONLY THAT: whether a terminal verb can take a
    referent the opening touched (so the two moves would link) is not read; a pair here is the product of the two
    static facts."""
    ok = resolvable_verbs() if resolvable is None else resolvable      # asked of the fold once, not once per pair
    term = terminal_codes(rows)
    ends = {r["code"]: [v for v, _ in route(r, ok)] for r in rows if r["code"] in term}
    opening = {k: opening_producers(k, ok) for k in opening_kinds()}
    return {(k, c): (opening[k], ends[c]) for k in opening for c in sorted(ends)}


def routeless_pairs(routes: dict) -> list:
    """The `(opening kind, terminal code)` pairs of an `opening_routes` table with no act route, sorted."""
    return sorted(p for p, (o, t) in routes.items() if not o or not t)


_TERMINAL = terminal_codes(MOVES)
_KIND_CODES = {}
for _r in MOVES:
    for _k in _r["kinds"]:
        _KIND_CODES.setdefault(_k, set()).add(_r["code"])
del _r, _k
# A kind read BY SIGNATURE ALONE (`_SIG_KINDS`): one with a signature that does not carry `via`. A `via` signature (CH) LAYERS a code over a kind's kind-only
# codes (`_VIA_KINDS`: `arrest.made` is CH through a church seat and still BR, CA and PU by kind), so the strand reading keeps those codes (B21s.02).
_SIG_KINDS = frozenset(g["kind"] for g in SIGNATURES if "via" not in g)
_VIA_KINDS = frozenset(g["kind"] for g in SIGNATURES if "via" in g)
_VIA_CODES = frozenset(g["code"] for g in SIGNATURES if "via" in g)


def _reachable_codes() -> frozenset:
    """The codes a strand's move can carry: a code with a kind `world_q.flows_in` admits (`MOVE_KINDS`) that `move_codes`
    can return for it, which is any code of a kind with no signatures and, for a kind with signatures, only a code a
    signature names. DR (its one kind, `person.died`, is graded by DN, XE and KL signatures) and DA and FA (their kinds
    are in `rosters.yaml: strife_kinds.never`) are not."""
    sig = {}
    for g in SIGNATURES:
        sig.setdefault(g["kind"], set()).add(g["code"])
    return frozenset(r["code"] for r in MOVES for k in r["kinds"]
                     if k in world_q.MOVE_KINDS and (k not in _SIG_KINDS or r["code"] in sig.get(k, ())))


_REACHABLE = _reachable_codes()


def move_codes(e, rd: Readers) -> list:
    """A move's codes as the world reading knows them: its signature matches when its kind has signatures, else every
    code its kind maps to (one code only when the kind is unambiguous)."""
    if e.kind in _SIG_KINDS:
        return sorted({c for c, _ in classify(e, rd)})
    codes = set(_KIND_CODES.get(e.kind, ()))
    if e.kind in _VIA_KINDS:                                        # B21s.02: the layered code only where its seat is read
        codes = (codes - _VIA_CODES) | {c for c, _ in classify(e, rd)}
    return sorted(codes)


def terminal_for(w) -> Callable:
    """`world_q.flows_in`'s terminal test at CODE level, `terminal(e, a)` with `a` the causing act `flows_in`
    already resolved: a kind with signatures is terminal when a code it matches is terminal (`terminal_codes`:
    `ends` above 0 and `terminal` not false), read through `a`'s verb and march side; any other kind when every
    code it maps to is (`world_q.CONCLUDING_KINDS`)."""
    base = readers_for(w)

    def terminal(e, a) -> bool:
        if e.kind in _SIG_KINDS:
            rd = Readers(lambda _: a.verb if a is not None else None, lambda _: world_q.march_side(w, a), base.victim_held, seat_held=base.seat_held)
            return any(c in _TERMINAL for c, _ in classify(e, rd))
        return e.kind in world_q.CONCLUDING_KINDS
    return terminal


def _single_code_runs(seq) -> list:
    """`seq` (one strand's moves, each a list of its codes) split into RUNS of consecutive moves with exactly one code
    each, as code sequences: a move with no code or several breaks the run, so two codes either side of it are
    never read as adjacent."""
    runs, cur = [], []
    for codes in seq:
        if len(codes) == 1:
            cur.append(codes[0])
        else:
            runs.append(cur)
            cur = []
    runs.append(cur)
    return [r for r in runs if len(r) > 1]


def pair_profile(seqs, shuffles: int = 200, seed: int = 0) -> list:
    """Adjacent code pairs over each strand's moves (`seqs`: per strand, each move's list of codes), paired only
    within a run of single-code moves (`_single_code_runs`), against a SHUFFLED-ORDER CONTROL (each run's order
    permuted `shuffles` times with a seeded `random.Random`): `[(pair, observed, control mean), ...]`, most observed
    first. A pair above its control is one the order produces, not the mix of codes."""
    rng = random.Random(seed)
    obs, ctl = Counter(), Counter()
    for s in (run for seq in seqs for run in _single_code_runs(seq)):
        obs.update(zip(s, s[1:]))
        for _ in range(shuffles):
            t = list(s)
            rng.shuffle(t)
            ctl.update(zip(t, t[1:]))
    return [(p, n, ctl[p] / shuffles) for p, n in sorted(obs.items(), key=lambda kv: (-kv[1], kv[0]))]


# the study's window: `b` within the next 3 coded moves after `a` (its Method, 'Links'; the study is not in the repo)
LINK_WINDOW = world_q.STRAND_RECENT  # [JUSTIFIED: the study's own window for a windowed link, inherited and not fitted; magnitude is the study's] -- one owner, `world_q`
# `pair_profile`'s shuffle count, shared by the two link readings
CONTROL_SHUFFLES = 200  # [JUSTIFIED: the shuffle count pair_profile already uses; a mean over seeded permutations, not a rule parameter]


def _by_pair(links) -> dict:
    """`{(base a, base b): [link index, ...]}`: the links at the codes `move_codes` can yield."""
    out = {}
    for k, l in enumerate(links):
        out.setdefault((base_code(l["a"]), base_code(l["b"])), []).append(k)
    return out


def _instances(coded, by_pair) -> list:
    """`(link index, i, j)` for each place in `coded` (a strand's non-empty moves, each a list of codes) where a move
    carrying a link's `a` is followed, within `LINK_WINDOW` coded moves, by a move carrying its `b`."""
    out = []
    for i, ci in enumerate(coded):
        for j in range(i + 1, min(i + 1 + LINK_WINDOW, len(coded))):
            for a in ci:
                for b in coded[j]:
                    out.extend((k, i, j) for k in by_pair.get((a, b), ()))
    return out


def link_profile(seqs, links=LINKS, shuffles: int = CONTROL_SHUFFLES, seed: int = 0) -> list:
    """The WINDOWED link count: `[(link, strands showing it, control mean), ...]` in `links` order. `seqs` is per strand,
    each move's list of codes; a move with no code is skipped. The control is the same count over each strand's coded
    moves in SHUFFLED ORDER (`shuffles` permutations with a seeded `random.Random`), as a mean number of strands: a
    link above its control is one the order produces, not the mix of codes. A side-suffixed link is read at its base
    code, so its count is an UPPER BOUND (see the module docstring)."""
    rng = random.Random(seed)
    by_pair = _by_pair(links)
    obs, ctl = [0] * len(links), [0] * len(links)
    for seq in seqs:
        coded = [c for c in seq if c]
        for k in {k for k, _, _ in _instances(coded, by_pair)}:
            obs[k] += 1
        for _ in range(shuffles):
            t = list(coded)
            rng.shuffle(t)
            for k in {k for k, _, _ in _instances(t, by_pair)}:
                ctl[k] += 1
    return [(l, obs[k], ctl[k] / shuffles) for k, l in enumerate(links)]


def flow_profile(seqs, links=LINKS) -> dict:
    """The LEAVE-AND-REJOIN profile over strands that hold a coded move (rule in the module docstring; no randomness):
    `strands`, `left` (an on-flow move followed by an off-flow run), `rejoined` (some off-flow run followed by an
    on-flow move), `share` (mean over strands of the share of coded moves on the flow), `end_off` (strands whose last
    coded move is off the flow), `departures` and `rejoins` (Counters: the codes of the on-flow move a detour leaves
    from, and of the on-flow move it returns to, once per detour; a move that carries two link codes adds each)."""
    by_pair = _by_pair(links)
    out = {"strands": 0, "left": 0, "rejoined": 0, "share": 0.0, "end_off": 0,
           "departures": Counter(), "rejoins": Counter()}
    shares = []
    for seq in seqs:
        coded = [c for c in seq if c]
        if not coded:
            continue
        flow = [set() for _ in coded]
        for k, i, j in _instances(coded, by_pair):
            flow[i].add(base_code(links[k]["a"]))
            flow[j].add(base_code(links[k]["b"]))
        out["strands"] += 1
        shares.append(sum(1 for f in flow if f) / len(coded))
        out["end_off"] += not flow[-1]
        last_on, off_run, left, back = None, False, False, False
        for f in flow:
            if f:
                if off_run:
                    back = True
                    out["rejoins"].update(f)
                off_run, last_on = False, f
            elif last_on is not None and not off_run:
                off_run, left = True, True
                out["departures"].update(last_on)
        out["left"] += left
        out["rejoined"] += back
    out["share"] = sum(shares) / len(shares) if shares else 0.0
    return out


def link_lines(seqs, links=LINKS, study=STUDY_FLOW, shuffles: int = CONTROL_SHUFFLES, seed: int = 0, reachable=None) -> list:
    """The block's link lines and leave-and-rejoin lines for `seqs` (per strand, each move's codes). `reachable` is
    the codes a strand's move can carry (default `_REACHABLE`)."""
    reachable = _REACHABLE if reachable is None else reachable
    n = len([s for s in seqs if any(s)])
    out = [f"  the study's {len(links)} drawn links, windowed ({LINK_WINDOW} coded moves): strands showing each, of {n} with "
           f"a coded move, against the shuffled-order control; every count is an UPPER BOUND where an end code needs side, "
           f"office or context (a side-suffixed link is read at its base code):"]
    for l, o, c in link_profile(seqs, links, shuffles, seed):
        ref = f"  study {l['cases']} of {l['of']} cases" if "cases" in l else ""
        lost = sorted({base_code(e) for e in (l["a"], l["b"])} - reachable)
        if lost:
            mark = f"  UNREACHABLE: {', '.join(lost)} reach(es) no strand move, so no order can show this link"
        elif o == 0 and c == 0:
            mark = "  no strand shows a then b, in its order or any shuffle"
        else:
            mark = "  does not beat its control" if o <= c else ""
        out.append(f"    {l['a'] + '>' + l['b']:<10} {l['tier']:<6} observed {o:>3}  control {c:6.2f}{ref}{mark}")
    f = flow_profile(seqs, links)
    top = lambda cnt: ", ".join(f"{c} {v}" for c, v in sorted(cnt.items(), key=lambda kv: (-kv[1], kv[0]))[:5]) or "none"
    out.append("  leave-and-rejoin (this realm; the rule is simpler than the study's, so the study's figures are a reference):")
    out.append(f"    strands that leave and rejoin the flow: {f['rejoined']} of {f['strands']} "
               f"(leave at all {f['left']}); mean share of coded moves on the flow {100 * f['share']:.0f}%; "
               f"strands ending off the flow {f['end_off']} of {f['strands']}")
    out.append(f"    departures from, by code: {top(f['departures'])}; rejoins at, by code: {top(f['rejoins'])}")
    out.append(f"    the study's own figures (reference): {study['leave_and_rejoin']} of {study['cases']} cases leave and rejoin; "
               f"mean share on the flow {study['mean_share_pct']}%; {study['end_off']} end off the flow")
    return out


def strand_shape(strands, done: dict, earlier=None, how=None) -> dict:
    """`{"opened", "escalated", "closed", "stayed"}` over `strands` (B36.02), `done` being `{strand id: concluded}`.
    *opened*: the strand holds an `opens` move (true of every strand `flows_in` returns; printed as the denominator's check).
    *escalated*: it holds a move by a doer other than the doer of its first opening move, later in the log than that opening.
    *closed*: its latest move (largest `index`) is terminal, is not an opening move, and the strand is concluded.
    *stayed* (`earlier`, a set of strand ids concluded at the previous season boundary; `None` reads one season only, and
    then the value is `None`): how many of those are still concluded strands now. It reads `Move` fields that exist
    (`doer`, `opens`, `terminal`, `index`) and adds no roster.

    `how` (B36.04), `{Event id: "act" | "term" | "threshold"}` as `corpus_run.closed_by` gives it, splits `closed` by how the
    closing move's Event ended something: the return gains `"by_act"`, `"by_clock"` and `"other"` (a closed strand whose
    last move writes no closing cell; the three sum to `closed`). The split is `corpus_run.closed_by`'s, never re-derived here."""
    opened = escalated = closed = by_act = by_clock = 0
    for s in strands:
        first = min((m for m in s.moves if m.opens), key=lambda m: m.index, default=None)
        opened += first is not None
        escalated += first is not None and any(m.index > first.index and m.doer is not None and m.doer != first.doer
                                               for m in s.moves)
        last = max(s.moves, key=lambda m: m.index)
        if last.terminal and not last.opens and done[s.id]:
            closed += 1
            if how is not None:
                by_act += how.get(last.event) == "act"
                by_clock += how.get(last.event) in ("term", "threshold")
    stayed = None if earlier is None else sum(1 for s in strands if s.id in earlier and done[s.id])
    out = {"opened": opened, "escalated": escalated, "closed": closed, "stayed": stayed}
    if how is not None:
        out.update(by_act=by_act, by_clock=by_clock, other=closed - by_act - by_clock)
    return out


def turn_of(event_id, log_ix: dict, rd: Readers) -> str:
    """The turn that opened or closed an era as `<kind>/<code>`: the Event's kind and its strife codes (`move_codes`, `-` for none), or `None`."""
    e = log_ix.get(event_id)
    return "None" if e is None else f"{e.kind}/{'-'.join(move_codes(e, rd)) or '-'}"


# ---------------------------------------------------------------------------------------------------------------------------------------
# CR-97 (B11F2.03): PLOT POINTS AND OFFICE INFLUENCE, columns (a) to (h) of the strands block. Every one is computed from the FINISHED LOG and the act
# store, never from live state; each reuses what already reads it (`arc.consequence_acts`, `arc.shuffled_causes`, `chronicle.chain_ends`,
# `storybar.chains`, `corpus_run._reach`, `world_q.flows_in`) and builds nothing beside them. A reading, grades nothing (V2).
# ---------------------------------------------------------------------------------------------------------------------------------------

# (b)'s and (f)'s chain depth: the consequence chain depth `arc` reads (`CHAIN_MIN_DEPTH`).
D = ARC.CHAIN_MIN_DEPTH  # [ASSUMPTION; medium; Jordan to correct; revert: D = 2]

#: The record kinds `world_q.open_referents` reads: a restraint or a hold is a Tenure, a war is a Proposition (its `commit` edges), a docketed referent is a DocketItem.
OPEN_STORES = ("Tenure", "Proposition", "DocketItem")
#: THE CELLS A TURN WRITES, derived from the write matrix at import and listed nowhere: a cell of a store `open_referents` reads whose row `emits` a strand-move kind
#: (`world_q.MOVE_KINDS`). Today that is a Tenure's `since` and `until` (`tenure.opened`, `tenure.closed`); no move kind writes a war Proposition or a DocketItem,
#: so those stores turn nothing until one does (a war has no strand-move writer until B21b's CR-91 carrier lands).
TURN_CELLS = frozenset(cell for cell, row in MATRIX.items() if cell[0] in OPEN_STORES and set(row.emits) & world_q.MOVE_KINDS)
RESTRAINT_KINDS = (DETAIN_KIND, BAN_KIND)
CLOSURE_CLASSES = ("decider", "roll", "threshold", "open")


def _is_turn(e, s, records, tenures) -> bool:
    """Whether Event `e`, a move of strand `s`, WRITES A TURN: a Receipt on a `TURN_CELLS` cell whose Tenure is a restraint on one of `s`'s parties or a `hold` on one of its
    referents. A conferral writes `until` on the edge it opens and closes nothing, so an `until` on an Event of an opening kind is no turn (`closed_by`'s rule). LIMIT: a death
    that empties a seat is read (the Receipt names the Office, as `death_seats` reads it); any other turn on a Tenure whose holder died before the horizon is not, for its edge left the store with him."""
    opening = MATRIX[("Tenure", "since")].emits
    for r in e.changes:
        if not isinstance(r, Receipt):
            continue
        pair, _owner = records.of(r, e)
        t = tenures.get(r.subject)
        if t is None and e.kind == TENURE_CLOSED and r.subject in records.w.offices:
            # A death pops the dead man's Tenures from the store and closes his seat by a Receipt naming the Office (`death_seats`): the holder changes.
            if r.subject in s.referents:
                return True
            continue
        if pair not in TURN_CELLS or t is None or (pair == ("Tenure", "until") and e.kind in opening):
            continue
        if t.kind in RESTRAINT_KINDS and t.subject in s.parties:
            return True
        if t.kind == "hold" and t.object in s.referents:
            return True
    return False


def strand_turns(w, s, records=None, tenures=None, log_ix=None) -> frozenset:
    """(a) THE TURNS OF STRAND `s`: the Event ids of its moves that write a change to what keeps a flow open (`_is_turn`), read from each move's own Event in the
    log. NEVER from `open_referents` at the end: a restraint opened and closed again leaves no live edge, and its turns are in the log all the same."""
    records = _Records(w) if records is None else records
    tenures = {t.id: t for t in w.tenures} if tenures is None else tenures
    log_ix = {e.id: e for e in w.log} if log_ix is None else log_ix
    return frozenset(m.event for m in s.moves if _is_turn(log_ix[m.event], s, records, tenures))


def redealt(strands, seed: int) -> list:
    """THE SHUFFLED-MEMBERSHIP CONTROL: the moves of `strands` re-dealt among the same strands, each keeping its size, by a seeded shuffle; each strand keeps its own
    parties and referents (so a turn is read against a strand it may not belong to)."""
    moves = [m for s in strands for m in s.moves]
    random.Random(seed).shuffle(moves)
    out, i = [], 0
    for s in strands:
        out.append(s._replace(moves=tuple(moves[i:i + len(s.moves)])))
        i += len(s.moves)
    return out


def plot_reading(w, strands, causes_log=None) -> dict:
    """(a) PLOT POINTS over `strands`. A strand holds a PLOT POINT when an OPENING move, a TURN reachable from it by `causes*` (not the opening itself) and a consequence
    act (`arc.consequence_acts`) in that chain are all its own moves; in the chain is the opening itself, or a move the opening reaches that stands on the turn's line
    (the turn, or a move on the turn's `causes*`, or a move whose `causes*` holds the turn) [ASSUMPTION; medium; Jordan to correct; revert: any move the opening reaches].
    `causes*` is `corpus_run._reach`'s walk over `causes_log` (default the log; the shuffled-causes control hands in `arc.shuffled_causes`).
    `{"strands", "with_plot_point", "moves", "consequence_moves", "turns", "turns_from_opening"}`."""
    log_ix = {e.id: e for e in w.log}
    records, tenures = _Records(w), {t.id: t for t in w.tenures}
    act_of = CH._act_of(w)
    made = ARC.consequence_acts(w, act_of)
    cons = frozenset(eid for eid, a in act_of.items() if a.id in made)
    reach = _reach(list(w.log if causes_log is None else causes_log), frozenset(m.event for s in strands for m in s.moves))
    out = {"strands": len(strands), "with_plot_point": 0, "moves": 0, "consequence_moves": 0, "turns": 0, "turns_from_opening": 0}
    for s in strands:
        opens = [m.event for m in s.moves if m.opens]
        held = [m.event for m in s.moves if m.event in cons]
        turns = strand_turns(w, s, records, tenures, log_ix)
        fed = [(t, o) for t in sorted(turns) for o in opens if o != t and o in reach.get(t, ())]
        out["moves"] += len(s.moves)
        out["consequence_moves"] += len(held)
        out["turns"] += len(turns)
        out["turns_from_opening"] += len({t for t, _ in fed})
        out["with_plot_point"] += any(c == o or (o in reach.get(c, ()) and (c == t or c in reach.get(t, ()) or t in reach.get(c, ())))
                                      for t, o in fed for c in held)
    return out


def closure_class(w, s, done=None, log_ix=None) -> str:
    """(a') CLOSURE CLASS of strand `s` from its latest terminal move, or from the death that left a side with nobody (S3d) where that is what ended it: `open` if it is not concluded at the horizon (`world_q.concluded`); `threshold` if that move's
    Event has no causing act (a MATTER or CALENDAR Event); `roll` if the act's verb declares a `contests:` prize or is a `graded_tasks` route (the roll decides);
    else `decider` (an act settles it with no draw against another). The labels borrow `ENDINGS_CLASSIFIED.yaml`'s vocabulary and read nothing from it."""
    if not (world_q.concluded(w, s) if done is None else done):
        return "open"
    log_ix = {e.id: e for e in w.log} if log_ix is None else log_ix
    wiped, m = world_q.strand_wiped_out(w, s), s.moves[-1]
    if wiped and not (m.terminal and m.index < wiped[0]):       # S3d: the death ended it, not an earlier terminal move
        last = wiped[1].id
    else:
        last = next(x.event for x in reversed(s.moves) if x.terminal)
    a = causing_act(w, log_ix[last])
    if a is None:
        return "threshold"
    row = VERB_TABLE.get(a.verb)
    return "roll" if (row is not None and row.contests) or a.verb in GRADED_TASKS else "decider"


def _kind_of(w, rung):
    return w.rungs[rung].kind if rung in w.rungs else None


def held_kind(w, pid):
    """The highest rung kind among `pid`'s live `hold` tenures: the rung a seat stands at (`Office.rung`) or the rung held directly (the walk `own_purview` makes)."""
    p = w.persons.get(pid)
    kinds = []
    for t in (p.tenures if p is not None else ()):
        if t.kind == "hold" and t.live:
            rung = w.offices[t.object].rung if t.object in w.offices else t.object
            if _kind_of(w, rung) is not None:
                kinds.append(_kind_of(w, rung))
    return max(kinds, key=world_q.rung_ordinal, default=None)


def move_rows(w, strands, log_ix=None) -> list:
    """(c) OFFICE INFLUENCE, one row per move: `act` (an act caused it), `via` (the seat the act exercised, or `None`), `seat_kind` (c)(i) the rung kind of that seat,
    `held_kind` (c)(ii) the highest rung kind among the doer's live `hold` tenures, `influence_kind` (c)(iii) the rung kind of `faction_q.influence_rung` of the seat."""
    log_ix = {e.id: e for e in w.log} if log_ix is None else log_ix
    rows = []
    reach: dict = {}
    for s in strands:
        for m in s.moves:
            a = causing_act(w, log_ix[m.event])
            via = a.via if a is not None else None
            seat = w.offices.get(via)
            rows.append({"event": m.event, "act": a is not None, "via": via,
                         "seat_kind": _kind_of(w, seat.rung) if seat is not None else None,
                         "held_kind": held_kind(w, a.actor) if a is not None else None,
                         "influence_kind": _kind_of(w, reach[via] if via in reach else reach.setdefault(via, faction_q.influence_rung(w, via))) if seat is not None else None})
    return rows


def referent_breadth(w, strands, memo, log_ix) -> tuple:
    """(d) `(seat-exercised moves, those whose subject lifts the strand's rung)`: the strand's lowest covering rung over its moves' places before the move and with it."""
    seat = lifts = 0
    for s in strands:
        for i, m in enumerate(s.moves):
            a = causing_act(w, log_ix[m.event])
            if a is None or a.via is None:
                continue
            before = world_q.lowest_covering(memo.ancestry, (x.place for x in s.moves[:i]))
            after = world_q.lowest_covering(memo.ancestry, (x.place for x in s.moves[:i + 1]))
            seat += 1
            lifts += before is not None and after != before
    return seat, lifts


def dissemination(w, strands, rows) -> dict:
    """(e) `{(c)(iii) rung kind: (act-caused moves, `claim.deposited` Events whose `causes` name one)}`; a move whose act exercised no seat is under `None`."""
    named = Counter(c for e in w.log if e.kind == SB._DEPOSIT for c in e.causes)
    out: dict = {}
    for r in rows:
        if r["act"]:
            n, d = out.get(r["influence_kind"], (0, 0))
            out[r["influence_kind"]] = (n + 1, d + named[r["event"]])
    return out


def chain_paths(w, act_of) -> tuple:
    """The consequence chains of depth `D` or more as `chronicle.consequence_chains` cuts them: `(rows, [act ids of each deepest path, first act first])`."""
    made = ARC.consequence_kinds(w, act_of)
    cut = frozenset(a.id for a in act_of.values() if a.id not in made)
    rows = SB.read(w.log, act_of, [0], cut)["executed"]
    return rows, [ARC._deepest_path(rows, end) for end in CH.chain_ends(rows, D)]


def matched_holders(holders, acts) -> dict:
    """The MATCHED-HOLDER control: for each holder of `holders`, the first (by id) person who is no holder and has the same number of acts AND the same verb mix in
    `acts` (`(person, verb)` pairs), each used once. A holder nobody matches is absent: no match is claimed."""
    mix: dict = {}
    for pid, verb in acts:
        mix.setdefault(pid, Counter())[verb] += 1
    taken: set = set()
    out = {}
    for h in sorted(holders):
        if h not in mix:
            continue
        twin = next((p for p in sorted(mix) if p not in holders and p not in taken and mix[p] == mix[h]), None)
        if twin is not None:
            taken.add(twin)
            out[h] = twin
    return out


def emergence_row(w) -> list:
    """(h) `[(person id, name)]`, sorted: the persons holding a head seat (`faction_q.HEAD_SEAT`) whose `influence_rung` is of the realm or the duchy kind (the two
    highest of `RUNG_KINDS`). A result row, read by nothing."""
    out: set = set()
    for seat in sorted({x for x in faction_q.HEAD_SEAT.values() if x in w.offices}):
        kind = _kind_of(w, faction_q.influence_rung(w, seat))
        if _top(kind):
            out |= {t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object == seat and t.subject in w.persons}
    return [(pid, w.persons[pid].name) for pid in sorted(out)]


def field_dose(w, fl, pid, memo=None, done=None, shown=None) -> dict:
    """(g) THE FIELD THE STAMP WOULD REACH for `pid` (CR-100's dose, read before it is built): `open_within` the open strands whose rung has `pid` within it
    (`s.rung` in his ancestry), `presented_within` those the stamp reads (`world_q.within_stamped`, its one owner: those `presented` shows, at most `flow_capacity` per rung below the realm,
    plus the open era's realm-rung strands, which are bounded by the era's cut alone), `stamp` the referents and parties of those, never himself, that meet `FLOW_STAKE_CLASSES`, and `realm_stamp` the part of it that realm-kind
    strands give."""
    memo = world_q._StrifeReading(w) if memo is None else memo
    done = {s.id: world_q.concluded(w, s) for s in fl.strands} if done is None else done
    if shown is None:
        slots, _ = world_q.presented(w, fl)
        shown = frozenset(sid for ids in slots.values() for sid in ids)
    anc = set(memo.ancestry(pid))
    within = [s for s in fl.strands if not done[s.id] and s.rung in anc]
    seen = [s for s in world_q.within_stamped(w, memo, fl, pid, shown) if not done[s.id]]
    stake = lambda ss: world_q._stakes_of(w, w.persons[pid], ss, lambda s: False, FLOW_STAKE_CLASSES)   # noqa: E731
    return {"open_within": len(within), "presented_within": len(seen), "stamp": stake(seen),
            "realm_stamp": stake([s for s in seen if _kind_of(w, s.rung) == world_q.REALM_KIND])}


def _share(a, b) -> float:
    return a / b if b else 0.0


def _top(kind) -> bool:
    return kind is not None and world_q.rung_ordinal(kind) >= len(RUNG_KINDS) - 1


def columns(w, fl, done, memo, seed: int) -> tuple:
    """`(lines, numbers)` for columns (a) to (h) and the three controls over one world; `numbers` is `{name: value}`, the figures `spread_lines` prints per seed."""
    log_ix = {e.id: e for e in w.log}
    strands = list(fl.strands)
    n = len(strands)
    act_of = CH._act_of(w)
    num: dict = {"strands": n}
    out = [f"  CR-97 columns (seed {seed}; {n} strands, computed from the finished log and the act store; a reading, grades nothing):"]
    real = plot_reading(w, strands)
    num.update(moves=real["moves"], turns=real["turns"], plot_share=_share(real["with_plot_point"], n),
               consequence_share=_share(real["consequence_moves"], real["moves"]), turn_reach_share=_share(real["turns_from_opening"], real["turns"]))
    out.append(f"  (a) PLOT POINTS: strands with one {real['with_plot_point']} of {n}; moves that are consequence acts {real['consequence_moves']} of {real['moves']}; "
               f"turns reachable by causes* from an opening move {real['turns_from_opening']} of {real['turns']}")
    classes = Counter(closure_class(w, s, done[s.id], log_ix) for s in strands)
    num.update({f"class_{c}": _share(classes[c], n) for c in CLOSURE_CLASSES})
    out.append("  (a') CLOSURE CLASS (latest terminal move): " + ", ".join(f"{c} {classes[c]}" for c in CLOSURE_CLASSES) + f" (of {n} strands)")
    rows_c, paths = chain_paths(w, act_of)
    moves = {m.event for s in strands for m in s.moves}
    by_act: dict = {}
    for eid, a in act_of.items():
        by_act.setdefault(a.id, set()).add(eid)
    acts_in = {c: by_act.get(c, set()) for p in paths for c in p}
    events = [set().union(*(acts_in[c] for c in p)) for p in paths]
    verbs = {a.id: a.verb for a in act_of.values()}
    shapes = SB.chains(SB.read(w.log, act_of, [0])["acts"], verbs)
    num.update(b_chains=len(paths), b_event_share=_share(sum(len(e & moves) for e in events), sum(len(e) for e in events)))
    out.append(f"  (b) CHAINS IN STRANDS (depth {D} or more, D an [ASSUMPTION], revert D = 2): {len(paths)} chains; their Events that are strand moves "
               f"{sum(len(e & moves) for e in events)} of {sum(len(e) for e in events)}; chains holding any {sum(1 for e in events if e & moves)}, all {sum(1 for e in events if e and e <= moves)}; "
               f"distinct verb chains of {D}+ acts {sum(1 for k in shapes if len(k) >= D)}")
    rows = move_rows(w, strands, log_ix)
    seated = [r for r in rows if r["act"] and r["via"] is not None]
    num.update(act_none_share=_share(sum(1 for r in rows if not r["act"]), len(rows)),
               via_none_share=_share(sum(1 for r in rows if r["act"] and r["via"] is None), len(rows)),
               c_seat_top=_share(sum(_top(r["seat_kind"]) for r in seated), len(seated)),
               c_held_top=_share(sum(_top(r["held_kind"]) for r in rows if r["act"]), sum(1 for r in rows if r["act"])),
               c_influence_top=_share(sum(_top(r["influence_kind"]) for r in seated), len(seated)))
    hist = lambda key: ", ".join(f"{k} {v}" for k, v in sorted(Counter(str(r[key]) for r in rows if r["act"]).items()))
    out.append(f"  (c) OFFICE INFLUENCE per move ({len(rows)} moves; act=None {sum(1 for r in rows if not r['act'])}, via=None {sum(1 for r in rows if r['act'] and r['via'] is None)}): "
               f"(i) seat kind [{hist('seat_kind')}]; (ii) highest held kind [{hist('held_kind')}]; (iii) influence kind [{hist('influence_kind')}]")
    seat, lifts = referent_breadth(w, strands, memo, log_ix)
    num.update(d_seat_moves=seat, d_lifts=lifts)
    out.append(f"  (d) REFERENT BREADTH: seat-exercised moves {seat}, of which lift the strand's rung {lifts}")
    spread = dissemination(w, strands, rows)
    num["e_per_event"] = _share(sum(d for _, d in spread.values()), sum(c for c, _ in spread.values()))
    out.append("  (e) DISSEMINATION (claim.deposited per act-caused move, by influence kind): "
               + (", ".join(f"{k} {d}/{c}" for k, (c, d) in sorted(spread.items(), key=lambda kv: str(kv[0]))) or "none"))
    on_chain = {rows_c[a]["actor"] for p in paths for a in p} & set(w.persons)
    num["f_present_share"] = _share(len(on_chain), len(w.persons))
    out.append(f"  (f) PRESENCE: persons doing in a chain of depth {D}+ {len(on_chain)} of {len(w.persons)}")
    slots, _ = world_q.presented(w, fl)
    shown = frozenset(sid for ids in slots.values() for sid in ids)
    doses = {pid: field_dose(w, fl, pid, memo, done, shown) for pid in sorted(w.persons)}
    stamped = sum(1 for d in doses.values() if d["stamp"])
    total, realm = sum(len(d["stamp"]) for d in doses.values()), sum(len(d["realm_stamp"]) for d in doses.values())
    cap = lambda pid: sum(world_q.flow_capacity(k) for k in {_kind_of(w, r) for r in memo.ancestry(pid)} if k in RUNG_KINDS)
    broken = sum(1 for pid, d in doses.items() if d["presented_within"] > cap(pid))
    default_open = sum(1 for s in world_q.flows_in(w).strands if not world_q.concluded(w, s) and done.get(s.id))
    num.update(g_stamp_share=_share(stamped, len(w.persons)), g_realm_share=_share(realm, total), g_bound_broken=broken, g_default_open_code_concluded=default_open)
    out.append(f"  (g) THE FIELD THE STAMP WOULD REACH (at the last lap-end): persons with a non-empty within-stamp {stamped} of {len(w.persons)}; "
               f"stamp from realm-rung strands alone {realm} of {total}; persons over the flow-capacity bound {broken} (0 expected below the realm; the open era's realm-rung strands are stamped uncapped); "
               f"strands the kind-level terminal reads open while the code-level one reads concluded {default_open}")
    em = emergence_row(w)
    num["h_emergence"] = len(em)
    out.append(f"  (h) EMERGENCE ROW: head-seat holders of realm or duchy influence {len(em)}: " + (", ".join(f"{pid} {name}" for pid, name in em) or "none"))
    shuf = plot_reading(w, strands, shuffled_causes(w.log, seed))
    deal = plot_reading(w, redealt(strands, seed))
    holders = {pid for pid, _ in em}
    twin = matched_holders(holders, [(a.actor, a.verb) for a in {x.id: x for x in act_of.values()}.values()])
    num.update(plot_share_shuffled_causes=_share(shuf["with_plot_point"], n), plot_share_shuffled_membership=_share(deal["with_plot_point"], n),
               matched_holders=len(twin), matched_present_share=_share(len({t for t in twin.values()} & on_chain), len(twin)),
               holders_present_share=_share(len({h for h in twin} & on_chain), len(twin)))
    out.append(f"  CONTROLS: plot-point strands with causes shuffled {shuf['with_plot_point']} of {n}, with moves re-dealt to strands of the same sizes {deal['with_plot_point']} of {n} "
               f"(real {real['with_plot_point']}); matched holders (same act count and verb mix) {len(twin)} of {len(holders)}: present on a chain, holders "
               f"{len({h for h in twin} & on_chain)}, matched {len(set(twin.values()) & on_chain)}")
    return out, num


def spread_lines(per_seed: dict) -> list:
    """The SPREAD print: every figure of `columns` per seed, then min, max and spread (max - min) over the seeds read; the strands per seed come first (N beside every figure)."""
    seeds = sorted(per_seed)
    out = ["  CR-97 spread over seeds " + ", ".join(map(str, seeds)) + " (strands per seed: " + ", ".join(f"{s} {per_seed[s]['strands']}" for s in seeds) + "):"]
    for name in per_seed[seeds[0]]:
        vals = [per_seed[s].get(name, 0) for s in seeds]
        out.append(f"    {name:<34} " + " ".join(f"{s}:{v:.4g}" for s, v in zip(seeds, vals)) + f"   min {min(vals):.4g} max {max(vals):.4g} spread {max(vals) - min(vals):.4g}")
    return out


def strands_block(w, seed: int, resolvable=None, earlier=None, numbers=None) -> list:
    """The shipped-realm reading of CR-76 for one world. Prints; writes nothing; a reading, never a bar (V2).

    `earlier` (B36.02), `None` by default, is the set of strand ids `concluded` at the previous season boundary: given,
    the `shape:` line also reports closed-and-stayed (`strand_shape`). `numbers` (CR-97), `None` by default, is a dict the block fills with the figures of its CR-97
    columns (`columns`), so `measure` can print them per seed with their spread."""
    rd = readers_for(w)
    fl = world_q.flows_in(w, terminal_for(w))
    log_ix = {e.id: e for e in w.log}
    codes = {m.event: move_codes(log_ix[m.event], rd) for s in fl.strands for m in s.moves}
    done = {s.id: world_q.concluded(w, s) for s in fl.strands}
    known = {pid: world_q.flows_known(w, p) for pid, p in w.persons.items()}         # B38.64: each person's own reading, once per block
    memo = world_q._StrifeReading(w)
    state = {s.id: world_q.strand_state(w, s, known, memo) for s in fl.strands}
    out = [f"STRANDS (seed {seed}): {len(fl.strands)} strands, {len(fl.eras)} era(s)"]
    by_kind = Counter((w.rungs[s.rung].kind if s.rung in w.rungs else None) for s in fl.strands)
    out.append("  per rung kind: " + ", ".join(f"{k} {n}" for k, n in sorted(by_kind.items(), key=str)))
    out.append(f"  concluded {sum(done.values())} of {len(fl.strands)}")
    sh = strand_shape(fl.strands, done, earlier, closed_by(w))
    stayed = "" if sh["stayed"] is None else f" · closed-and-stayed {sh['stayed']}"
    out.append(f"  shape: opened {sh['opened']} · escalated {sh['escalated']} · closed {sh['closed']} "
               f"(by act {sh['by_act']} · by clock {sh['by_clock']} · other {sh['other']}){stayed} (of {len(fl.strands)} strands)")
    for era in fl.eras:
        inside = set(era.strands)
        cats = sorted({opened_on(s) for s in fl.strands if s.id in inside})
        out.append(f"  era {era.id}: {len(era.moves)} moves, {len(era.strands)} strands, "
                   f"{'concluded' if era.concluded else 'OPEN'}; rule={era.rule[0]} holder={era.rule[1]} "
                   f"conditions={','.join(era.conditions) or 'none'} opened_by={turn_of(era.opened_by, log_ix, rd)} "
                   f"closed_by={turn_of(era.closed_by, log_ix, rd)}; opening kinds beneath: {', '.join(cats) or 'none'}")
    out.append("  conditions n/a (no reader or no emitting row): " + (", ".join(world_q.era_condition_na()) or "none"))
    for s in fl.strands:
        kind = w.rungs[s.rung].kind if s.rung in w.rungs else None
        seq = "-".join("/".join(codes[m.event]) or "?" for m in s.moves)
        out.append(f"    {s.id[:12]:<12} {str(kind):<10} {s.rung or '-':<20} moves {len(s.moves):>3} "
                   f"opening {opened_on(s):<18} {'concluded' if done[s.id] else 'open':<9} "
                   f"state={state[s.id]:<9} subject={len(s.subject)} "
                   f"incompatible-span {world_q.incompatible_span(w, s)}  {seq[:60]}")
    arms = Counter(r[0] for s in fl.strands for r in world_q.open_referents(w, s.parties, s.referents, frozenset(m.event for m in s.moves)))
    out.append("  open referents over the strands, by arm (an arm at 0 is vacuous in this world): "
               + ", ".join(f"{k} {arms[k]}" for k in (DETAIN_KIND, BAN_KIND, "at_war", "docketed")))
    slots, grouped = world_q.presented(w, fl)
    out.append(f"  presented: {sum(len(v) for v in slots.values())} in {len(slots)} rung(s); grouped {len(grouped)}")
    seqs = [[codes[m.event] for m in s.moves] for s in fl.strands]
    prof = pair_profile(seqs)
    out.append("  adjacent code pairs in strands, observed against the shuffled-order control (top 10):")
    for p, n, c in prof[:10]:
        out.append(f"    {p[0]}->{p[1]}  observed {n:>3}  control {c:6.2f}")
    if not prof:
        out.append("    none (no strand holds two adjacent moves with one code each)")
    out.extend(link_lines(seqs))
    routes = opening_routes(MOVES, resolvable)
    bare = routeless_pairs(routes)
    out.append(f"  route check: {len(bare)} of {len(routes)} (opening kind, terminal code) "
               f"pairs have no act route")
    for k, c in bare:
        out.append(f"    NO ROUTE  {k:<20} -> {c}")
    taken = Counter(a.verb for a, made, refused in attempts(w, w.tick) if made and not refused)
    ends = {c: t for (_k, c), (_o, t) in routes.items()}
    for c in sorted(ends):
        if ends[c]:
            n = {v: taken[v] for v in ends[c]}
            out.append(f"    route taken  {c:<3} " + " · ".join(f"{v} {k}" for v, k in n.items())
                       + ("  ROUTE, NEVER TAKEN" if not any(n.values()) else ""))
    more, figures = columns(w, fl, done, memo, seed)
    if numbers is not None:
        numbers.update(figures)
    return out + more


def _shares(hist: dict) -> dict:
    """One histogram's code -> share of its terminal moves; an empty histogram has no shares."""
    n = sum(hist.values())
    return {c: v / n for c, v in hist.items() if v} if n else {}


def strife_guard(off: dict, on: dict) -> tuple:
    """THE STRIFE GUARD as a function over two arms (strife-flows `00_MASTER` section 6, v11 head section 7): `off` and `on`
    each map a seed to that seed's terminal-code histogram (code -> count of strand endings). Returns `(verdict, codes_off)`:
    `codes_off` is the count of distinct codes the off arm reached; `verdict` is
      FAIL   a code reached off is not reached on (a route closed), OR some code's POOLED share on is above its pooled share
             off by more than the off arm's seed-to-seed spread of that code's share (max minus min over the off seeds that reached a
             terminal, so an empty seed does not widen it), so a concentration is seen where reachability alone is blind;
      BLIND  fewer than two codes reached off and no route closed (a guard that saw one code, or none, cannot judge a concentration: it replaces PASS, never the closed-route FAIL);
      PASS   neither clause fires, with a non-blind off arm.
    The spread comes from the off arm, no number is set here. A reading, never a bar on the realm: only the arms handed in are judged."""
    off_p, on_p = Counter(), Counter()
    for pool, arm in ((off_p, off), (on_p, on)):
        for h in arm.values():
            pool.update(h)
    codes_off = sum(1 for v in off_p.values() if v)
    if not codes_off:
        return "BLIND", 0
    if any(v and not on_p.get(c) for c, v in off_p.items()):
        return "FAIL", codes_off
    if codes_off < 2:
        return "BLIND", codes_off     # a closed route is seen with one code; a concentration is not (its spread is trivially 0)
    per_seed = [sh for sh in (_shares(h) for h in off.values()) if sh]    # a seed that reached no terminal has no share, so it does not widen the spread
    off_sh, on_sh = _shares(off_p), _shares(on_p)
    for c, share_on in on_sh.items():
        vals = [sh.get(c, 0.0) for sh in per_seed]
        if share_on - off_sh.get(c, 0.0) > max(vals) - min(vals):
            return "FAIL", codes_off
    return "PASS", codes_off


def count_event(e, rd: Readers, seen: Counter, act: Counter, residue: Counter, signatures=SIGNATURES) -> None:
    """Count one Event once: `seen` by kind; `act` by each signature it matches; and, when its kind is named by
    some signature but it matched none, `residue` by `(kind, cause_verb, side)`. The signatures for one kind are
    mutually exclusive, so an Event lands in `act` or `residue`, never both (a test holds that)."""
    seen[e.kind] += 1
    hits = classify(e, rd, signatures)
    for hit in hits:
        act[hit] += 1
    if not hits and any(g["kind"] == e.kind for g in signatures):
        residue[(e.kind, rd.cause_verb(e), rd.attacker_side(e))] += 1


def measure(seasons: int, seeds: tuple, strands: bool = False) -> dict:
    """Run each seed through the owner (`populated.run`), classify its log, and pool the counts. `strands` adds the
    CR-76 reading per seed (`strands_block`); off, nothing about the report changes."""
    seen, act, residue = Counter(), Counter(), Counter()
    block: list = []
    figures: dict = {}
    for s in seeds:
        w = build_realm(s)
        life: list = []
        populated.run(seasons, s, w=w, on_season=lambda w_: life.append(SB.strand_life(w_)))
        rd = readers_for(w)
        for e in w.log:
            count_event(e, rd, seen, act, residue)
        act[("SH", None)] += len(natural_shocks(w))       # B21s.01: the one reading no Event carries
        act[("XP", None)] += sum(r["revived_lapsed"] for r in SB.life_summary(life))    # B51.05: XP, trouble persists -- a strand lapsed at a season's end that moves again by the next (a reading over the log)
        if strands:
            figures[s] = {}
            block += strands_block(w, s, numbers=figures[s])
    if strands and figures:
        block += spread_lines(figures)
    sig_codes = {g["code"] for g in SIGNATURES}
    rows = []
    for r in MOVES:
        st, n = grade(r, seen, act, r["code"] in sig_codes or "reading" in r)
        rows.append((r, st, n, route(r)))
    m = {"seasons": seasons, "seeds": tuple(seeds), "seen": seen, "act": act, "residue": residue, "rows": rows}
    if strands:
        m["strands"] = block
    return m


_VIA_WORD = {"ecclesiastical": "church"}      # a template's plain word, for the label only


def _via_label(kind: str) -> str:
    """B21s.02 (CR-74 side effect): a residue Event whose kind carries a `via` signature (CH on `arrest.made`) is one NOT through such a seat, and says so
    beside the codes that still count it by kind alone, so it is not read as an unexplained mover. Empty for any other kind."""
    vias = sorted({g["via"] for g in SIGNATURES if g["kind"] == kind and "via" in g})
    if not vias:
        return ""
    kind_only = sorted(r["code"] for r in MOVES if kind in r["kinds"] and r["code"] not in {g["code"] for g in SIGNATURES})
    seats = " or ".join(_VIA_WORD.get(v, v) for v in vias)
    return f"  <- {kind.partition('.')[0]}, not through a {seats} seat ({', '.join(kind_only)} kind-only)"


def report(m: dict) -> str:
    out = [f"strife moves: {len(m['rows'])} codes, {m['seasons']} seasons, seeds {list(m['seeds'])}", ""]
    tally = Counter(st for _, st, _, _ in m["rows"])
    out.append("  ".join(f"{k} {tally[k]}" for k in ("OBSERVED", "UNOBSERVED", "KIND-ONLY", "DARK", "GAP")))
    out.append("")
    out.append(f"{'code':<4} {'move':<24} {'status':<11} {'n':>6}  {'A':>4} {'R':>4}  {'ends':>4}  route")
    for r, st, n, rt in m["rows"]:
        a = m["act"].get((r["code"], "A"), 0)
        rr = m["act"].get((r["code"], "R"), 0)
        rtxt = ", ".join(v for v, _ in rt) if rt else "NONE"
        ends = r.get("ends", 0) if r.get("terminal", True) else 0
        out.append(f"{r['code']:<4} {r['name']:<24} {st:<11} {n:>6}  {a:>4} {rr:>4}  {ends:>4}  {rtxt}")
    out.append("")
    out.append("No verb route (a condition of possibility is missing):")
    for r, st, n, rt in m["rows"]:
        if not rt:
            why = r.get("gap") or r.get("reading") or r.get("dark") or "kinds come from matter or the gate, not a verb"
            out.append(f"  {r['code']:<3} {r['name']:<22} {why}")
    rows = [r for r, _, _, _ in m["rows"]]
    term, bare = terminal_codes(rows), routeless_terminals(rows)
    out.append("")
    out.append(f"Terminal codes with no static route ({len(bare)} of {len(term)}): " + (", ".join(bare) or "none"))
    out.append("")
    out.append("Residue: Events of a kind some signature names that matched NO signature, by (kind, cause verb, side):")
    res = m.get("residue", Counter())
    for (kind, verb, side), n in sorted(res.items(), key=lambda kv: (-kv[1], str(kv[0]))):
        out.append(f"  {n:>5}  {kind:<16} cause={verb}  side={side}" + _via_label(kind))
    if not res:
        out.append("  none")
    if "strands" in m:
        out.append("")
        out.extend(m["strands"])
    return "\n".join(out)


def main(argv=None) -> int:
    a = list(sys.argv[1:] if argv is None else argv)
    strands = "--strands" in a
    a = [x for x in a if x != "--strands"]
    if len(a) < 2:
        print("usage: python -m engine.season.harness.strife <seasons> <seed> [seed ...] [--strands]")
        return 2
    seasons, seeds = int(a[0]), tuple(int(x) for x in a[1:])
    print(report(measure(seasons, seeds, strands)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
