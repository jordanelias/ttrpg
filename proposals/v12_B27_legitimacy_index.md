# The legitimacy index: its design, argued against F8 (V12 B27.19, CR-65)

## Status: PROPOSED (V12 B27.19; design-first, build HELD on this file's merge, ED-1094's default; resolves nothing at runtime, CLAUDE.md §0.05; not canon)

Every key, roster and symbol below was `git grep`-ed on the tree at `0370ba3cc` and is quoted with its line. A design document is never the
reason a behaviour is correct (CLAUDE.md §0.05): what this file decides is a build's edit set, its falsifiers and its control, and the build is
what will be checked.

**The ask, copied (the carry, v11 `_part4.md:608-620` at fork ref `1b7c2f87`):** *"R-36 scales an authority's weight in a territory by its
legitimacy there. P4 reads it as a barrier index in `queries/cache`, built from residents' ledgers and read by the draw: its own critic calls
that ED-SC-0040's read routed through a cache and a stored magnitude between barriers (S-7; P4 critic finding 16)."*

**R-36, Jordan's words** (`proposals/2026-10-29-parliament-and-debate/2026-10-30-social-contest-primitives-and-kinds.md:65`): *"The legitimacy
of the authority, which is related to a territory in terms of political legitimacy and religious piety, then, can impact the weight/impact of
the authority for a social contest. For example, a territory that places little weight in the words of Church of Solmund may not have a heresy
proceeding that occurs in those lands be biased in favour of Church because the authority vested into the church is weak there."*

**The decision in one sentence.** The draw takes R-36's term, but from no one's ledger: the share of a territory's people bound in public
(a live `commit`) to the authority's own faction (`top.faction`), read off World edges by the owner that already weighs a faction's members
(`faction_q.weight`), scales that authority's regime weight inside `seam/wrappers/sigma.py::_power`; a blend weight at 0 is the L ≡ 1 control
and is identical in the draw to alternative B, so the two alternatives are one build's two arms, not two builds.

---

## 0. What is on the tree (the reading this design composes on)

