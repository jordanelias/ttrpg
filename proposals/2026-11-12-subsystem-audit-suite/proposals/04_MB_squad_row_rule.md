# MB · the squad's row rule, its formation of places and its exchange cap, decided first (B30.01)

## Status: PROPOSED — reference, not mechanism (CLAUDE.md §0.05); resolves nothing at runtime

**Lane:** MB. **Item:** B30.01 of Batch B30-mb-nested (`workplans/valoria_master_workplan_v12_part37_cont.md`, carried into
`workplans/valoria_workplan_v16_part3.md` track R04.c5g). **Builds on:** `04_MB_squad_grid_of_named_characters.md` (called
SQUAD below), §2 and §3. **Fixes what B30.04 and B30.05 build.** **What it changes in `engine/season/`:** nothing; it is a
design. Every number below is a **seed**; its head, once code reads it, is the data B30.04 writes
(`references/troops.yaml: deployment`, exported to `engine/engine_params/troops.json`; the closed sets in
`engine/engine_params/battle_orders.json` through `tools/export_battle_orders.py`). If this file and that data disagree,
the data wins and this file is wrong.

## Words (each defined once, here)

- **squad** — the members of one faction present at a place of battle, when none of them is a cohort and the side has no
  standing-order Record of an army (SQUAD §1's scale rule, unchanged). Each member is a `Person`.
- **place** — one member's label `(row, file)`, fixed when the squad is set up. A place is a name, not a position.
- **row** — `front` or `rear`. **file** — a number naming a column of places, counted from 1.
- **formation of places** — the set of places one side may hold: so many rows by so many files.
- **standing member** — a member neither felled nor yielded nor withdrawn. A felled or yielded member leaves his place
  (SQUAD §3), so the place is **empty**.
- **weapon in hand** — the kit record a member holds when the round opens: `DuelState.form`
  (`engine/season/queries/inputs.py`, class `DuelState`), the primary when it is `None`.
- **striker** — the member whose target is being chosen. **reach** — whether a striker may be paired with a given target.
- **pairing round** — one pass in which every standing member is paired once and each pair fights one duel round
  (`modules/combat/fight.py::fight_round`).
- **exchange cap** (`field_exchanges`) — the most pairing rounds one squad field may run.
- **sheet** — what a member brings beyond his person: his place and his standing orders, each a `(condition, response)`
  row (SQUAD §2).

---

## (1) The row rule — DECIDED: the reach rule as SQUAD §3 writes it (ladder step 4, precedent)

**The rule (SQUAD §3, unchanged):** a front-row member may be struck by any striker. A rear-row member may be struck only
when the front place of his own file is empty, or by a striker whose weapon in hand is a missile or pole weapon. A member's
row does not decide what he does; his standing orders, a played member's decider, or the chooser do (SQUAD §3), and
his weapon in hand decides what his blow can reach.

**The alternative not taken** (`audits/24_GROUNDING_GAMES.md` GC-9; `research/game_precedent_suite/grounding/ogre_battle.md`
row 5): a member's row decides which action he takes, one action in the front row and another in the rear, and whom he
strikes is set by his side's tactic with no reach limit.

**The ladder (CLAUDE.md §0), in order:**

1. *Superseded?* No later ruling decides the row rule. ED-MB-0102 (`registers/editorial_ledger_mb.jsonl`: "the grid is
   nominal, an overlay for organization; integers only set up formations") binds how either rule may be built (clause 5
   below); it chooses neither.
2. *Irrelevant?* No: B30.05 builds the squad entry and needs one rule.
3. *A design document?* Silent on the choice. SQUAD keeps the reach rule "as written" while saying the choice is the MB
   lane's (its `Reconciled:` and `Grounded:` lines); GC-9 records two facts and takes no decision.
4. *Precedent?* **Yes, and it decides.** The tree has already settled, for the scale above the squad, that what a
   fighter's blow can reach is set by the class of the arm in hand, never by where he stands:
   - `modules/mass_battle/troop_types/registry.py::support_ranks_for` and `support_weight` ("Ranks behind contact a troop
     type's weapon reaches: the `support_ranks` of the class of the arm in hand"), read by
     `modules/mass_battle/core/exchange.py` and switched on (`MB_SUPPORT_RANK_CAP = True`,
     `modules/mass_battle/config.py`); the classes `non_pole`, `pole`, `pike`, `missile` are rows of `references/troops.yaml`.
   - The ruling quoted at `modules/mass_battle/troop_types/registry.py:122` (Jordan, 2026-07-02: "Ranged is troop type as
     per the weapon assigned to troop"): what a fighter does follows his weapon, not his assigned role.

   The reach rule is that shape at the scale of named persons: the arm's class decides how deep a blow goes. The
   alternative makes place, not weapon, decide what a fighter does, which the ruling above declines for troops. Two rules
   about one quantity (how deep a blow reaches) at two scales is the S defect "calculations consistent in methodology"
   names (CLAUDE.md §0.06), and B30.08 (MBA-07) compares the squad against the contact draw on one scene, which only
   reads cleanly if both scales answer that question the same way.
5. *(Corroborating, not needed.)* The alternative has no owner to build on: the duel round decides a fighter's action by
   approach and weapon in hand, and holds no per-class, per-row action table; building one is new apparatus where the
   existing round serves (CLAUDE.md §0, "refine before you build").

**What the referents still get under this rule.** Ogre Battle's other half, "whom a unit strikes is set by its tactic"
(`ogre_battle.md` rows 3, 4, 12), is already in clause (4): the target words `opposite`, `weakest`, `leader`. A member whose
place should change his conduct can say so through the condition `front_empty`. The rule chosen is the proposal's own
design with snippet-grade precedent from one game (GC-9); the precedent that decides it is the tree's, not a referent's.

**What the precedent does NOT carry.** `support_ranks` counts the striker's own depth behind the contact; the reach rule
counts the target's depth. The precedent fixes the form (the arm's class sets reach), not the thresholds. The thresholds
are SQUAD's as written, a seed `[ASSUMPTION; Jordan to correct]`.

**B30.05 builds the reach rule as written** (E-14: the machinery ships; any change of rule is a design follow-up).

**Falsifiers for (1).**
- (SQUAD's, B30.05's `test_rear_member_unreachable_by_melee`) in some pairing round, a rear-row member whose file's front
  place holds a standing member is paired with a striker whose weapon in hand is neither missile nor pole. The test counts
  the pairing rounds it checked (`assert checked >= 1`), so it cannot pass by not running.
- The reverse: a rear-row member whose file's front place is empty is never paired with any striker across a field whose
  orders target him (the rule then refuses what it should admit).
- A pairing chosen by the striker's row rather than his weapon in hand: swap two members' places, keeping kits, and the
  set of reachable targets for a given striker changes in a way the rule above does not predict.
- A squad member's action (approach) changing with his row alone, with orders, decider and chooser held fixed (that is the
  alternative, built by accident).

---

## (2) The formation of places — seed two rows of three files

**Seed:** `rows` 2, `files` 3 `[ASSUMPTION; Jordan to correct]`. Basis: Unicorn Overlord's two rows of three slots,
held at snippet grade (`research/game_precedent_suite/grounding/unicorn_overlord.md` row 5, two search snippets that
agree; `research/game_precedent_suite/tutorials/T19_tactics_narrative.md` "Open items", memory grade); Ogre Battle's
front and rear rows (`ogre_battle.md` row 5; its slot count is not established). Not a cited fact. Its head is
`references/troops.yaml: deployment` once B30.04 lands it, `status: seed`.

**Intent.** Two rows are the least that gives the reach rule something to protect; files let a front member shield the
member behind him and no other. Places are assigned in claimant order, front row first (SQUAD §2).

**Falsifiers for (2).**
- A squad entry whose formation size is not read from the data: plant `rows: 1, files: 8` in a test world (B30.08's
  scene, `UNDECIDED` 4) and the entry still lays out two by three, or needs a code edit to run.
- A side of more members than places that loads and fights without the overflow being refused or reported (what an
  overflow member does is not decided here; see "Unsettled").
- A seed carried as if cited: any text or test that names the 2 x 3 as a fact of a referent.

---

## (3) The exchange cap `field_exchanges` — seed 3

**Seed:** 3 pairing rounds `[ASSUMPTION; Jordan to correct]`. Basis: SQUAD's "the engine's three phases", which is the
direction quoted at `modules/mass_battle/config.py:476-484` ("limit of three phases per simultaneous engagement per
turn"). The seed borrows the **count**, not the unit: a phase there is a span of ticks, and a pairing round here is one
duel round per pair. Its head is `references/troops.yaml: deployment` once B30.04 lands it, `status: seed`.

**Intent.** A squad field is a short clash inside a season, not a full duel: a pair fights a few rounds, then the field
ends by SQUAD §3's three endings (a side with no standing member; a side whose orders all say `withdraw`; the cap).

**Falsifiers for (3).**
- A squad field whose trace shows more pairing rounds than `field_exchanges` as read from the data; or the count the
  entry runs not changing when the data's value is changed.
- **An inert cap.** A duel `fight` runs up to twelve rounds (`modules/combat/fight.py`, `wrapper.DEFAULT_ROUNDS`); three
  rounds a pair may rarely fell anyone. If, over the seeded squad scenario (B30.06, seeds 0–19), nearly every field ends at
  the cap with no member felled or yielded and the end state never differs between two sheets, the seed has made the squad
  field a constant again (the defect SQUAD was written to remove, F-MB-02). Read at B30.06; a seed change is a data edit.

---

## (4) The conditions and responses, closed as SQUAD §2 closes them

**Conditions** (a closed set): over the duel round's view, own wounds, opponent's wounds, the round, measure closed; and
two the formation adds: `front_empty` ("nobody stands before me", SQUAD §2) and `leader_down` (my side's leader is
felled or yielded).

**Responses** (a closed set, one per standing-order row): an approach, `aggressive`, `normal` or `defensive`; or a target
word, `opposite` (the member at the same file across), `weakest` (the most wounded member I can reach), or `leader` (the
other side's leader, if I can reach him); or `withdraw`. A target word is resolved under the row rule of (1): it chooses
among reachable members only; when none is reachable the member falls back to the empty sheet's default
`[ASSUMPTION; Jordan to correct — SQUAD states no fallback; this is the least rule that keeps every standing member paired]`.

**Empty sheet:** fight the one opposite at the `normal` approach (SQUAD §2). **Row cap:** at most `standing_order_cap`
rows per member (D-U1-11f; its seed and head are B20's `battle_orders.json`, not this file).

**Intent.** Delegated and commanded play are the same rounds: a played member's decider answers in the same words.

**Falsifiers for (4).**
- A condition or response outside these sets that loads (B30.04's exporter tests refuse it by name).
- A target word that pairs a striker with a member (1) forbids him: `leader` reaching a rear-row leader behind a
  standing front member with a sword in hand.
- (SQUAD gate 4) a decider that returns each member's own standing-order response changes the outcome or the draw count.
- A sheet with more than `standing_order_cap` rows that loads (B30.04's falsifier).

---

## (5) The formation is nominal (v13 MB §1.2; ED-MB-0102)

A place `(row, file)` is a **label fixed at setup**. The row rule reads one thing about it: whether the place in front of
a member is held by a standing member. It never reads a distance, a coordinate or an adjacency between files. On a mixed
field (`resolve_field`), a squad member is a one-person body deployed by that field's own continuous deployment; no
mapping from place to a field position is written. This follows the ruling quoted in ED-MB-0102 ("the grid is nominal,
an overlay for organization; integers only set up formations"), under which the cell engine's own snapped positions were
deleted.

The only use of "grid" this design admits is in quotation, as in `IS_B1_PC_MB_DICE.md` §1.1 row 11 ("**mode 2**: a grid
attack is one round"), which it reads as a strike inside this formation of places; clause (2)'s "grid" of the plan's text
is read the same way.

**Falsifier for (5).** Any reader in `modules/mass_battle/squad.py` or `engine/season/seam/wrappers/mass_battle.py`
that turns a place into a position: at B30.05, `git grep -nE "row|file" modules/mass_battle/squad.py`, read for any use of
`row` or `file` as a number in arithmetic (a distance, an offset, a coordinate handed to the field) rather than as a key
compared for equality or the front/rear test.

---

## Unsettled (named, not decided here)

- **The missile clause has no round to land in.** The reach rule lets a striker whose weapon in hand is a missile reach a
  rear member; but personal combat's weapon export carries no missile record (a missile arm "has no duel key and fights
  hand to hand with its sidearm", `references/troops.yaml`, the arms comment), so the round the pair fights is a sidearm
  fight. As written, B30.05 builds the clause, and it will admit a rear target that the round then fights with a dagger.
  Whether a missile reaches the rear at all before the round can shoot is a design follow-up, not a B30 item.
- **Who owns "is the weapon in hand a pole".** The class lives on the troop file's arm rows (`class`, keyed by MB arm,
  carrying `duel_key`); the duel kit record in `DuelState.form` carries no class. B30.05 needs one reader from a kit record
  to its class (the troop file's `duel_key`, read in reverse, is the existing owner); it must not grow a second class
  table in the squad entry.
- **A side larger than the formation.** Clause (2) seeds six places; the realm's fields hold two to six persons a side
  (SQUAD "The problem"), so the seed covers today's realm, but nothing says what a seventh member does.
- **The exchange cap's adequacy** is read at B30.06 by the inert-cap falsifier of (3), not settled here.
