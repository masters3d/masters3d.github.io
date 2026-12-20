+++
title = "Progressive Sequencing: Building the Next Step"
date = "2028-04-08"
description = "When the way forward is unclear, a small step can reveal what is blocking the next one. Progressive sequencing is a way to build and revise that path as you go."
template = "blog-post.html"
[taxonomies]
categories = ["Engineering Systems"]
tags = ["scaffolding", "progressive-disclosure", "forward-progress", "learning", "async-work", "quest-engine"]
[extra]
scheduled = true
editorial_track = "engineering-systems"
related = ["leverage-and-the-stairs-you-build", "longest-path-learning-data-structures-algorithms-tech-interview", "set-action-reload", "challenge-matching-and-flow", "shared-understanding-as-a-practice"]
+++

I like thinking about a difficult goal as a wall. If I cannot get over it in one
move, I can build stairs. Each step gives me a place to stand while I figure out
the next one.

I wrote about the staircase in
[Leverage and the Stairs You Build](/blog/leverage-and-the-stairs-you-build/).
There I was thinking about the tools, practice, and scaffolding that make a hard
thing possible. Here I want to look at the order of the steps, especially when I
cannot yet see what is stopping me.

I first heard this idea of progressive sequencing from Ben Meer. In his DRIVE
method, the Reverse Engineer step works backward from a goal to milestones and
key tasks, sequencing them logically
([Meer’s description](https://benmeer.com/drive/)). I am applying that idea to
uncertain work, where each result can change which step makes sense next.

## When the wall is invisible

Sometimes the blocker is obvious. A project needs access to a service, and
nobody on the team has permission. Ask for access, name who can grant it, and
record what can be done while waiting.

Other times I only know that I am stuck. I had that feeling while
[learning data structures and algorithms](/blog/longest-path-learning-data-structures-algorithms-tech-interview/).
I was following courses but ran into unfamiliar jargon and code I could not get
running locally. It felt like hitting an invisible wall.

Finding an MIT lecture on dynamic programming gave me a different entry point. I
understood it, then started the course from the beginning and worked through
problems by hand. I did not need a complete map of everything I would learn
before taking that first step.

That experience helps me distinguish two kinds of next step. If I know the
obstacle, I can work on removing it. If I do not, the next step can be an
experiment that helps me see the obstacle. Both can move me toward the goal.

## A step that teaches me something

Imagine a team wants to make a slow report faster. Splitting the work into
"change the database," "rewrite the service," and "update the screen" gives the
team three tasks, but it does not explain where the time is going.

I would first run one representative report and measure the time spent
retrieving the data and rendering it. If retrieval takes most of the time, the
next step could be inspecting the query and testing an index. If rendering takes
most of it, I would look at the screen instead. If the result varies, I would
measure a few more cases before choosing either path.

The measurement is a step even though the report is still slow. It changes what
I know and gives me a reason to choose one action over another. After a change,
I would run the same report again and check whether it actually got faster
without breaking the result.

The steps do not all have to be planned at the start. I need a goal and enough
of a plan to choose the next action. The result can change the plan. That is the
loop I described in [Set. Action. Reload.](/blog/set-action-reload/): act, take
in what happened, and bring it into the next action.

## Showing enough to take the next step

Progressive disclosure has a specific history in interface design. In their 1982
paper on the Xerox Star interface, David Canfield Smith and coauthors use the
term for property sheets that show the properties of the selected object and
reveal more complexity when it is needed
([paper](https://worrydream.com/refs/Smith_DC_1982_-_Designing_the_Star_User_Interface.pdf)).
A setup guide uses a related idea when it starts with one working command and
links to configuration options for the next stage.

I am borrowing progressive disclosure as an analogy for planning, not claiming
the interface-design term as my own. In an interface, someone designs what to
show. In an uncertain project, a test or a conversation can reveal information
that nobody had yet. The goal in both cases is to make the next decision
manageable without pretending the remaining complexity has disappeared.

There is a limit. Hiding an advanced option is different from hiding a cost or a
risk someone needs to know before acting. A setup guide should say if a command
deletes existing data, even if deletion is an edge case. The step should be
small enough to try and clear enough to judge.

## Forward progress

Forward progress is the question of whether useful work can continue rather than
wait forever. It is different from asking whether an action is safe. A lock can
protect shared state, for example, while two operations each wait for a lock
held by the other. The state stays protected, but the work is stuck.

A queue lets a producer and consumer work at different times, but it cannot make
a failed or stopped consumer pick up its work. A retry can help with a temporary
error, but repeating an action forever does not resolve a permanent blocker. A
design for forward progress needs a way to notice the stall and decide what
happens next.

The same question applies when work crosses a team. Imagine a change is waiting
for a security review. A message saying "blocked" tells me very little. A note
with the proposed change, the specific question, the reviewer, and a date to
follow up gives the reviewer a place to start and lets the rest of the team see
what is waiting.

While the review is pending, the team might test the change in isolation or
write documentation, if those tasks do not depend on the decision. It should not
deploy around the review just to keep moving. If no independent work is useful,
waiting and following up is a valid choice. The human version also needs an
owner and a way to recover when a handoff stalls.
[Shared Understanding as a Practice](/blog/shared-understanding-as-a-practice/)
is about keeping that context available and maintained, so the next person does
not have to reconstruct the whole problem from a chat thread.

## Keep the goal in view

A sequence of small tasks can keep me busy without getting me closer. For the
slow report, ten cleanups do not count as a faster report unless the result
changes. Sometimes a test shows that the goal is too expensive, unsafe, or no
longer worth pursuing. Changing direction can be the useful outcome.

This fits the [Quest Engine](/blog/quest-engine-introduction/) for me. Search
helps find the next possibility, Drive takes an action, and Renew uses the
result to improve what happens next. The goal gives those moves a direction. The
[right size of challenge](/blog/challenge-matching-and-flow/) matters too: a
step that is still too large can feel like the original wall.

Forward progress does not mean always taking an action toward the original goal.
Sometimes I need a decision from someone else, a rest, or permission to stop. I
can leave the work in a recoverable state, name what I am waiting for, and
decide when to check again. That is better than pretending motion is progress or
bypassing a safety check.

The next time you hit a wall, try writing down what you know, what you need to
find out, and one step that could tell you the difference. Then see where that
step lets you go.