| what | where (`0370ba3cc`) | quoted |
|---|---|---|
| the authority's weight a proceeding reads today | `engine/season/seam/wrappers/sigma.py:1745-1753` (`_power`) | `return rank + modifier + regime["power"].get(AUTHORITY_BY_FACTION.get(top.faction), 0.0), rank` |
| the regime's weight per authority (realm-wide, no territory) | `engine/season/arrangements.yaml:276-279` (`context: regimes:`) | `crown: {… power: {parties: 0.0, polity: 1.0, church: 0.0, guild: 0.0, none: 0.0} …}`; `theocracy: {… power: {… church: 2.0 …}` |
| who reads `_power`'s first member | `sigma.py:2048` (the arranger's tilt) and `sigma.py:1887` (`Present.power`, handed to the proceeding module) | `tilt = rig * max(0.0, fmath.tanh((_power(w, arr, regime)[0] - _power(w, weak, regime)[0]) / fx.get("power_scale")))` |
| who reads `_power`'s second member | `sigma.py:1989`, `:2000` (precedence: who presides) | `precedence = {x: _power(w, x, regime)[1] for x in bench}` |
| faction → authority | `engine/season/data/rosters.py:1378`; roster `rosters.yaml:4241` (`authorities:`) | `AUTHORITY_BY_FACTION = _load_authority_by_faction(roster_map("authorities", "by_faction"), …` |
| membership, the one route | `engine/season/queries/world_q.py:2789` (`members`) | *"Everyone with a LIVE `commit` to this Proposition. §14.2: "Membership is `commit`."* |
| a faction's weight, residence-weighted, stored nowhere | `engine/season/queries/faction_q.py:210` (`weight`) | *"THE ONE OWNER of a faction's weight: it is a Query, computed on demand and stored nowhere (no `Rung` field, `04` §B.3's "NEVER: any social aggregate")"* |
| that weight already in the draw | `sigma.py:980-992` (`_faction_power_of`) | `mine, yours = faction_weight(w, host), faction_weight(w, theirs)` |
| where a person lives; the territory a rung is in | `world_q.py:2481` (`residence_of`); `world_q.py:3182` (`enclosing_territory`) | *"the first `territory` rung on `rung_id`'s containment walk up (`ancestry`, the one walk; the rung itself included), or `None`"* |
| the F8 re-source (B24.02) | `world_q.py:1340-1347` (`_live_commit_propositions`), `:1350` (`reception`), `:1424` (`proofs`) | *"A World edge, read off the committer's own edge list and in nobody's ledger … so reading it reads no person's ledger: `reception` and `proofs` ask no other."* |
| the F8 row | `architecture/meta/04_CODE_ARCHITECTURE.md:250` | *"the fold may ask the ACTOR'S OWN ledger, through the `PersonInterior` snapshot the act carries, and no other. A Query taking a ledger and an asker who is not its holder still does not exist"* |
| no legitimacy on a Rung | `engine/season/state/carriers.py:1397` | *"S10.1 -- a Rung owns NO social aggregate: no norms, no densities, no reputation, no unrest, no legitimacy. EVERY ONE IS A QUERY"* |
| the cache row | `engine/season/queries/cache.py:1-5` | *"`queries/cache` \| barrier indexes: presence, object-side Tenures, subtree aggregates \| any store, at a barrier only"* |
| the three readers the carry lists as LANDED | `world_q.py:4212` (`opinion_of`), `queries/person_q.py:1261` (`legitimacy`), `world_q.py:6281` (`standing_crossed`) | read at §4 |
| the regime in force | `sigma.py:1683` | `ERA, REGIME, STRIFE = "plain", "crown", "peace"` (a `[HOOK]`: *"No tree field names … the regime in force"*, `:1680-1682`) |

**A reading taken at the design's open** (a scratch probe, not committed: `build_realm(s)` at `0370ba3cc`, `PYTHONHASHSEED=0`, each person's
residence through `residence_of` and `enclosing_territory`, each live `commit` to a `FACTION_BY_PROP` Proposition mapped through
`AUTHORITY_BY_FACTION`). Seeds 0, 1 and 2 read identically (the build is seed-independent): 86 persons, 17 territories, every person in one;
43 persons hold a live faction `commit` (polity 32, church 7, guild 4), and none holds two. Over the BOUND residents of each territory
(§3's denominator): 8 of 17 territories have none bound (the zero-denominator case, 0.5); of the other 9, the polity share is 1.0 in five
(`terr_ALT`, `terr_T14`, `terr_T3`, `terr_T4`, `terr_T8`), 0.87 in `terr_T1`, 0.75 in `terr_T2`, 0.25 in `terr_T9` and 0.0 in `terr_T5`; the church share is 0.0 in seven, 0.07 in `terr_T1` and 0.75 in `terr_T9`. Over ALL residents instead, the
church share is 0.0 in 15 of 17 territories (§3, why the denominator is the bound). That reading counted by authority CLASS; §4's numerator
is now the one faction `top.faction`, so the polity shares quoted here are the class's and are not re-measured by this edit (the church and guild
shares, one faction each, are unchanged).

---

## 1. The two alternatives, and the one taken

The carry names two; P4's own form of the first is a third reading, stated so that it can be refused by name.

