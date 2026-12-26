# READINGS · 07 — SLICES, GRAPHS, CHAINS, LOOPS · ECHO AND PROPAGATION

## Status: **RATIFIED 2026-09-05 (ED-IN-0204) — Jordan ruled "adopt in full". This is LAYER 1: the code architecture and shape, which GOVERNS HOW ALL CODING IS CONDUCTED. Under CLAUDE.md §0.05 it is reference for GAME MECHANISM — the code is the formula — and binding as AGENT INSTRUCTION, the same standing as CLAUDE.md itself. The game code it governs is `engine/season/` and the modules it reaches by composition row (`modules/<name>/`). ⚠ AMENDED 2026-10-03 (Jordan-directed, ED-IN-0284; corrected by ED-IN-0285): the clause after `engine/season/` is new; before it, Layer 1 claimed `engine/season/` alone. ⚠ AMENDED 2026-10-28 (Jordan-directed, ED-IN-0302, ED-IN-0303): Godot's words name Godot constructs, so a registered module's playable form is a *scene* (a run of it, a *scene instance*), and *rung* is the world side (a *container* left in a quotation, a field name or a plan title predates this); the scene tree lives in `game/`, not `port/`.**
## A **reading** of Stages 1–4. ⚠ **If this and a stage disagree, the stage is right.**
## Answers: *"Where are the slices and graphs and chains and loops?"* · *"How do we echo and propagate?"*

---

# §1 · Slices — two different cuts, often confused

**The unit of ATTENTION is a SCENE:** one person's attention, one occasion, one place. Three bounds
closing on one object. `interaction < SCENE < season < campaign`.

**The budget counts scenes, not interactions** — which is the whole of why ~5 matters. **At one,
a King's scarcity is identical to a copyist's and nobody ever chooses what to leave undone.**

⚠ AMENDED 2026-12-26 (R2, R11, `ED-IN-0518`): read "~5" as five meetings or fights started and five written pieces, within the season's days (`04` §B.9).

**Fidelity does not fork the slice.** Summarised in a line, narrated, or expanded into its own
contest — same object, different rendering. **That is what stops a played scene and a summarised one
having to agree merely *on average*,** which is the twenty-year complaint against every auto-resolve
in the genre.

**The unit of PARALLELISM is an owner.** Each step's body slices by the owner of what it writes; every
step's boundary is global. ⚠ **Two bodies do not slice:** the ordered fold needs one order, and the
witness fan-out is one pass. **Shard either and the parallelism claim becomes unsound rather than
unproven.**

---

# §2 · Graphs — several, and confusing them is a design error

| graph | shape | reachable from a decision? |
|---|---|---|
| **containment** | tree, single parent | **yes** — an aggregate over descendants, on demand |
| **subordination** | sworn person-edges, **no root** | no — resolver-side |
| **the lateral web** — ties, knots, commitments, distant holds | spans rungs freely | **no** |
| **causation** — `causes[]` | append-only, acyclic in time | resolver-side |
| **claim citation** | **cyclic on purpose** — rumour citing rumour | per-holder ledgers |
| ~~**touch graph**~~ | **REJECTED** | contests are *declared*, never inferred from write collisions |

⚠ **That rejection matters.** Inferring contests from collisions is the keyword router in new dress —
it hands an undeclared contest to every pair of `work` acts on one site.

> **The split between the first three IS the design.** An aggregate over descendants is licensed and
> cheap; following a tie, a commitment or a distant holding **leaves the subtree** and becomes
> resolver-side, therefore invisible to a person deciding. **That is why nobody can know their
> faction's true strength — only what they claim about it.**

---

# §3 · Chains — four, each doing different work

**`causes[]` is the NARRATIVE LAYER, not an audit trail.** An arc *is* a chain of these links.
Required non-empty; `[ROOT]` where there genuinely is no antecedent, so the empty list is
**unrepresentable rather than discouraged**. ⚠ **Leave them empty and you have not lost logs — you
have lost the ability to say that anything was ever ABOUT anything.**

**The `tell` chain is the only transport.** No news service, no rumour tick, no ambient diffusion. **If
a thing is known two duchies away, a named person carried it and spent a scene doing so.**

