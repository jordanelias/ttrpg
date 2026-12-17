"""The run's record: `results.json` and `TRACE.txt`, the SOLE emitter of `runs/` (W15, guardrail G7).

`trace_log.py` is the channel; `run_cases.main()` fills it and returns the report. This writes the report as
`results.json` (which `harness/delta.py` reads out of git) and the trace as `TRACE.txt`. The eight markdown files (the decision register, the step sequence, the two per-case logs, the probe ledger, the two
unmapped registers and the assumptions table) were deleted at R05.del S-R05.03 (nothing read them; the assumption and
unmapped-row sources they printed were deleted with them).
"""

from __future__ import annotations

import json

from ..data import files
from ..trace_log import TRACE

RUNS = files.RUNS_DIR


if __name__ == "__main__":
    from . import run_cases as R
    with TRACE.recording():         # the rows below are read here, and `R.main()` fills them
        rep = R.main()
        (RUNS).mkdir(exist_ok=True)
        (RUNS / "results.json").write_text(json.dumps(rep, indent=1, default=str))
        (RUNS / "TRACE.txt").write_text(TRACE.dump_text())
