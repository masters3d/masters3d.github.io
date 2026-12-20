+++
title = "An Incident Is Not a Crisis"
date = "2028-04-29"
draft = true
description = "Crisis Engineering by Marina Nitze, Matthew Weaver, and Mikey Dickerson was on my audiobook list in late 2026. Its five indicators of crisis read like the opposite of my severity ladder: an incident is something the process can handle, and a crisis is when the process, and the map behind it, stops working. That is also the short window when the human part of a system can change."
template = "blog-post.html"
[taxonomies]
categories = ["Engineering Systems"]
tags = ["crisis-engineering", "incidents", "severity", "sre", "sensemaking", "books", "change"]
[extra]
editorial_track = "engineering-systems"
related = ["blameless-engineering-debugging-systems-not-people", "development-vs-production"]
+++

_Draft. The book facts and quotes below are linked to their sources. What is
missing is the author's own reaction after finishing the book: which parts
landed, which did not, and one crisis (not incident) he lived through. Add those
before publishing; do not schedule it with only the summary._

In late 2026 I had four audiobooks going, and
[_Crisis Engineering_](https://www.hachettebookgroup.com/titles/marina-nitze/crisis-engineering/9780306836862/?lens=balance)
by Marina Nitze, Matthew Weaver, and Mikey Dickerson had 4 hours and 30 minutes
left. I wrote in [The Books You Read](/blog/the-books-you-read/) that I would
rather read it before I need it.

The title sounds like it is about incidents, and I have written about
[severity ladders](/blog/if-everything-is-a-sev-2-nothing-is/) and what happens
when everything gets filed as a 2.

The book is about something else.

## A crisis is a window

The authors run a firm called Layer Aleph. Dickerson was a
[site reliability engineer at Google from 2006](https://usdigitalserviceorigins.org/interviews/mikey-dickerson/),
joined the HealthCare.gov rescue, and became the first administrator of the U.S.
Digital Service. With that background, the book could have been SRE for
government. Its definition goes somewhere else. In an
[excerpt published by UX Magazine](https://uxmag.com/articles/book-excerpt-the-crisis-worth-using),
they write that in a large organization, "rapid, directed change is possible
only in particular windows of opportunity. We refer to these windows as crises."

Nitze says it more plainly in a
[McKinsey Author Talks interview](https://www.mckinsey.com/featured-insights/mckinsey-on-books/author-talks-how-to-succeed-when-systems-fail).
A complex system is "any system that's made of humans and computers." The
computer part is "generally pretty easy to change," and the human part "is very
difficult to change." Crisis engineering is harnessing a crisis to change the
human part quickly.

That turns a bad week around. Incident habits are about getting back to normal
as fast as possible. The book asks what should not go back.

## Five indicators

Layer Aleph lists
[five indicators of crisis](https://crisisengineering.layeraleph.com/the-five-indicators-of-crisis/)
on its site:

1. A fundamental surprise, something that breaks the organization's "consensus
   reality" (its belief about how things work and what is happening).
2. A failure of sensemaking. Information stops making sense, or changes so fast
   it is useless by the time it arrives.
3. A
   [core function stops](https://crisisengineering.layeraleph.com/the-five-indicators-of-crisis-ii/)
   or falls an order of magnitude behind demand: grounded flights, a claims
   backlog that keeps growing.
4. [Increased visibility](https://crisisengineering.layeraleph.com/the-five-indicators-of-crisis-iii/)
   from regulators, auditors, media, or whistleblowers.
5. A rigid deadline. They add that "most deadlines, and many so-called timing
   constraints, are more flexible than they appear," and a missed one is usually
   a few extra meetings. "Not a crisis."

That last line makes the same argument as my severity post, from the other side.
If everything is a Sev 2, nothing is. If every deadline is a crisis, nothing is,
and the real window gets spent like any other week.

## The map is broken

The first two indicators are about the map, not the system. Nitze puts it this
way in the interview: "if you are in a crisis, definitionally your map of how
the world works is broken in some way."

That is where an incident and a crisis split for me. An incident runbook assumes
the map is right. You know which service is down, who owns it, and what "fixed"
looks like, and the severity tells you who gets woken up. In a crisis those
assumptions are the thing that failed, so the runbook has nothing to hold on to.

"Consensus reality" also sounds close to what I called
[shared reality](/blog/shared-reality-and-the-reality-distortion-field/): what a
team believes is true because people it trusts believe it too. A crisis is when
the world stops agreeing with it.

Their answer to a broken map is physical. Nitze describes a crisis engineering
center, a room where people meet in person, with a convening authority who says
this is the priority and whoever is called in goes "above all else." That is
heavier than an incident bridge, and I think it has to be. You cannot fix a
shared map over a status page.

## After the fire

I wrote in
[Good at It Is Not the Same as Wanting It](/blog/good-at-it-is-not-the-same-as-wanting-it/)
that when a fire is out, I try to spend the next stretch on work that makes the
next fire smaller. The book gives me a sharper version of that. The fire is also
the moment when the people who usually say no are willing to say yes. If I only
restore service, I put the old map back and close the window.

I am not sure yet how often a team like mine sees a real crisis. Most of what I
have lived through were incidents, and the five indicators are a good test for
not calling them anything bigger.

_Next time something breaks, I want to ask two questions instead of one: how do
we get back to normal, and which part of normal should we not get back to?_