| | the alternative | its falsifier (what would show it wrong, or show it is what was built) |
|---|---|---|
| **A** (P4 §3.6, as written) | L is a barrier index in `queries/cache`, built from residents' ledgers (their `opinion_of` the authority), read by the draw as a seat's weight × L | **F8's falsifier:** in a hand-built territory, a deed claim planted in ONE non-party resident's ledger, no edge changed, moves the authority's weight in the draw. Under A it must move; that motion is the breach §2 refuses. **Refused at §2.** |
| **A′** (this design) | L is the share of the venue's territory's people bound in public to the authority's own faction (live `commit` Tenures: World edges, read off no ledger), computed when read and stored nowhere; it scales that authority's regime weight inside `_power` by `1 − k + k·L` | (a) two hand-built territories identical but for one resident's `commit`, at `k > 0`, give the authority's seat different `_power(...)[0]`, and equal ones at `k = 0`; (b) A's falsifier above reads **unmoved** (`==`, never `approx`): the draw does not see a ledger; (c) `_power(...)[1]` (precedence) is equal in every arm: L decides how much an authority weighs in the room, never who presides |
| **B** (the carry's alternative; research file 02 §3.5 as the armature cites it, `2026-10-30-social-contest-armature.md:82`, `:209`) | the draw takes no L term; hostility acts through persons' own later choices (summons obedience, warrant service, a ban's bite) | two proceedings identical but for the venue's territory's congregation give the authority's seat equal power and equal tilt. That is what B predicts, and it is exactly what R-36's own example forbids (*"may not have a heresy proceeding … be biased in favour of Church because the authority vested into the church is weak there"*) |

**Taken: A′, with B as its control arm.** At `k = 0`, `1 − k + k·L` is exactly 1.0 and the draw is B's; so the build is one switch, and
B is not discarded but measured against. The armature already read R-36 this way (`2026-10-30-social-contest-armature.md:82`, row B19:
*"**both, in different channels**: weight × L in the draw (ruled); availability and enforcement through persons' own later acts (`comply`,
`arrest`), no term"*). Shipping B alone would remove a term a Jordan ruling put in the draw; this design does not propose that, so nothing
here overwrites a ruling. Taken by CLAUDE.md §0's step 5 (what the architecture makes clearly right): one owner of membership, one reader
of the authority's weight, one switch whose control is the other alternative.

**What B's channels are on this tree** (so that B is not credited with a carrier it lacks): `verb_table.yaml:231` (`comply`) and `:159`
(`arrest`) are rows; `world_q.leave_referents` (`world_q.py:4763`) and `world_q.joinable` (`:4340`) read the person's own `opinion_of`;
`sigma.py:1032` (`_opinion_hostility_of`) prices an offer of service by it. There is no `evade` or `defy` row (`grep -nE '^  - verb:\s+"(evade|defy)"'
engine/season/verb_table.yaml`: no hit): P4's *summons obedience* has no carrier. Building it is not this item.

**A′ and B meet in play, which is the design's point.** A deed a resident witnesses moves HIS `opinion_of` the faction (his own ledger,
read by his own Query); below `INDIFFERENCE` his own chooser may `leave` (`leave_referents`); the closed `commit` is a World edge; the share
falls; the authority weighs less in that territory's rooms. Every link is a person's own choice or a public edge, and the draw reads only
the last. P4's *"L moves through witnessed deeds"* (§3.6) survives, carried by persons rather than by a cache.

## 2. P4 Q2, by CLAUDE.md §0's ladder: **no**, and the index taken is not a ledger read

**The question** (P4 §11 Q2, `2026-11-01-social-contest-proposal-4-authority-staged.md`, the line beginning `2. **F8.**`): *"May the draw read
R-36's L from a barrier index built from residents' ledgers (`queries/cache`, 04 §A.2)?"*

**The step taken: 4, precedent.** B24.02 re-sourced `reception` and `proofs` so that no draw reads another person's ledger (ED-SC-0040,
option B, `registers/editorial_ledger_sc.jsonl` row 5: *"option B, `reception` and `proofs` are re-sourced from commits"*), and the tree
carries it: `world_q.py:1340-1347`, *"A World edge, read off the committer's own edge list and in nobody's ledger … so reading it reads no
person's ledger"*. A cache built over residents' ledgers and read by the draw is the read ED-SC-0040 closed, routed through a cache (P4's
own critic, finding 16, `…-proposal-4-authority-staged.md:848`, accepted there). So the answer to Q2 as asked is **no**.

