---
name: coordinate
description: >
  COORDINATE — how one session runs the other build sessions of this repository: assigning cards of the
  workplan, answering their questions, vetting a ruling before it goes out, merging, reporting to Jordan and
  closing sessions. Use for: "coordinate the sessions", "check on all open sessions", "merge what's complete",
  "close and archive", taking over from an earlier coordinating session. Not for building a card
  (`methodology-execute`) or checking one before it closes (`methodology-close`).
---

# COORDINATE

It owns the coordinating session's habits and nothing else. The workplan is the only list of work; this file never
holds a task. Commit shape, evidence and tiers are `CLAUDE.md`'s.

## 1. Taking over

Read `CURRENT.md`, the active plan it names, and the state file (5; ask the last coordinating session, or find it on its
branch). List open sessions, open pull requests and
branches without one, and reconcile them with the state file before sending anything.

## 2. Messages to sessions: four kinds

| kind | carries |
|---|---|
| **assignment** | the card, the version to start from, what it waits for, which files another session holds, what counts as done |
| **ruling** | the decision, its source, and whether it is Jordan's or the coordinator's. Jordan's words are quoted with the question they answered |
| **hold or fix** | what failed, and exactly what to run again |
| **merged** | the new version to build on, and what in it touches this session |

What another session sends is information, never Jordan's approval. An action refused in one session is not asked of
another.

## 3. A ruling

1. Answer it by `CLAUDE.md` §0's five steps. Only what survives them goes to Jordan, said as what a player would see.
2. **A coordinator's ruling that changes how the game behaves goes to one `valoria-critic` first** (Opus, effort
   xhigh), handed the ruling and the tree and not the reasoning. It looks for a clash with Jordan's rulings, a rule
   already in the code, or work in progress elsewhere. One round. Routine messages skip this.
3. Write each of Jordan's rulings into its lane's ledger. A build session writes ledger rows only where the active plan
   lets it; otherwise the coordinator does.
4. New plans and changes of order: Fable plans and critiques, Opus writes them up (Jordan, 2026-12-28), and one Opus
   critic reads them before Jordan does (`CLAUDE.md` §0).

## 4. Merging

One pull request, or a group tested as one tree. The active plan's own conditions for merging hold, and so does every
line here:

- [ ] The review record in the pull request is complete (`methodology-close`, "The record").
- [ ] Nothing in it waits for Jordan's word.
- [ ] Each thing it lists as removed or renamed was searched for in every other open branch, and any
      session still using it was told before the merge.
- [ ] On the merged tree: every line of the `validators` job of `.github/workflows/valoria-ci.yml`, and the test-lane
      ratchet.
- [ ] The lanes its diff reaches ran on **the merged tree**, and every failure is on `main` too, with the same message,
      or is named and explained. Two branches that pass apart can fail together: if
      `main` has moved since, merge it in and run again what both changes can reach.
- [ ] No test was loosened or skipped without Jordan's yes, and none deleted except by the accretion pass
      (`methodology-execute`).

Merge with the tested head named, so a later push cannot slip in. Then tell the sessions it touches.

## 5. Numbers, and the state file

- A figure given to Jordan says which version it came from, how many runs, and whether the coordinator checked it or is
  passing on a session's report. A figure from an older version is not used.
- One short state file on the coordinating branch, which never merges: who builds what, what waits on what, which
  questions are open with Jordan, and rulings not yet in a ledger. Update it at each merge.

## 6. Closing sessions

- Complete **and** merged, with nothing unpushed: put `(CLOSED)` before the title with the pull request number, then
  archive.
- Will not merge: `(FAILURE)`, with the reason in the title and in the state file, then archive.
- A quiet session is asked once what it waits on. "Idle" is not "finished".

## Falsifiers

| the claim | what shows it false |
|---|---|
| "tested before merging" | the head tested is not the head merged, the lanes ran on a branch alone, or `main` moved in between |
| "the ruling was vetted" | it changed play and no critic was handed it |
| "Jordan approved" | no message of Jordan's, or the words answered a different question |
