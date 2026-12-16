#!/usr/bin/env python3
"""
ci_register_size_check.py
Runs in CI (GitHub Actions) against the checked-out repo.
Fails if any governed file exceeds its token threshold.
This is the external enforcement gate — runs outside Claude, cannot be bypassed.
"""
import os, sys

ATOMIZATION_RULES = "references/atomization_rules.yaml"


def yaml_max_tokens(match_path, rules_file=ATOMIZATION_RULES):
    """Read the `max_tokens` for a `- match: "<match_path>"` block from the
    atomization-rules policy file, without a YAML dependency (consistent with the
    no-PyYAML-in-validators convention, cf. ci_vetting_check.py). Returns int or
    None if the file or entry is absent. This keeps a single source of truth for
    thresholds that are also declared in the policy file."""
    if not os.path.exists(rules_file):
        return None
    target = f'match: "{match_path}"'
    in_block = False
    with open(rules_file, encoding='utf-8', errors='replace') as f:
        for line in f:
            stripped = line.strip()
            if stripped.startswith('- match:'):
                in_block = target in stripped
                continue
            if in_block and stripped.startswith('max_tokens:'):
                try:
                    return int(stripped.split(':', 1)[1].split('#', 1)[0].strip())
                except ValueError:
                    return None
    return None


# Single-sourced from references/atomization_rules.yaml; falls back to the
# inline default only if the policy entry is missing.
COVERAGE_MATRIX_LIMIT = yaml_max_tokens("tests/coverage_matrix.md") or 10_000
# Same single-sourcing for the patch register. The old hardcoded 20_000 had drifted
# above the policy file's 15_000 — two gates, one file, two limits. Read the cap from
# the policy so they cannot diverge again. (Live register is ~5k tokens, well under both.)
PATCH_REGISTER_LIMIT = yaml_max_tokens("registers/patch_register_active.yaml") or 15_000
# Third instance of the SAME defect this file already fixed twice above (ED-IN-0097, W4):
# module_contracts.yaml's cap was hardcoded 18_000 here while the policy file declared its own
# — two gates, one file, two limits. The W4 OI-54 join raised the policy cap to 24_000 and this
# hardcoded copy kept failing, which is exactly how the drift announces itself. Single-sourced.
MODULE_CONTRACTS_LIMIT = yaml_max_tokens("references/module_contracts.yaml") or 18_000

# Primitives (repo root, lane roster, token estimate, ids, Status reader) are
# owned by tools/ci_common.py — plan G7, ED-IN-0159 §8.3. See its module docstring;
# the two lines below are the bootstrap, anchored on THIS file's directory.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ci_common  # noqa: E402

