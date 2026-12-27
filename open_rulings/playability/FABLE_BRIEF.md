# Adjudication brief

## What Jordan asked (verbatim)
> Interrogate current game state for NERS and excessive detail. Spawn agents across slices to collate information,
> refer to videogame precedents and best practices in playability, then use Fable to adjudicate carefully followed by
> an adversarial Opus critique. Fable adjudication will concern NERS, identifying and culling excessive detail, and
> playability. For example, it may be too granular to require specific timber and ore in order for a smithy to produce
> particular weapons given that the game can scale as large as a grand strategy. Conversely, specificity and
> granularity may be more appropriate in terms of customization--choosing your own weapon primitives or designing
> army units--rather than trying to create a fully realistic economy when we can use proxy values and analogues

And, mid-run, a RULING (ledger ED-SE-0099):
> I don't want to be concerned about how fast trees grow and how many there are or the ability to mine iron deposits
> when we can just say some territories have lots of wood and some have lots of iron.

A second RULING the same day (ED-SE-0100):
> When it comes to food, we know that some territories have more arable land. We know that weather/climate over seasons
> can have positive, neutral or adverse effects upon crop growth. We can respect seasonal cycles in crop growth on a year
> to year basis like real life. We don't need to know about corn breeds or soil conditions.

Note what this one KEEPS as well as what it removes. Together the two show the grain Jordan wants: a territory property,
a small set of legible states, real seasonal rhythm; no sub-variety underneath.

A third RULING (ED-SE-0101):
> Remember that we can have trade among settlements, so surfeits and deficits can occur across both good stores as well
> as finances

So the cut is in how things are PRODUCED, not in who holds them: per-settlement stores and money, surplus, deficit and
trade stay. Judge how much the player must do by hand to trade, and what trade must show.

A fourth, a DIRECTION (ED-FA-0101; he hedged it with "likely"):
> King, and likely other political and religious leaders, likely need to have more robust supporting
> characters/staff/courts/bureaucracy that can filter and manage on behalf such that only the most critical
> demands/invitations/etc reaches the character

He then RULED (ED-FA-0102):
> It's why we need to have officials/officers at each rung below the faction leader, and it will need to fan out with
> greater numbers at each rung for manageability. Real life political structures, basically.

Then (ED-FA-0103, put as "could"):
> More characters could be obviated by having more "processing" institutions with many nameless characters represented
> by one or two named characters, eg a court of advisors or a council of a territory

This is the general pattern of his proxy rule applied to people: one body stands for many.

Then (ED-FA-0104):
> settlements communities and hearths just have representatives

Then (ED-FA-0105):
> hearths may be too granular too. we don't need a million random characters

And last, which SETTLES the hearth question (ED-FA-0106):
> hearths stay for named characters arc purposes and stuff, but they don't necessarily need characters

So: settlements and communities have one representative each; hearths stay as a rung but need no representative and no
generated people (rule only on what in the code forces one to be populated); the fan-out and the institutions apply
above settlement level. Hold every filled rung and institution to the headcount principle. Officials and institutions
add people: weigh that against per-person detail and run cost (what an official needs when nobody is playing them, and
what only matters when the player meets or is one).

Design this from existing objects (slice E has a section on what delegation the code already supports). A filter is
people with their own minds, not an engine hiding things; say what the holder can still see and overrule, and what a
filtered-out matter does in the world.

Apply all of these to every case they reach, including by clear implication; do not re-ask what it settles.

## Your inputs
In /tmp/claude-0/s/236039572914/scratchpad/: BRIEF.md (the collators' rules, which bind you too), and
slice_A_economy.md, slice_B_combat.md, slice_C_massbattle.md, slice_D_character.md, slice_E_verbs_politics.md,
slice_F_information.md, slice_G_precedents.md, slice_H_playability.md. Read all eight in full. The repository is
/home/user/ttrpg (game code: engine/season/, modules/). NERS definitions: CLAUDE.md §0.06. Method:
skills/ners/SKILL.md (N = what can the game no longer do; hunt false N-lines; E is a ratio scored last; R includes a
world that generates drama with no player; S includes one method per quantity and pausing across scales; a fix that
adds a system has failed). CODE IS THE MECHANISM; prose is reference.

The collators are cheaper models and can be wrong. Before any verdict that cuts, proxies or folds something turns on a
collator's claim, open the cited file:line yourself (or run the probe) and confirm it. Say which claims you checked.

## What you must produce
1. **The test.** State, in plain words, the rule that decides whether a detail earns its place — the one a future
   builder can apply to a new proposal without you. It must handle the hard cases: detail that no player chooses but
   that makes the unwatched world produce drama; detail that matters only when a player is present; detail that is
   customization; detail that is cheap to run but expensive to learn (and the reverse). Attack your own test on three
   cases where it gives an uncomfortable answer.
2. **Verdicts, system by system**, worst excess first. Each: what exists today; verdict KEEP / PROXY / CUT / FOLD /
   DEEPEN (customization) / PRESENT-ONLY (the computation stays, the player-facing surface changes); the replacement in
   its smallest form, built from objects that already exist; what the player gains; what is lost (the N-line you tried
   to hold); the precedent that bears; confidence; what would overturn it; the ruling that protects or licenses it.
   Every CUT or PROXY names the files and keys it reaches. Do not invent a replacement system.
3. **Where depth should grow**: the customization the player cannot exercise today, limited to what existing code
   already nearly supports.
4. **Playability**: the player's attention and decision load across a season, the action menu, legibility; separate
   presentation fixes from design changes.
5. **NERS** for the game as it stands and for the game after your verdicts: the skill's §10 table (no scores, no
   averages), with R and S claims marked as unmeasured where they are.
6. **Jordan's calls**: only questions that survive CLAUDE.md §0's five tests (superseded, irrelevant, answered by a
   design document, by precedent, by architecture). Framed by consequences in the game, not code, each with your
   recommendation. Expect very few.
7. **Do NOT change**: things that look like excess and are not, with why.

Jordan cannot audit code; write verdicts he can read. No labels you coined without saying what they mean.

## Output
Write to /tmp/claude-0/s/236039572914/scratchpad/ADJUDICATION.md. Write the head and first sections before you
finish checking, and append. At most ~5,000 words. Do not edit anything in the repository. Your reply: the path and at
most 15 lines.

## Note on the tree
The repository is now at 25686532 on branch claude/loving-cray-2s7kdx. It differs from the collators' 303638db only by
the ledger rows above and their id counters. Where two slices disagree, or a slice contradicts the code, the code wins.
Also read the collators' probe scripts where a number matters (scratchpad/C_probe, probeD, probe, E, g_scripts).
