+++
title = "Software Factories Need a Why"
date = "2028-04-22"
description = "A software factory can turn specifications into tested changes, but a fast pipeline still needs a purpose and feedback from the people using its output. The Quest Engine offers a way to connect the work of making software to the work of improving the system that makes it."
template = "blog-post.html"
[taxonomies]
categories = ["Software Engineering"]
tags = ["software-factories", "agents", "quest-engine", "ingenio", "feedback-loops", "testing"]
[extra]
scheduled = true
editorial_track = "software-engineering"
series = "quest-engine"
+++

A software factory makes software through a repeatable system rather than a
series of isolated handoffs. Requirements, code, tests, deployment, and feedback
all have a place in that system. Coding agents can do more of the work inside
it, but they do not decide whether the result was worth making.

The name makes me think of
[ingenio](/blog/ingenio-the-engine-inside-engineering/), the Spanish word I
chose for my engineering notes. An ingenio is a sugar cane mill: cane goes in,
sugar comes out, and people have to build and operate the works in between. A
software factory also turns inputs into an output, but the comparison gets
interesting when we ask who chooses the input and what happens after the output
reaches someone.

## What Goes Into the Factory

A request by itself is rarely enough to build from. A team needs context about
the user, the existing system, constraints, and what a successful change would
look like. A specification carries some of that context. Tests and scenarios
give the factory ways to check the result.

StrongDM's [Attractor specifications](https://github.com/strongdm/attractor)
describe components for a software factory built around coding agents. That is
one approach to the idea: specify a workflow and let agents carry out parts of
the implementation and validation. A factory does not have to use that exact
approach, or remove people from review, to benefit from repeatable steps.

Imagine a team building an account recovery flow. The input is not simply "add a
reset button." The team needs to know how a user proves ownership, what happens
when the email never arrives, and how to prevent someone from taking over an
account. An agent can propose the code and run checks. Someone still has to
decide which risks are acceptable and whether the recovery path helps a person
who is locked out.

## A Green Factory Can Make the Wrong Thing

I have seen a smaller version of this problem in
[INGENIO-1](/blog/cognitive-continuous-integration-and-the-broken-agent-loop/).
It took my notes and generated structured specifications. The workflow could run
successfully while producing documents that nobody used. The output was
consistent, but the system had no useful measure of whether it helped a reader.

That lesson applies to a software factory. Passing tests matter, but they only
check what the tests cover. A successful deployment says the change reached
production, not that a user could recover an account. A count of merged changes
says even less about the outcome. Faster production can also make a mistaken
assumption reach more people sooner.

The factory needs checks at more than one boundary. Unit tests can catch a
broken function. An end-to-end recovery scenario can exercise the whole path,
including an expired link. Feedback from support and actual users can reveal a
case the scenario missed. None is a substitute for the others, and each needs
someone responsible for acting on a failure.

## Search, Drive, Renew

The [Quest Engine](/blog/quest-engine-introduction/) gives me a way to look at
the whole loop. It starts with a Why: what improvement are we trying to make for
whom? For the recovery flow, that could be helping legitimate users regain
access without making account takeover easier.

- **Search** for the context: talk to support, inspect existing failure modes,
  understand the security constraints, and find what the current system can
  already do.
- **Drive** the change: choose a strategy, write the specification, implement
  it, and test the recovery paths. Agents can help with each step, within
  boundaries the team can inspect.
- **Renew** after the change: compare the results with the goal, investigate
  failures and unintended effects, and change the product or the factory's
  checks as needed.

Those moves can happen inside a single change and across many changes. An agent
may run a test and revise its code during Drive. The team can also look across
releases and discover that the scenarios themselves missed a common problem.
That discovery should inform the next Search, not just close the current ticket.

## Operating the Factory and the Product

[Development and production](/blog/development-vs-production/) are different
kinds of work. The factory produces changes to the product; the product then
runs in an environment the factory cannot fully reproduce. Incidents, support
requests, accessibility problems, and costs are inputs to the next cycle.
Keeping the product running and improving the system that produces changes both
need time and ownership.

Automation can shorten the distance from an idea to a testable change. It can
also make it tempting to treat the pipeline as finished once it runs on its own.
I would rather have a factory that can stop, show its evidence, and learn from
the people affected by its output. Someone still has to own the Why.
