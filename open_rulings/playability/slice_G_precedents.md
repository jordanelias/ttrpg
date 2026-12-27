# Slice G: videogame precedents on granularity and abstraction

**Tags.** [DEV] developer statement I read in the text · [DEV-s] developer statement seen only as a search snippet or press quote · [REVIEW] · [COMMUNITY] · [SUITE] from `research/game_precedent_suite/` (not re-checked) · [M] from memory, unverified.
`S:<app>/<gid>` = `https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/<gid>` (developer's own post).

**The existing suite already covers** what about 70 games *support* (production chains, stockpiles, crafting, designers, auto-resolve: `tables/`, `tutorials/`, `THROUGHLINES.md` §1-2, primitives P20-P22, P35, P36). It does not collect developers' stated reasons for cutting or adding detail, which is what this file adds. I used the Steam feed; it is not all of any studio's writing.

## Precedent table

| game | domain | how abstract | what the player customizes | outcome / lesson | source |
|---|---|---|---|---|---|
| Hearts of Iron IV | resources for production | Resources are a flow into factories, not stockpiled; shortage cuts a line's output | which lines get factories | A material gates a *rate*, with no inventory to manage | [DEV-s] dev diary 24, https://forum.paradoxplaza.com/forum/threads/hearts-of-iron-iv-24th-development-diary-11th-of-september-2015.881207/ |
| HoI4 | tank designer (1.11) | chassis + modules; reliability acts as a budget; cost counts | role-specialised designs | Devs: ship designer was "encouraging too many generalist designs"; tanks should force trade-offs among mobility, firepower, protection, plus cost and reliability | [DEV] S:394360/4074045878068843938 |
| HoI4 | division templates (2026) | a grid of battalions; one template, many divisions [SUITE T07] | composition | Redesign put combat width in the grid and added shift-click fill "to reduce unnecessary clicking" | [DEV] S:394360/1833334318568855 |
| Crusader Kings III, Silk & Silver | trade goods (2026) | 40+ goods, grouped into substitutable categories | routes; a "primary good" | "it doesn't really care whether it gets grain, millet, or rice. What it really wants is cereals… the right level of abstraction" | [DEV] S:1158310/1832065502823661 |
| same | who sees which grain | landed dukes get automatic "distribution routes" moving all basic goods (grain, iron, wood, stone) at no capacity cost; merchants get the fancy goods | rulers: tolls; merchants: routes | Detail follows the role: the ruler's basics are automatic, the specialist plays them | [DEV] S:1158310/1842212951313198 |
| Victoria 3 | war | no map units; armies assigned to fronts | strategy, commitment | Stated reason: economy-and-politics game; "a higher level of decision-making" | [DEV] S:529340/4186652991110070918 |
| Victoria 3 1.5 | war, revisited | discrete formations and mobilisation options added | formation composition | Many fronts had led to "mandatory micromanagement… which defeats the design goal"; goals were Agency ("degree of control the player feels"), Depth, Visuals | [DEV] S:529340/5127964289173036151 |
| Victoria 3 (2025-26) | trade, commanders, navy | trade made autonomous; fewer, weightier commanders; ships become individual objects, not "manpower packages" | policy levers; ships | Trade rework liked for "removing the micromanagement aspect" while keeping strategic tools; detail added and removed in one plan | [DEV] S:529340/1803527891737766; 1826992588593407 |
| Stellaris 4.0 | population | single pops grouped; groups give Workforce; the planet produces | species traits, policies | Main reason was late-game performance; streamlining secondary | [DEV] S:281990/1791580425962120 |
| Stellaris 2.2 | planet management | tiles replaced by districts; forced sector automation removed | planet specialisation | Automation had been mandatory only so players would not "make themselves miserable" on tiles; fixing the grain removed the need | [DEV] S:281990/2450411965551681400 |
| Stellaris 4.5 | ship design | auto-designer steered by doctrine / weapon / defence policies | a preference, or the full designer | A policy-level dial between designing every ship and accepting defaults | [DEV] S:281990/1844115010503624 |
| Civilization VII | builders, settlements | builder units removed, growth improves tiles; Towns have no production menu | town specialisation (locked for the Age) | "rulers of an empire making important choices, not a servant tied down to micromanagement duties" | [DEV] S:1295660/6148070194801570719; player reaction mixed [COMMUNITY] |
| Age of Wonders 4 | hero item crafting | parts ("infusions") under a 5-point budget; **one** crafting currency; rare materials unlock and strengthen infusions | item type, infusions, name | Deep customisation over a one-number economy | [DEV] S:1669000/5288974951221376837 |
| Age of Wonders 4 | race traits | point-buy | traits | Arbitrary slot limits "got in the way of the player having fun" and were cut | [DEV] same post |
| Bannerlord | weapon smithing | parts: blade, guard, grip, pommel [DEV-s https://www.taleworlds.com/en/Games/Bannerlord/Blog/32]; stats from physical properties; stocked materials and stamina [M] | parts and sizes | Devs wanted distinct weapons without hidden random variables | [DEV] S:261550/2486412956101626038 |
| same | the economy around it | | | Complaints: part-unlock grind, charcoal/wood steps, stamina | [COMMUNITY] https://steamcommunity.com/app/261550/discussions/0/2958293022030867166 |
| Total War: Warhammer III | one lord's body | body parts carry stats and abilities | the Daemon Prince only | Parts customisation confined to one marquee character, not the armies | [DEV-s] https://warhammer-community.com/2022/01/19/build-your-own-daemon-prince-to-bring-a-personal-touch-to-the-end-times-in-total-war-warhammer-iii |
| Total War: Pharaoh | economy | food, wood, stone, bronze, gold in place of one treasury | trade, allocation | Scarcity praised; a reviewer lists it as tedious. No developer reason found | [REVIEW] https://game8.co/articles/reviews/1130 |
| Mass Effect 1→2→3 | inventory | cut entirely in 2; upgrades automatic; a refined mod system back in 3 | 3: weapon parts | Producer: feedback called options "too cumbersome, so we totally removed them"; "might have cut a little too deep" | [DEV-s, press] https://www.videogamer.com/?p=33888 |
| XCOM: Enemy Unknown | tactical economy | time units and many attributes → two actions | classes, abilities, loadout | Time units "got in the way of people treating their squads as a team" | [DEV-s] https://gamingbolt.com/aftermath-xcom-enemy-unknown-interview-with-jake-solomon · [REVIEW] https://www.gamedeveloper.com/design/a-deep-dive-into-xcom-and-xcom-2 |
| Battle Brothers | settlement wealth | a single wealth rating **replaced by** concrete attached sites (wheat fields, iron mines) that can be seen and burned | raid or protect sites | "An abstract wealth rating… often isn't transparent enough to explain why a settlement is doing poorly" | [DEV] S:365360/371903707728613582 |
| Battle Brothers | company supplies | pooled food, tools, ammo, medicine; tools repair all gear | gear on each man | A carry cap was added so the pools stay a consideration | [DEV] S:365360/424810855069972099; [SUITE T02] |
| Manor Lords | militia arms | item-level: weapons come from stock, a shortage shrinks the unit | what workshops make | Item chains are tolerable at village scale (squads ≤36) | [SUITE R3b, S2 grade] |
| Frostpunk 2 | city scale | buildings → districts, days → weeks | districts, laws, factions | "a change of scale was needed to support the core themes"; a reviewer felt less attached to the city | [DEV-s] https://www.pressreader.com/australia/edge/20231102/282724821617910 · [REVIEW] https://pcgamer.com/games/city-builder/frostpunk-2-review |
| Unicorn Overlord | squad design, auto battle | combat resolves itself | formation, leader, gear, per-character Tactics list, with outcome preview | All the granularity sits in preparation | [SUITE T19]; [DEV-s] producer on automatic combat, https://www.invenglobal.com/heroes/articles/18795/developer-interview-inside-unicorn-overlord-a-chat-with-producer-akiyasu-yamamoto |
| Total War, Bannerlord, Jagged Alliance 2, KoH II | lower-scale battle | play it or auto-resolve | pre-battle placement | Delegation is optional beside a played battle; CK3, Dominions and Oriental Empires offer no play at all | [SUITE THROUGHLINES P35] |
| Alpha Centauri → Beyond Earth | unit workshop | designs from components | chassis, weapon, armour, ability [M] | Successor team: a favourite whose design "could have been improved" | [DEV-s] https://pcgamer.com/civilization-beyond-earth-interview-everything-you-need-to-know-about-the-new-factions-aliens-technology-and-more/4 |

## Patterns that recur

1. **Keep the choice, delete the bookkeeping under it.** AoW4 forge (parts + one currency); HoI4 (designs over flow resources); Battle Brothers (gear per man, pooled tools). *Counter:* Manor Lords and Dwarf Fortress [SUITE] make the item chain the game, at small headcounts.
2. **Abstract the quantity, keep the cause visible.** Battle Brothers replaced a wealth number with places on the map; CK3 names categories, not every grain. A proxy fails when the player cannot say why it moved or what to do about it. *Counter:* Civ VII folds builders into growth and players act on the growth number.
3. **Automation the player is forced to use marks the wrong grain.** Stellaris removed mandatory sectors once tiles went. Victoria 3's abstraction of armies produced its own micromanagement through front splitting. *Counter:* CK3 distribution routes and Victoria 3 autonomous trade are forced automation that was welcomed or intended, where the automated thing was never the role's choice.
4. **Cutting for tedium overshoots when it takes the choice too.** Mass Effect 2 → 3; Victoria 3 adding formations. *Counter:* XCOM's time-unit cut held; its devs replaced the resource with sharper choices rather than removing them.
5. **Customisation needs a budget and a trade-off, or designs converge.** HoI4 (reliability, cost; fewer generalists); AoW4 (infusion points; unequal traits in equal slots was a fault). *Counter:* AoW4 also cut limits that existed only for flavour.
6. **Design once, apply many.** HoI4 templates, Unicorn Overlord tactics, Stellaris ship designs and policies, Alpha Centauri workshop. *Counter:* Bannerlord smithing makes single items by hand, which suits a hero's sword and not an army.
7. **Grain follows the role and scale the player is acting in.** CK3 ruler vs merchant goods; Warhammer III parts only on the hero; optional auto-resolve. *Counter:* Frostpunk 2 moved the whole game up a scale and lost some attachment.
8. **Model only what reaches the player's mind.** Tynan Sylvester (RimWorld): "anything in the Game Model that doesn't copy into the Player Model is wasted"; "Choose the minimum representation that supports the kinds of stories you want to generate", illustrated with food modelled as anything from every foodstuff down to nothing [DEV] https://tynansylvester.com/2013/06/the-simulation-dream/. *Counter:* the same essay allows cheap detail that affects nothing else ("hair") as flavour.

## Direct bearing

**Timber and ore for a smithy.** No precedent found where a strategy game spanning grand scale asks the player to hand specific materials to a specific smithy for a specific weapon. The nearest item-level cases are village or warband scale (Manor Lords, Bannerlord), and Bannerlord's material layer draws complaints [COMMUNITY]. Candidate rule:
- no per-smithy material stocks or recipes;
- a material appears only if it is (a) a place that can be held, raided or lost, or (b) an unlock that changes *what can be designed* (AoW4 Magic Materials);
- its effect is a rate or availability gate (HoI4), a cost term, or both, shown with its cause ("no iron: heavy arms slower").
Risk in the other direction: collapsing everything into one Prosperity number repeats Battle Brothers' opaque wealth rating unless the screen says what moved it. A repo grep shows `timber` and `ore` among site yield kinds (`engine/season/hole_register.yaml:2070-2071`, a register note; not run) and no smithy; other slices own the code.

**Weapon primitives.** Supported, with limits: few part slots (Bannerlord four); each part moves a number the resolver reads and the player is shown; a budget or cost so no design dominates (HoI4, AoW4); one pooled cost rather than part-by-part materials; no unlock grind (the Bannerlord complaint). Spend the depth on named people's weapons; a troop type takes a design once. What would overturn: a probe showing the combat resolver cannot separate the designs, in which case the parts are decoration.

**Unit design.** Supported as reusable templates: composition, kit design, and a doctrine or order list (HoI4, Unicorn Overlord), with a ready default and a coarse preference dial for players at grand scale (Stellaris 4.5), plus auto-resolve beside play. Show the consequence inside the editor (HoI4 width indicator, Unicorn Overlord preview). Avoid: a design per unit instance, or a designer whose output only ever averages into one strength number.

## Not found / not checked

- TaleWorlds' own reason for the smithing **material** economy; the 2017 crafting blog page returned 403 (parts list is from a search snippet).
- Paradox forum pages did not load; Paradox claims rest on the Steam copies, HoI4 diary 24 on a snippet.
- No Creative Assembly statement on the multi-resource economy or on reducing supply lines; no Master of Orion 3 developer postmortem.
- No developer statement found on cuts in Romance of the Three Kingdoms, Field of Glory, Dominions, Ogre Battle or Dwarf Fortress; not searched deeply. No GDC talk was watched; XCOM and Mass Effect rest on press reports.
- Why Battle Brothers pooled tools and ammo was not found.
- The tree is now at `c9313b64`, not the brief's `303638db`; I edited nothing.
