+++
title = "Thinking in Systems Meets the Quest Engine"
date = "2028-04-29"
draft = true
description = "Donella Meadows's stocks, flows, and feedback loops describe how a system changes over time. The Quest Engine's horizons describe how people search, act, and renew at different scales. The models overlap, but they are not the same."
template = "blog-post.html"
[taxonomies]
categories = ["Engineering Systems"]
tags = ["systems-thinking", "stocks-and-flows", "feedback-loops", "quest-engine", "books"]
[extra]
editorial_track = "engineering-systems"
related = ["adding-a-time-horizon", "an-engine-inside-each-mode"]
+++

_Draft. This review compares the book's core model with the Quest Engine. It
needs the author's review of the interpretation and the comparison before it can
be published._

Donella Meadows's
[_Thinking in Systems_](https://www.chelseagreen.com/product/thinking-in-systems/)
starts with a useful question: what builds up, and what changes it? The
[Donella Meadows Project's introduction to stocks and flows](https://donellameadows.org/systems-thinking-resources/)
describes a stock as an accumulation and flows as the rates that fill or drain
it. Feedback connects the level of a stock to decisions that change those flows.

That is different from asking what a person or team should do next.

## What accumulates

A stock is a quantity that persists: inventory, money, skill, or trust. Flows
change it. If more enters than leaves, it grows; if more leaves than enters, it
shrinks. Its current level carries the history of earlier flows.

Feedback begins when the level affects a decision that changes an inflow or
outflow. A
[balancing loop](https://donellameadows.org/a-visual-approach-to-leverage-points/)
can push a stock toward a target; a
[reinforcing loop](https://donellameadows.org/a-visual-approach-to-leverage-points/)
can amplify growth or decline. Delays matter because the stock does not change
as quickly as the decision that changes its flows. Meadows's
[publisher page](https://www.chelseagreen.com/product/thinking-in-systems/)
lists stocks, flows, feedback, and time delays among the book's core concepts.

The Quest Engine describes another part of the picture. I use
[short, mid, and long horizons](/blog/adding-a-time-horizon/) for operational,
tactical, and strategic work. Search gathers context, Drive acts on it, and
Renew improves the next loop. Those are modes of work, not the quantities that
accumulate inside a system.

| Systems thinking                                                     | Quest Engine                                                                      | Where the comparison stops                                                                                        |
| -------------------------------------------------------------------- | --------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------- |
| A stock is a level that accumulates over time.                       | A horizon sets the scale of a Search–Drive–Renew loop.                            | A horizon is not a stock, and a stock is not a phase.                                                             |
| A flow changes a stock.                                              | Drive changes something in the world.                                             | Drive can change a flow, but the two are not interchangeable.                                                     |
| Feedback uses information about a system's state to alter its flows. | Search notices conditions; Drive acts; Renew carries learning into the next loop. | Feedback may operate continuously inside a loop. Renew is not just the corrective part of every feedback process. |

This distinction keeps the comparison useful. Calling every repeated process the
Quest Engine would hide the mechanics Meadows helps make visible. Calling every
stock change a Drive would miss the inflows and outflows that keep changing
between deliberate actions.

## The horizons change the question

At the short, operational horizon, a test result can feed back into a code
change. The team searches for the failure, acts, and adjusts based on the
result. In stock-and-flow terms, that action may change a flow, while the
system's state changes only as the flow continues.

At the mid, tactical horizon, the question can shift to what is accumulating:
unresolved work, repeated defects, or the team's capacity to deliver. A
project's audit can inform the next search, but the audit does not itself tell
us which flows created the current stock.

At the long, strategic horizon, a team can look at accumulated reliability,
capacity, or recurring failure across quarters. A new direction may change
flows, but the stock may take longer to respond. That delay makes a quick
before-and-after judgment unreliable.

These are not competing descriptions. The
[Quest Engine's time horizons](/blog/adding-a-time-horizon/) orient the work
loop; stock-and-flow thinking helps explain how the system being worked on
behaves. Each horizon can contain feedback and stocks. A stock can persist
across several horizons, while its flows change many times inside one.

The connection also shows why the loops do not collapse into one another. A test
can steer an operational action without improving the system that will run the
next project. An audit can carry learning forward without changing the capacity
stock immediately. And a strategic renewal can choose a new direction without
guaranteeing the flows needed to make it happen.

_Meadows gives a way to ask what accumulates and what moves it. The Quest Engine
gives a way to ask how people learn, act, and improve across time horizons.
Keeping both questions in view makes the relationship clearer than trying to map
one model directly onto the other._
