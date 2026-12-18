+++
title = "An Engine Inside Each Mode"
date = "2026-12-18"
description = "Search, Drive, and Renew each contain another loop. The questions change with the scale, but each loop needs a reason, a picture of its context, an action, and a way to learn."
template = "blog-post.html"
[taxonomies]
categories = ["Quest Engine"]
tags = ["quest-engine", "search-drive-renew", "self-similar", "learning", "contextual-awareness", "systems-thinking"]
[extra]
scheduled = true
editorial_track = "quest-engine"
series = "quest-engine"
related = ["the-fractal-pattern-inside-the-quest-engine", "meta-learning-four-levels", "objective-function-search-drive-renew"]
+++

A team has a failing test. An agent searches the logs, makes a change, and runs
the test again. That is a Quest Engine loop at the scale of a task.

But what happened inside the search? The agent looked at an error, tried a way
to explain it, and revised its understanding when the evidence did not fit. The
search had its own search, drive, and renewal.

In [Adding a Time Horizon](/blog/adding-a-time-horizon/) I followed the loop
from an immediate action to a project and a longer strategy. Now I want to turn
the lens inward. Each of the three modes can contain the whole engine. A search
can have a search inside it. So can an action and a review. The names tell me
which frame I am looking at, not which work is allowed to happen there.

## One Loop Inside Each Move

Imagine the failing test belongs to a service the team is changing. The goal is
to make the service safer to change without breaking the behavior people depend
on. Here is how the loop can appear inside each mode of that task.

🔭 **A loop inside Search.** The outer work is understanding the failure. First
inspect the test and gather the available signals. Then choose a hypothesis and
probe it, perhaps by tracing the input through one dependency. Finally compare
that explanation with what the probe showed and update the picture. The action
inside this loop is an investigation; it is still part of the outer Search
because its job is to find out what is happening.

🛠️ **A loop inside Drive.** The outer work is changing the service. Before
making a change, inspect the relevant code and constraints. Implement a small
change, run the test, and use the result to revise it. Repeat for the next
piece. The inner Search gives the action enough context; the inner Renew helps
the next attempt. The outer Drive remains responsible for getting a useful
change into the world.

♻️ **A loop inside Renew.** The outer work is improving the way the team works.
Gather the failures and feedback from the task. Try a change to the process,
such as making a slow test easier to run. Then check whether that change helps
and keep, revise, or undo it. There is action inside renewal, but its target is
the system doing the work: the next search and the next drive should be easier
or more effective.

These are not three separate checklists to finish in order before moving on.
Each outer mode can contain many smaller loops, and each inner loop can have
smaller ones of its own. The probe may require several attempts; the
implementation may contain several probes; the process change may need its own
trial. What repeats is the relationship between finding out, acting, and
improving, not the contents of the work.

The frame matters. Running a test can help an agent understand a failure during
Search, guide a code change during Drive, or evaluate a process change during
Renew. The command alone does not tell me which mode I am in. I have to ask what
the larger activity is trying to accomplish.

## The Five Ws and How at Every Scale

[The Contextual Core](/blog/the-four-ws/) separates the questions. Why is the
directive: what counts as better? Who, What, When, and Where locate the work.
How is the action. The four locating questions connect the reason to the action,
rather than disappearing into the How.

They work inside a mode too. For the investigation above:

- **Why** investigate? To find the cause well enough to choose a safe fix.
- **Who** can explain the behavior or is affected by the failure?
- **What** failed, and what evidence would distinguish the possible causes?
- **When** did it start, and when does it happen?
- **Where** in the service or its dependencies does it appear?
- **How** will we probe it, and what will we change in our understanding after
  the result?

The same questions can be asked for the implementation and the review. The Why
of a code change is to restore the intended behavior safely. The Why of a
process review is to make future changes easier to validate. Each has its own
people, facts, timing, boundaries, and actions.

Those local reasons sit within a larger reason. A project may exist to deliver a
dependable capability over weeks. A quarter's strategy may aim to make the
service easier to maintain across several projects. The immediate task's Why is
to fix this failure safely. Each answer gives the smaller loop a direction,
while the larger goal gives that local reason a place.

At the reflex scale, a function such as moving away from heat can explain the
loop without claiming the body consciously chooses a purpose. At the visionary
edge, a Why could be to make a new way of living possible for future
generations. That is a speculative direction, not a goal every team needs.

A Why at one scale is not automatically correct because a larger goal exists. A
failing test may reveal that the requested behavior was misunderstood, or that a
team is optimizing a metric instead of helping its users. The result can travel
back up: revise the task, reconsider the project, or question the strategy. As
[The Meta Structure](/blog/the-meta-structure/) puts it, the frame moves when we
zoom. The reason for one action may be a step in a larger action.

## Learning Changes the Next Loop

Learning is present in all three modes. In Search, a failed hypothesis changes
the picture. In Drive, feedback changes the next attempt. In Renew, the team
looks across attempts and changes the practice itself. The learning is not
complete just because someone noticed a pattern. It has to reach the next
person, instruction, test, or decision that can use it.

Suppose three investigations found the same dependency confusing. Fixing one bug
teaches the agent about that bug. Updating a shared test fixture or documenting
the dependency can make future investigations better. If the team later notices
that its reviews consistently miss the same kind of evidence, it can change how
it reviews its own learning. That is another loop around the loop, with a
different object of improvement.

That change still needs evidence. Try it on work where the result can be
checked, compare it with what happened before, and keep a way to reverse it.
Agents can collect evidence and propose updates, but people own the goal, the
permission to change the process, and the decision to accept the result.

[The Why Behind the How](/blog/quest-engine-the-why/) gives the human reasons
for the three modes: Mastery for Search, Autonomy for Drive, and Purpose for
Renew. I can want to understand better, have room to act, and know the work is
still worth doing. Those motivations are related to the local Why of a
particular probe or fix, but they are not substitutes for it. “I want to learn”
does not tell me which failure to investigate; “fix this test” does not by
itself tell me why the work matters.

_The time horizon tells me how far out I am looking. The nested loop tells me
where I am within that view. At either scale I can ask why, locate the work,
act, and bring what happened back into the next question. Which loop are you
inside right now?_