**Petition → `carry` → docket → date → sitting** is demands rising. Every arrow is a person's act or a
calendar fact. **No automatic promotion, no queue drain, no priority function** — the filter is a
person and the person pays, **which is why it produces politics rather than a work queue.**

**The ordered fold** is contention: each act sees the world its predecessors left. Scarcity falls out
free — the second claimant on an emptied granary gets a *different Event* — **and no act ever knows
another existed.**

---

# §4 · Loops — and the one that matters has never run

**The season loop:** `CALENDAR → MATTER → DELIBERATE → RESOLVE → ENCOUNTER → WITNESS → CENSUS`.
Seven steps, four barriers, the world frozen between MATTER and RESOLVE. ENCOUNTER (M4,
`ED-IN-0279` clause (a), 2026-09-28) shares barrier 3 and RESOLVE's write class rather than
opening a fifth barrier — see `03_VERBS_AND_LOOPS.md` §D.1 and `04_CODE_ARCHITECTURE.md` §A.2/§C.1.

⚠ AMENDED 2026-12-26 (R9, `ED-IN-0518`): the loop is run in stretches of days, so the freeze is from the end of CALENDAR (in the first stretch, of MATTER) to RESOLVE (`04` §C.1).

**The contest nest:** the same loop, smaller person set, shorter clock, entered at exactly one place —
RESOLVE — bounded by a caller-supplied cap.

> ### **AND THE ONE THAT IS ACTUALLY THE GAME:**
> a claim lands in someone's ledger → **raises a question** → forms a candidate → **becomes an act**
> → emits an Event → is witnessed → **deposits as a claim in SOMEONE ELSE'S ledger** → raises *their*
> question.

~~**Measured today: ZERO instances.**~~ ⚠ **SUPERSEDED 2026-09-04, AND THE ZERO IS KEPT LEGIBLE
RATHER THAN DELETED.** It was true when written and is not now: the corpus check that asks exactly
this — an act by one person caused by an act of another — passes **30 of 30** on the NPC lane and
**54 of 59** on ARC, the five misses being the five one-season cases where the loop has no `t+1` to
close in. `H-102` is the row. **The second sentence still stands**: nothing moves a Record to a
second person (`H-84`), and what closed the chain was a claim reaching a listener, not a Record.

> **The clock ticks, the fold folds, the world wears — and no story has ever crossed between two
> people.** Every graph in §2 exists; the one chain that would connect them has zero links.

⚠ **And the open debt above all of it: SPIRALS.** Four arcs plus the King are self-feeding loops, and
**nothing bounds one across seasons.** The contest cap bounds within a tick; nothing bounds
season-to-season feedback.

⚠ **CORRECTED 2026-09-03 — this sentence ended *"and no stage pretends otherwise"*, and a stage now
does.** Stage 1's `ID-16` states the missing axis — *a design enumerates its loops and signs each
one* — and says why a design made almost entirely of refusals converges: every refusal is a damping
term. **The debt is not closed and its shape has changed**: what is missing is no longer a doctrine
but a **representation**, and `ID-16` names the blocker rather than papering it — the enumeration is
a cycle over *what is written* × *what every typed reader consults*, of which a verb's `requires` is
one, and `requires` is prose in all 32 rows (`F.24`). **So the honest state has two halves.** The **declared** signed list is buildable now — a `LOOP` row
kind with a `sign` column in `hole_register.yaml`, the closed-set form `G.3.1` puts first — and it is
what `ID-16` owes. ⚠ **It is not yet a mechanism**: `G13` validates the column's SHAPE — a LOOP row must carry a sign,
an amplifying one must name its bound — and no RESOLVER reads it, which is the reading `ID-13`
requires. Delete the column and the season loop is byte-identical. The
**derived** check recomputes the cycles from **what is written** × **every typed reader** — the
question sources and the channel predicates as much as a verb's `requires` — and compares them to
the declared list. ⚠ *Stage 1 corrected that definition on 2026-09-04: stated as `writes` × verb
`requires` alone it returns a set DISJOINT from the declared list, because on all four declared
loops the WRITE edge belongs to a STEP — WITNESS writes the ledger, MATTER decays, WITNESS evicts —
and no verb declares those writes. **Disjoint, not empty:** the verb-only graph has its own cycles
(`work` on `Site.condition`, three verbs on `Rung.stores`, `confer`/`revoke` on `Tenure.until`), and
the first of them is `H-105`, which the design found. This note said *empty* for one commit, which
would have read as an argument that typing `requires` buys the enumeration nothing. The reason is a write-side one: `tell` DOES carry a `requires` on the cycle (`_req_tell`
reads the ledger WITNESS wrote), so the first wording of the correction, which said no verb
precondition sits on a cycle at all, was itself false.* The `requires` half is blocked until it is
typed. **What would be reference rather than
mechanism is a table of loops written into a markdown file**, which is a narrower thing than *the
enumeration is unbuildable*, and Stage 1 records the correction.

