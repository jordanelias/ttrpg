# Three rulers: for whoever builds it

## Status: PROPOSED and HELD, 2027-01-01, with `00_FOR_JORDAN.md`. Reference; resolves nothing at runtime. Building is paused. Every number is an assumption, for Jordan to correct.

Nothing here names a person in code. The three must come out of the rules everybody is under; what differs is their rows.

## 1. What was run

`main` at `36b94e3c`. Worlds 0 to 3, four seasons (`storybar.drive`, arm `off`, `PYTHONHASHSEED=0`). The trial: worlds 1 and 2, two seasons, on a copy of the repository with only the rows of section 2 changed; its control is the same two worlds' first two seasons. Scripts and run files were not kept.

| reading | result |
|---|---|
| `church_influence` at each close | 33, 38, 43, 48 in all four: the season cap, every time |
| wars, demands, towns seized, battles won | 0 |
| acts of the three on or toward an Altonian of the cast, and the reverse | 0 |
| Duchess: `compliance.given` / `withheld` | 0 / 63 |
| Duchess: `commitment.made`; papers of terms declined | 0; 71 |
| pleas put to the King / granted by him | 60 / 10 |
| likeness of one ruler's mix of acts across worlds (1 is identical) | 0.88, worlds 1 to 3 |
| the same between two rulers | 0.36 to 0.43, worlds 1 to 3 |
| trial, Duke against Duchess | 0.22 before, 0.77 after |
| trial, Duke's lies in two seasons | 41 and 15 before; 4 and 2 after |

World 1 is the case to keep: `motion` by the Duke (season 2), carried, the Confessor strips the King, `succeed` by the Queen, and the Duke's own `succeed` refused.

**What this does not show.** Four worlds and one year. The blind reader (one reader, once) saw counts of acts, not a telling, and the sheets covered only these three. The trial's weights were one guess at each person.

## 2. Who they are (rows only)

`references/npc_registry.yaml` (`goals`, `beliefs`, pursuits) and `engine/season/npcs.yaml` (`concerns`, `second`, `met`, `lines`).

