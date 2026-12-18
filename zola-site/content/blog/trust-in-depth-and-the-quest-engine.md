+++
title = "Trust in Depth and the Quest Engine"
date = "2028-03-18"
description = "AWS's Scope, Know, Bound, and Observe layers expose what Search, Drive, and Renew need around them before an agent can safely act on its own."
template = "blog-post.html"
[taxonomies]
categories = ["Software Engineering"]
tags = ["quest-engine", "agents", "ai-safety", "governance", "search-drive-renew"]
[extra]
scheduled = true
editorial_track = "software-engineering"
related = ["quest-engine-introduction", "objective-function-search-drive-renew", "safe-self-modification-for-agents", "measuring-an-agent-beyond-task-completion"]
+++

The help desk example in
[Shawn Bice's AWS post, _Trust in Depth: Giving agents more autonomy without losing control_](https://aws.amazon.com/blogs/machine-learning/trust-in-depth-giving-agents-more-autonomy-without-losing-control/),
published October 15, 2026, starts with an ordinary request. Offboard an
employee. Block his access, transfer his mailbox, and reclaim a license.

Then Legal needs the emails preserved for a dispute. The cheapest license might
not preserve the hold. Giving the successor access before blocking the departing
employee's sign-in could leave the wrong person able to open the mailbox.

I can describe that work with the
[Quest Engine](/blog/quest-engine-introduction/). Search establishes the
account, the successor, and the preservation requirements. Drive makes the
changes. Renew checks the outcome and improves how the next offboarding works.

But describing the work leaves a question unanswered. What actually stops the
agent from doing it in the wrong order?

## Where the layers fit

Bice describes four layers: **Scope** before a run, **Know** at deployment,
**Bound** during execution, and **Observe** after each run. Automated reasoning
supports precise rules across those layers. I read these as requirements around
the Quest Engine's loop, rather than four replacement names for its moves.

**Scope** overlaps with Search and with deciding what better means. The team
defines the job, the permitted tools and data, the forbidden outcomes, and the
decisions a person keeps. In
[The Objective Function Is the Human-Agent Interface](/blog/objective-function-search-drive-renew/),
I described an action space: what the agent may read, write, run, change,
delete, publish, or escalate.

The gap is turning that description into a restriction the agent cannot change.
A prompt saying "do not delete the account" still leaves the agent able to call
a delete tool if it has one. In AWS's example, the agent receives six tools and
account deletion is absent. Search can help discover the necessary permissions;
someone must configure and enforce them.

**Know** has a narrower meaning here than knowing the context. AWS describes an
approved agent registry, a distinct identity for each agent, and identity checks
on each request. An operator should be able to trace an action to an agent and
the authority under which it acted.

The Quest Engine's shared understanding helps people agree on who owns the work.
That agreement does not authenticate a tool call. A worklog with an agent's name
also cannot establish that the named agent made the request. The missing pieces
are identity, delegated authority, and attribution enforced by the systems
receiving the requests.

**Bound** overlaps with Drive, but it constrains Search and Renew too. Searching
can expose private records. Renewal can change instructions or permissions.
Every mode can take an action that needs a limit.

AWS describes policy enforcement at AgentCore Gateway for tool calls routed
through it, plus sandbox boundaries and content guardrails. The gateway's
coverage matters: a second route to the same service would need equivalent
controls. Adaptive control inside the agent helps it choose a better next step;
an external policy check must still reject a forbidden one.

**Observe** supplies evidence for Renew and feedback for the next Search. AWS
describes traces of model calls, tools, policy decisions, and results, with
evaluators for qualities such as correctness and tool choice.

The Quest Engine already calls for comparing results with expectations and
carrying improvements forward. To do that reliably for an agent, I need more
than its summary of what happened. I need records from the tools and enforcement
systems, connected to the same run. A successful API response tells me a request
worked. It does not tell me the employee was offboarded correctly.

## The order has to be enforced

Imagine giving the help desk agent all six tools, each individually approved. It
can still combine them incorrectly.

In Bice's example, the gateway rejects mailbox conversion until sign-in has been
blocked. Later, it rejects the license change until the legal-hold requirements
have been checked. The agent finds a preservation requirement, places the hold,
confirms it is active, and changes to a license that supports it. The task
finishes without someone approving every call.

That adds something specific to the Quest Engine comparison. A strategy may
describe the right sequence, but the environment needs to remember which
prerequisites actually succeeded for this account. An attempted sign-in block
cannot count as a successful block. A hold checked for another employee cannot
satisfy this employee's requirement.

If I were implementing this workflow, I would test those cases directly. Try
conversion before blocking sign-in. Try it after a failed block. Present a hold
result for a different account. Try the license change while preservation status
is unknown. The expected result in each case is a rejection before the protected
change occurs, with enough evidence to explain why.

These are proposed acceptance checks, not tests I have run against AWS or a
Quest Engine implementation.

The article goes further than testing. Automated reasoning can establish that a
precisely specified rule holds across the paths covered by a model and its
assumptions, or find a counterexample. That qualification matters. A proof about
the modeled gateway cannot establish that no unmodeled credential or alternate
API route exists.

It also cannot decide whether a policy captures everything Legal intended.
People still have to settle ambiguous requirements. More test cases help find
mistakes; they do not establish the same claim as a proof over a specified
model. Neither excuses a wrong specification.

## What I would add around the loop

[Safe Self-Modification for Agents](/blog/safe-self-modification-for-agents/)
argues for keeping the goal, the grade, and the undo outside the agent's reach.
Trust in Depth broadens the question from an agent changing itself to every
action it takes under delegated authority.

The Quest Engine supplies a way to organize understanding, action, and
improvement. The posts describing it do not supply an agent registry, an
identity service, a policy gateway, a sandbox, or an audit system. Those need
implementations and evidence of their own.

I would start by writing a small agreement for one workflow:

- The human owner defines success, forbidden outcomes, and when to ask for
  judgment.
- Each agent acts under a distinct, revocable identity with only the
  capabilities needed for that job.
- An external enforcement system checks both the requested action and its
  prerequisites, using trustworthy state for the correct account.
- The run leaves a record of attempts, policy decisions, completed changes, and
  the final outcome.
- Renewal proposes improvements from that evidence. Changes to permissions or
  the checks that grant them require separate authorization.

Observation needs its own boundaries too. Recording every piece of context can
copy sensitive mailbox data into a second system. I would decide what evidence
is necessary, who can read it, and how long it stays before collecting it.

Some offboarding changes cannot be undone cleanly. When preservation status is
unclear, the agent should stop before making the license change and send the
unresolved question to the responsible person. A retry or a confident summary
does not resolve that uncertainty.

I think the useful connection is the feedback between these systems. Search
helps specify a safe job. Drive produces actions that external controls can
accept or reject. Renew uses the resulting evidence to improve the workflow,
while the human owner decides whether the evidence justifies more autonomy.

Start with the offboarding rule that must never be skipped, and demonstrate that
a wrong-order request is blocked even when the agent tries it.
