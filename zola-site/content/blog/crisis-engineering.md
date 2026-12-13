+++
title = "Crisis Engineering"
date = "2029-01-07"
description = "A review of Crisis Engineering by Marina Nitze, Matthew Weaver, and Mikey Dickerson, and its lessons on sensemaking, shared purpose, and turning crisis work into lasting improvements."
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
and I liked it. The examples come from a wide range of work, including
government, nuclear engineering, and software. That range helped me see the book
as a general approach to engineering under pressure, rather than a guide only
for software outages.

It felt like an extension of the operational thinking I associate with SRE: take
lessons from running systems and make them useful to other kinds of engineering.
The book treats crisis work as a specialized mode, not a way to run an
organization every day. It also shows how to turn what people learn during a
crisis into work that can be tracked and finished afterward.

## Making sense together

Sensemaking was my favorite idea in the book. When something goes wrong, people
need to build a shared picture of what is happening before they can choose what
to do. The examples made that work feel concrete. It is not enough for each
person to have a plausible explanation; the group needs a shared sense of
purpose and a way to update its understanding as new information comes in.

I also liked the attention to backlogs. A crisis may reveal many improvements,
but those ideas need to become work someone can pick up after the immediate
problem is over. That is familiar from software engineering, but the book made
the connection across fields.

## What I wanted more of

I wanted more about how AI could help with this work. An AI could help collect
context, keep track of changing hypotheses, and make unresolved questions
visible. People would still need to decide what the evidence means and how to
work together. The useful question for me is how to put AI into the process
itself, rather than treat it as a separate summary tool. That connects to the
hands-on process I described in
[Elon's Algorithm](/blog/elons-algorithm-manual-process/): understand the
current work before trying to change or automate it.

I also wanted more about what happens after a crisis. Some fixes are meant to be
temporary, but they can stay in place long after the emergency. I would have
liked a clearer way to keep track of who owns a temporary fix, when it should be
reviewed, and what would let the team remove it. The work does not end when the
immediate problem is solved.

I recommend the book. It gave me a useful way to think about crisis work, and
the examples made the ideas travel beyond software. I would like to see more
about how teams can keep those lessons alive once the crisis has passed.
