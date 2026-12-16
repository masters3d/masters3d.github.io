+++
title = "Scouts, Builders, Settlers"
date = "2028-03-25"
draft = true
description = "Scouts, Builders, and Settlers map onto Search, Drive, and Renew as modes you switch between rather than fixed roles. Because even Settlers build, Builder generalizes into the doing mode, while Settlers act as Critiquers aligned to an ML gate and choose what legacy to leave as Teachers, Judges, or Leaders of the community."
template = "blog-post.html"
[taxonomies]
categories = ["Quest Engine"]
tags = [
  "quest-engine",
  "search-drive-renew",
  "modes",
  "critique",
  "machine-learning",
  "legacy",
  "leadership",
]
[extra]
editorial_track = "quest-engine"
series = "quest-engine"
related = [
  "quest-engine-introduction",
  "an-engine-inside-each-mode",
  "adding-a-time-horizon",
  "reward-prediction-error",
  "knowing-walking-returning",
  "update-propagation",
]
+++

Over the life of a project, a team, or a career, I cannot stay in one stance.
Sometimes I have to go out ahead into unfamiliar ground and find out what is
actually there. Sometimes I have to put my head down and make the thing happen.
And eventually, if anything I care about is going to outlast one sprint or my
own time on the team, I have to stay with what got made, hold it up to a
standard, and make sure the people who come next inherit something solid.

Those three stances give me a human vocabulary for the
[Quest Engine](/blog/quest-engine-introduction/): **Scouts**, **Builders**, and
**Settlers**, mapped to Search, Drive, and Renew.

Two problems show up as soon as I put those names on the table. First, even
Settlers have to build (standards, schools, systems, shared habits), and Scouts
build rough prototypes too, so "Builder" has to widen beyond construction into
the doing itself. Second, "Settler" sounds passive if I stop at the everyday
meaning of settling down. Making Settlers the **Critiquers**, aligned with an
**ML gate**, gives that third mode its actual job and clarifies which kind of
Settler I want to become when I start thinking about legacy.

## Three modes, not three job titles

People often talk about scouts, builders, and settlers as personality types or
fixed career tracks, as if some folks only explore, others only ship, and a
third group shows up later to keep the lights on. I find the triad far more
useful when I treat all three as modes I step into depending on what the moment
demands, the way I framed switching modes in
[Director and Thinker](/blog/director-and-thinker-work-mode-personalities/).

| Mode                    | Quest Engine | Generalized role     | Core job                                                                |
| ----------------------- | ------------ | -------------------- | ----------------------------------------------------------------------- |
| Scout                   | Search       | Exploring            | Walk unfamiliar ground, test assumptions, and bring back a usable map   |
| Builder                 | Drive        | Doing                | Act on a chosen direction and turn intent into a change in the world    |
| Settler (the Critiquer) | Renew        | Critiquing / ML gate | Test what was made against a standard, gate what stays, and tend legacy |

In **Scout mode**, my job is contextual awareness. I walk ahead of the group,
look for blocked paths and solid footing, talk to the people who already know
the terrain, and sketch a map others can read. A good Scout brings back a usable
map, not a finished building.

In **Builder mode**, my job is committed action. I take the map, pick a path,
own the tradeoffs as they arrive, and carry the work from idea to working
reality.

In **Settler mode**, my job is renewal and legacy. I stay after the rush of
shipping fades. I critique whether what we made holds up, decide what should
become permanent practice and what should be pruned, and pass on what we
learned.

All three modes operate at two scales at once. Inside a single project, I scout
the problem, do the work, and settle the result so teammates can maintain it.
Over a longer arc, a career or a community also shifts its center of gravity:
early on I spend most of my hours scouting and doing, and later more of the work
becomes settling (the same shift from personal output to team and system health
I looked back on in
[Ten Years in Software Engineering](/blog/ten-years-in-software-engineering/)).

When any one mode drops out, the loop breaks predictably. Scouting without doing
leaves a shelf full of maps nobody walked on. Doing without scouting moves fast
in the wrong direction. Doing without settling leaves half-finished structures
behind while everyone chases the next shiny patch of ground.

## Generalizing the builder into the doing

The word "Builder" starts to creak as soon as I look at what Settlers actually
do. Even Settlers have to build. A Settler builds onboarding paths, design
standards, automated checks, rituals, and institutions. Scouts build too: quick
spikes, throwaway scripts, trail markers, and rough sketches meant to test
whether the ground holds weight.

