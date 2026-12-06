#!/usr/bin/env bash
# run_all.sh -- rebuild every trace table from the repo's working tree.
#   bash run_all.sh            build once (uses the existing run_probe.json)
#   bash run_all.sh --probe    also re-run the realm probe (~4 min) first
#   bash run_all.sh --twice    build, copy every table to rerun/, build again, diff the two (determinism check)
# Run from anywhere; it cds to the repo root (TTRPG_REPO, default /home/user/ttrpg).
set -euo pipefail
T="$(cd "$(dirname "$0")" && pwd)"
REPO="${TTRPG_REPO:-/home/user/ttrpg}"
cd "$REPO"
OUTS="rosters.json callgraph.json kinds.tsv kinds.json kind_refs.tsv claim_sites.tsv unrostered_kinds.tsv fields.tsv fields.json field_sites.tsv matrix_xcheck.tsv folds.tsv folds.json edges.tsv edges.json summary.md"

build() {
  python "$T/rosters_dump.py"
  python "$T/graph.py"
  python "$T/build_kinds.py"
  python "$T/build_fields.py"
  python "$T/build_folds.py"
  python "$T/build_edges.py"
  python "$T/build_summary.py"
}

if [[ "${1:-}" == "--probe" ]]; then
  python "$T/run_probe.py" --seeds 0,1 --seasons 2 --out "$T/run_probe.json"
fi
build
if [[ "${1:-}" == "--twice" ]]; then
  mkdir -p "$T/rerun"
  for f in $OUTS; do cp "$T/$f" "$T/rerun/$f"; done
  build
  rc=0
  for f in $OUTS; do
    if ! cmp -s "$T/$f" "$T/rerun/$f"; then echo "DIFF: $f"; rc=1; fi
  done
  [[ $rc == 0 ]] && echo "DETERMINISM: all $(echo $OUTS | wc -w) outputs byte-identical across two builds"
  exit $rc
fi
