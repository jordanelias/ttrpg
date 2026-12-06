# C-FEUD — flagship chain premise check: FEUD / DUEL

Agent C-FEUD. Repo /home/user/ttrpg. Read-only (no repo edits). Scratch scripts: /tmp/claude-0/s/820534643000/scratchpad/c_feud/.
Method: premise-check SKILL (STEP 0 → 7). O below is written BEFORE opening notes or code for this chain
(caveat, as C-SUCC: the caller's prompt already named code facts — H-337 grudge polarity, learned regard 25-65x smaller, challenge
accepted twice, stakes all 'blood', 0/66 accept scorings with risk, mirror 52/48, wound 8 claims / yield 1 witness, reverse dispute,
0 stance rows move — so O is not perfectly blind; it is written from the words, and those facts are treated as claims to RE-RUN, not as O).
Status: IN PROGRESS — written incrementally.

## STEP 0 — FRAME
PREMISE (verbatim, the caller's sentence): *"When one person insults, wrongs or humiliates another, the wronged remembers; he may
answer with words, a challenge to a duel, a plot or violence; the duel is fought and one side yields or falls; the people who saw it
take sides; the quarrel is settled, or it passes to kin and friends and comes back."*
Scope: SLICE named by the caller — entry link = the wrong (insult / wrong / humiliation act); exit link = the quarrel settled, or
inherited by kin and friends and returning, plus the narrative record. Two scales: season loop (engine/season) and module
(modules/combat, the duel's resolution).

## STEP 1 — CHAIN (links, in play order; provisional dependencies in [ ])
| # | link (plain sentence) | deps |
|---|---|---|
| L1 | THE WRONG: one person performs an act that insults, wrongs (harms, cheats, betrays) or humiliates another, as one authored event | — |
| L2 | WHAT THE WRONG WRITES: the act leaves a grievance in the wronged (a remembered injury naming the wrongdoer), lowers his regard for the wrongdoer, and is known to those who saw it | L1 |
| L3 | MEMORY: the wronged REMEMBERS — the grievance persists across seasons (fades slowly, or not at all for a grave wrong), and is proportional to the wrong (humiliation in public > slight in private) | L2 |
| L4 | THE CHOICE TO ANSWER: the wronged's decision layer offers him answers — words (a retort, demand for apology), a challenge to a duel, a plot, violence — and picks among them by what he values and the size of the grievance; no grievance → no answer | L3 |
| L5 | THE CHALLENGE: a challenge is one act addressed to the wrongdoer, with stakes (first blood, yield, death) | L4 |
| L6 | ACCEPT / REFUSE: the challenged decides to accept or refuse; his choice weighs his own risk (the challenger's skill vs his) and the cost of refusal (shame, lost standing); refusing is visible and costs | L5 |
| L7 | THE DUEL: the duel is fought between the two, by their skill, arms and armour; better fighter wins more often; mirror ~50/50 | L6 |
| L8 | THE OUTCOME: one side yields or falls (wounded, killed); the stakes chosen bound the outcome (first blood stops at a wound, death may kill); the result is known — to the two, and to those who saw it | L7 |
| L9 | THE WITNESSES TAKE SIDES: those who saw the duel move — regard toward victor/loser, honour/standing of each changes; some side with the winner, some with the loser (kin of the loser especially) | L8 |
| L10 | SETTLEMENT: the duel (or an apology, a pardon, a forgiveness, a payment) settles the quarrel — the grievance closes; the loser does not re-challenge at once; the winner has no fresh grievance to answer | L8 |
| L11 | INHERITANCE: if not settled (or if the wronged dies), the quarrel passes to his kin and friends — they take up his grievance against the wrongdoer | L8 L10 |
| L12 | RETURN (REVENGE): the inheritors answer in their turn (challenge, plot, violence) — the feud comes back | L11 L4 |
| L13 | RECORD: the Event log tells the story with causes[]: X insulted Y; Y remembered; Y challenged X; X accepted; they fought; X yielded; the crowd turned on X; the matter closed / Y's brother took it up | all |

## STEP 2 — ORDINARY ACCOUNT (O), written from the words before reading notes or code
| # | O predicted (E-classes that apply) |
|---|---|
| L1 | E2: one event, an author (wrongdoer), a target (wronged), a time, a trace. E3: insult (words), wrong (a harmful/cheating/betraying deed), humiliation (an insult before witnesses / a defeat shown) are three nameable acts or one act with a severity. E4: the decision layer OFFERS an insult to someone with low regard / rivalry (a CK-style AI insults rivals) [GENRE for "offered"]. E9: no wrong → nothing downstream |
| L2 | E4 direction: the wronged's regard for the wrongdoer FALLS (never rises), and a grievance naming the wrongdoer is written in the wronged. Proportion: humiliation > insult > slight; a wrong witnessed by many is known to many. E10: the witnesses' beliefs record it. E8: the insulter loses something (regard of witnesses, honour) [GENRE] |
| L3 | E6: the grievance persists across seasons; fades slowly; a grave wrong (killing kin) does not fade for years [GENRE: CK "never forgive"]. E4: its size is proportional to the wrong and is the SAME size wherever it is read (the decision layer reads what was written, not a much smaller copy). E11: a kindness raises regard; a wrong lowers it — opposite polarity |
| L4 | E4: the bigger the grievance, the more likely an answer; E9: zero grievance → no hostile answer is ever chosen toward that person. The choice between words / challenge / plot / violence depends on who the wronged IS (a proud swordsman challenges; a schemer plots; a weak man retorts or bides his time) and on the relative strength (a weak man does not challenge a champion). E5: the wrongdoer can refuse a demand. All four answers are OFFERED to the wronged |
| L5 | E1: anyone can challenge anyone of comparable standing [GENRE: honour cultures restrict duels to peers]. E2: one act; author, addressee, stakes. E3: the stakes are chosen by the challenger (and maybe negotiated): first blood / yield / death — at least two levels |
| L6 | E4: the challenged's willingness falls as the challenger's advantage rises (a weak man refuses a champion) and rises with the shame of refusing. E5: refusal is possible, visible, and costs (honour, regard of witnesses). E2: one act per challenge — accepted once. E9: a challenge already accepted cannot be accepted again |
| L7 | E4: skill, arms, armour, wounds decide; better fighter wins more; E12 mirror ~50/50 and flips on swap; same seed → same duel |
| L8 | E4: yield ends it without death; a fall is a wound or death; the stakes cap it (first blood stops at the first wound). E10: the result is in the record; everyone who watched learns both the wound AND the yield (the same audience for both). E9: a yielded loser is not killed after yielding [GENRE]. E11: winning ≠ losing in effect |
| L9 | E3: "the people who saw it" = the witnesses (those present). E4: their regard/standing judgement of victor rises, of loser falls (or the crowd sides with the wronged party if the duel was just); kin/friends of the loser side with him. Some regard row MOVES for witnesses. E10 traceable |
| L10 | E4: a duel fought to its stakes SETTLES: the grievance closes (or shrinks); the loser cannot immediately re-challenge over the same wrong; the winner has no NEW grievance. E11: forgiveness / pardon / apology also close a grievance, without fighting. E7: a settled quarrel stays settled unless a new wrong. E12: no loop where every duel spawns the next |
| L11 | E3: "kin and friends" = family (by blood/marriage) and those with high regard for the wronged. E4: when the wronged dies (or loses and the quarrel is unsettled) his kin/friends acquire a grievance toward the wrongdoer, proportional to closeness. [GENRE: CK blood feuds pass to heirs] |
| L12 | E4: the inheritors answer (challenge / plot / violence) — the feud returns, generations later in some cases; E6 slower than the first answer; E12 not every season forever: there is an exit (settlement, reconciliation, extinction of a line) |
| L13 | E10: each step is an Event with causes[] linking the answer to the wrong, the duel to the challenge, the side-taking to the duel, the revenge to the inherited grievance; a player can read the feud as a story |
