---
name: methodology-close
description: >
  METHODOLOGY-CLOSE — the four-phase pipeline for verifying a nontrivial code change against a stated
  plan, before it closes. PHASE 1: `premise-check` on the diff's claims, by execution — does the
  running code do what the premise sentence says, in its ordinary meaning (run only where the diff
  changes engine behaviour). PHASE 2: a fan of Sonnet reviewers (agonists,
  effort max), each holding one lens over the diff, reconciled by a single Opus cross-examiner
  (antagonist, effort high) checking accuracy, fidelity to plan, correctness, compliance with code
  architecture, and logic — the same five lenses double as the default agonist roster, sized to
  the plan's own independent parts, never a fixed count. PHASE 3: the native `/code-review --fix`,
  then `/simplify`, then the `layer-conformance` skill, run in that order on one shared tree, each
  one's fixes applied before the next reads it. PHASE 4: one terminal critique — Opus, always at
  effort xhigh — auditing code correctness, interdependencies,
  and forward/backward sweeps, run as a top-down holistic pass that HANDSHAKES a bottom-up granular
  one (every altitude-level finding traced to the site that causes it, and back). Reuses
  `valoria-critic` for every critic dispatch in Phases 2–4; mints no new roster entry. Use
  for: "run methodology-close", "close this position", a finished implementation that needs
  checking against its plan before `/close`, "agonist antagonist pass", "final adversarial
  critique", pre-commit deep review of a code change **that already exists**. If the diff does not
  exist yet and needs building first, use `methodology-execute` instead — it runs this pipeline,
  verbatim, as its BATCH-CLOSE, once per batch of items it built rather than once per item (workplan v19: once per
  card, which is one pull request). Not for: design-quality grading
  (`ners`), a target that resolves by a draw (`resolution-diagnostic`), Layer placement checked on
  its own with no code change to verify (`layer-conformance` directly), or a change with no stated
  plan — write the plan first (CLAUDE.md §0's first bullet).
---

# METHODOLOGY-CLOSE — the agonist/antagonist verification pipeline

## Created 2026-09-28 (ED-IN-0280) as `methodology`, per Jordan's directive to add this pipeline as a skill. Split 2026-09-29 into `methodology-close` (this file, unchanged in content) and `methodology-execute` (adds a build phase ahead of it), when Jordan asked for the pipeline to also orchestrate the build. Invocable as a project skill through the symlink `.claude/skills/methodology-close`. Revised 2026-10-16 at the user's direction: Phase 4 runs at `xhigh` (was `max`); the antagonist stays at `high`; the Phase 2 fan stays at `max`. Revised 2026-12-09 at the user's direction: `premise-check` added as Phase 1, ahead of the fan; the former Phases 1–3 are now 2–4 (the 2026-10-16 sentence above is in the new numbers).

## What this skill owns, and what it copies

| the content | its single owner |
|---|---|
| the relay itself — stateless dispatch, what makes a critic independent, what a producer is handed and withheld | **CLAUDE.md §10** |
| model tiers, the effort ladder, and the fan-out sizing rule ("ask what N-1 would miss") | **CLAUDE.md §10** |
| structural read-only independence | **`.claude/agents/valoria-critic.md`** |
| correctness bugs in the current diff | the native **`/code-review`** |
| reuse, simplification, efficiency, altitude cleanup | the native **`/simplify`** |
| Layer placement and Layer-1 conformance | **`layer-conformance`** |
| whether the running code does what the premise sentence says (a run, in the ordinary meaning of the words) | **`premise-check`** |
| design quality — N/E/R/S | **`ners`** |
| a target that resolves by a draw | **`resolution-diagnostic`** |

**This file owns the sequence**: which phase runs when, at what tier, checking what, and how a
holistic finding and a granular one must be traced to each other rather than filed as two
unrelated lists. It mints no guard, adds no roster entry, and produces no document — its output is
edits to the diff under review, plus at most one paragraph in the commit message, the same bound
`ners` and `layer-conformance` declare for themselves.

⚠ **Two words this file uses narrowly, scoped to itself.** `valoria-critic.md` names itself the
*antagonist* half of a *producer→critic* relay. Nothing dispatched below produces new code — every
dispatch in every phase is read-only. Inside this file, and only inside this file, **agonist**
means *one independent first-pass reviewer, holding one lens over an already-existing diff*;
**antagonist** means *the single reconciler that cross-examines every agonist's output against the
working tree*. Both roles run on the same tool-restricted agent (`valoria-critic`) — what differs
is the prompt: which lens, and whether it is handed one output or several. CLAUDE.md §4 binds a
coinage to mean one thing read cold; this paragraph is that definition, and it does not travel
back to `valoria-critic.md`'s own producer/critic sense — **nor does it travel forward into
`methodology-execute`'s build phase.** That skill's build dispatches are `valoria-author`, a
producer, and are never called agonist or antagonist; this is the one definition of both words in
the `methodology-*` family, and `methodology-execute` cites it rather than restating or widening
it.

**Relation to `/close` and to `methodology-execute`.** This pipeline runs *before* `/close`, on a
diff that is otherwise ready to commit — whether that diff already existed, or
`methodology-execute` just built it. `/close` step 3 also runs `layer-conformance`; Phase 3 below
is not a duplicate of that step, it is why that step should find nothing new by the time it runs.
`methodology-execute`'s BATCH-CLOSE **is** this file's Phases 1–4, invoked by reference, not
copied, run once against a whole batch's cumulative diff rather than once per item; a change to
the sequence, the tiers or the checklists below is made once, here. **Under workplan v19** there is one close
per card, run by the session that built it (its part 2 §1): the diff under review is the card's diff, the plan is
the card, and the CI steps below are skipped (no v19 build session reads CI).

**Where CI runs relative to the phases — RULED 2026-10-13 (the session's user: *"We run CI at the
end of a batch, correct whatever is required then, implement all fixes and changes and everything as
per the closing sequence, and then we run CI again to confirm that we successfully did it"*).** Twice,
and inside no phase: the first run starts as Phase 1 opens, on the diff under review, and its reds are
reconciled beside Phases 1–4's findings (2.5, 4.7); the second runs on the commit carrying every fix,
after Phase 4 and `/close`, and confirms. The ruling's own order decides the first run's place: CI
*first*, then "correct whatever is required then" together with the closing sequence's fixes, then CI
again — so a first run after Phase 4 would read a tree the closing sequence had already corrected, and
the ruling would have no first run to correct from. Neither run replaces a phase, and a green run is
not evidence about any of them. Which commits start no run, which commit is the confirming head, and
what happens to a result not yet reported are `methodology-execute`'s CHECKPOINTS AND BASELINES.
**Which tests the close runs is `python tools/tests_for_diff.py`'s answer for the diff under review** (a subsystem-confined
diff runs that subsystem's `-m` suite; anything else, the full gates of `CLAUDE.md` §0.4), not a fixed command; for a
v19 card, the lane it names for the card's diff, never the whole season lane.

---

## THE FOUR PHASES, AND WHY THE ORDER IS NOT NEGOTIABLE

```
PHASE 1 · PREMISE-CHECK                run the diff's premises as coded, against their plain meaning  ──▶
PHASE 2 · AGONIST FAN → ANTAGONIST     lens-review the diff against the plan, cheap and early         ──▶
PHASE 3 · MECHANICAL GATES             code-review → simplify → layer-conformance, fixed              ──▶
PHASE 4 · TERMINAL CRITIQUE            Opus: holistic × granular, interdependencies, sweeps
```

**Each phase's edits are read by a later one, so the order follows what each phase can change.**
Phase 1 runs first because a BEHAVIOUR fix changes what the code does, and only a run shows whether
it is right; every later phase should read the tree with those fixes in. Phase 2's Sonnet fan then
catches gross deviations from the plan and obvious bugs in that tree, for a fraction of a terminal
Opus pass's cost, and its applied findings are read by Phase 3. Phase 3 runs after the fan because
`/simplify` and `layer-conformance` move code, and should grade the tree as the fan left it; it runs
before Phase 4 so that the terminal critique reads the tree as it will be left. Phase 3's native
tools catch the mechanical classes they already exist to catch. **Opus sits at two places, not one, by Jordan's
2026-09-29 tiering ruling for this skill:** the Phase 2 antagonist, because reconciling five
independent (and possibly disagreeing) lenses into one verdict is itself the
competing-considerations judgment CLAUDE.md §10 names for Opus — not a defect a Sonnet pass would
already have caught, but the act of deciding which of several Sonnet findings survives; and the
Phase 4 terminal critique, run unconditionally at xhigh effort rather than escalated on a trigger,
because it is this pipeline's final gate. ⚠ **The antagonist at `high` is CLAUDE.md §10's own
default; Phase 4 at `xhigh` is one step above it, a deliberate, named exception for this skill's
final gate (§10: "defaulting straight to max is the tiering mistake §10 exists to prevent") — not a
general licence to skip the trigger discipline elsewhere.** Running the phases out of order, or skipping
one because an earlier one found nothing, is not a shortcut: each phase checks a different axis,
and a clean pass on one is not evidence about the others (see GUARDRAILS).

---

## PHASE 1 · PREMISE-CHECK — DOES THE RUNNING CODE DO WHAT THE CLAIM SAYS

**`premise-check` owns the method** — its STEPs 0–7, its oracle (the premise as stated, the ordinary
meaning of its words, genre convention), its controls, its three depths (EXECUTES, FORMS, FIRES),
its verdict classes and its output. This phase owns four things only: when it runs, what it is
handed, who runs it, and how its findings are applied. Nothing of the method is restated here.

### 1.1 What it is handed

The scope is `premise-check`'s own **PR** scope, the diff under review standing in for the PR: the
premises are what the plan and the commit messages claim the element now does, **put in plain words
from them, never from the diff's docstrings or notes** (its STEP 0), and the chain covers the element
end to end, links the diff did not touch included. A **SLICE** runs only where the invocation names
one and its boundary; a PR-scope run is never widened to a slice on this phase's say-so (its own
rule). For a batch (`methodology-execute`), the diff is the batch's range and the plan is the batch's
own instructions together (that skill's step 6); for a v19 card, its diff stands for the PR and the card for the plan. The precondition is 2.1's and binds this phase too:
with no plan there are no premise sentences to run.

### 1.2 Trigger — read from the diff, as 3.4 reads Lens B's

Run it when the diff changes what the engine does and a premise sentence can name it: code or data the
game runs or reads at runtime: `engine/` outside its `tests/`, `modules/`, and the registries under
`references/` that code loads. A diff confined to prose, ledgers, skills, tools or tests, or whose
claims yield no premise sentence, has no element to run: skip the phase and say so, and why. A skipped
phase counts as finished.

### 1.3 Who runs it, and at what size

`premise-check`'s own: one reader per premise at most (its *Size to the subject*), sized to the
question (CLAUDE.md §0.4 cl.6), its tier the §10 calculation it names. This file fixes no tier, effort
or count for the phase. Its run needs a shell, which `valoria-critic` does not hold, so the run is the
orchestrator's own or a reader `premise-check` sizes. **Its blind predictor (STEP 2) is dispatched by
default**, as `premise-check` makes it the default in PR scope: the orchestrator that built or
integrated the diff has read its notes and code, and a prediction written after that describes the
notes. The predictor is a `valoria-critic`, handed the premise sentences and nothing else, and the
only dispatch of this phase that fits that agent. Running first does not protect the oracle; the
predictor does. A run that skips it states why.

### 1.4 Reconcile

The orchestrator applies each finding that needs no ruling, or rejects it with the run that rejects
it (§0.1 pt 4); CLAUDE.md §0's five-step ladder, which `premise-check` STEP 5 applies, decides what
is a ruling. Its link table and play-back are the reply, not a file. A behaviour fix's test stays
only if CLAUDE.md §0.1 pt 3 keeps it (it observes game state and sits in one lane): in a
`methodology-execute` BATCH-CLOSE its accretion pass decides, and in a bare close the orchestrator
decides, in the same commit. A measured gap with no fix is filed in the shape `premise-check` STEP 7
item 4 gives, where `methodology-execute`'s rule sends it to the hole register (a BATCH-CLOSE) or
the user asks; a bare `methodology-close` files none unprompted. Phase 2 then reads the tree with
these fixes in it.

---

## PHASE 2 · THE AGONIST FAN, RECONCILED BY ONE ANTAGONIST

### 2.1 Precondition — there must be a plan to check fidelity against

CLAUDE.md §0's first bullet: state what changes, in what order, and how you will verify, before
the first edit. If nothing was stated, this skill has nothing to check "fidelity to plan" against.
Write the plan (even one sentence, for a small change) before dispatching anything below.

### 2.2 Size the fan — the checklist is the default roster, not a floor or a ceiling

The antagonist's checklist (2.4) doubles as the default set of agonist lenses:

| lens | what it reviews |
|---|---|
| **ACCURACY** | for every changed file, re-derive what changed and why, and check it against the plan — not against the diff's own commit message |
| **FIDELITY TO PLAN** | does the diff's scope match the plan's scope — nothing broader, nothing narrower, no silent substitution of one fix for another |
| **CORRECTNESS** | for the diff's own stated inputs, does the code do the right thing — a first bug pass |
| **COMPLIANCE WITH CODE ARCHITECTURE** | a first-pass placement sanity check only — *not* the full Lens A/B pass, that is Phase 3's job |
| **LOGIC** | is the control flow and conditional structure internally sound, independent of whether it is the *right* thing |

Collapse a lens that plainly does not apply (a one-line config change has no architecture surface
worth a dedicated pass). Split a lens further along component lines if the diff touches several
independent modules under one lens. Before adding a sixth agonist, or collapsing below five, name
what the change buys — CLAUDE.md §10: *"before spawning N agents, ask what N-1 would miss."*

### 2.3 Dispatch the fan

Each agonist is `Agent({ subagent_type: "valoria-critic", model: "sonnet", ... })`, prompted with
its one lens, the plan, and the diff — never the other agonists' output. State the effort in the
prompt itself (`Effort: max`): the Agent tool carries no effort field of its own, so this is the
only place to put it. **No `isolation: worktree`** — every Phase 2 dispatch is read-only, so there
is no write-write hazard to isolate against.

Fire the first dispatch alone, wait for its first streamed token, *then* send the rest in one
message. CLAUDE.md §10 point 3: parallel agents sharing a long prefix (CLAUDE.md, the plan, the
diff) cannot read each other's cache until the first response begins streaming — firing all of
them at once pays full price on every one.

### 2.4 The antagonist

One dispatch, same `valoria-critic` agent, `model: "opus"`, `Effort: high` stated in the prompt —
Opus because reconciling five lenses into one verdict is a competing-considerations judgment, not
another lens-pass; `high` rather than `max` because Phase 4 (`xhigh`) is where this pipeline spends its
top effort. Hand it every agonist's output — not their reasoning — plus the plan and the tree. Its
job is `valoria-critic`'s own contract, run once across all five lenses: re-verify every claim
against disk; rule `uphold`/`overturn`/`soften`/`sharpen` per claim; and additionally cross-check
the agonists against *each other* — two lenses disagreeing about the same site is itself a
finding, not a tie to average away.

### 2.5 Reconcile

The orchestrator — not a subagent — applies each surviving finding, or rejects it with the
measurement that rejects it. Never a bare "disagree." This is an edit to the diff, not a document.

---

## PHASE 3 · THE MECHANICAL GATES, IN ONE ORDER, ON ONE TREE

### 3.1 Why sequential, not fanned

Each of the three edits the tree it runs against. Running them concurrently is the write-write
hazard CLAUDE.md §10 reserves `isolation: worktree` for; none of the three is given one here, so
they queue.

### 3.2 The order, and why it is this one

1. **`/code-review --fix`** — correctness bugs first. Nothing else here is worth checking on a tree
   that still has an open correctness defect.
2. **`/simplify`** — reuse, simplification, efficiency, on the now-correct tree. It applies its own
   fixes by contract; no flag needed.
3. **`layer-conformance`** — placement and Layer-1 conformance, last. Its own doc places it at
   `/close` step 3 for the same reason: it wants the tree to have stopped moving before it grades
   placement.

### 3.3 Apply before the next stage reads the tree

A `/simplify` fix changes what `layer-conformance` will see. Grading the pre-simplify tree is
grading a tree that is about to change again — apply each stage's fixes in full before starting
the next.

### 3.4 layer-conformance's own trigger, not re-derived here

Run its Lens B when the diff touches `engine/season/` or `modules/`, the trees Lens B checks; a diff
confined to prose, ledgers, skills or tools has nothing for it, and the report says Lens B was
skipped for that reason. Run Lens A too if Phase 1, Phase 2 or `/code-review` added a tool, a guard, a hook,
or a governance rule. Its own A1–A5 decide anything finer; this skill does not restate them.

---

## PHASE 4 · THE TERMINAL CRITIQUE

### 4.1 One dispatch, not a fan

The point of the top tier is a single judgment pass. A chorus of Opus critics is the redundancy
CLAUDE.md §10 warns against, not corroboration. If you can name what a second Opus critic would
catch that the first missed, that is Phase-2-shaped work — run it there, at Sonnet, first.

### 4.2 Tier — always xhigh, no trigger needed

`model: "opus"`, `Effort: xhigh` in the prompt, every time (set at max by Jordan's 2026-09-29
ruling for this phase; lowered to xhigh 2026-10-16 at the user's direction — the last pass over a
diff three earlier phases have already worked is breadth work, and max bought no measured gain). No escalation logic to apply and no trigger to name: this is the pipeline's
one unconditional top-tier dispatch, run after three earlier phases have already narrowed what it
needs to check. ⚠ This is a named exception to CLAUDE.md §10's default of `high` — one step above it, not the
`max` that §10 warns against — and it applies here because this phase *is* the judgment-node use
case §10 reserves Opus for, not because the warning stopped applying in general.

### 4.3 What it is handed

The plan, the post-Phase-3 diff, and a bare receipt of what Phases 1–3 already changed — path plus
one line each, the same shape `valoria-author`'s own receipt takes — never their transcripts or
reasoning. Independence here is structural, the same as everywhere else in this pipeline: it comes
from what the critic is handed, not from how hard it tries not to peek.

### 4.4 The checklist

| item | what it means here |
|---|---|
| **CODE CORRECTNESS** | as 2.2's sense, re-run against the post-fix tree, not the original diff |
| **INTERDEPENDENCIES** | every caller/importer of anything the diff's signature-level changes touch, found by grepping the changed name across the *whole* tree, not just the diff's own files. The method is CLAUDE.md §0.1 pt 1's — grep the assignments and the callers, not just the readers the diff itself touched — and `layer-conformance` §B3's discipline applies: put a floor on what the scan covered and assert it |
| **FORWARD AND BACKWARD SWEEPS** | **backward** — does the diff still honour what every existing caller assumed before it landed. **forward** — does everything that will read the diff's new state or contract get it right. CLAUDE.md §0.1 pt 1's read/write-asymmetry hazard (a getter moves to a new source while a setter still writes the old field) is the canonical worked failure of exactly this pair |
| **OFF THE HAPPY PATH** | the diff's changed code at the inputs 2.2's CORRECTNESS does not cover — empty, extreme, failed, partial, restarted, regenerated — by `claim-review` STEP 5's route of that name; and for any guard, filter or null the diff adds or edits that claims to exclude X, construct an X that passes it (its STEP 4). Both are read at that owner, not restated here. Scope is the diff's changed code, never the whole subject: a subject-wide review is that skill, invoked by name, and is not part of this pipeline |
| **LOGIC** | as 2.2's sense, re-run once more — a fix applied in Phase 1, 2 or 3 can introduce a defect the earlier pass had no occasion to check |

### 4.5 The handshake — the one requirement this phase cannot skip

Two passes, and neither is a verdict alone:

- **TOP-DOWN (holistic)** — does the diff cohere with the plan, the architecture, and the rest of
  the system it now sits inside.
- **BOTTOM-UP (granular)** — does each individual site (a line, a function, a call) actually do
  what it claims, checked against disk.
- **HANDSHAKE** — every top-down finding is traced down to the specific granular site that produces
  it; *"this feels wrong at a high level"* is not a finding until it names a `file:line`. Every
  granular finding is traced up to whether it matters at the holistic level — severity is a
  top-down question. A granular defect with no holistic consequence is reported as downgraded, not
  dropped silently.

⚠ **This is not `ners`' six directions, and not its ladder-vs-aggregate reading of top-down and
bottom-up.** CLAUDE.md §0.06 and `ners` §7.1 ask whether a *design mechanic's* demand or opportunity travels
the game's own scales. This phase asks whether a *code change's* coherence travels between the
system's altitude and its own lines — a different axis wearing the same two words. Name which one
you are running, the same discipline `layer-conformance`'s A5 applies to the word "Layer."

### 4.6 Worked example

*A diff adds a `settlement.morale_eff` cached property and updates the three call sites its author
found.* **Top-down:** the change coheres with the plan ("cache the derived morale read") and the
architecture (one owner, one cache, one invalidation point) — passes. **Bottom-up:**
`grep -rn 'settlement\.morale ='` finds a fourth site, a test fixture, still assigning the *old*
field directly, never read by the new property — CLAUDE.md §0.1 pt 1's exact hazard. **Handshake:**
the granular finding is traced up — it makes that fixture's test silently assert against stale
data, a false green, which *is* a holistic consequence, so it is not downgraded. A critique
reporting only "coheres with the plan" (top-down alone), or only "one stale assignment at
`fixtures.py:214`" with no stated consequence (bottom-up alone), would each have missed half of
what made this a real finding.

### 4.7 Reconcile

Same as 2.5 — the orchestrator applies or rejects with a measurement, in this commit.

---

## THE RECORD: WHAT THE PULL REQUEST MUST SAY BEFORE THE CLOSE IS DONE

The pull request carries the table of `.github/PULL_REQUEST_TEMPLATE.md`, "Review record": one line for each of the four
phases, and one for what the change removed or renamed. Each phase reads *run*, with the commit it read and what came of
it, or *not run*, with the reason. A phase cut short is *not run*, never *run*. The only reasons that count are the
triggers this file gives (1.2, 3.4) and, for a diff that changes no code and no data the game reads, that fact; want of
time is not one. **While a line is blank, or a reason does not count, the close is not finished and nobody merges it**
(Jordan, 2026-12-30; which reasons count is the coordinating session's). The removed-or-renamed line names every setting, field, function,
act kind and file this change took away, so that whoever merges can search the other open branches for each; "none" is
an answer.

## GUARDRAILS

- **Produces edits, not documents.** No directory beyond `skills/methodology-close/`, no findings
  file.
  The prohibitions `layer-conformance` states in its own WHAT THIS PASS MAY NOT PRODUCE section —
  each with its own failure clause — bind here without restatement.
- **A clean phase is not evidence about the others.** Phase 1 finding nothing is not licence to
  skip Phase 2; Phase 2 finding nothing is not licence to skip Phase 3, and Phase 3 finding nothing
  is not licence to skip Phase 4. Each checks a different axis (run against the premise, lens-reviewed,
  mechanically-gated, holistic×granular) and says nothing about the rest.
- **No new roster entry.** Every dispatch in Phases 2–4 is `valoria-critic`, and so is Phase 1's blind
  predictor; the rest of Phase 1 is the orchestrator's run or the readers `premise-check` sizes (1.3).
  "Agonist" and "antagonist" are prompt-assigned roles, not agent files. Promoting a distinct agent belongs to
  CLAUDE.md §10's roster discipline — only after a shape has recurred enough to need one, and this
  one does not yet.
- **Nothing here is a fixed count.** Fan size and the lens roster are read from the diff and the
  plan at hand every time. An edit that hard-codes a number into this file is the defect §10 names:
  "sized for its typical subject, not for yours." (Tier and effort ARE fixed, by 2.4's and 4.2's
  named exception — that is a model/effort choice, not a count.)
- **No self-scheduling** (CLAUDE.md §11, as always).

## FALSIFIERS

| the claim | what would show it false |
|---|---|
| "the close is finished" | a blank line in the pull request's review record, or a phase cut short and recorded as run |
| "the premise check ran" | the diff changed code or data the game runs and the phase was skipped with no stated reason; or a premise's verdict was read from code or notes, not a run; or a depth (EXECUTES, FORMS, FIRES) is claimed beyond what the run reached; or a premise sentence was written from the diff's docstrings; or no blind predictor ran and no reason for skipping it is stated |
| "Phase 1 found nothing" | no control (P, N, C or M) named as having been run and able to fail — only an absent finding |
| "the fan matched the plan" | more or fewer independent lenses existed in the plan than agonists were dispatched, with no stated collapse or split reason |
| "the antagonist checked all five" | one lens has neither a finding nor a stated attack that failed |
| "code-review, simplify, and layer-conformance all ran, fixed" | no invocation record for one of the three, or a later one graded a tree still carrying an earlier one's unapplied finding |
| "the terminal critique handshook" | a top-down finding with no cited `file:line`, or a granular finding with no stated holistic disposition |
| "the fan ran at max" | any agonist dispatch's stated effort was below `max` |
| "the antagonist ran Opus at high" | the antagonist dispatch was `sonnet`, or its stated effort was anything other than `high` |
| "Phase 4 ran at xhigh" | the terminal critique's stated effort was anything other than `xhigh` |
| "Phase 4 found nothing" | no named failed attack — only an absent finding |

**If this skill's guidance conflicts with `CLAUDE.md` or `architecture/`, they win.** This file is a
method; those are the rules.
