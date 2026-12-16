"""The gap taxonomy. Importers name this module directly (`from ..gaps import Forbidden`).

`InstrumentDefect` is deliberately NOT a subclass of `ShapeGap` -- see its own docstring.
Every `ShapeGap.__init__` writes a `TRACE.gap` row.
"""

from __future__ import annotations

import contextlib
from dataclasses import dataclass

from .trace_log import TRACE


class InstrumentDefect(Exception):
    """THE INSTRUMENT WAS CALLED WRONG. Deliberately NOT a `ShapeGap`.

    ⚠ THIS EXISTS BECAUSE `run_cases` CATCHES EVERY `ShapeGap` AND FILES IT AS A GAP. A probe
    that wrote `w.tenures += [...]` against the read-only Tenure view was refused, and a refusal
    that is a `ShapeGap` is filed as a hole in the design: A BUG IN THE PROBE, reported as a gap.

    That is the worst failure this instrument can have. Its entire output is the claim *"here is
    what #353 does not specify"*, and a call-site bug that lands in that column corrupts the
    measurement in the direction that flatters it -- more holes found. `CLAUDE.md` §0.1 point 4:
    a number without a control is not a measurement, in EITHER direction.

    So: a refusal that means *"the design forbids this"* is a `Forbidden` and is a finding. A
    refusal that means *"you called me wrong"* is this, and is an INSTRUMENT-ERROR -- a bucket
    `run_cases` already had. The separation is by CLASS, so no probe can absorb one as the other,
    and its falsifier, `test_w5_no_gap_is_an_instrument_defect`, is retired."""


class ShapeGap(Exception):
    kind = "GAP"

    def __init__(self, what: str, where: str, needs: str = "", law: str = ""):
        self.what, self.where, self.needs, self.law = what, where, needs, law
        # A refusal a probe DELIBERATELY provokes to verify it fires is not a gap in the
        # case-blocking sense. `expect_refusal()` marks the window so a passing probe does not
        # deposit a blocking gap row.
        TRACE.gap(self.kind, what, where, needs, law)
        super().__init__(f"[{self.kind}] {what}  @{where}" + (f"  needs: {needs}" if needs else ""))


class Unspecified(ShapeGap):
    """ARCHITECTURE.md NAMES this and does not specify it. Part IX S61-S62 is its own list.
    This is also the kind for EVERY unmarked cell -- matrix or Partition -- because
    S30/S30.1 are one doctrinal condition and splitting them across two counters made the kind
    histogram a measurement of the transcription rather than of the design."""
    kind = "UNSPECIFIED"


class Forbidden(ShapeGap):
    """A law forbids what the case requires."""
    kind = "FORBIDDEN"


class NoProducer(ShapeGap):
    """Something the case needs -- a state change, or an INPUT -- that no step of the loop
    produces. The question `q` is an input, not a state change."""
    kind = "NO-PRODUCER"


class Collision(ShapeGap):
    """Two in-chain documents specify incompatible things. Part IX S62 is its own list."""
    kind = "COLLISION"


class Unowned(ShapeGap):
    """A value the case must change that the ownership table (S22) assigns to nobody. S22.3
    names four itself. Distinct from UNSPECIFIED: a specified mechanism with no writer."""
    kind = "UNOWNED"


class Ungraded(ShapeGap):
    """S42.2's polarity rule: zero evidence maps to the verdict AGAINST the thing measured. A
    row with no grade FAILS the export; it does not default to `assumption`. This fires
    on an unregistered harness fixture, which is the same polarity applied to a number."""
    kind = "UNGRADED"


# GO-10 (B41.03): A REFUSAL IS A TYPED VALUE; A DEFECT STAYS A RAISE. The oracle keeps raising (`World.write`'s `NoOpReceipt` and
# `NotYours`, a constructor's `Unspecified`): where the fold turns one of those into a game outcome -- the row's refusal Event -- the
# call is run through `refusal_of`, which hands back a `Refusal` `{code, needs, law}` in place of the raise, and the caller emits the
# Event from it. A raise no catch names propagates untouched: it is a DEFECT, tagged by the `where` every `ShapeGap` carries, and it
# ends the run where it is found. `code` is a member of `REFUSAL_CODES`, the codes the converted sites carry:
#   `wrote nothing` -- the write gate found no named subject moved (`NoOpReceipt`, F9): `loop/resolve.py::_fold`, and the site-sum
#                      write in `SeasonDriver.resolve` that refuses every act staged on the site;
#   `not yours`     -- the write gate refused a Tenure change as not the actor's (`NotYours`, F3): the same two writes;
#   `no band floors`-- `WorldReader.read`'s `floor` stem for a site kind with no registered band floors (`Unspecified` at `S12.1`):
#                      `_fold`'s typed precondition, which reads it as UNKNOWN and refuses;
#   `office refused`-- the office's constructor refused an `establish` (`Unowned`, `Unspecified`, `Forbidden`):
#                      `loop/predicates.py::_req_establish`'s `office resolves` clause.
REFUSAL_CODES = frozenset({"wrote nothing", "not yours", "no band floors", "office refused"})


@dataclass(frozen=True)
class Refusal:
    """An act the engine declines, as a value: `code` (a `REFUSAL_CODES` member), and the `needs` and `law` of the raise it replaced.
    An off-roster code is an `InstrumentDefect`: the call site named a code no reader of the roster knows."""
    code: str
    needs: str = ""
    law: str = ""

    def __post_init__(self):
        if self.code not in REFUSAL_CODES:
            raise InstrumentDefect(f"refusal code {self.code!r} is not in REFUSAL_CODES ({sorted(REFUSAL_CODES)})")


def refusal_of(call, *catches):
    """`call()`, or a `Refusal` in place of the raise one of `catches` names. A catch is `(gap class, code)` or `(gap class, code,
    where)`, the last matching only a raise carrying that `where` tag; the catches are asked in order and the first match answers. Any
    other raise propagates. Every code is checked against the roster before the call, so a misnamed catch fails whether or not it fires."""
    for catch in catches:
        Refusal(catch[1])
    try:
        return call()
    except ShapeGap as gap:
        for cls, code, *where in catches:
            if isinstance(gap, cls) and (not where or gap.where == where[0]):
                return Refusal(code, gap.needs, gap.law)
        raise


@contextlib.contextmanager
def expect_refusal():
    """Mark a window in which a refusal is EXPECTED -- the probe is verifying the law fires.
    Gap rows raised inside are tagged `expected` and excluded from blocking counts."""
    TRACE.expecting += 1
    try:
        yield
    finally:
        TRACE.expecting -= 1
