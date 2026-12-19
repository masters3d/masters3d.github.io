+++
title = "Crisis Engineering"
date = "2029-01-07"
description = "A review of Crisis Engineering and its connection to SRE: incident command, sensemaking, shared purpose, and turning crisis lessons into lasting improvements."
template = "blog-post.html"
[taxonomies]
categories = ["Engineering Systems"]
tags = ["crisis-engineering", "sre", "sensemaking", "incidents", "engineering", "AI", "books"]
[extra]
editorial_track = "engineering-systems"
scheduled = true
related = ["the-books-you-read", "blameless-engineering-debugging-systems-not-people"]
+++

I just read
[_Crisis Engineering_ by Marina Nitze, Matthew Weaver, and Mikey Dickerson](https://www.hachettebookgroup.com/titles/marina-nitze/crisis-engineering/9780306836862/?lens=balance),
and I liked it. The examples I noticed ranged across government, nuclear
engineering, and software. The publisher describes the book as a hands-on guide
to leading through chaos, built from cases including the rescue of
HealthCare.gov, wildfire response, and pandemic logistics. It also frames the
approach around recognizing five signals of a crisis. That range helped me see
the book as a general approach to engineering under pressure, not a guide only
for software outages.

The connection I saw was to Site Reliability Engineering. SRE takes lessons from
operating software systems and makes them into practices other teams can use:
responding to incidents, communicating clearly, learning from outages, and
tracking work that makes the system more reliable. _Crisis Engineering_ seems to
extend that operational mindset to situations where the system may be a
government program, an emergency response, or a complex engineering project. The
details change, but people still have to understand what is happening,
coordinate decisions, and improve the system while the crisis is unfolding.

## Making sense together

Sensemaking was my favorite idea in the book. During a crisis, the facts are
incomplete and often spread across people who each see only one part of the
system. A team has to compare those partial views, decide what is known, and
keep revising its explanation as new information arrives. That gives people
something better to act on than the first plausible story.

Shared purpose helps the team do that without requiring everyone to have the
same expertise or agree on every explanation. If the purpose is to keep people
safe while restoring a service, each person can make decisions from their own
role while the group keeps the same outcome in view. Disagreement about what
caused the problem can stay visible instead of turning into a fight about whose
account wins.

This is also part of how SRE organizes incident response. Google's
[incident-management guidance](https://sre.google/resources/practices-and-processes/incident-management-guide/)
uses three Cs: coordinate, communicate, and control. It describes roles such as
an Incident Commander, who coordinates the response; a Communications Lead, who
keeps updates moving; and an Operations Lead, who focuses on mitigation and
recovery. The separation matters. The person changing the system should not also
have to answer every incoming question and keep the whole response organized.

I see a close connection here to the book's emphasis on sensemaking and shared
purpose. Clear roles give people a way to contribute their local knowledge
without losing the common picture. Communication is not an announcement after
the decision; it is how the picture gets shared and corrected. The shared
purpose gives the response a direction, and the incident structure helps the
team move in that direction.

## After the immediate crisis

The SRE connection continues after service is restored. Google's
[postmortem guidance](https://sre.google/sre-book/postmortem-culture/) treats
the write-up as a way to understand contributing causes and define actions that
reduce the chance or cost of a repeat. Those actions then need owners and a
place in the team's backlog. Otherwise the team can learn what should change
without ever changing it.

I liked that _Crisis Engineering_ also draws attention to the work that follows
the immediate response. A crisis can expose many things that need to change; the
challenge is turning those observations into work that people can carry forward.
SRE gives this a familiar shape for software teams: document what happened,
identify corrective actions, prioritize them alongside other work, and check
that they are completed. The wider crisis-engineering view asks similar
questions in organizations that may not have an on-call rotation or a software
backlog.

That follow-through may be harder outside software. An SRE team can put a
corrective action in its service backlog, but a crisis that crosses agencies or
engineering disciplines may have no single team with the authority and time to
own it. I would have liked more about how the book handles that handoff, and how
temporary measures get reviewed after the urgency fades.

## What I wanted more of

I wanted more about how AI could help with this work. An AI could collect
updates, maintain a timeline, and keep observations separate from hypotheses. It
could surface unanswered questions or remind the group when two people are
working from different assumptions. That would support the sensemaking work; it
should not decide which explanation is true or turn uncertainty into a confident
summary.

That is where the connection to SRE makes the AI question concrete for me.
Incident response already has roles, updates, logs, and post-incident actions.
AI could help keep those pieces connected while people are busy restoring the
system. But a team still needs to inspect what the AI collected, agree on what
it means, and own the decision. I would like to see more about how to put AI
inside those processes rather than add it as a separate tool for writing a
summary. That connects to the hands-on process I described in
[Elon's Algorithm](/blog/elons-algorithm-manual-process/): understand the
current work before trying to change or automate it.

I wanted a clearer life cycle for emergency workarounds. Some fixes are meant to
be temporary, but they can stay in place long after the emergency. I would have
liked a clearer way to keep track of who owns a temporary fix, when it should be
reviewed, and what would let the team remove it. The work does not end when the
immediate problem is solved.

I recommend the book. SRE gave software teams a practical way to learn from
operating systems; _Crisis Engineering_ helped me see how that thinking can
apply to other kinds of complex work under pressure. I would like to see more
about how teams keep temporary measures from becoming permanent and carry
lessons into the next crisis.
