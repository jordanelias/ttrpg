# Discourse, hegemony and antagonism, beside the regime of truth

## Verdict

- **The regime of truth stays Foucault's.** It asks what counts as true here, and who may say so.
- **Hegemony, in Laclau and Mouffe's sense, is the best addition.** It asks whose particular meaning of a word like "peace" comes to stand for everyone's. It belongs to the contest over the era's idea.
- **Antagonism is the hardest form strife can take**, not another word for strife. Most strife is a demand that could still be met.
- **Discourse should not become a sixth scale.** All five scales are already made of it.

These are two theories doing two jobs, not one theory.

## 1. What the thinkers mean

### Discourse

**Foucault:** what can be said, and count, under given rules. He calls truth "a system of ordered procedures for the production, regulation, distribution, circulation, and operation of statements" [1, p. 170].

**Laclau and Mouffe:** the whole web in which words, acts and things get their meaning, "the structured totality resulting from the articulatory practice" [2, p. 105]. They do not deny the world: an earthquake "certainly exists", but whether it is a natural event or "the wrath of God" depends on discourse [2, p. 108].

**Incompatible:** Foucault separates discourse from practices that are not discourse. They call that inconsistent: "Our analysis rejects the distinction" [2, p. 107]. Bizas argues that they misread him [6].

### Hegemony

**Gramsci:** leadership won by consent and backed by force, "hegemony protected by the armour of coercion" [5]. It has a leading class and a single centre.

**Laclau and Mouffe:** they drop both. An order can have "a variety of hegemonic nodal points" [2, p. 139]. Laclau later defines hegemony as a particular group taking up a "universal signification" larger than itself [3, pp. 70–71]. The word that carries it is emptied so that many can share it. In "radical disorder, the demand is for some kind of order", and which arrangement supplies it is secondary [3, p. 96].

**Foucault:** in the passages I read, the word means prevailing domination, not a theory. The task is "detaching the power of truth from the forms of hegemony" [1, p. 171].

### Antagonism

**Laclau and Mouffe:** not a clash of interests. "The presence of the 'Other' prevents me from being totally myself": a peasant driven off the land "cannot be a peasant" [2, p. 125]. Being ruled is not yet antagonism [2, pp. 153–154].

**Mouffe:** antagonism is struggle between enemies. *Agonism* is struggle between adversaries who accept each other's right to fight for their view [4, p. 7]. Conflict is tamed, never abolished.

**Foucault:** he studies power through "the antagonism of strategies". His *agonism* is something else, the "permanent provocation" between power and freedom [7].

### Where they part

| | Foucault | Laclau and Mouffe |
|---|---|---|
| A subject is | someone made so by control and by being tied to an identity [7] | in 1985, a position within a discourse [2, p. 115] |
| Power's centre | none to capture; the state rests on many smaller power relations [1, p. 157] | none given; a force can partly build one |
| Truth | the central question | not central; the question is how meaning gets fixed |
| Must order exclude a "them"? | not required (my reading) | yes |

The last row is the deepest conflict. Hansen contrasts Foucault's "modest positivism" with their stress on negativity [8, abstract only].

## 2. What the game already has

| In play now | Where | What it amounts to |
|---|---|---|
| A told claim is believed more or less by comparing hearer's and teller's creeds | `loop/witness.py:387`; `world_q.py:12057` | Whom I trust, not who is *authorized* to say what is true |
| That comparison barely discriminates | `data/fixtures.py:1217`, `:1397` | I built the starting realm once (seed 0): 4,652 of 4,656 pairs with creeds read as opposed |
| "Regime" means the faction in the realm's highest office | `world_q.py:11512`; `harness/spans.py:165` | A government. It contradicts the ratified ruling, "not a political regime" (strife master, R13), and your words now |
| Causes can be heard, joined and argued | `world_q.py:7460`; `loop/effects_information.py:1212` | Persuasion |
| A person can read an order differently from its author | `loop/effects_information.py:1965` | The closest existing contest over *meaning* |
| The hungry petition or riot | `verb_table.yaml:2055`, `:2526` | Separate demands. I found nothing that joins unlike ones |
| Believed descent colours regard | `person_q.py:1463` | Caste as prejudice, not as struggle |
| War is a declared cause people commit to | `world_q.py:7790` | A side by commitment |
| Eras are cut by war and quiet | `world_q.py:11919` | No idea is involved. A creed split has no reader (`rosters.yaml:5524`) |
| A treaty counts when the other leader accepts the winner's high office and keeps their lands | `world_q.py:8030`, `:8041` | The nearest thing to consent |

(All in `engine/season/`; `world_q.py` and `person_q.py` are in its `queries/` folder.)