---

# §5 · Echo — an Event does not travel. A Claim does.

**The Event is a fact in one log. What propagates is per-person BELIEF about it.** Propagation here is
epistemic, not mechanical — so two people present at one event end up holding different, both-honest,
incompatible claims, and **nothing reconciles them.**

**Three carriers, and nothing else:**

| carrier | reaches you because | what you learn |
|---|---|---|
| **presence** | you were there | what changed **and who did it** |
| **a document** | you hold the Record | **only that it changed** — no attribution |
| **a telling** | someone told you | whatever they said, at their confidence |

**Because each mints a DIFFERENT claim**, the document-holder and the eyewitness are not two copies of
one message. **Which is what makes covert action expressible without a flag:** an act nobody was
present for produces no first-hand attribution anywhere — not because it was marked hidden, but
because the observer set was empty.

---

# §6 · Upward and downward

**UPWARD is aggregation, computed and never pushed.** Demands rise as *acts*. And the numeric half
composes over the containment subtree, on demand, cached at a barrier, discarded there. **A count over
ENDED edges is refused, because it can only climb.**

**DOWNWARD is refraction — and every instinct here is wrong**, because every instinct says tree-walk.

> **A dispensation travels by being NOTICED, not down a chain of posts.** Publishing is a `tell`, so
> it **distorts in transit**. **Scope enumerates EXECUTORS, not places.** It does not apply — it lands
> as a compliance contest, per rung.

**Four forbidden implementations, each tempting:** broadcasting to descendants (deletes distortion and
per-witness belief at once) · applying it as a state write (deletes the compliance contest, and with
it all political friction) · a scope over places (cannot express a body with no containment node) ·
**assuming delivery**, which erases *never received* versus *received and refused* — and that
distinction is the whole of enforcement drama.

**Then nothing further is needed.** The recipient's own need plus their new claim yields an opening
through the same option set every act comes through. **Nobody authored an opportunity for anybody.**

---

# §7 · Decay, and the flood that proved the bound

**Claim confidence fades on its own** — one of only three things the world does unasked — and eviction
ranks on **confidence × recency, never on salience.** A ledger has a cap.

**So influence is not taken away; it lapses.** *He loses the town by being forgotten* is not a mechanic
anyone wrote — it is what happens when nobody spends a scene renewing the claim.

⚠ **The measured lesson.** When MATTER began emitting per write, events went **207 → 896 → 3,389** over
two, three and four seasons, every ledger pinned at its cap, and the test suite stopped finishing. The
fix was not a smaller cap — it was **channel predicates**, dropping deposits **678 → 68** over three
seasons.

> **Unbounded echo is the failure mode, and the correct bound is *who could have perceived this*,
> never *how important it is*.** Bound it by importance and you have built salience-ranked memory,
> which is a narrator deciding what matters — **the actor the design exists to refuse.**

---

# §8 · What must not propagate

No pushed aggregate. No broadcast. **No cascade** — destroying a thing sets `until` on the tenures
naming it and touches nothing else. **Reaction inside a season takes as long as the news does.** A person may answer, later in the same season, anything that has reached him; he may not answer what has not. *"You anticipated, or you are late"* holds for whatever happens before word arrives. ⚠ AMENDED 2026-12-24 (Jordan, R9, "1 Yes"; Jordan: "I think it should be days-based with travel accounted for"; R14, "yes"): read "**No within-season reaction at person scale:** *you anticipated, or you are late.*" No signals, no subscription table.
