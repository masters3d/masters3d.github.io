+++
title = "Sensors, Actuators, Controllers"
date = "2027-03-31"
description = "Sensing, acting, and controlling each need the other two. The mode names the purpose of the work, while learning can improve how the whole loop runs."
template = "blog-post.html"
[taxonomies]
categories = ["Quest Engine"]
tags = ["quest-engine", "search-drive-renew", "feedback-loops", "systems-thinking", "tiger-beetle"]
[extra]
scheduled = true
editorial_track = "quest-engine"
series = "quest-engine"
related = ["quest-engine-introduction", "an-engine-inside-each-mode", "pause-scan-sprint", "adaptive-control"]
+++

When I feel lost, I need to start by sensing. What is the question asking? What
do I know, and what is missing? Once I have a picture, I can act on it. Then I
can look at what happened and adjust.

That sounds like three separate jobs: a sensor takes in information, an actuator
does something, and a controller uses feedback to steer. I see the same broad
pattern in the [Quest Engine](/blog/quest-engine-introduction/): Search for
context, Drive toward an outcome, and Renew by learning from the work. But the
more I look at each job, the harder it is to separate them.

## What is the goal of the mode?

To sense, I have to act. I might open a log, ask a person, or run an experiment.
I also have to decide where to look and when I have enough information. Those
are choices about the search itself.

To act, I still need to sense. When I change code, I read the code I am changing
and watch the tests. I also steer: if the result is different from what I
expected, I adjust the next step. Acting without any information about what I am
acting on would be a guess.

To control, I need both. I compare a reading with an intended result, then take
an action based on the difference. Even looking back at a finished piece of work
requires gathering evidence and deciding what to change.

So the name of a mode tells me what I am primarily trying to accomplish, not
which activities are allowed. When I am sensing, the goal is a better picture. I
act in service of that picture. When I am acting, the goal is a change in the
world. I sense in service of that change. When I am controlling, the goal is to
steer or improve the work, using both the picture and the actions available to
me.

[An Engine Inside Each Mode](/blog/an-engine-inside-each-mode/) describes a
Search, Drive, Renew loop inside each of the larger modes. This is another way
to see that overlap. Asking a question is an action inside Search. Checking a
test is sensing inside Drive. Looking for a better way to work uses both inside
Renew.

## Steering and improving

Control operates at more than one scale. During Drive, feedback can help me
steer toward the current goal. If a test fails after a change, I inspect the
failure and adjust the code. That is [adaptive control](/blog/adaptive-control/)
during the work.

Renew asks a different question: can I improve the system that does this work?
If the failure exposed a gap in how we test, I might add a check that catches
the same class of problem earlier. The next search has a better signal, and the
next change has a faster feedback loop. The improvement reaches beyond the
particular action that revealed it.

I can also decide that my way of gathering context takes too long, or that I
keep checking too frequently to make progress. Changing the cadence of the whole
loop can improve sensing and acting together. Control includes steering this
run; learning can change how future runs work.

## The tiger beetle

The [tiger beetle](/blog/pause-scan-sprint/) makes the distinction easier to
see. At high speed, it cannot form a useful image of its prey, so it stops,
looks, reorients, and runs again. The
[Cornell report on its pursuit](https://news.cornell.edu/stories/1998/01/tiger-beetles-go-blind-chasing-prey-high-speeds)
describes the stops as a way to find the prey again.

Where is the controller? At the stop, the beetle can use the new picture to
change direction for the next run. That is steering within the chase. It does
not require us to claim the beetle has learned a better hunting method.

The beetle also has antennae to detect obstacles while it runs, as the earlier
post describes. So even this example does not give us an animal with all sensing
switched off during action. Its vision cannot track the prey at speed; another
sense still helps it move. The senses have different jobs.

Now imagine a hunter that repeatedly searches one spot and finds nothing, then
chooses a different spot on a later attempt. If experience caused that change,
that would be a kind of improvement across attempts. I do not know whether this
is how the beetle learns. The distinction helps me ask what happens in my own
work: did I only correct the direction of this run, or did I change something
that will help the next run too?

When I feel lost, sensing gives me a place to start. I can ask what I am looking
for and take a small action to find it. Then I can move toward an outcome, use
feedback to steer, and look back at the way the loop worked. All three functions
are present throughout; the question is which one I need to put in the
foreground now.