**The door the item leaves, taken:** the design shows its index is not a ledger read. A′ reads `commit` Tenures, the very edge B24.02
re-sourced `reception` onto, through `members` (`world_q.py:2789`), and composes as `faction_q.weight` does (`faction_q.py:210`:
residence, not presence; summed `Person.weight`) — a faction aggregate the draw ALREADY reads (`sigma.py:991`, `_faction_power_of`). It is
computed on the ask and stored nowhere, so S-7's *"stored magnitude between barriers"* does not arise and no `Rung` field is added
(`carriers.py:1397`). It uses no `queries/cache` row; if a profile ever asks for one, `cache.py:3` names *"subtree aggregates"* as a
legitimate barrier index, and that is a later item's.

| falsifier for §2 | observes |
|---|---|
| `test_a_residents_ledger_moves_no_authority_weight` `[ASSUMPTION: name]` | a claim planted in a non-party resident's ledger (no edge touched), `k > 0`: `_power(...)` and the tilt `==` before and after. Red means the build reads a ledger and §2's answer is broken |
| a source scan of the new Query | it names `.ledger` nowhere; its inputs are `w.tenures`, `residence_of`, `enclosing_territory`, `Person.weight` |

**Observed on the tree, not decided here** (CLAUDE.md §0, report only what was seen): `sigma.py:1041` reads `_world_q.opinion_of(w, p, host)`
for the SUBJECT of a `retain`-like offer, and `opinion_of`'s regard term reads that subject's ledger (`world_q.py:4272`:
`deed_doers(p.ledger, {"kinds": DEED_KINDS}, p.id)`), inside the single roll's composer. That is a non-actor's ledger reached at the draw,
the shape ED-SC-0040 closed for `reception`. This design does not cite it as a counter-precedent (B24.02 is the later and explicit ruling
on the draw) and does not touch it; it is the orchestrator's to route.

## 3. The L ≡ 1 control arm and the defined cases (copied), as A′ reads them

**Copied (the carry):** *"the L ≡ 1 control arm and the defined cases (an empty territory and a zero denominator read 0.5; NaN is refused,
not clamped; `opinion_full <= 0` refused at load)."*

