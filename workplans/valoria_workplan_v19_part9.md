# Valoria workplan v19, part 9: where the game has no content, and what fills it

## Status: ADOPTED 2026-12-27 (`ED-WR-0116`; asked for in `ED-WR-0115`). One critic read it (verdict: adopt with thirteen changes, all made below). The invented facts are HELD BACK: adopting this part ratifies none of them (rule 3). Resolves nothing at runtime.

Jordan asked that the narrative runs be gone through for every moment where content had to be built by hand
because it did not exist:

> "we also need you to examine all the moments from narrative testing where content had to be hand built because it
> didn't exist for something to run, which means we need to use those logs to identify all the regions of content
> gaps that we have yet to identify" (27 December)

That account (`evidence/2026-12-27-v19-basis/content/05_content_gaps.md`) was compiled apart from this plan and checked by one reader against the tree, the 956 recorded problems
and parts 1 to 8. It finds 35 gaps that nothing planned fills: 13 nobody had written down, and 22 known, nine of
which sat on a card that named them and did not supply them. This part places every one: on a new card, on an
adopted card (amended, and marked there), or left out with the reason and what it costs a player.

**Ten cards: four in wave 2, six in wave 3. No session is added.** None of them needs a card of part 8.

**Three rules.**
1. *Written content is data read by code that is already there, and each card says what that code reads.* The first
   draft of this part named readers by their names; opened, five of them read something else, and the rows would
   have loaded and done nothing. Every reader below was opened, and the card says what its body reads.
2. *Facts about a named person come from the authored cast and from canon, extended and never contradicted.* No
   authored value is changed. Where a card has to invent (a parent, a secret, a stance), it marks the row as
   invented and adds it to one list, **the invented facts**.
3. *The invented facts are held back, loudly.* Merging a pull request ratifies what it proposes unless the
   exception is called out (`ED-1094`). So the body of every pull request that lands invented facts names them as
   held back, and each row keeps its mark until Jordan has read the list.

**What I did not read.** The 55 sample stories and the five tester lists. Section 4 says which stories were walked
step by step, by whom, and which were not.

---

## 1. Every gap, placed

"No." is the account's number. **Bold** in the third column is a card of this part; a card in capitals without bold
is an adopted card, amended.

