# A first set of content

## Status: PROPOSED (2026-12-23). Lane: IN. Every row is `[ASSUMPTION; medium; Jordan to correct]`. None has been built or loaded.

## 1. Cards

| card | family, scale | where it may fall | what changes | who learns | who answers, and how | needs first |
|---|---|---|---|---|---|---|
| Drought | weather, territory | farming territories not already in a bad spell | the region's year turns poor; no direct loss | the territory | holder: `transfer`, `exchange`; residents: `petition` | a way to set the year's spell |
| Storm on the quay | weather, settlement | a harbour town | the harbour's condition falls a band; travellers are held up, for as long as the time model says | the town | holder: `restore`; the stranded: `interview`, `tell` | `restore` chosen again; the time model (PR #769) |
| Rot in the granary | weather, settlement | stores above two seasons' need | a fifth of the grain is lost | those present | the keeper: `conceal`, `tell`, `transfer`; a visitor: `examine` | nothing |
| Hard winter | weather, duchy | northern territories | journeys are slower; by how much follows the time model | the duchy | commanders: wait, or `march` regardless | the time model (PR #769); an announced reach for the duchy |
| Hearth fever | disease, household | a hungry household | those in it worsen one step | the household | kin: `tend`; its head: `move` | someone with the healing skill |
| Camp flux | disease, community | a garrison | bodies worsen; the garrison's numbers fall | the garrison | captain: `discharge_troops`, `tend`, `march` | nothing |
| Failing together | tear, territory | territories bordering a broken site | nothing further: it names the pattern the spread has made | those who stand at two such places | `examine`, `research`; Church: `open_case`, `utter` | the source and spread switched on |
| The Katepano is instructed | outside, realm | the envoy in place and free | the envoy learns of a demand: tutors for Prince Torben (`canon/03_canonical_timeline.md:141`) | the envoy | envoy: `tell`, `issue`, `conceal`; Crown: `convene`, `comply`, `evade / defy` | news to one person |
| The Schoenland ship is late | outside, settlement | a trading harbour | expected goods do not arrive | the town, the factor | factor: `tell`, `lie`; holder: `exchange`, `dispatch` | an office or second person for Schoenland |
| Unpaid garrison | strife start, community | one garrison, at the start | its captain knows a due was never paid, and aims against the payer | the captain | `petition`, `conspire`, `release` | seeding a fact |
| The old forgery | strife start, household | two families, at the start | one person knows a charter was forged and who gains | that person | `tell`, `open_case`, `conceal`, `forge` | seeding a fact |

The Southernmost, which the tear cards and travellers draw on:

| place | what an ordinary character can do there | what it costs | needs first |
|---|---|---|---|
| a locked city | `examine`, `research`, then `tell` what was found | the Church may make a case of it | the place on the map |
| snapped ground | pass through with `move` | the body worsens | harm on arrival |
| oscillating ground | `surveil`, `examine` | the body worsens; little is retained | the spread starting here |
| the gate camps at Oastad and Stillhelm | `interview` those who come back; `move` on | nothing | the two camps |

## 2. Offences

Only deeds the game can commit; there is no act of stealing. The court is chosen by the judge's seat, not by
this table. Sentences are limited to what the game can perform: detention, a ban on office and oaths, an
oath of service.

| offence | the event on record | civil / Church sentence | note |
|---|---|---|---|
| forgery | `record.forged` | detain / ban | covert: someone must find it |
| destroying a record | `record.destroyed` | detain / ban | |
| damaging a building | `site.damaged` | oath to repair / oath | the oath names the site |
| laying waste | `site.ravaged`, `rung.razed` | detain / ban | a crime only outside a declared war |
| killing | `person.died` with an act behind it | detain / ban | never for illness |
| wounding | `body.changed` by a fight, not an accepted challenge | oath / none | |
| unlawful holding | `person.captured` with no warrant | detain / ban | |
| defying a lawful order | `compliance.withheld` | oath / ban | the charge names the order |
| resisting arrest | `arrest.resisted` | detain / none | |
| conspiracy | `plot.joined` | detain / ban | needs a witness inside |
| false identity | `cover.assumed` | detain / none | |

## 3. Orders

| order | names | obeyed when | scale |
|---|---|---|---|
| carry word | person, message, recipient | the recipient holds the message | person |
| send grain | from, to, amount | a matching `transfer` is made | settlement |
| remit a due | place, one season | the due is not taken | territory |
| mend | building | it is restored or worked | settlement |
| attend | person, date | they are present at the sitting | duchy |
| bar the road | place, one season | arrivals are turned back (no such effect exists yet) | community |
| muster | commander, place | the army stands there | realm |
| arrest | person, offence | the arrest is made | any; the only order that licenses arrest |

Refusing any of them is `evade / defy`, recorded as a refusal of that deed.

## 4. Occasions

| occasion | who has it | when | answered by |
|---|---|---|---|
| dearth | holder of the place; a resident | they know the harvest failed and the stores will not last | `transfer`, `exchange`, `issue`; `petition` |
| waiting case | the case's own judge | a case has no date | `convene` |
| the bench | a judge at a sitting | the date has come | `determine`, `speak` |
| accusation | a judge | they know of an offence in §2 | `open_case` |
| summoned | accused, witness | they learn the date | `speak`, `tell`, `move` |
| charged | the person ordered | they hold an order of §3 | the act it names |
| instructed | an envoy | they hold an instruction | `tell`, `issue`, `conceal` |
| sickness | kin; holder | someone beside them worsens | `tend`; `issue` |

`[ASSUMPTION: the stores "will not last" below a set number of seasons' need — the number is new and yours]`
