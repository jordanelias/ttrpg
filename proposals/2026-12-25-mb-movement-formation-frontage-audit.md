# Movement, formation and frontage in mass battles: an audit of the mechanics as they stand

## Status: PROPOSED (opened 2026-12-25, lane MB). Part 1 of several. Reference only: it resolves nothing at runtime, it builds nothing in game code, and merging the pull request that carries it ratifies nothing in it. IN PROGRESS: this head was pushed first, by instruction; the findings follow in later commits.

## 0. The request, in Jordan's words

Received 2026-12-25 (23:26 UTC), verbatim. This is the design intent the audit measures the engine against. Nothing
below this section may soften it to fit what the code does or what a source says; where the engine or the evidence
disagrees with a statement, the report says so beside the statement.

> Movement work: return to Fable for a comprehensive audit of the movement/formation/frontage mechanics as they currently stand.
>
> Ensure you are considering that (1) each unit cell has its own facing even though the unit itself has its own centroid facing, which determines the general orientation of all cells in the unit and represents the command direction; (2) units have their front cells being supported by cells behind them, which means front cells continually get their troop count 'healed' at expense of supporting cells losing troops; (3) this means that if a unit is engaged with another unit, then all of the troops cells are actively turning towards the engaged cells in their unit; (4) consequently units that are engaged on multiple sides are consequently trying to 'heal' their fronting cells from a reduced pool of support cells; (5) a unit that is fronted on opposite sides, then, is being pulled in opposite directions for 'healing' from the support cells; (6) the more points of contact that a unit has with an opponent, the more points that stress the supporting cells; (7) the further apart these points of contacts, then, the more the unit will suffer a penalty in being able to defend itself because the ability to coordinate 'healing' from support cells is further stressed; (8) consequently a pincer attack on a unit has the biggest negative impact; (9) individual cells that are part of a troop that is currently engaged are not able to instantaneously change their facing upon engagement due to command/coordination; (10) there is a ripple effect of troops needing to re-orient when facing multiple points of contact, which means that attacking from side or from behind has a period of time on top of the unit support cell stress whereby they have a specific advantage against the cells in which they have contact.
>
> This means that you need to consider individual troop cell facing and relationships, the troop unit facing and orientation as a whole, the locations of all points of engagement, and how troop cells that are not directly in contact with an opponent are instead serving for troop rotation.
>
> Further, you need to consider that the unit cell is not a 100% static block in shape. An Arrowhead formation, for example, will not only fight from the very front cell--that is just the first point of contact. Units will have their cells, as time progresses in conflict, move to support and engage the surrounding troop while ensuring that they very roughly keep enough depth in their shape to ensure troop rotation and support
>
> Please refer carefully to academic military work as well as military war games/board games/simulations as to the holistic and granular impacts on frontage, points of engagement, surrounding, formation sides, troop support, troop rotation, replenishing troops, etc.

Two further instructions followed the same evening, verbatim:

> For open rulings, have Opus carefully review against academic research, war games, historical military battles, and logical analyses of cells and units. Unshallow repository to find more context about overall direction of mass battle

> Opus to decide on my behalf based upon what makes sense

So the questions this audit and pull request #923 had held for Jordan are decided here, by an Opus reviewer, on that
evidence, and recorded as rulings by delegation. Each remains his to reverse.

And a clarification, while the audit was running, verbatim:

> I never said splits apart--just that it gets increasingly strained and hollowed out

It governs how statements 4 to 8 are read throughout: a unit engaged on more sides, and on sides further apart, has
its support increasingly strained and its body hollowed out. Nothing in the statements says the unit, or its supply
of men, divides into parts. Where a working paraphrase of this audit said "pulled apart" or "split", it was the
auditor's wording and is wrong; the research briefs' section headings that use it are to be read in this sense.

### How the statements are numbered in this report

| # | the statement, shortened only for reference (the words above govern) |
|---|---|
| S1 | each cell has its own facing; the unit has a centroid facing that sets the general orientation of its cells and is the command direction |
| S2 | front cells are supported by the cells behind them: their troop count is continually replenished at the supporting cells' expense |
| S3 | when a unit is engaged, all of its cells are actively turning toward the engaged cells |
| S4 | a unit engaged on several sides replenishes its fronting cells from a reduced pool of support cells |
| S5 | a unit fronted on opposite sides is pulled in opposite directions for that replenishment |
| S6 | the more points of contact, the more points that stress the supporting cells |
| S7 | the further apart the points of contact, the greater the penalty to the unit's defence, because coordinating replenishment is further stressed |
| S8 | a pincer attack therefore has the biggest negative impact |
| S9 | cells of an engaged unit cannot change facing instantaneously on engagement, because of command and coordination |
| S10 | re-orienting toward several points of contact ripples through the unit, so an attack from the side or behind has, for a time and on top of the support stress, a specific advantage against the cells it is in contact with |
| S11 | a unit is not a static block: after first contact (an arrowhead's point is only that) its cells move to support and engage the surrounding enemy while roughly keeping enough depth for rotation and support |

## 1. Scope and method (to be completed with the findings)

- **What is audited:** `main` as it stands (`25ad388a` when this head was written), by running hand-built fields with
  controls on `modules/mass_battle/`. For each finding the report says whether the two open pull requests that touch
  this ground, #923 (movement and routes) and #919 (new units, a second weapon's cost), change it.
- **What is built:** nothing in game code. Measurement scripts are instruments, hand-run and in no gate.
- **Research:** the public web only, no connectors; each source cited with how much of it was read.
- **One adversarial critic** reads the report before it is shown (CLAUDE.md section 0).