| no. | gap | where it goes | if left out: why, and what it costs a player |
|---|---|---|---|
| 1 | no secrets or rumours at the start | **MATTERS** | |
| 2 | no threat, bribe or blackmail | **LEVERAGE** | |
| 3 | no written questions to disagree over | **MATTERS** (the questions and who stands where); **LAWS** (so a dispute can end in something) | |
| 4 | no marriage, betrothal, coming of age, burial or mourning | marriage as a pact between houses: **PACTS**, built last and cut if it does not come out simple. Coming of age: SUCCESSION, one value. Betrothal, burial and mourning left out | Betrothal adds nothing a marriage pact does not. Burial and mourning need a gathering nobody calls for a reason; AFTERMATH already prompts the kin. *Cost:* a death is followed by acts and by no ceremony |
| 5 | no wards or hostages | **PACTS** (the form exists; it gains an occasion) | |
| 6 | no local clergy | **PARISH** | |
| 7 | no preaching, conversion, tithe, rites or martyrs | preaching and tithe: **PARISH**. Conversion of a person: SWITCHES, which turns the crisis of faith on. Conversion of a crowd, rites and martyrs left out | A crowd holds a creed (all 51 crowds of townspeople do) and nothing moves it; nothing reads a rite. *Cost:* a named person's faith can turn; a town's never does |
| 8 | heresy, treason, theft and oath-breaking are not offences | heresy, and arms against one's own lord: **LAWS**. Oath-breaking and theft left out | No event says a sworn agreement was broken (a breach is worked out when asked, never recorded), and nobody owns a thing (gap 13). *Cost:* no court tries a broken oath; no thief |
| 9 | only two punishments | **PENALTIES** | |
| 10 | no alliance, truce, trade agreement, marriage treaty or mediation | truce, alliance, marriage: **PACTS**. Trade and mediation left out | A trade form exists already (the staple) and waits on TRADE. Mediation needs an act of stepping between two others that nobody has designed. *Cost:* a third power cannot broker a peace; it can only offer its own |
| 11 | office titles are casting notes | **CAST**, with WORDS | |
| 12 | aims have no ladder anyone can climb | **LADDERS** | |
| 13 | no belongings, gifts, keepsakes or relics | left out | A mechanism of its own that frees no sample story by itself; a gift of grain or a paper is already possible and LEVERAGE reads it. *Cost:* nothing personal changes hands |
| 14 | laws that last; what a Church or guild forbids (`WAR-096`, `BND-039`) | **LAWS** | Tolls, the other half of `WAR-096`, stay out: they wait on TRADE's money |
| 15 | crowds take no side (`WLD-043`); the Guilds and Schoenland have no land and almost no people | the side: **SIDES**. People and land for the Guilds and Schoenland left out; LAST WORD carries it | Content nobody has written and no ruling places. *Cost:* a town can back a house, but no guild can strike, and two sample stories stay out |
| 16 | family ties for 5 of 46 (`CRT-003`) | **CAST** | |
| 17 | creed: "20 of 46 hold none"; loyalty never moves; nearly every pair reads as opposed | nothing is written. The reading that calls nearly every pair opposed: SWITCHES, setting `held_reading`, measured first. Loyalty that moves: gap 7 | Nobody in the cast is without a creed; "twenty" are those whose strongest is below 3 of 5, and those are authored values (Baralta at 2, Ehrenwall at 2, the heir at 2) that this part does not touch |
| 18 | what a held paper says, to the person holding it (`WLD-063`, `KNOW-036`) | **HELD PAPERS** | |
| 19 | clues to find (CLM-3) | INQUIRY, which gains the clue rows after **HELD PAPERS** | |
| 20 | what counts as making amends; questioning a prisoner (`CHO-021`) | amends: **PENALTIES**. Questioning a prisoner: ARREST, which now makes prisoners | |
| 21 | laying down a seat; letting a follower go (`WLD-014`) | laying down a seat: ENDING, one row. Letting a follower go: left out | The one act that ends a pledge may be done only by the person bound, and always reads to onlookers as a broken vow; giving leave on paper means changing how every ended pledge is judged, which is OWN DEED's work and larger than a row. *Cost:* Maret's release stays a step that has to be forced, as now |
| 22 | what a friend does (`BND-031`) | STRAWS, one row: a friend of someone arrested, wronged or spoken against is prompted | It does not wait on Jordan: the plan's own ladder for answering open questions settles it |
| 23 | fear, and what onlookers will think (`CHO-022`) | fear that can be pressed: **LEVERAGE** (ruled, `ED-SC-0035`; the row's "nobody has ruled" is wrong in part). What onlookers will think: left out | No design. *Cost:* nobody is held back by shame before a crowd |
| 24 | foreign powers beyond three envoy cards (`WAR-126`) | left out, except that **PACTS** lets a truce or an alliance be made with one | Held: no foreign armies (`ED-WR-0079`). *Cost:* the Empire and Schoenland ask and bargain and never act |
| 25 | councils that can be called (`CRT-093`) | left out; LAST WORD | A called card (part 8) reaches one holder where no body sits. Each council is a roster of seats and a rule of consent, and none is written. *Cost:* no council refuses its lord |
| 26 | caste (`WLD-023`) | ENDING, one reading | Caste is in canon (the southern Einhir held as second class, by geography) and in the data as descent: crowds are written by descent, an aim exists to end it, and acts exist for upholding and overthrowing it. What is missing is one reading for the ending: how many towns still hold their southern Einhir lower |
| 27 | private wealth, credit, merchants, markets, fairs, feasts, holy days | left out; behind TRADE | *Cost:* no banker, no market day, no feast |
| 28 | what the sample arcs need and nothing carries (violence breaking up a hearing; stages of knowing; a measure of loyalty; acts that change a person inside) | left out | Each is a mechanism, and two of them are an arc's own carrier (`ED-IN-0225`). *Cost:* story 31 and a few turning points |
| 29 | the southernmost places; travel that teaches; forgetting | left out | Tied to threadwork, which is held. *Cost:* no journey into the ruins |
| 30 | who rises from land nobody holds (`WLD-071`) | left out; LAST WORD carries it by name already | |
| 31 | elections | left out; LAST WORD carries it by name already | |
| 32 | soldiers' pay; battle orders that take time | left out; LAST WORD carries both by name already | |
| 33 | a town's prosperity (`FOOD-025`) | left out | TRADE shows why each settlement is rich or poor; a score of governance is a second thing nobody asked for |
| 34 | news carried by house; an investigator's running file | left out | *Cost:* rivals do not watch each other through their own people; an inquiry has no dossier |
| 35 | threadwork and the damaged world | **held by Jordan** (`ED-IN-0515`) | Twenty sample stories |

**Held, and staying held:** threadwork; births and new cast beyond those a patron raises (`ED-WR-0011`, Jordan:
"World-gen NPC count, for now, is just the 46 NPCs we built"; decision C4, `ED-WR-0112`, lets a post-holder raise
someone, to at most 94); foreign armies (`ED-WR-0079`). No card here touches any of the three. PARISH fills its
posts by C4's raising, and PACTS makes a marriage a pact between houses with no child.

**Adopted cards this part amends, each marked on the card.** WORDS (the names of posts, beside the names of
places); STRAWS (the friend's row); SUCCESSION (the age of majority, one value); ENDING (laying down a seat; the
reading of caste); SWITCHES (`held_reading`, measured first); INQUIRY (the clue rows, and why they stopped before).

**The nine rows that sat on a card that did not supply them** are re-placed in parts 6 and 7: `CRT-003` to CAST;
`CHO-021` to PENALTIES and ARREST; `WAR-096` and `BND-039` to LAWS; `KNOW-036` and `WLD-063` to HELD PAPERS;
`WLD-014` to ENDING; `WLD-023` to ENDING; CLM-3 to INQUIRY after HELD PAPERS. `WLD-043` goes to SIDES and `BND-031`
to STRAWS.

---

## 2. Wave 2: four cards

Each is built by a wave-2 session whose own track ends early, so no session is added. All land in the third
landing.

### CAST · track: houses, after JOINING · S · third landing
- **Notice.** A post reads as a title and never as a working note: "the Queen", not "Queen (Widow Regent if Almud
  eliminated)"; a hidden post reads as its cover, so a spy is not announced by their title. More of the cast have
  parents, children, brothers, sisters and spouses, so that a death, a wound or an arrest reaches a family and an
  heir is somebody's child.
