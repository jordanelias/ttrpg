# Coordination register — the open sessions, 2026-12-24

## Status: WORKING RECORD. Reference only; ratifies nothing.

Coordinating session: `session_01Ub36iMCum4EvtmubSDHb6d`, branch `claude/ecstatic-meitner-s2rpsu`.

## Jordan's instruction (2026-12-24, verbatim)

> This is the new coordinatiom season for all open sessions/branches/PRs. Once the open ones are
> individually complete in terms of proposals and findings, you will collate all that work into this
> session, using their scratchpad as reference as required, and organize it logically. Fable! will then
> carefully adjudicate reconcile unify and orchestrate all of that work to ensure it is logically
> coherent, and then Opus will plan out how to code everything required in a parallelized manner for a
> new workplan where we can fan out sessions for fast building for Sonnet to execute

## Stages

| stage | who | starts when | output |
|---|---|---|---|
| 1. Hand-back | each open session | now | pushed branch, a private artifact of scratch files, a reply |
| 2. Collation | this session | every hand-back is in | this directory: one index by subject, pointing at the sources |
| 3. Adjudication | Fable decides; Sonnet or Opus writes | stage 2 done | one reconciled account; the questions only Jordan can answer |
| 4. Build plan | Opus | stage 3 done and those questions answered | a new workplan whose tracks can run at once |
| 5. Build | fanned-out Sonnet sessions | the plan is adopted | code |

Stage 3 divides deciding from writing because `CLAUDE.md` §10 rules that `fable` does not author
artifacts. Adopting the stage-4 plan retires v16 in the same commit (`CLAUDE.md` §2).

## Open work at 2026-12-24 05:15 UTC

All six branches fork from `806545a9`, the head of `main` at that time.

| session | PR | branch (`claude/…`) | subject | state when asked |
|---|---|---|---|---|
| `…01Ub36iMiRHh31q6qUtCZnwa` Verb time and action budgets | #773 | `epic-allen-o75h44` | faction and settlement rulings; season-idea adjudication | idle; had been acting as coordinator |
| `…01Ub36iLQxGv3Y1g9DwgCNZ2` Requirements | #768 | `bold-gauss-sswsdx` | time handoff; next-plan draft, not adopted | waiting on Jordan: may it push a one-row handoff fix |
| `…01Ub36iQcp1wZNgZd9oBpN4q` Fable-critiqued architecture proposal | #770, #772 | `verb-premise-check`, `friendly-cannon-gku8qu` | premise check of the verbs; verb design | idle |
| `…01Ub36iQbAJeMPF38KNwT9ys` Era regime temporal span model | #769 | `quirky-davinci-5ti0g2` | time model; era, regime, strife, arc, story; a `CLAUDE.md` §0 rule | waiting on Jordan: four questions |
| `…01Ub36iP22j7kyyh1tsdjxRf` Unshallowed content gaps | #771 | `hopeful-heisenberg-8v2k8d` | content and events; institutions and the Church | working |

## Known collisions

- #768 and #771 conflict in `references/id_reservations.yaml` and `registers/editorial_ledger_in.jsonl`
  (`git merge-tree`, pairwise over the six heads; no other pair conflicts textually).
- #772 does not carry the rulings recorded on #773 (its PR body says so).
- #769 records that its `ED-IN-0518` row is still owed, pending #771.
- Meaning-level conflicts between the six have **not** been looked for; that is stages 2 and 3.

## Hand-backs received

None complete.

- `…01Ub36iP22j7kyyh1tsdjxRf` (05:15 UTC): **#771 is not final; do not collate it as final.** Since the
  pull request was written Jordan asked that session for the world itself (social contest inputs,
  settlements, political and religious institutions, leaders, Löwenritter, Risk Breakers, Parliament,
  maps, threadwork, custom), traced through the whole history. It reports settlements done, readers
  running, and will send its hand-back when finished (head then `7640da972`).

## Not covered

- The jurisdiction-research sessions: another project, not reachable from this repository.
- `jordanelias/valoria-game`: not attached, its open pull requests not read.