If "Builder" meant anyone who constructs an artifact, every mode would blur into
Builder and the triad would stop separating the work.

[An Engine Inside Each Mode](/blog/an-engine-inside-each-mode/) resolves the
overlap. Each mode contains a complete Search, Drive, and Renew loop inside it.
The outer mode names what the whole effort is trying to accomplish, while the
inner Drive loop supplies whatever action is needed to get there.

That means "building" is a verb that shows up inside all three modes, while the
middle mode itself is broader than construction. Outside software, Drive often
produces a real change in the world without laying a single brick: running an
incident response, deleting dead code, migrating traffic, performing surgery,
making a hard decision, or running a play during a game.

I can try wider labels for that middle slot. **Doer** captures "the doing"
plainly, even if it sounds flat next to Scout and Settler. **Operator** fits
running a live system, though it leans toward upkeep. **Driver** connects right
back to Quest Engine's Drive. **Maker** stretches beyond construction without
covering every kind of execution.

Rather than throwing away a memorable triad, I keep **Builder** as the vivid
engineering example and generalize its meaning to **the doing mode**: any
committed action that turns a chosen direction into a changed world. When I see
someone building something, I can tell which mode they are in by asking what the
building is for.

- **A Scout builds to learn.** The artifact is a probe or a rough map, cheap to
  throw away once the terrain makes sense.
- **A Builder (the doing mode) builds to deliver.** The artifact is the working
  outcome that carries a strategy across the finish line.
- **A Settler builds to last.** The artifact is a standard, a lesson, a
  safeguard, or an institution meant to hold up after the original builder moves
  on.

Same verb, three different objectives and time horizons. Keeping that split
clear lets Settlers build aggressively without confusing their job with shipping
the next feature.

## Settlers as critiquers and the ML gate

The other word that needs sharpening is **Settler**. In casual talk, "settling"
sounds like slowing down, getting comfortable, or defending old walls out of
habit. Inside the Quest Engine, Renew has a much more active job.

Settlers are the **Critiquers**, the ones who critique what was scouted and
built, measure it against standards that outlast one release, and decide what
earns a permanent home. Critique here means careful examination and judgment,
never sniping from the sidelines. A Scout discovers possibilities, a Doer turns
one into a concrete candidate, and a Critiquer decides whether that candidate
deserves to become part of the settled ground.

That job lines up cleanly with how a **gate** works in machine learning, in two
related senses.