- **Run.** Three worlds, one season: people with any family tie (today 5 of 46, counted, so AFTERMATH's prompt to
  kin reaches one family); after, at least 30. Then AFTERMATH's own run, kill a duke: the kin who are told and
  prompted, before and after. For titles: the game's own printers print no post at all today (the 73 lines that
  show a casting note come from the testers' printing script), so the reading is WORDS' twenty lines, each naming
  a person by a clean title. Control: the same worlds with the new rows removed.
- **Owns.** `references/npc_registry.yaml: kin`, and its schema note, which today allows a tie only where the
  person's own text states one and now allows a tie marked invented; `offices.yaml: post` (clean titles; a cover
  for a hidden post); and `engine/season/npcs.yaml`, which is written by hand
  (`tools/export_npc_roster.py --check` refuses a row that names what is not there).
- **What reads it, opened.** Family: `data/cast.py::kin_of` reads the registry's `kin:` rows as (to whom, as what);
  `queries/world_q.py::heir_of` picks the first living person who holds a tie of kin to the dead, by the order of
  heirs already written (`heirs_named`, which the first draft cited, reads titles held and not family); the
  `kin_bond` setting makes a wrong to kin weigh on what a person feels; AFTERMATH prompts kin. Titles: nothing
  prints one yet, so WORDS, which owns the names of places, is amended to own the names of posts and to print them.
- **Invented facts.** Every tie not in canon or in the person's authored text is invented, marked, and on the list.
  Baralta stays "unmarried, childless, heirless", as canon has it. No creed is written and no authored value is
  changed.
- **Waits for.** SUCCESSION and JOINING (same files); WORDS for the titles.
- **Wrong if.** A title gives away a hidden post; a tie contradicts canon or a person's authored text; an heirless
  house gains an heir that changes who wins the seat in SUCCESSION's run without that being said; or the export is
  not re-run and the game still reads five families.
- **Rests on.** The account's gaps 11 and 16; `ED-WR-0011` and `ED-WR-0112`.
- **Rows.** `CRT-003` (the ties; SUCCESSION keeps the heirless houses). **Moves:** yes.
- **For Jordan to correct.** The invented ties, held back until read.

### HELD PAPERS · track: words and deck, after FIRST QUARRELS · M · third landing
- **Notice.** Whoever holds a paper knows what it says. The Confessor, who keeps the charter that freed the See's
  lands of tax, can quote it; the Treasurer, who has only heard of it, cannot. A paper can be shown, read out, read
  a second way, and used in an argument. A paper lying somewhere with nobody holding it can be found.
- **Run.** World 0: for each paper that exists at the start, whether its holder can say what it says, give it, or
  have it read. Today none can. After: every holder, and an argument in which a held charter counts. Control: the
  same world with the reader removed.
