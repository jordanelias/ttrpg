# Slice H: best practices in playability (web research, 2026-12-26)

**Use:** a checklist for a systemic strategy/RPG played as one character, turns = seasons. It is outside evidence, not a claim about what this game does: no code was read.

**Evidence marks.** [F] = page fetched (through a summarising model: re-verify a quote before showing it). [S] = search snippet only. [A] = paper abstract only. "Peer" = peer-reviewed; "trade" = practitioner or press, not peer-reviewed.

## Checklist (yes = passes)

Apply H1–H3 first as gates, then the rest. No single "no" means cut: it means proxy, fold or redesign unless the counter applies.

**H1. Real choice.** Does a competent player pick differently in different situations, with each option costing something (another action, a resource, a relationship)?
- Sources: S1 (not always the same pick, not random, a trade-off, situational, lasting, expresses style); S6 (viable options); S5 (with no scarcity there is "no reason NOT to take an action").
- Limit: expressive choices need no trade-off (Meier's naming a city, S2 [S]; S17). Exempt identity choices, but keep them cheap. S5 also found freely tradeable action points so interesting they warped the game around them.

**H2. Discernible and consequential.** Can the player perceive this detail's effect (readout, forecast or event), AND would a decision or story differ if it were replaced by an existing proxy value?
- Sources: S7 (only what reaches the player's mental model counts); S8 (actions and outcomes "discernable and integrated").
- Limit: S7 allows cheap flavour that affects nothing else ("hair complexity"). Some hidden variables pay off only over many seasons, so judge the counterfactual over a long horizon.

**H3. The player has the fun.** Does the player make, or read and react to, the interesting part, rather than the computer computing it unseen?
- Sources: S3, "the player should have the fun, not the designer or the computer": a Civ IV government model that decided for the player was cut although enjoyable to build.
- Limit: this game's R criterion wants drama without player involvement. NPC-side simulation passes if it surfaces as events the player can read (S7: simulation as co-author).

**H4. Forecast before commit.** Before spending the season, can the player see the likely result, rough odds and the main factors?
- Sources: S9 (showing exact Civ IV combat odds raised satisfaction; hidden "nasty surprises" are never good); S1 (err toward too much information); S10 (show every enemy intent); S11 [S] (immediate effects predicted, with breakdown).
- Limit: S10 is a small tactics puzzle; full telegraphing need not transfer. A character can only know what the character knows, so fog can be legitimate if the fog itself is visible. S9 also: people misread probabilities.

**H5. Why-trace.** After the season resolves, can the player trace each consequential outcome to a named cause in one or two lookups?
- Sources: S11 [S] ("clear feedback about cause and effect", nested tooltips); S12 [S] (nested tooltips in CK3); S1 (feedback; never just move on).
- Limit: tooltips can carry complexity that should have been removed. My inference: a cause needing three or more drill-downs is a smell. S18 [S] says opaque prose in place of numbers can heighten narrative involvement.

**H6. Smallest representation.** Is this the least structure that supports the choice or story it exists for, reusing an existing value before adding one?
- Sources: S7 ("minimum representation that supports the kinds of stories"; reuse health over adding a yield variable); S13 (complexity is a budget: comprehension and tracking are costs, depth is the return); S3 (change by halves or doubles, e.g. remove half the upgrades).
- Limit: elegance alone is satisfied by amputation. Dense games (Dwarf Fortress, Paradox) keep audiences. Score what is lost in choice and story first.

**H7. Tenth time and biggest scale.** Is it still interesting the tenth time, and can the things it governs multiply (1 holding to 50) without the decisions multiplying with them?
- Sources: S2 [S] (a tech tree cut because interesting once is not interesting ten times); S5 (100 units means 100 decisions a turn; players act because they must).
- Limit: a choice made only at creation or at milestones is exempt from the repetition half.

**H8. One game, not two.** Does it feed the main loop (a character in a world, season by season), rather than compete with it for attention?
- Sources: S3 (Covert Action: two games "fought with each other"; Pirates! and X-Com work because sub-games serve one focus); S16 (CK3: systems that did not feature characters were reworked to do so).
- Limit: a personal-plus-strategic fusion is two layers by design. The test is which one each mechanic serves and whether the hand-off is legible.

**H9. Delegation as a red flag, or as fiction.** Is it playable without bolt-on automation? Where delegated, is it to a visible agent whose behaviour is predictable, reported and overridable?
- Sources: S5 ("anytime you have to add automation to a game, it's a red flag"); S22 (peer: people misuse or disuse automation unless trust matches what it really does); S19 [S] (forum evidence: players distrust opaque sector AI, ask to set plans it executes).
- Disagreement: Paradox (S19) and others treat delegation as the normal answer to scale. My inference: in a one-character game, ordering a person is native play and can pass where a "governor toggle" would not, if that person's reasons are readable.

**H10. Navigable action list.** At a decision point, are the options distinct, grouped or filtered to what applies, few enough to compare, and are several hard decisions not stacked back to back?
- Sources: S20 (peer meta-analysis: overload rises with complex choice sets, hard tasks, unclear preferences, effort-saving goals); S1 (pacing; too many complex decisions feel out of control).
- Disagreement: S21 (peer meta-analysis) found a mean overload effect near zero. So there is **no defensible magic number**. One cross-national study found too little choice more common and more harmful than too much (Reutskaja 2022, in the Consensus results [A]). These are mostly consumer studies, not games.

**H11. Customization that plays differently.** Do builds or designs behave or read differently, with no trap or dominant pick, and can the player understand each primitive before choosing?
- Sources: S17 (peer: autonomy and control explain enjoyment of customization, functional or cosmetic); S6; S10 (distinctive weapons cut because they were hard to explain).
- Limit: more options is not automatically better. A small experiment (Devlin 2025, n=71, university repository [A]) found customization amount changed none of its outcomes; it was cosmetic avatar creation.

**H12. Story legibility.** Does it produce events that say who did what to whom and why, on stakes a person cares about, selected and surfaced rather than dumped in a log?
- Sources: S7 (prioritise systems that put life, death, wealth, status at stake; players supply intent); S14 (a raw simulation trace "will almost always lack story structure"; curation is required).
- Limit: heavy curation or a storyteller trades away surprise. Automated "interestingness" heuristics are unproven (S15: inconclusive, n=24).

## Where sources disagree

1. **Hide or show numbers:** S9, S10, S11 show them; S18 and the apophenia line (S7) value ambiguity. Reconcile (my inference): show what informs a choice the player is about to make; prose is fine for colouring what already happened.
2. **Automation:** a warning sign (S5) against the normal scaling tool (S19).
3. **Simulation depth:** S3 and S10 cut for clarity; S7 and S14 want rich simulation, on the condition it reaches the player or is curated.
4. **Choice overload:** S20 against S21.
5. **Depth:** Sirlin's definition is about expert multiplayer (S6); it does not settle single-player depth.
6. **Player optimisation:** S4 ("players will optimize the fun out of a game") says close dominant routes; the same column says put the player in control of their experience.

## What this suggests for adjudication (inference, not sourced)

- **Specific timber and ore for a weapon:** passes only if the player decides something about sourcing, sees it, and it stays interesting across many settlements (H1, H2, H7). Otherwise proxy with an existing supply or prosperity value.
- **Material as a weapon primitive:** different matter. It passes H11 if the chosen material changes how the weapon behaves and is shown at the moment of design. The same noun can be cut from the economy and kept in customization.
- **Scale:** ask H7 and H9 of anything that exists once per settlement, unit or person.
- **Menus:** count distinct intentions, not verb variants (H10).

## Sources

| id | source | author, date, venue, status |
|---|---|---|
| S1 | https://gamedeveloper.com/design/gdc-2012-sid-meier-on-how-to-see-games-as-sets-of-interesting-decisions | L. Alexander reporting Meier, 2012-03-07, Game Developer, trade [F] |
| S2 | https://www.escapistmagazine.com/v2/gdc-2012-sid-meier-sees-interesting-decisions-even-in-rhythm-games/ | The Escapist on the same talk, 2012, trade [S] |
| S3 | https://www.gamedeveloper.com/game-platforms/analysis-sid-meier-s-key-design-lessons | S. Johnson, 2009-05-05, Game Developer magazine column, trade [F] |
| S4 | https://www.designer-notes.com/game-developer-column-17-water-finds-a-crack/ | S. Johnson, 2011-03, column, trade [F] |
| S5 | https://www.designer-notes.com/my-elephant-in-the-room-part-1/ | S. Johnson, GDC 2022 talk, posted 2023-03-31, trade [F] |
| S6 | https://www.sirlin.net/articles/balancing-multiplayer-games-part-1-definitions | D. Sirlin, page dated 2014-08-15 (definitions 2001–02), trade [F] |
| S7 | https://www.gamedeveloper.com/design/the-simulation-dream | T. Sylvester, 2013-06-02, Game Developer (ties to his book Designing Games), trade [F] |
| S8 | https://www.wikipedia.org/wiki/Rules_of_Play | Salen & Zimmerman, Rules of Play, MIT Press 2003; book not opened, secondary summaries [S] |
| S9 | https://www.designer-notes.com/game-developer-column-9-playing-the-odds-3/ | S. Johnson, 2009-10, column, trade [F] |
| S10 | https://gamedeveloper.com/design/-i-into-the-breach-i-dev-on-ui-design-sacrifice-cool-ideas-for-the-sake-of-clarity-every-time- | A. Wawro quoting J. Ma, 2018-03-05, trade [F] |
| S11 | https://admin-forum.paradoxplaza.com/forum/developer-diary/victoria-3-dev-diary-29-user-experience.1506484 | Paradox UX designers, date not verified, developer diary; fetch returned HTTP 500 [S] |
| S12 | https://admin-forum.paradoxplaza.com/forum/developer-diary/ck3-dev-diary-16-tutorials-and-tooltips-and-encyclopedias-oh-my.1345581 | Paradox, date not verified, developer diary [S] |
| S13 | https://gamedeveloper.com/design/design-101-complexity-vs-depth | D. Felder, 2015-05-21, Game Developer blog, trade [F] |
| S14 | https://consensus.app/papers/details/w:cb9c7836-a509-41d9-a457-b5369fd2c0a7/?utm_source=claude_desktop | J. Ryan, "Curating Simulated Storyworlds", 2018, PhD thesis, UC Santa Cruz (committee-reviewed) [A] |
| S15 | https://consensus.app/papers/details/w:abaa781b-3cd1-4834-9310-55df952d75dc/?utm_source=claude_desktop | Lessard et al., 2026, FDG conference, peer [A] |
| S16 | https://www.pcgamesn.com/crusader-kings-3/wandering-characters | press quoting H. Fåhraeus, date not verified, trade [S] |
| S17 | https://consensus.app/papers/details/w:1e1f6957-9f14-489b-a91e-afd0bb7cb6a0/?utm_source=claude_desktop | Kim et al., 2015, Computers in Human Behavior, peer [A] |
| S18 | https://tommartin.myblog.arts.ac.uk/?p=254 | student case study of Dwarf Fortress, weak [S] |
| S19 | https://admin-forum.paradoxplaza.com/forum/developer-diary/stellaris-dev-diary-142-sectors.1163477/page-5 | Paradox diary and forum replies, date not verified, weak [S] |
| S20 | https://consensus.app/papers/details/w:7dc60da1-d6aa-47bf-9195-013959390c46/?utm_source=claude_desktop | Chernev et al., 2014, J. Consumer Psychology, peer meta-analysis [A] |
| S21 | https://consensus.app/papers/details/w:f0cd1c81-9839-4802-a917-7b8062771055/?utm_source=claude_desktop | Scheibehenne et al., 2010, J. Consumer Research, peer meta-analysis [A] |
| S22 | https://consensus.app/papers/details/w:6af51bb1-391d-46b4-8860-9c50ae479d3b/?utm_source=claude_desktop | Lee & See, 2004, Human Factors, peer review article [A] |

Also cited: [Reutskaja et al. 2022](https://consensus.app/papers/details/w:359c842c-9aec-4999-b844-1c09dfa69656/?utm_source=claude_desktop), J. International Marketing; [Devlin 2025](https://consensus.app/papers/details/w:338380d4-6324-4013-b3c0-bc2a7989a983/?utm_source=claude_desktop).

Consensus searches: [choice overload](https://consensus.app/quick/?q=choice+overload+meta-analysis+moderators+of+number+of+options&utm_source=claude_desktop), [customization](https://consensus.app/quick/?q=video+game+character+customization+autonomy+enjoyment+player+experience+experiment&utm_source=claude_desktop), [emergent narrative](https://consensus.app/quick/?q=emergent+narrative+simulation+player+perception+story+sifting+curation+evaluation&utm_source=claude_desktop), [automation trust](https://consensus.app/quick/?q=trust+in+automation+appropriate+reliance+transparency+delegation+review&utm_source=claude_desktop).

## Not checked

- No game code or game documents were opened; no heuristic has been applied to a real mechanic.
- [S] attributions come from a search tool's summary of several results: the URL given is the likeliest source, not a page I confirmed.
- Scholar Gateway returned ACCESS_DENIED. No full papers were read.
- No GDC video was watched; Sylvester's book was not opened.
- No source found on seasonal pause-and-decide pacing specifically (King of Dragon Pass / Six Ages searches gave nothing usable).
- Peer-reviewed work directly on grand-strategy legibility or micromanagement: none found in these searches, which is not evidence none exists.