First, look at neural network memory gates. Recurrent networks used to break
down on long sequences because information either faded out too quickly or piled
up without bound. Sepp Hochreiter and Jürgen Schmidhuber solved the retention
half in
[Long Short-Term Memory (1997)](https://pubmed.ncbi.nlm.nih.gov/9377276/) with
multiplicative gate units that learn to open and close access to long-term
state. Three years later, Felix Gers, Jürgen Schmidhuber, and Fred Cummins added
the [forget gate (2000)](https://pubmed.ncbi.nlm.nih.gov/11032042/) so a cell
processing a continual stream could reset stale state before unchecked
accumulation broke the network down.

Put those gates together and you get three distinct controls over long-term
memory:

- **The input gate** decides which new candidate updates earn a place in
  long-term state (what enters the legacy).
- **The forget gate** decides which stale patterns get dropped so old baggage
  does not choke the system.
- **The output gate** decides what to surface from long-term memory right now so
  the rest of the system can use it.

Second, look at an evaluation or quality gate in an ML pipeline, alongside the
critic in actor-critic learning that I covered in
[Reward Prediction Error](/blog/reward-prediction-error/). Training produces a
candidate model (the actor or builder). Before that candidate replaces the live
champion in production, a validation gate critiques it across accuracy, subgroup
regressions, latency, and safety thresholds. A candidate can beat the champion
on one headline number and still get rejected because it regresses on a group
that counts. That rejection also feeds back into the next run so the next
candidate improves, echoing why I argued for putting autonomous changes behind a
gate in
[Software 3.0 Needs Engineering, Not Magic](/blog/software-3-0-needs-engineering-not-magic/)
and keeping the grade outside the actor in
[Safe Self-Modification for Agents](/blog/safe-self-modification-for-agents/).

Settlers as Critiquers run the human version of that ML gate. Both failure
patterns match too. A gate jammed shut turns into a territorial gatekeeper who
rejects every Scout's new findings and every Doer's improvements, defending a
map of terrain that stopped existing years ago. A gate propped wide open lets
every half-baked experiment straight into permanent practice until noise buries
the signal and standards collapse. A calibrated gate is selective: it admits
strong work into long-term memory, prunes what went stale, and hands sharp
feedback back to the next Scout and Doer cycle.

I should also name where the ML analogy stops, because
[The Fractal Pattern Inside the Quest Engine](/blog/the-fractal-pattern-inside-the-quest-engine/)
asks for a functional match rather than a forced one. A neural gate or a CI
model gate optimizes weights and numeric thresholds handed to it from outside.
Human Settlers have to choose the values behind those thresholds, settle
tradeoffs that no single metric resolves, and take responsibility for the people
affected by the call (the accountability that stays human in
[Adding a Time Horizon](/blog/adding-a-time-horizon/)).

## Choosing what kind of settler to become

Once I step into Settler mode, the focus shifts from winning today's run to
**legacy**: what holds up after I leave, who can carry it, and what kind of
place I am leaving behind. That also forces a personal choice. If I do not
decide what kind of Settler and Critiquer I want to be, habit decides for me,
and unexamined habit drifts toward turf protection.

Three constructive settler archetypes stand out, each critiquing a different
layer of the system and matching a different part of the ML gate.

**Teachers** focus on capability transfer so the next wave of Scouts and
Builders does not start from dirt (the same move of returning with a corrected
map in [Knowing, Walking, Returning](/blog/knowing-walking-returning/)). When a
Teacher critiques work, they turn the verdict into an explanation people can
reuse: why a design failed, which principle held, and what mental model avoids
the trap next time.

In ML gate terms, Teachers act as the **output gate and teaching signal**,
surfacing hard-won lessons from long-term memory and converting errors into
usable updates. They still build plenty (curricula, onboarding paths, clear
examples, and code reviews that teach), and their legacy is people who stand on
their own and go further than the teacher did.

**Judges** focus on standards, fairness, and hard tradeoffs when incentives pull
in opposite directions. When a Judge critiques work, they test a candidate
against clear bars (reliability, safety, clarity, long-term cost), name the gaps
plainly, and hold the line even when shipping fast would feel easier.

In ML gate terms, Judges embody the **validation gate and input gate**, checking
whether a candidate truly beats the standing bar without hidden regressions
before admitting it into permanent state. They build rubrics, design review
criteria, automated checks, and precedent others can apply consistently, and
their legacy is trustworthy standards and decisions that still make sense when
the Judge is out of the room.

**Leaders of the community** focus on the commons: shared culture, direction,
trust, and whether the group can renew itself over time (mirroring the widening
scope in
[Individual Contributor Levels as Changing Scope](/blog/individual-contributor-levels-as-changing-scope/)).
When a community leader critiques, they examine the gating rules and norms
themselves, spotting rules that turned into dead weight, noticing when newcomers
get shut out, and checking whether people still feel safe saying a broken
process is broken.

In ML gate terms, they steward the **forget gate and gating policy**, retiring
obsolete constraints before the system clogs, routing attention to the right
scouts and doers, and updating what the group measures as conditions change.
They build shared rituals, bridges across groups, and the next generation of
leaders, and their legacy is a community that stays healthy after its original
builders move on.

Most experienced practitioners move across all three over a normal month:
teaching a newer teammate in the morning, judging a tricky design tradeoff at
noon, and tending team norms across the quarter. Still, naming which kind of
Settler you want to grow into changes where you put your time and how you judge
your own contribution. Every one of the three also feeds
[Update Propagation](/blog/update-propagation/) in its own way: through people
(Teachers), through standards (Judges), or through shared culture (Leaders of
the community).

Settling never ends the loop for good. Whenever the terrain shifts underneath a
settled place (a new platform, a new team, or agents changing how engineering
work gets done), a healthy Settler welcomes Scouts back through the gate, steps
into Scout mode again when needed, runs a new Doer pass, and updates the gate
from what the world showed them.

_Sometimes the moment asks me to scout, sometimes to do the work, and eventually
to settle in as a critiquer who guards what deserves to last and lets go of what
does not. Building happens in every mode; the horizon decides what that building
serves. When I step into Settler mode, which part of the gate am I tending
(teaching, judging, or leading the community), and will the place still hold
once I am gone?_
