# Deposing somebody begins at the top (after its one critique)

**What you said.** Major subterfuge, such as trying to depose a ruler, is a coordinated effort dictated from the top down by a noble of high standing who has something to gain. Most people have duties to see to first.

**What the game does.** Six worlds, eight seasons each. Every world has 2,200 to 2,600 invitations to plot, one act in fifteen of all that is done, and 75 to 95 plots begun, about half of them by people who hold no post. Anybody begins one against any post-holder they think ill of (`world_q.plot_targets`), and nothing asks what they stand to gain. Crowds are invited, hundreds of times, and can never join.

**What a plot can do today.** Only a lesser lord can lose a post to one, by a motion its members carry. Against the King, the Duke, the Duchess or the Confessor a plot brings no motion. It is where an attempt on a ruler's life may come from (ED-FA-0129). The motions against the King are a different thing: any member of Parliament he has wronged may call him to account openly (ED-FA-0119). That is a lawful road and not a plot, and stays as it is here; who may remove a ruler, and for what, is the institutions session's.

**The smallest change: who may begin.** One question where a target is offered (`world_q.may_plot_against`), which every road to a plot already passes through. It is the characters session's gate for grave acts, and this is what it asks for a plot:

1. **Standing.** Against the head of a house or body, only another head begins. Against anybody else, somebody whose own post is as high and carries a power of its own; a title alone, such as queen or heir, is not enough.
2. **Something to gain, as they know it.** Any one of: the post is what they want (`npcs.yaml: wants`); the target has gravely wronged them or theirs (a death, a seizure, a post or land taken); a warrant of the target's is out against them. Dislike is none of these. Land and a case against oneself are left out until somebody's own memory can answer for them.
3. **No honest road left**, as that gate asks of every grave act.

**Whom they ask.** Single people, never a crowd, and only where the asker knows a reason: sworn to them or serving under them; kin or friend; gravely wronged by the target. **Somebody close to the target** (kin, sworn to them, serving under them) only where they have a grave wrong or a gain of their own. What binds them to the target then counts against the asker from the first invitation; today it counts only from the second person asked.

**Caution.** Everybody asked can talk, so a plot stays small.
- Whoever asks weighs each invitation against how many outside the plot already know of it, by what the asker has heard: those who said no, and any word that it is talked of. Each one makes the next invitation less worth the risk, and soon not worth it.
- When they hear that the target, or the target's own people, have been warned, they let it drop. The act exists (`release`), and nobody uses it for this today.
- Being found out costs what the lies session says exposure costs: belief, respect, and a case to answer.

**Who directs.** Whoever began it asks the others in, as now, and alone brings its motion. Giving each member a task needs something new to carry and read it, and is left out.

**A lesser person with a wrong** petitions, opens a case, or tells somebody higher.

**Left out, and yours to bring back.** That lesser people never begin a plot against a ruler is stronger than your word, which was "more likely". Gentlemen without a duke have done it. I have made it never for the sake of a plain rule.

**Counted.** Under these rules, at the opening of worlds 1 and 2 two people could begin a plot: the Duchess and the Duke, each against the King, because each wants the throne. After four seasons, one in world 1 (the Duke) and two in world 2 (the Duchess; and the Confessor against the Inquisitor, over an arrest). Today there are about 20 such pairs of somebody and a target at the opening, and 150 to 300 later. So: a plot or two in a world, and nearly always against the King. If that is too few, the second point is the one to widen, by writing for more of the great what post they want: only a few have it written.

**Coordinator's word (2 January, ED-FA-0185): build it**, as a case of the characters session's gate. (1) The rare exception stays: somebody below may begin one against a head only over the gravest wrong (a death of their own kin, or their own ruin), never for gain, and they seek out a head or a great lord to lead it before anybody else. (2) Whoever moves in Parliament to EMPTY a ruler's seat is a head, or moves it for one who asked, and the record says for whom; a member wronged in their own person may still call the ruler to account, which ends in censure at most. Waits on the coordinator's answer about ED-FA-0119. (3) What the great want is the cast session's to write.

**Meeting point with the characters session.** `world_q.may_plot_against` owns who may begin; it reads `stake_q.stake(p, victim, fx)` (`worth`, `kind`: aim, wrong, threat, `of`) and `stake_q.no_honest_road(p, victim, fx)`. Theirs lands first.