THRESHOLDS = {
    # ── Active registers (strict limits — must chunk before exceeding) ──────
    # session_log_current.md / session_logs/index.md entries removed 2026-07-01 (ED-1084):
    # the retired session-log machinery moved to deprecated/session_machinery/ and is frozen.
    # editorial store + file index moved to JSONL/SQL (2026-05-28 cutover);
    # editorial_ledger.jsonl is checked soft below; valoria_index.sql is generated.
    # Interim: bumped 5_000 -> 12_000 to match the sanctioned interim cap in
    # g.TOKEN_THRESHOLDS (633f5e57; canonical_sources rode 9k->12k pending the
    # freshness SHA-split, roadmap K-2 / workplan LB-6). Returns to 5_000 when
    # the 115 canonical_sha fields move to references/canonical_freshness.yaml.
    "references/canonical_sources.yaml":      14_000,   # raised 2026-09-09 ED-IN-0179; see references/atomization_rules.yaml note
    # Single-sourced from references/atomization_rules.yaml (PATCH_REGISTER_LIMIT) so the
    # validator and the policy file can't drift (was hardcoded 20_000 vs policy 15_000).
    "registers/patch_register_active.yaml":   PATCH_REGISTER_LIMIT,
    # Single-sourced from references/atomization_rules.yaml (COVERAGE_MATRIX_LIMIT).
    # coverage_matrix grows naturally as test coverage expands; adjust the cap in
    # the policy file (one place) and this validator follows. Drift between the two
    # is caught by tests/valoria/test_coverage_matrix_threshold.py.
    "tests/coverage_matrix.md":   COVERAGE_MATRIX_LIMIT,
    # The relief valve for the line above, RESTORED 2026-08-23 (Jordan: "just solve token room
    # stuff"). It existed until cadf9c7 deleted it in the evacuation, while coverage_matrix.md's
    # header went on pointing here — so the live file drifted to 94% of a BLOCKING cap with its
    # documented relief valve absent, on a file ci_co_file_checker rule 3 REQUIRES every
    # simulation-output commit to append to. Archiving 26 settled sections took it 94% -> 48%.
    # Cap is a plain literal, not single-sourced from atomization_rules.yaml, matching the other
    # _archive entries below; only the LIVE caps are in SINGLE_SOURCED
    # (tests/valoria/test_coverage_matrix_threshold.py).
    "tests/coverage_matrix_archive.md": 60_000,
    # "arcs/registers/arc_register.md" RETIRED 2026-08-12 (plan step G2, §1.6):
    # arcs/ was EVACUATED 2026-08-05 (ED-IN-0145); CLAUDE.md §3 says do not recreate.
    "references/propagation_map.md":         15_000,
    # 8,000 -> 18,000 at workplan v16 B41.11: the display words for every verb and Event kind
    # (315 one-line entries, about 7,500 tokens) live in the index by the item's own rule.
    "references/names_index.yaml":           18_000,  # unified names index (the one place a name lives)
    # ── Previously-uncapped large registers (added 2026-07-20, ED-IN-0077 data-mgmt review) ──
    # Growth caps with headroom over current size.
    "references/id_reservations.yaml":       15_000,  # the ID-allocation source of truth
    # Single-sourced from references/atomization_rules.yaml (MODULE_CONTRACTS_LIMIT) — see above.
    "references/module_contracts.yaml":      MODULE_CONTRACTS_LIMIT,  # the 27-module I/O spine
    "references/definitions/definitions.yaml": 8_000,  # generated unified definitions store (ED-IN-0077)
    # ── Archives (soft limits — warn when approaching split threshold) ──────
    # These are large by design; alert when year-split is needed
    "registers/patch_register_archive.yaml":     100_000,
    "registers/editorial_ledger.jsonl":         150_000,  # live append-only editorial store (post-2026-05-28 cutover); large by design
    # Overflow chunk for registers/editorial_ledger.jsonl (2026-07-02, first split — settled
    # resolved/struck/superseded/applied entries ED-001..ED-330; 2026-07-07 second split,
    # user-approved during the Key & Echo armature ratification pass — the active ledger had
    # drifted to 152,202 tokens against the 150,000 cap, so the next batch of terminal-status
    # flat entries, ED-331..ED-759, moved here to restore headroom). Mirrors the
    # patch_register_active/archive co-location convention. Recognized by
    # tools/validate_ed_citations.py ARCHIVE_JSONL_PATHS so archived-ED citations still
    # resolve. Soft limit matches the active ledger's own cap.
    "registers/editorial_ledger_archive.jsonl": 150_000,
    # Per-lane active ledgers (2026-07-08 atomization pass): ED-<LANE>-NNNN entries split
    # out of registers/editorial_ledger.jsonl by lane, mirroring registers/handoffs/HANDOFF_<LANE>.md.
    # Generous headroom — each lane starts small (largest today, IN, is ~34 entries) but
    # this is a live append-only store like its parent, not a fixed-size snapshot.
    # RAISED 50_000 -> 120_000, RULED 2026-08-21 by Jordan: "merely fiat made trying to get work
    # done, not anything essential." The cap had become the thing it was supposed to prevent — a
    # blocking gate whose only observable effect was stopping lanes from recording work.
    #
    # WHAT THE MEASUREMENT ACTUALLY SHOWED, because the reported blocker was stale. ED-IN-0185 Q5
    # recorded "~108 tokens of headroom" and it was carried forward for six days as "no lane can
    # file". Measured 2026-08-21 the file was at 45,998 / 50,000 — 4,002 tokens, roughly four rows.
    # Real, tight, and not the emergency the citation described: the 2026-08-19 archive split had
    # already relieved it and nothing re-measured. A number that is re-cited rather than re-taken
    # rots, which is the same defect class as the duplicated date CLAUDE.md §1 records.
    #
    # WHY A RAISE AND NOT MORE ARCHIVING. Archiving was the designed relief valve and it has run
    # out of room: editorial_ledger_in_archive.jsonl is itself at 135,224 / 150,000 (90%), so
    # archiving moves the wall rather than removing it. These files are APPEND-ONLY STORES READ BY
    # TOOLS — validate_ed_citations globs them, obs_core parsed them — not documents a session
    # reads cover to cover, so the token cap is protecting nobody from a context cost that is not
    # paid. 120_000 sits below the flat ledger's own 150_000 and gives every lane ~80 rows.
    "registers/editorial_ledger_mb.jsonl": 120_000,
    "registers/editorial_ledger_pc.jsonl": 120_000,
    "registers/editorial_ledger_fi.jsonl": 120_000,
    "registers/editorial_ledger_sc.jsonl": 120_000,
    "registers/editorial_ledger_fa.jsonl": 120_000,
    "registers/editorial_ledger_wr.jsonl": 120_000,
    "registers/editorial_ledger_in.jsonl": 120_000,
    "registers/editorial_ledger_go.jsonl": 120_000,
    "registers/editorial_ledger_se.jsonl": 120_000,
    # Per-lane ARCHIVE overflow (ED-IN-0075, IN was the first lane to reach its 50k cap):
    # resolved/superseded entries move here from the live lane ledger; still loaded into the
    # ED universe by tools/validate_ed_citations.py (globs editorial_ledger_*_archive.jsonl),
    # so archived-ED citations keep resolving. Large cap like the flat editorial archive.
    "registers/editorial_ledger_in_archive.jsonl": 250_000,  # RAISED 150_000 -> 250_000 with its live twin (Jordan, 2026-08-21). At 135,224 / 150,000 the ARCHIVE was itself at 90%, so archiving relieved nothing — the relief valve had no room. See the live-ledger note above.
    # [ED-MB-0051, 2026-07-29] MB lane archive — same 150k overflow ceiling as the IN sibling.
    "registers/editorial_ledger_mb_archive.jsonl": 250_000,
    # PC was the THIRD lane to reach its 50k cap (ED-PC-0050, 2026-07-29), during the E0-E3
    # combat-correctness arc. Same convention as the IN archive above: settled entries move here
    # by ED-IN-0245's TWO criteria and no others — pre-current-month OR terminal status — which is
    # what the print_advice() text below already says. ⚠ This comment USED to add a third criterion
    # ("needs_jordan not True ... still awaiting Jordan stays"), which the ruling does not contain,
    # and a 2026-09-22 pass read it as authority and held terminal ids back on the strength of it.
    # needs_jordan is NOT a criterion, because archiving does not bury the question: HANDOFF.md's
    # census greps registers/editorial_ledger*.jsonl, a glob that matches the _archive siblings.
    # Re-measure rather than quoting a count from this comment — the census command is in
    # HANDOFF.md §1 and the figures it returns move with every commit (the re-cited-number defect
    # this file warns about 25 lines above). Anything non-terminal and dated this month stays.
    # NOTE the MB sibling above landed independently on main the same day — three lanes crossed
    # the 50k cap within a week, so this is now a recurring pattern rather than a one-off. Adding
    # the cap by hand each time is the manual step; a per-lane default would retire it.
    "registers/editorial_ledger_pc_archive.jsonl": 250_000,
    # The remaining six lanes got their archive sibling in the 2026-09-22 ED-IN-0245 sweep (both
    # criteria applied at once: pre-current-month OR terminal status, whole ids only), which is the
    # first pass to archive out of a lane that had never overflowed. Same 250_000 convention and the
    # same validate_ed_citations.py glob (editorial_ledger_*_archive.jsonl) as the three above, so
    # nothing about citation resolution changes when a lane's first archive appears.
    "registers/editorial_ledger_fa_archive.jsonl": 250_000,  # created by the 2026-09-22 ED-IN-0245 archive pass
    "registers/editorial_ledger_fi_archive.jsonl": 250_000,  # created by the 2026-09-22 ED-IN-0245 archive pass
    "registers/editorial_ledger_go_archive.jsonl": 250_000,  # created by the 2026-09-22 ED-IN-0245 archive pass
    "registers/editorial_ledger_sc_archive.jsonl": 250_000,  # created by the 2026-09-22 ED-IN-0245 archive pass
    "registers/editorial_ledger_se_archive.jsonl": 250_000,  # created by the 2026-09-22 ED-IN-0245 archive pass
    "registers/editorial_ledger_wr_archive.jsonl": 250_000,  # created by the 2026-09-22 ED-IN-0245 archive pass
    # Audit/simulation-run verdict registry (added with the GitHub Pages dashboard,
    # 2026-07-11): one JSONL line per completed audit/simulation-balance run, appended
    # by 8 skills (valoria-canon-guard, -mechanic-audit, -resolution-diagnostic,
    # -module-adjudicator, -vector-audit, -editorial-register, -combat-simulator,
    # -simulator). Same append-only shape as the editorial ledger; generous headroom
    # since audit cadence is far lower than editorial-decision cadence.
    "references/audit_registry.jsonl": 50_000,
    # "deprecated/archives/session/session_log_archive_part_7.md" RETIRED 2026-08-12
    # (plan step G2, §1.6): evacuated 2026-08-05 with the rest of deprecated/archives/
    # except the editorial-ledger archives the ED citation gate reads.
    # "registers/patch_register_index.md" RETIRED 2026-08-23 (S6/6f, ED-IN-0194): a generated
    # index last built 2026-05-10 by index_gen.py, which itself went to the fork in 6a. A cap on a
    # file that no generator maintains measures nothing.
}

