# The six axes, and where each body stands

## Status: APPROVED by Jordan, 2026-12-30 (`ED-IN-0611`). Not built: nothing here is in the game yet.

The axes are Jordan's (`ED-IN-0607`), and so are the positions marked **J** (`ED-IN-0606` to `0611`, on main). One marked with a letter comes from a design document, named below. How Jordan's words were turned into cells is the coordinating session's reading, for Jordan to correct.

A side is **strong** or **mild**; there is no finer scale. Sides need not be mutual: the Wardens are mildly annoyed by the Church, and the Church is strongly against them. A dash means the body has no side.

| body | 1. Einhir religion / the Church of Solmund | 2. Einhir politics / Altonian influence | 3a. Which Einhir | 3b. Einhir / Altonians as peoples | 4. Valoria / the Empire | 5. Who rules the realm | 6. The realm / the Church's power |
|---|---|---|---|---|---|---|---|
| **Valorsmark** (the Crown) | the Church, mild; keep the texts closed, since the realm is easier to manage so **J** | keep the influence, mild: the present order is built on it **J** | central first, then northern, then southern; mild **J** | – | independent, strong **J** | itself, to remain; strong **J** | against the Church, strong **J** |
| **Hafenmark** | the Church, strong; keep the texts closed, since they brought the Calamity **J** | keep the influence, strong: it lies closest to the Empire **J** | northern, the most legitimate Einhir; southern last, as Valorsmark has it **J** | – | independent, strong **J** | itself, to become; strong **J** | against the Church, strong **J** |
| **Varfell** | keep the texts open **b** | end the influence **a** | end the caste **J** | – | independent, strong **J** | itself, to become; strong **J** | against the Church, strong **J**; wants it expelled **a** |
| **Church of Solmund**, and its Inquisition | spread orthodoxy, stamp out the rest; strong **J** | – **J** | – *(1)* | – | – **J** | – *(2)* | for it, and in time to rule; strong **J** |
| **Restoration Movement** | the Einhir way, strong; against the Church **J** | end the influence, strong **J** | end the caste (approved, row 3) | – | against the Empire, strong **J** | – *(3)* | against the Church, strong **J** |
| **Wardens** (not yet a body in the game) | Einhir, strong: their threadwork is itself a threat to Church teaching **J**; the Church is an annoyance to them, mild **J** | – **J** | shelter for the caste's victims **c** | – | – **J** | against the throne, mild: an annoyance **J** | – |
| **Löwenritter** | – **J** | – **J** | – **J** | – | independent, from serving the realm | whoever is sovereign, strong **J** | against the Church interfering, strong **J** |
| **Guilds** | – | – | – | – | – | – | – |
| **Altonia** | – *(4)* | keep its influence | – | the Altonian people **J** | take Valoria back, strong **J** | against the throne, strong **J** | *for* the Church's power, as a tool to take Valoria **J** *(4)* |
| **The realm's court** | – *(5)* | – | – | – | – | the realm itself **J** | – |

**a** `canon/03_canonical_timeline.md:144`, of Duke Vaynard. **b** The general ambition Varfell has today. **c** `faction_politics_v30.md:644`, an archived design.

1. The Church opposes the Restoration through axis 1 alone. The Confessor's pressing on the southern Einhir (`canon/03_canonical_timeline.md:142`) is that person's own, not the Church's.
2. The Church does not care who rules, so long as it has its influence. A throne that acts against the faith crosses it on axis 1.
3. Its members differ: some would end the throne, some only reform it. That is a belief of each person and no side of the body.
4. The Empire's people follow Solmund and other faiths, so it has no side in the quarrel of religions. Whatever help it gives the Church is for its own ends.
5. The court is people appointed by the King, the Duke and the Duchess. Each carries their own house's sides.

**Two pulls in one house.** Valorsmark and Hafenmark hold the Church's faith and still will not have priests rule. That is meant to pull two ways: they stand with the Church against Varfell's open texts, and with Varfell against the Church's power.

**The Duchess.** Baralta believes she has a divine right to rule. It is her own belief, beside "against the Church taking power" and beside her present goal, "by right of deed".