| case (copied) | A′'s reading | its falsifier |
|---|---|---|
| **L ≡ 1 control** | `k = 0` (`Fixtures.authority_share_step`, `[ASSUMPTION: the name]`; control 0.0): the factor is exactly 1.0 and the Query is **not called** (the control computes nothing, as `standing_band_floors` at its control `()` computes nothing, `fixtures.py:530-531`), so the draw and the realm hash equal the build's parent | the realm content hash at seeds 0 to 2, one and two seasons, at `k = 0` `!=` the parent's (`reading @<parent sha>`): the carry's own *"a built index shows an L ≡ 1 arm with no draw difference at control"* |
| **an empty territory reads 0.5** | a territory in which no person resides (`residence_of` → `enclosing_territory`), and a venue whose walk meets no territory (`enclosing_territory` → `None`), read 0.5 `[ASSUMPTION: the venue above any territory joins this case — basis: P4 §3.6, "L is read at the territory containing the venue, walking ancestry"; revert: 1.0, the regime's weight unscaled]` | a hand-built territory with no resident: `authority_share(...) == 0.5` |
| **a zero denominator reads 0.5** | the denominator is the summed `Person.weight` of the territory's residents who hold a live `commit` to any faction Proposition (`world_q.faction_props`, `world_q.py:3426`); where none does, 0.5. **Measured at the open: 8 of 17 territories.** `[ASSUMPTION: the bound residents, not all residents, as the denominator — basis: an unbound man is no evidence for or against any authority; over all residents the church reads 0.0 in 15 of 17 territories (§0's reading), which is the "unbound" count, not a judgment; revert: all residents]` | a territory whose residents hold no faction `commit`: `== 0.5`; one resident's `commit` added to the authority's faction: `== 1.0` |
| **NaN is refused, not clamped** | the share is a ratio of non-negative sums; a NaN (a NaN `Person.weight`) raises `Unspecified` (`engine/season/gaps.py:44`), and so does any value outside `[0, 1]`; nothing clamps (P4 §3.6: *"`clamp01(NaN)` read 1.0"*) | a planted NaN weight raises; it does not return a number |
| **`opinion_full <= 0` refused at load** | `opinion_full` has no carrier on the tree (`git grep -n opinion_full -- engine references modules`: no hit; it is P3's normaliser, `…-proposal-3-authority-first.md`) and A′ reads no opinion, so the key is not built. Its role, a load-time refusal of a scale that would make the term meaningless, passes to the one number A′ adds: `authority_share_step` outside `[0, 1]` is refused at `Fixtures` load (at `k > 1` the factor goes negative where L is small, which armature row B20 forbids: *"floored at 0"*) | `Fixtures(authority_share_step=1.5)` and `(-0.1)` refuse at load |

L is on `[0, 1]` by construction (armature B20's floor at 0 holds without a clamp), and `1 − k + k·L` is on `[1 − k, 1]`: an authority can
weigh less where it is thin, never more than the regime says, and never less than `1 − k` of it (*"swept small"*, P4 §3.6).

## 4. Which reader of R-36 the build edits: **none of the three listed**; the edit is the reader of the authority's weight

| symbol (LANDED, per the carry) | what it reads | edited by the build? |
|---|---|---|
| `world_q.opinion_of` (`world_q.py:4212`) | ONE person's opinion of a faction, from his own interior and his own ledger (`:4272`) | **no.** It stays the person's own reader, the start of §1's chain; routing it into the draw is alternative A |
| `person_q.legitimacy` (`person_q.py:1261`) | how ONE person `p` reads ONE holder: `stance_toward(p, holder)` plus deed terms over `p.ledger` | **no.** A per-person, per-holder estimate (R7; B33.51 deposits a ruling's deeds where it reads), never a territory's; reading it for the room's residents is A again |
| `world_q.standing_crossed` (`world_q.py:6281`) | the question a standing crossing raises, *"IT READS AND WRITES NOTHING ELSE: `p`'s own ledger, the log's id set, and the one record"* | **no.** It is a question to one person, not a weight |

**The build's edit set, by symbol** (HELD on this file's merge):

1. NEW `engine/season/queries/faction_q.py::authority_share(w, faction, territory) -> float` `[ASSUMPTION: the name — basis: the word
   *legitimacy* already names `person_q.legitimacy`'s per-person reading, and one word for two quantities fails CLAUDE.md §4's word rule;
   this Query is a share of public membership]`, beside `weight`, on `weight`'s inputs: each person once, his `Person.weight`, his
   territory `enclosing_territory(w, residence_of(w)[pid])`; numerator the bound residents committed, through `members`, to the authority's
   own `top.faction` (the faction `_power` already reads, `sigma.py:1753`), not to any faction of its class; denominator §3's. `[ASSUMPTION:
   the authority class is too coarse to measure political legitimacy — basis: `AUTHORITY_BY_FACTION` (`rosters.yaml:4257-4266`) maps seven
   factions (Valorsmark, Hafenmark, Varfell, Löwenritter, Restoration Movement, Altonia, Schoenland) all to `polity`, so a territory wholly
   bound to the Restoration Movement would read L = 1.0 for a crown court; revert: the class numerator, which reads exactly that.]` A Query:
   no `TRACE` write beyond what `members` already traces, no field, no cache. Not a second carrier: the carrier is the `commit` Tenure
   (`members`: *"THIS IS THE WHOLE OF MEMBERSHIP AND THERE IS NO SECOND ROUTE"*); this reads it. Why not `weight` summed over an authority's
   factions: the class is the coarse reading just refused, and a man committed to two factions of one class would count twice; reading one
   faction counts each person once with no argument about it.
2. `engine/season/seam/wrappers/sigma.py::_power(w, pid, regime, territory=None)`: its regime term
   `regime["power"].get(AUTHORITY_BY_FACTION.get(top.faction), 0.0)` multiplied by `1 − k + k · authority_share(w, top.faction, territory)`,
   the Query skipped at `k = 0`; `rank`, `modifier` and the second member (precedence) untouched. Call sites: `:2048` (the tilt) and
   `:1887` (`Present.power`) pass the venue's territory (`_Sitting` gains it; `proceeding_input` holds `venue`); `:1989` and `:2000` read
   `[1]` only and pass none.
3. `engine/season/data/fixtures.py`: `authority_share_step = 0.0` (control), a NUMBER row in `hole_register.yaml` graded `assumption`,
   swept `0 / 0.25 / 0.5`, shipped `0.25` `[ASSUMPTION; Jordan to correct; revert: 0.0, which is alternative B — basis: P4 §3.6 "swept
   small"]`, refused at load outside `[0, 1]`.

**What the build changes in computed play, read before it is built.** The live regime is `crown` (`sigma.py:1683`), whose `power` row gives
`polity: 1.0` and `church: 0.0` (`arrangements.yaml:277`). So at the shipped step the build moves only polity seats' power, by the polity
share of the venue's territory (§0's reading: 1.0 in five territories, 0.87, 0.75, 0.25, 0.0, and 0.5 in eight). **R-36's own example, a
church-weighted hearing in a land of thin piety, is unreachable on this tree with or without L**: the church weighs 0.0 under the crown and
no carrier names another regime (`sigma.py:1680-1682`'s `[HOOK]`). The build's test reaches it by passing the `theocracy` row
(`arrangements.yaml:278`, `church: 2.0`) to `_power` directly; the realm reaches it only when the regime gets a carrier, which is not this
item. That is stated, not hidden: the build is R-36's mechanism, and R-36's example in play waits on the regime.

| falsifier for §4 | observes |
|---|---|
| the build's diff | touches none of `opinion_of`, `legitimacy`, `standing_crossed` (`git diff --stat` names none of their files' hunks at those symbols) |
| `test_a_thin_congregation_weakens_its_authority` `[ASSUMPTION: name]` | the `theocracy` row passed to `_power`; two territories differing only in residents' church `commit`s; the church arranger's tilt over a crown party is lower where the share is lower at `k > 0`, equal at `k = 0` (`assert checked >= 1` over the pairs it builds) |