Two proposals treat a regime as like-minded people (30_WR_B) or as the government (time model part 12, B3). Neither is Foucault's sense.

## 3. What each would add in play

*Interpretation, except where a source or your words are cited.*

**Era.** You called it a long-term "idea" of the peninsula. It could be one word everyone wants, such as "peace", which the Crown, the Church and the Restoration each fill differently: obedience, one faith, land returned. The era turns when one filling becomes common sense, or stops being believed. *Missing today.*

**Regime.** A verdict, a priest's word and a villager's testimony would carry different weight, and that arrangement could itself be challenged. *Partly present.*

**Strife.** Your definition, demands and stressors, fits Laclau closely. His smallest unit is the demand: a request that becomes a claim when refused [3, p. 73]. Unmet, unlike demands can join against whoever refuses them. *The demands are present; the joining is missing.*

**A side** is then people whose demands differ but who share a name and an opponent. Granting one demand can split them.

**Antagonism** is strife in which one side's existence blocks what the other is: a creed forbidden, a caste barred, a family put off its land. Hunger alone is not antagonism. Payment does not end it; the terms must change, or one side must be destroyed.

**Winning the peninsula.** You settled this: control by arms, treaties or both, then peace, with caste and creed "resolved enough". Control is present. Mouffe gives "enough" a usable meaning: opponents remain, but not as enemies. Foucault adds a warning: taking the throne does not by itself take the regime of truth.

**A village or one person.** A village meets this as a refused petition, a verdict, or a neighbour saying "your hunger and my eviction have one cause". A person meets it as a name to bear: heretic, tenant, low-born. They may accept it, refuse it, or make it a banner.

## 4. What to leave out

- **Hegemony as a village contest.** Laclau and Mouffe say "a medieval peasant community" has "no hegemonic forms": life repeats, then flips to total opposition when threatened [2, p. 138]. Laclau's later book is broader. Safest: factions fight over hegemony; villages supply demands and sudden risings.
- **A hegemony score.** It would only measure popularity.
- **"Everything is discourse"**, and antagonism as "the limit of all objectivity" [2, p. 122]. The engine keeps real grain and wounds apart from beliefs, and canon has its own account of reality.
- **Mouffe's democracy.** Her adversaries share "liberty and equality" [4, p. 7]. Only enemy versus adversary transfers.

## 5. Strongest objection

*"You put Foucault on the regime and Laclau on the era and called it one system. Then you turned joined demands into an ordinary alliance."*

On the first: the two questions come apart. Two Church parties may accept the same proofs and authorities yet fight over what peace means. Rebels who trust different authorities may march under one word. If play could never show both cases, the concepts have been blended and one should go.

The second changed my reading. An alliance trades interests. Laclau's joined demands share nothing positive, only being unmet [3, p. 96], and joining changes what each person is asking for. If play cannot show that change, call it an alliance and drop Laclau.

## 6. Choices for the director

1. **Can a conquered people hold back the ending?** *Yes:* holding every town is not enough while a caste or creed is still treated as an enemy. *No:* conquest followed by quiet wins. I recommend yes, limited to caste and creed.
2. **Can unlike grievances join under one name?** *Yes:* the hungry and the evicted can rise together, and a clever lord can split them by granting one demand. *No:* each is answered alone. I recommend yes.
3. **Is an era one shared word with rival meanings, or a separate name for each side?** *Shared:* players fight over what "peace" means. *Separate:* each side tells its own age. I recommend shared.

## Sources

I read passages, not whole books, in online copies; page numbers are the printed ones.

1. Foucault, "Truth and Power", in *The Chomsky–Foucault Debate* (New Press, 2006).
2. Laclau and Mouffe, *Hegemony and Socialist Strategy*, 2nd ed. (Verso, 2001), mainly ch. 3.
3. Laclau, *On Populist Reason* (Verso, 2005), chs. 4–6.
4. Mouffe, *Agonistics* (Verso, 2013), ch. 1.
5. *Stanford Encyclopedia of Philosophy*, "Antonio Gramsci", §3; also "Michel Foucault".
6. Bizas, "Ernesto Laclau reading Michel Foucault" (2015, working paper).
7. Foucault, "The Subject and Power" (foucault.info; no page numbers).
8. Hansen, "Laclau and Mouffe and the ontology of radical negativity", *Distinktion* (2014), abstract through Consensus.

**Not reached:** the "Method" chapter of *History of Sexuality* 1; *The Archaeology of Knowledge*; Laclau's essay on empty signifiers and his 1990 revision of antagonism; Gramsci's notebooks (known here only through [5]).

**Companion reading:** `regime_of_truth.md` did not exist when this was finished, so I could not compare.