| | today | would read |
|---|---|---|
| King, aims | "...by never flinching", held as a grudge against the Duchess; Torben | *Keep the realm whole and the last word in it mine*, for the realm; Torben, unchanged |
| King, temper | virtue .45, stability .30 | stability first; some wealth, reputation and learning, which make a person flexible and practical; virtue kept small, for the doubt canon gives him |
| King, house | does not hold `goal_crown_realm_united`: it has no object, so nobody is committed to it, though its deeds weigh | as it is |
| Duchess, aims | against the King; against the Confessor | against the King until she holds the throne; the second becomes *the Church serves my claim and does not judge it*, with no standing side for or against the Confessor |
| Duchess, temper | stability .50, justice .30 | reputation, stability and learning |
| Duchess, refusals | conspire, forge | forge (Jordan's choice 1) |
| Duke, aims | against Cardinal Tormann (for "expel the Church"); for the Queen (for "break the caste") | *take the throne*, against the King until he holds it; then against the Church |
| Duke, temper | justice .35, individuality .30 | individuality, justice, honour: stiff in his beliefs |

**The trial says this alone fails**, and two things went wrong that a rebuild must watch. The King's new temper made him lie far more and put both dukes under warrant. In world 2 the Duke accepted terms that made him, briefly, a member of the Church.

## 3. The gaps

| | what is missing | what would be built | cost |
|---|---|---|---|
| **A. Steps toward the throne** | `goal_hafenmark_dynastic_assertion` and `goal_varfell_takes_the_crown` have as object the house's *own* seat, and `goal_deeds: rule` lists only oaths and harms to whoever sits there (`goals.yaml`, `rosters.yaml`) | add to `rule`'s lists a vote, a judgment and a blessing for the claimant, and a claim made. Unseating the King is not a step by itself: `07_axes.md` has it that hurting one house is no help to the others. First check that each kind records for whom it was done | rows, and one field if a kind does not |
| **B. Favour that follows use** | `person_q._cause` already turns what someone's deeds did for one's house into regard, once A gives it something to read. But regard lands on the person, and the Duchess starts with set grudges (`goal_hafenmark_church_influence_suppressed`, `stance: -1`, and her relation to Cardinal Olafsson) | that ambition reworded as in section 2, with deeds both ways; a deed done by right of a post also laid at its house, which is change H of `../2026-12-30-character-feeling/05_factions.md`, already approved | H as planned; one goal row |
| **C. "Against the Church's power" and still helping it** | Jordan's axis has Hafenmark strongly against the Church's power. Gifts to the Church lie on no ambition's list today, so they cost her nothing; if they come to feed its influence, they will | nothing now. When influence is rebuilt, a gift must not count against her while it is serving her claim | settle with the Chronicle session |
| **D. A refusal with a whom or a what** | `lines` names acts only (`choose.strike_scruples` compares the verb) | a line may also be an act with a person's house, or with what the paper binds one to do: the Duke, no terms from Altonia; the Duchess, no oath to or troops of anyone outside the realm | one comparison, and the loader's check |
| **E. The Church's influence** | every proclamation by a churchman adds 1, so the cap is all that shows | owned by the Chronicle design (`ED-WR-0129` onward): count land, cases and dismissals, not proclamations | not this card |

A house follows its ruler by the approved reckoning: when its record has gone against an aim for two seasons, whoever speaks for it holds to it or says the new thing (`05_factions.md`, section 3). Nothing more is needed here.

**Waits on planned work:** grants as offers, and not the same terms to all (pull request 1100, held); MOTION; WAR AND PEACE; Altonia's envoy cards (SITES); PACTS; the obeying rule (`08_to_obey.md`). Order: A, then the rows of section 2 *with* B, then D.

## 4. Wrong if

Three worlds or more, four seasons, unless a row says otherwise.

1. **Who is who.** A reader given a year of deeds, in sentences, names and ranks removed, cannot name each ruler *and point to a deed that shows the aim*. Sorting them into three is not enough: today's game passes that.
2. **Swapped aims** (the control). Give the Duke the Duchess's aims and refusals and leave his temper: if the reader still calls him the Duke, it is habit that shows and not aim.
3. **The Duchess and the Church.** Two copies of one world, the Church's court finding for her in one and against her in the other. Her dealings with the Church next season are the same in both; or she is never seen to do both in any world.
4. **An empty throne.** Unseat the King by hand. One season later the Duchess and the Duke have each done nothing about it.
5. **Altonia.** The same offer put to all three gets the same answer, or the Duke accepts more than about one time in ten.
6. **The King.** His nearest ally is the same house in every season of every world; or he ends as often at war with both dukes as with neither.
7. **After a loss.** Take a town from each: all three do the same next, or any of them does nothing about it for two seasons.
8. **No favour.** Any of the three outlasts other rulers in every world, or a rule is found that reads who they are.
9. **Everybody else.** With A to D in, no other named person's favour ever follows use.

## 5. Conflicts

| | taken here |
|---|---|
| `canon/03_canonical_timeline.md` names Henry VIII for Baralta and von Lohengramm for Vaynard | replaced by `ED-FA-0128`; the file is to be corrected when this is approved |
| It names Catherine for Queen Lenneth too | her aims stay, the model goes [ASSUMPTION; Jordan to correct] |
| It makes the King northern Einhir; `ED-IN-0611` gives Valorsmark as central | the later word [ASSUMPTION: what is said of the house is true of its King] |
| It says the Duke is "not specialist intelligence-themed" (ED-787); Richelieu had informers | proof and patience are his manner; he gets no spy network and no special skill |
| `ED-IN-0611`: Hafenmark strong in the faith, closed texts, and the Duchess's divine right | kept. She believes in Solmund and in her own right; it is the Church's *judgment* she will not accept |

## 6. What the history supports

Approach, not biography. All read as extracts or passages, none as a whole book, by three gathering sessions; I did not open the pages again.

**Catherine.** *Holds:* took the Church's property ([Smith](https://www.encyclopedia.com/people/history/russian-soviet-and-cis-history-biographies/catherine-ii)); had "no legal claim whatsoever to the throne, but artfully built her case", including the charge that her husband threatened the faith ([Whittaker 2001](https://src-h.slav.hokudai.ac.jp/publictn/acta/18/whittaker.pdf)); promised to protect Muslims' religion on taking the Crimea ([manifesto, 1783](https://www.thegazette.co.uk/London/issue/12470/page/3/data.pdf)). Called a great commission on the laws, then let it lapse ([entry](https://www.encyclopedia.com/history/encyclopedias-almanacs-transcripts-and-maps/legislative-commission-1767-1768)). *Qualified:* that the treaty of 1774 made her protector of the Orthodox abroad is disputed ([Davison](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/8BB994FBDE3F721E6A852B073D7F0998/S0037677900089099a.pdf/div-class-title-russian-skill-and-turkish-imbecility-the-treaty-of-kuchuk-kainardji-reconsidered-div.pdf), abstract only), and her tolerance had limits: 1.5 million Eastern Rite Catholics were "forcibly united" to Orthodoxy ([Jaskievicz](https://encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/catherine-ii-great-empress-russia)). *Hurt by* Pugachev's revolt, after which she hardened ([Kimmel](https://www.ebsco.com/research-starters/biography/yemelyan-ivanovich-pugachev)).

**Richelieu.** *Holds:* fought the Habsburgs through "a complex constellation of proxies" before open war in 1635; had fortresses away from the frontier destroyed; at Alès took the Huguenots' political privileges and largely left their worship, often pardoning leaders who submitted ([Rehman 2019](http://tnsr.org/2019/06/raison-detat-richelieus-grand-strategy-during-the-thirty-years-war/)). The *Testament politique* ranks punishment above reward and would have one negotiate everywhere without cease ([1764 edition](https://archive.org/download/maximesdtatout02richuoft/maximesdtatout02richuoft.pdf); its authorship is argued over). *Qualified:* he also worked to ally with the great nobles and not only to break them ([Gregory 2012](https://ora.ox.ac.uk/objects/uuid:e730d78f-e11c-4f8d-b14f-f073924f3780/files/m025bfaf3bb29bc92e0f16eb0262e5ca5)). He served a king and never sought a throne: that part is Vaynard's own. *Hurt by* dependence on the King's favour, and by tax revolts (Rehman).

**Bismarck.** *Holds:* used Austria in 1864 and fought it in 1866, then treated it leniently so that little hostility should remain ([Headlam 1899](https://www.gutenberg.org/files/12400/12400-h/12400-h.htm)); fought the Catholic Church, failed, and settled, keeping some of his laws ([bpb 2015](https://www.bpb.de/kurz-knapp/hintergrund-aktuell/209483/vor-135-jahren-das-ende-des-kulturkampfes/)); called himself an "honest broker" in 1878 ([speech](https://www.gutenberg.org/cache/epub/13056/pg13056-images.html)). *Qualified:* his 1879 alliance with Austria lasted; and he was no lover of peace as such, since he sharpened the Ems telegram to bring on war in 1870 ([documents](https://germanhistorydocs.org/en/forging-an-empire-bismarckian-germany-1866-1890/original-and-edited-versions-of-the-ems-dispatch-july-13-1870)). "No open war" is therefore Almqvist's, from Jordan's words. *Hurt by* dependence on one monarch, who let him go in 1890, and by the enemies he made of Catholics and socialists.

**Not found or not verified:** how any of the three met a famine; Catherine's taking credit for others' work; Bismarck's saying about waiting for the steps of God, for which no first source was seen.

## Review record

REVIEW