## 5. The build, held

- **WHERE:** `engine/season/queries/faction_q.py` (`authority_share`); `engine/season/seam/wrappers/sigma.py` (`_power` and its two
  power-reading call sites, `_Sitting`); `engine/season/data/fixtures.py` (`authority_share_step`); `engine/season/hole_register.yaml`
  (one NUMBER row); NEW `engine/season/tests/test_sc_authority_share.py` `[ASSUMPTION: the file name]`, game-state, lane `season_loop`.
- **TESTS, written first and read red:** §2's ledger falsifier, §3's five cases, §4's thin-congregation test, and the control:
  `test_the_control_arm_moves_no_draw` (`k = 0`: `_power` equal to the parent's formula over every seated person of a hand-built hearing).
- **GATE:** the new file passes; the realm content hash at seeds 0 to 2, one season, at `k = 0` equals the parent's (`reading @<sha>`);
  at the shipped step it moves (declared) and is quoted; `python -m engine.season.harness.register --check` counts not risen.
- **HASH MOVERS at the build:** at `k > 0`, every computed sitting with an arranger's tilt or a seated polity person in a territory whose
  polity share is not 1.0. Declared then; none at this design step.
- **GLOSSARY at the build:** *authority share* (or the name the build takes): "the share of a territory's people bound in public to the
  authority's own faction, as a parish counts its congregation".

## 6. Assumptions and what is left to decide

Each `[ASSUMPTION]` above stands with its revert. Content, listed for Jordan as content and not as a ruling (D-19): **who is bound at the
realm's build.** At the open only 7 of 86 persons hold a church `commit` (§0); the share is therefore thin almost everywhere by the build's
authoring, not by any play. A congregation is content, as P4 §3.6's *"Content owed: a Church goal that engages `solmund_orthodoxy`"* was
under A.

**No `needs_jordan` decision survives CLAUDE.md §0's ladder.** P4 Q2 is answered by step 4 (B24.02). The choice between A′ and B is
answered by step 5 (one switch whose control is B), and the ruled draw term (R-36, read as armature B19 reads it) is kept, so no ratified
canon is overwritten. The shipped step is a swept number with a control, the tree's ordinary `assumption` grade.