- **Owns.** `boot/realm.py::seed_content`, which writes the starting papers and whose own note says a paper's
  "holder gets no content claim", because that knowledge is only ever given by an event that opens a holding and
  the start has none; the line in `loop/effects_information.py` by which taking or being given a paper gives the
  same knowledge; the proof a held paper brings to an argument (the existing `proofs` source; no new source).
  (`data/claims_seed.py`, which the first draft named, only loads and checks, and is TELLING's file.)
- **Waits for.** WORDS (it owns what a paper's terms read as), AGREEMENTS.
- **Wrong if.** Someone knows a paper's terms who never held or heard them; holding a forged paper tells its holder
  it is forged; or FORGERY's run changes.
- **Rests on.** The account's gap 18; the old quarrel *the Church's boundary* ("the document: something to read,
  want and steal"), which brought no act in a season as the game stands. It also removes the reason the clue card
  stopped under v17: "nobody is ever offered research on a paper nobody holds".
- **Rows.** `KNOW-036`, `WLD-063` (the half WORDS does not do). **Moves:** yes.

### LADDERS · track: people, after WANTS · S · third landing
- **Notice.** Some people keep count. A commander who has heard of three failures by the one they serve comes to a
  point where something must be done about it, and what they do is their own choice. The count is of things that
  happened and that they have heard of, and it falls again as old news is forgotten.
- **Run.** Three worlds, four seasons: people whose count filled, about whom, and what each did next. Today two
  counts exist (one written for "The Counter She Keeps", one for Ehrenwall's coup), each at three, and nothing
  answers a full count. After: at least six counts, and someone whose count filled does something about its
  subject in two worlds of three. Control: the same worlds with the rows removed.
- **Also (the content register, 28 December).** One of the counts is of pleas a lord left unanswered (`petition.ignored`), so that doing nothing also adds up.
- **Owns.** `rosters.yaml: tally_axes`: six or more rows, each saying which events are counted, about whom (a
  person, a post or a place) and how many; one row of `rosters.yaml: occasion_answers` for a full count, with at
  least one act that presses and one that settles.
- **What reads it, opened.** `queries/world_q.py::tally_reached`: for each row, each person, post or place about
  which the person's **own memory** holds at least that many remembered events of the kinds named. It "opens a
  question and decides nothing". The count is what they still hold, so it falls as memories fade.
- **What the first draft got wrong.** It put the steps in the list of an aim's stages. That list's own header says
  a stage cannot ask about an event; a step written that way loads without complaint and never passes (the critic
  ran it). The two offences it carried have moved to LAWS.
- **Waits for.** WANTS (same session); AFTERMATH landed, so that defeats and lost towns are heard of.
- **Wrong if.** A count names a person or an outcome; every officer's count fills in a year; a full count is
  answered by the same act every time; or anything is stored (the count is read from memory each time it is asked).
- **Rests on.** The account's gap 12; rulings A-47 and A-48 (a full count forces no act); `ED-IN-0225`.
- **Rows.** None. **Moves:** yes.

### SIDES · track: land, after MATERIALS · M · third landing
- **Notice.** A town's people back somebody: the house that holds them, an older loyalty, the Church. It is said
  in the talk of the town and shown on the page. Whoever asks whom a town backs gets that answer: a lord weighing
  a levy, a claimant counting support, an army deciding whether the gates will be shut. Backing a house does not
  make townspeople its soldiers or its members.
- **Run.** First, before anything is written: a list of every place in the game that counts the members of a
  house, and what it does with the count. Then the fifteen test files on marching, taking, razing, leaving,
  mustering and feeding that broke when this was tried before: all pass with the sides written. Then world 0: each
  town's side, and three questions answered from it by hand (will this town open its gates; whom does it petition;
  whom does a rising name). Today a crowd's row may carry a side and nothing reads it. Control: the same worlds
  with the sides removed, and every world's fingerprint unchanged until a reader is switched to read them.
- **Owns.** `cohorts.yaml`: the `side:` of each crowd; one reading, whom a town backs, in `queries/world_q.py`;
  the readers that ask it (TOWN WALLS' defence, PLEA's addressee, RISING's naming), each by one line.
- **What reads it, opened.** `boot/realm.py::_cohort_side` accepts a `side:` on a crowd's row and checks that it
  names a house: "validated only; nothing is minted from it". The file's own rule is that no row carries a
  membership, because a membership "makes the faction occupy the settlement at build".
- **Why it broke before, and why that has gone.** v17 tried it by making a side a sworn membership. That made every
  crowd a soldier and every town read as occupied from the first day: 45 tests broke, then 20 when narrowed, and
  the card was dropped (`proposals/2026-12-24-coordination/40_failures.md`, "COH-1"). The critic ran it again on
  this tree: 190 tests pass unchanged, and 43 fail with memberships. OCCUPATION, in wave 1, now reads occupation
  from armed arrival and counts a town's own people on the town's side, and TOWN WALLS has every town defended by
  its own people, so the two things a membership was needed for are done another way. A side is therefore what the
  crowd's row says, and never a membership.
- **Waits for.** MATERIALS (same session); OCCUPATION and TOWN WALLS landed.
- **Wrong if.** Any of the fifteen files fails; any town reads as occupied by its own people's house; a crowd is
  counted as a soldier; every town backs its holder; or the side is written and no reader asks it.
- **Rests on.** `ED-IN-0352`, ruling 7 (Jordan, 8 November: several crowds per settlement "along caste, creed and
  allegiance"); the account's gap 15.
- **Rows.** `WLD-043` (the side; people and land for the Guilds and Schoenland stay with LAST WORD). **Moves:**
  yes, once a reader asks.
- **For Jordan to correct.** Which house each town backs, drafted from who holds it and what its people are.

---

## 3. Wave 3: six cards

Each is added to a wave-3 track that exists, so the thirteen sessions are not exceeded. The prompts track becomes
the longest (LAWS is large, and PARISH follows it): **PARISH is the first card to slip** if the wave runs long.

### MATTERS · track: talk, after TELLING · M
**Amended in part 11, section 2** (`ED-WR-0121`).
- **Notice.** People have things they would rather were not known, and somebody knows: a cardinal's dealings, which
  today are an aim to keep hidden and a rival's "partial proof" with nothing behind either. Towns carry rumours,
  some false. There are questions people take sides on that are not "which house is right": whether Einhir
  children may be taught their own heritage; whether the See's lands owe tax; whether a lord may levy in a hungry
  year. A person can be told what someone's stance is, and argue it.
- **Run.** World 0, one season: arguments by subject (the account counted 20 in most of a season: 13 on a house's
  creed, 2 on plots, 5 on something just said); facts held by fewer than five people that someone would lose by
  (today none beyond who holds which post). After: at least a third of arguments are on a written question; every
  secret has a holder, a subject and a way to come out. Control: the same worlds with the rows removed.
- **Owns.** `claims/histories.yaml`: about a dozen secrets, each a deed with its doer, its witness and who has
  heard, and about a dozen rumours, some false. `boot/realm.py`: each question is seeded as a **proposition**, and
  each stance as that person's sworn word for or against it, the way aims are seeded; the questions themselves, eight
  to twelve, in one new file read by that seeding.
- **What reads it, opened.** Secrets and rumours: `boot/realm.py::seed_content` puts each row of the histories in
  its holders' memories "and nobody else's". Questions: the act of arguing forms only on a proposition, so a
  question written as a remembered fact, as the first draft had it, would never be argued. What an argument moves
  is ARGUMENT's; what a person chooses to say is TELLING's.
- **A secret is a deed first.** Each secret's deed is put in the log as something that happened, with the traces such a
  deed leaves, and memories follow from it. A memory with no deed behind it can be told and never found.
- **What it does not do.** It does not lower the count of pairs the game reads as opposed. That reading
  (`queries/world_q.py::commensurate`) looks at the five loyalties only. What lowers it is a setting that exists,
  `held_reading`: on world 0 it gives 4,652 opposed pairs of 4,950 as shipped and 1,148 at its other value. SWITCHES
  measures that first, because an earlier change of it was reverted.
- **Invented facts.** Nearly all of it: every secret's deed, every rumour, every stance. Two start from what is
  authored (the cardinal's hidden dealings and the duchess's proof; the two people who aim to teach "forbidden"
  schooling). All of it is marked and on the list.
- **Waits for.** TELLING (same session), ARGUMENT, NEWS (`ED-SC-0035`: "every secret is impossible until fan-out
  stops being total"), HELD PAPERS.
- **Wrong if.** A secret is known to more than a quarter of the cast after one season; every argument is still
  about a house; a question has everyone on one side; or a secret names a deed canon contradicts.
- **Rests on.** The account's gaps 1 and 3; `ED-SC-0035` (Jordan, 6 September: a secret is a matter of who knows
  what); the content proposal of 23 December, whose row for secrets was planned and never written.
- **Rows.** None. **Moves:** yes.
- **For Jordan to correct.** The invented facts, held back until read; which questions the realm argues about.

### LAWS · track: prompts, after GATHERINGS · L
**Amended in part 11, section 2** (`ED-WR-0121`).
- **Notice.** A dispute can end in a law. Parliament, a lord over their own land, or the Church over its own
  people can make a standing rule that forbids one kind of act in one place: no levy in a hungry year; no rite
  outside a church. A law is on paper, is told, can be broken in the sight of others, charged, repealed, and kept
  by both sides of a quarrel. One law stands when the world opens, from canon: the suppression of Einhir practice.
  Speaking against what the Church has forbidden is heresy; taking up arms against one's own lord is a charge a
  court can hear.
- **Run.** By hand in world 0: a question from MATTERS is argued in Parliament, a motion carries, the law stands;
  a person who then does the forbidden thing where others can see has done something that can be charged; the law
  is repealed and they have not. Today a motion can only remove an officer or unseat the King, and a decree is a
  charter, a grant, an order or a commission. Then three worlds, eight seasons: laws made, broken, charged,
  repealed. **And a named arm of the run for J-6:** risings and refusals before and after the offence of arms
  against one's lord, paired by world against the same world without it; if they fall, that offence is taken out
  and the rest of the card stands. Control: the same worlds with the form removed.
- **Owns.** Four things, none of which exists. (1) A new reading, whether an act is forbidden here and by whom.
  (2) A form that binds a place and not a person. (3) The event of doing a forbidden thing in the sight of others.
  (4) `queries/person_q.py::charge_offence`, which gains a condition, and three rows of `offences.yaml` that need
  it: breaking a law; speaking against a law of the Church on doctrine; a march against one's own lord. Also one
  kind of motion in MOTION's list, and the one starting law.
- **What exists, opened, and why it is not enough.** `queries/world_q.py::lawful` answers one thing: whether the
  *form of a court or sitting* is allowed under the form of rule in force; its own note says a list of forbidden
  acts "is not built". A form of agreement binds only the people it names ("a clause forbids nothing and compels
  nothing"). `charge_offence` matches a deed's kind alone and refuses a condition, so without (4) "a march against
  one's own lord" could only be written as "a march", and every march would be treason.
- **Waits for.** GATHERINGS (same track); MOTION, FORMS, ARGUMENT, SENTENCE and MATTERS landed.
- **Wrong if.** A law removes an act from anyone's choices; a law names a person; every law is the same law;
  nobody ever breaks one; every march is charged; or risings fall under the J-6 arm and the offence stays.
- **Rests on.** J-1 (Jordan, 7 December: a constitution or decree may make acts available or unavailable); J-6;
  R27 (a law both sides keep ends a trouble, which gives part 8's *The disputation* its ending);
  `canon/03_canonical_timeline.md` (the settlement's "suppression of Einhir cultural practices"); the account's
  gaps 3, 8 and 14.
- **Rows.** `WAR-096` (lasting laws; its tolls wait on TRADE), `BND-039` (what a Church or guild forbids).
  **Moves:** yes. **Stories, on paper:** 6 (without its hinge), 10; with LADDERS, 34 and 47.

### PARISH · track: prompts, after LAWS · M · the first to slip
- **Notice.** The Church has someone on the ground: a priest's post in each territory that has a church, filled by
  the Church's head or a cardinal raising a local person, as any post-holder may, and taken away by the head
  alone. A priest can speak to a town on a question,
  and collects the tithe, which the Church asks of a lord for the land they hold and the lord pays or refuses.
- **Run.** World 0: Church officers by place (today six sit in one town and one at the capital; the 41 places of
  worship are used only for upkeep); after, one in each territory with a church once raised. By hand: a tithe
  agreed, paid for a season, then refused; the Church's head hears of it and has something to do. A priest speaks
  on a question and a named listener moves on it. Control: the posts removed.
- **Owns.** `offices.yaml`: one post per territory with a church, beneath the Church's head. One form of
  agreement, the tithe, in `instruments.yaml`, **with the Church as the maker and the lord as the one who owes**,
  so that the due is paid at the maker's seat. One row of `rosters.yaml: occasion_answers` (a priest's occasion to
  speak where a law of the Church is broken or torn ground is seen) and its stamp in
  `queries/world_q.py::questions_for`. Preaching is the existing act of speaking before a town, on a question.
- **What reads it, opened.** A due may be paid only at the giver's own seat or on the granted ground
  (`data/instruments.py`, `DUE_PLACES`), which is why the Church must be the maker; the file's header lists the
  tithe among forms "not landed" for want of a reader. Posts are filled by JOINING's raising.
- **Waits for.** LAWS (same track); OFFICIALS, JOINING and DEPUTIES landed; TRADE for the tithe's payment.
- **Wrong if.** A priest appears whom nobody raised; the tithe is paid from nothing; a sermon moves a whole town;
  or, in three worlds, the priests of different territories never differ in what they speak on.
- **Rests on.** The account's gaps 6 and 7; decision C4; `ED-IN-0352`, ruling 5 (the Church has infrastructure in
  all territories). It gives TORN GROUND's and part 8's "Church's officer there" somebody to be.
- **Rows.** None. **Moves:** yes. **Stories, on paper, not walked:** 36, 50; 4 with MATTERS and LAWS.

### LEVERAGE · track: talk, the second session, after FORGERY · M
**Amended in part 11, section 2** (`ED-WR-0121`).
- **Notice.** You can press someone with what they dread: "sign, or the Confessor hears of it." You can also give
  before you ask. Naming someone's fear, or a secret you hold about them, makes them likelier to yield, and you
  cannot be sure which way a cornered person breaks. Telling the secret spends it; pressing a fear does not. A
  gift given this season counts for you when you ask. You cannot call in a debt: that stays refused.
- **Run.** By hand in world 0: the same request put three ways to the same person (bare; with a secret held about
  them named; after a gift); the believed and true chance of each. Today none differs, and no act of extortion
  exists. Then three worlds, four seasons: requests pressed, yielded to, and refused, and what the pressed person
  did next. Control: the two rows removed.
- **Owns.** Two rows of the roster of what helps in a contest (`rosters.yaml: advantage_sources`) and their two
  functions in `seam/wrappers/sigma.py`; what the pressed person remembers of being pressed.
- **What reads it, opened.** The roster holds seven sources today and is closed: a row without a function, or a
  function without a row, is refused when the game loads. Its own note says a threat, a held secret and a bribe
  would each be "a row here plus its function". Pressing already has a working precedent in questioning.
- **Waits for.** FORGERY (same session); MATTERS (there must be secrets), LIES, NEWS.
- **Wrong if.** Pressing always works; the presser can read which way the person will break; a debt can be called
  in; the pressed person holds nothing against the presser afterwards; or a gift buys the same thing twice.
- **Rests on.** `ED-SC-0035` (Jordan, 6 September: "fears are leverage that you can press"; "cornered man breaks
  toward the feared thing"; "second-person lever stays refused"); the account's gaps 2 and 23.
- **Rows.** None. **Moves:** yes. **Stories, on paper:** 8, 17 (walked: it holds, its mutual deterrence thinner
  than told), 18.

### PENALTIES · track: goods, after BUILDING · M
**Amended in part 11, section 2** (`ED-WR-0121`).
- **Notice.** A court can do more than jail or ban. It can fine; order the wrong made good to the person wronged;
  set a penance, which is an order the sentenced must be seen to carry out; and censure in public, which is told.
  Making amends unasked is one of these done before any court asks, and it ends the matter if the wronged forgives.
- **Run.** By hand: one case to each of the six sentences, and each carried out or defied. Today the list of
  sentences is custody and ban. Then SENTENCE's own run again: the share of sentences that fit the charge.
  Control: the four new sentences removed.
- **Owns.** The list of sentences (`data/content.py`, which holds the two "the game can perform today") and the
  sentence column of `offences.yaml`; the effect that carries each out (a payment, by TRADE's money; an order, by
  ORDERS' kinds; an announcement); one row for amends offered. Amends end the matter by the act that exists,
  forgiving, which only the wronged person can do; where part 8's CLOSINGS has landed, by its ending as well.
- **Waits for.** BUILDING (same track); SENTENCE, TRADE and ORDERS landed.
- **Wrong if.** A fine is paid from nothing; a penance refused has no consequence; every court gives the same
  sentence; or amends are accepted by someone who was not wronged.
- **Rests on.** The account's gaps 9 and 20. A guild court is not built: it waits on the Guilds having people.
- **Rows.** `CHO-021` (amends; questioning a prisoner is ARREST's). **Moves:** yes. **Stories, on paper:**
  strengthens 10 and 21; frees none alone.

### PACTS · track: seat, the third session, after ENDING · M
- **Notice.** Houses and powers can bind themselves in more ways, each making one thing true. *A truce*: neither
  marches on the other until it runs out. *A ward* is asked for where it makes sense: as a term of a peace or a
  truce, or by an envoy's instruction. *An alliance*: when one is attacked, the other is called and is seen to come
  or not. *A marriage* between two houses: the two are kin, with everything kin already means, until it is broken.
- **Run.** By hand: each paper made, kept and broken, and what each side and each onlooker then has to do. Today
  the fourteen forms hold none of the three, and wardship is written and never offered. Then three worlds, eight
  seasons: pacts made, kept, broken. Control: the forms removed.
- **Built in this order, and the last may be cut:** truce, ward, alliance, marriage.
- **Owns.** Three forms in `instruments.yaml`. `data/instruments.py: FORBEAR_OVER` gains one value, the maker's
  own ground. The effect that writes a tie of kin when a marriage is accepted and ends it when the paper is
  broken. One row of `rosters.yaml: occasion_answers` (an ally attacked) and its stamp in
  `queries/world_q.py::questions_for`. The condition under which wardship is offered, in the conditions FORMS built.
- **What reads it, opened.** A promise not to act may cover only the granted ground or the one who receives
  (`FORBEAR_OVER`), never the maker, so "neither marches on the other" cannot be written today in one paper; that
  is the one value added. A truce for a term of years is readable now (peace and tribute run that way). An ally's
  call is not a clause at all: the prompt carries it. Wardship is a written form whose one clause sends the ward to
  live at the guardian's seat.
- **Waits for.** ENDING (same session); WAR AND PEACE, AGREEMENTS, FORMS, AFTERMATH and CAST landed.
- **Wrong if.** An alliance is never called on; a truce is broken with no cost in what others think; a marriage
  produces a child, or needs anyone's recorded sex; a ward is offered by every lord in every season; or the
  marriage clause needs more than the one effect, in which case marriage is cut and the card closes on three.
- **Rests on.** The account's gaps 4, 5 and 10; `ED-IN-0590` (a decision on delegation: "wardship waits"; this is
  what it waited for); `ED-FA-0020` (kin held as hostages, ratified in text); `ED-WR-0011` (no births).
- **Rows.** None. **Moves:** yes. **Stories:** none. (The first draft credited story 20; walked, it ends in a
  foreign invasion and is not playable.)
- **For Jordan to correct.** Whether marriage belongs in the game as a pact with no children.

---

## 4. The 55 sample stories, wave by wave

**On paper.** "Playable" means every step has something to carry it, not that it would arise unaided or read well.
None of the 55 was played. **Five were walked step by step, by the critic of this part:** 6, 17, 20, 34 and 47.
**The rest are the account's reading and were walked by nobody for this plan.** The stories were written against
older rules, and a stricter reading gives lower numbers.

| after | playable, on paper | which |
|---|---|---|
| today | 1 | 53 The Wound Economy |
| waves 2 and 3 as adopted | 7 | adds 7 The Army That Stayed, 14 The Purple Shroud, 21 The Excommunication, 23 The General Falls, 49 The Mediator's Debt, 54 What The Unaffiliated Know (not walked) |
| with part 8 (the strife deck) | 7 | none added by name: the deck bears on whether they arise, which nobody has measured |
| with part 9, before SIDES is counted | 18 | LADDERS: 3 The Hammer's Reserve (not walked). LADDERS and LAWS: 34 Ehrenwall's Count, 47 The Counter She Keeps (walked: the counts work, and each ending needs a law). MATTERS and LAWS: 6 The Debate That Won the Wrong Thing (walked: it holds without its hinge, a concession worded to change nothing, because a paper has no wording of its own), 10 The Penitent Duke (not walked). MATTERS and LEVERAGE: 8 What the Guilds Know, 18 The Stolen Steward (not walked), 17 The Sinigaglia Dinner (walked). PARISH: 36 The Tithe That Fed the Enemy, 50 The Counter That Runs Backward; with MATTERS and LAWS, 4 Vaynard's Wager (not walked) |
| with SIDES counted | 21 | 16 The Empty Fort, 55 The Withdrawal; with PARISH, 44 The Invisible Majority (none walked; the account lists all three as waiting on sides) |
| wave 4 | 21 | ANSWERS frees none by name |

**Not freed by v19, and why.** Two wait on people and land for the Guilds as well as sides (40, 46). Four on
foreign powers that act (11, 25, 38, and 20, which ends in an invasion). Five on one thing each that no card
supplies (1, 13, 15, 24, 31). Twenty on threadwork, held (2, 5, 9, 12, 22, 26, 27, 28, 29, 30, 32, 33, 35, 37, 39,
41, 42, 43, 48, 51). Three are not to be freed (19 is a passage of rules; 45 needs a foreign army; 52's numbers
were never written). That is 21, 2, 4, 5, 20 and 3: 55.

---

## 5. What goes to Jordan from this part

1. **The invented facts**, as one list, when CAST and MATTERS land: every family tie, secret, rumour and stance not
   found in canon or the authored cast. They are held back: the body of each pull request that carries them says
   so, and each row keeps its mark until the list has been read.
2. **Marriage as a pact with no children**: built last, and cut if it does not come out simple.
3. **Values drafted and marked for correction:** the age of majority, 16 (on SUCCESSION); which house each town
   backs (SIDES); which questions the realm argues about (MATTERS).