**Why outsiders hardly touch the Wardens.** In the Southernmost, people without the gift can barely function or remember: they cannot render what is there (canon P-08, P-13). It is recorded here as the reason only. Building it is a separate card.

## The Wardens

Two of the cast belong to them and to no house: **Edeyja, Warden-Chief**, who leads them, and **Orm, Second Senior Warden** (`references/npc_registry.yaml`). In the game today they are two unattached people, living in Kronmark and in the capital. Neither counts as Restoration. *To build:* make the Wardens a body with Edeyja's post at its head and Orm under her, seated at Askeheim in the Southernmost, where the registry places Orm.

**Who believes the thread is real.** Only those who practise threadwork should. Edeyja and Orm are sure of it, as they should be. Four others partly believe: Maret Uln, Yrsa Vossen and the Riskbreaker Sigrid Torsvald, all written as having the gift, and **Duke Vaynard**, for whom the texts are old tales by Jordan's word. *To build:* only the Duke's belief is taken away; the other three keep theirs, and know it is dangerous to say so to the Church. Varfell's old line would then read: *Varfell keeps the old Einhir tales and texts open to anyone.*

## How the game would use it

The game already has an older list of this kind, with fourteen names. Eight ambitions are marked with one, and nothing reads the marks. (For the builder: `thrust_axes` in `rosters.yaml`.) *It is replaced by these six. No second list is made.*

- Each ambition says which axis it lies on. Each body says its side on each axis, once, in this table.
- When a deed serves or hurts an ambition on an axis, a member of any body with a side there feels it as for them or against them. Members of a body with no side there feel nothing from it.
- On axes 1, 2 and 4 a body is on one side or the other, so helping one side hurts the other. On axis 3 there are three Einhir peoples, southern, central and northern: Valorsmark and Hafenmark each think best of their own and look down on the southern, and Varfell and the Restoration want that ended. On axis 5 each house stands for itself: helping one is against the other two, and hurting one is no help to the others by itself. On axis 6 the three houses stand together, with the Löwenritter and the Restoration.
- A strong side is felt more than a mild one. The two sizes are set once, for every body and axis.
- So nobody is simply a friend or a foe. Hafenmark and the Crown are against each other over who rules, and together against the Empire. No number anywhere adds the two up.
- What serves the Restoration's faith hurts the Church because they stand opposite on axis 1. That needs no rule of its own.
- It is one pull among a person's others. A priest may still go against it.

**What stops kindness from being revolution.** An ambition lists the *kinds* of deed that move it, and feeding or tending people is on none of the lists for axes 1 to 3. So bread sent to Stillhelm advances no revival and does not hurt the Church's ambition, since alms are its own work. It still warms the town toward whoever sent it. *This is the coordinating session's limit on Jordan's "entirely against", for Jordan to correct.* What does move them: the caste weakened, the old rites taught, Edeyja sheltered from the Church, a town won over to the Movement.

**The Church's bid to rule** (axis 6) is faint at first and grows with the Church's power. *How that is measured waits until it is built.*

## What this changes in the ambitions (`06_house_ambitions.md`)

| | |
|---|---|
| Row 10, Hafenmark | changes to *Hafenmark takes the Crown.* Jordan's axis 5 replaces "her own seat only" |
| Varfell | gains the same aim. Today it wants two southern territories and says nothing of the throne |
| The Crown | row 11, the realm united, is its side of axis 5: to remain ruler |
| Land short of the throne | a house's share of the realm's posts follows the land it holds (`ED-IN-0608`), so all three want land. No row of its own |
| Restoration, against Altonian influence | from the axis; no row of its own until Altonian custom, law or trade is something a deed can touch |
| Crown and Varfell, against the Church's power | from the axis. Hafenmark has a row already |
| Church, against the Wardens | from axis 1, strong; the Wardens' own annoyance at the Church is mild |
| Restoration, against the Empire and the Church's power | from axes 4 and 6 |
| Row 1, Löwenritter | loyalty is to the realm and the sovereign's office, not to the Almqvist family |