# ── Early warning (ED-MB-0063 residual, 2026-08-01) ───────────────────────────
# THE PATTERN THIS EXISTS FOR. Registers approach their caps SILENTLY: output was
# binary OK/FAIL, so a file at 99% of its cap printed the same "OK" as one at 10%.
# The first signal was therefore a BLOCKING failure on whichever PR happened to add
# the next entry — structurally, someone other than whoever grew the file.
#
# Measured 2026-08-01, all three found in one session and all three already over 95%:
#   registers/editorial_ledger_mb.jsonl   49,260 / 50,000   98.5%   (740 tokens left)
#   registers/editorial_ledger_in.jsonl   47,602 / 50,000   95.2%
#   tests/coverage_matrix.md              14,655 / 15,000   97.7%
#
# WARN is REPORT-ONLY and must stay that way. A blocking warn is just a lower cap,
# which re-creates the same cliff a few thousand tokens earlier; the point is to move
# the cost onto the session doing the growing, not to add a second wall.
WARN_FRACTION = 0.85


def main():
    violations = []
    warnings = []
    checked = 0

    for path, threshold in sorted(THRESHOLDS.items()):
        if not os.path.exists(path):
            print(f"SKIP {path}: not present in repo")
            continue
        try:
            with open(path, encoding='utf-8', errors='strict') as f:
                content = f.read()
        except UnicodeDecodeError as e:
            print(f'FAIL {path}: encoding error — {e}')
            violations.append((path, -1, threshold))
            checked += 1
            continue
        tokens = ci_common.tokens(content)
        checked += 1
        if tokens > threshold:
            violations.append((path, tokens, threshold))
            print(f"FAIL {path}: {tokens:,} tokens (limit {threshold:,})")
        elif tokens >= threshold * WARN_FRACTION:
            warnings.append((path, tokens, threshold))
            print(f"WARN {path}: {tokens:,} / {threshold:,} tokens "
                  f"({tokens / threshold:.0%} of cap — archive settled entries soon)")
        else:
            print(f"OK   {path}: {tokens:,} / {threshold:,} tokens")

    print(f"\nChecked {checked} files.")
    if warnings:
        print(f"\n[APPROACHING CAP: {len(warnings)} file(s) at or above "
              f"{WARN_FRACTION:.0%}] — report-only, this does not fail the gate.")
        for path, tokens, limit in warnings:
            print(f"  {path}: {tokens:,} / {limit:,} ({limit - tokens:,} tokens of headroom)")
        print("    Action: archive WHOLE settled ids — never individual rows. The ledgers")
        print("    are append-only, so an id's effective status is its LAST row; moving only")
        print("    the resolved row silently reverts it (ED-IN-0112 incident, pinned by")
        print("    tests/valoria/test_ledger_hygiene.py).")
        print("    ⚠ TWO CRITERIA, RULED by Jordan 2026-09-17 (ED-IN-0245), and the second is")
        print("    the one that keeps being missed:")
        print("      1. ANYTHING DATED BEFORE THE CURRENT MONTH leaves the live ledger.")
        print("      2. ANYTHING CARRYING A TERMINAL STATUS leaves it — EVEN IF ITS BODY")
        print("         IMPLIES IT IS STILL CURRENT. The status field decides, not the prose.")
        print("    The live lane ledger is an INDEX OF OPEN WORK, not a history. Deep archive")
        print("    is registers/archive/ as dated .yaml fragments — UNCAPPED (atomization_rules")
        print("    on_exceed: skip) and globbed by validate_ed_citations.py, so every archived")
        print("    id still resolves. Archiving into the _archive.jsonl sibling only defers the")
        print("    problem: on 2026-09-17 that file hit 92% of ITS cap the same hour.")
    if violations:
        print(f"\n[REGISTER SIZE VIOLATIONS: {len(violations)}]")
        for path, tokens, limit in violations:
            print(f"  {path}: {tokens:,} tokens exceeds {limit:,} limit")
            print(f"    Action: archive resolved/applied/struck content to the _archive file")
            print(f"    Ref: register chunking protocol in CLAUDE.md")
        sys.exit(1)
    else:
        print("All register sizes within limits.")
        sys.exit(0)


if __name__ == '__main__':
    main()
