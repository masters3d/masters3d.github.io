+++
title = "Claude Opus 5.6: A Jump I Can See"
date = "2028-04-29"
draft = true
description = "My first impressions of Opus 5.6, the models since 4.5, and why passing tests alone makes it hard to grade an agent."
template = "blog-post.html"
[taxonomies]
categories = ["Software Engineering"]
tags = ["claude", "agents", "rust", "ai-development", "validation"]
[extra]
editorial_track = "software-engineering"
related = ["ai-tools-journey-opus-4-5", "one-year-after-opus-4-5", "models-are-tools-portability-watermarks", "measuring-an-agent-beyond-task-completion"]
+++

I have been converting scripting-language tools to Rust with agents. After using
Opus 5.6, the difference from 5.5 feels significant. It is much better at this
work.

These are my first impressions as of December 22, 2026, the day after
[Anthropic announced Opus 5.6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6).
I use these models almost daily, though not every model in the series. I do not
have a controlled comparison or a percentage to give you. I also have only a
short time with 5.6 so far.

## The Steps Since 4.5

In [my AI tools journey](/blog/ai-tools-journey-opus-4-5/), I wrote about how
Opus 4.5 made Rust CLI work practical for me. That was a big step from Opus 4. I
needed less steering and could ask an agent to work in a language I had
previously avoided for that kind of task.

The release dates helped me put the versions in order:

- [Opus 4.5](https://www.anthropic.com/news/claude-opus-4-5), November 2025.
- [Opus 4.6](https://www.anthropic.com/news/claude-opus-4-6), February 2026.
- [Opus 4.7](https://www.anthropic.com/news/claude-opus-4-7), April 2026.
- [Opus 4.8](https://www.anthropic.com/news/claude-opus-4-8), May 2026.
- [Opus 5](https://www.anthropic.com/news/claude-opus-5), July 2026.
- [Opus 5.5](https://www.anthropic.com/claude-opus-5-5), September 2026.
- [Opus 5.6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6),
  December 2026.

There was a 4.7 as well as a 4.8. My impression of 4.6 was that it was a little
better, but not a leap like 4.5. I wondered whether it was faster;
[GitHub introduced a fast mode for Opus 4.6](https://github.blog/changelog/2026-02-07-claude-opus-4-6-fast-is-now-in-public-preview-for-github-copilot/).
That was a speed option, not a separate intelligence upgrade, and I cannot say
how much of my impression came from it.

The changes from 4.8 to 5 and from 5 to 5.5 did not feel like huge jumps to me
either. I did see improvements in some areas with 5.5. In others it seemed less
eager to think things through. I cannot quantify either impression, and I am not
claiming the models got uniformly better or worse.

## What I Actually See

I do not sit and watch every agent work. Often I see the result and whether the
tests pass. Different agents can get to a passing result, possibly taking
different amounts of time or work to get there. Looking only at the result makes
it hard to tell how much better one model is. The same model can also produce
different results on different runs.

The model is also only one part of the setup. The harness, instructions, tools,
and tests all affect what comes back. I wrote about that distinction in
[Models Are Tools](/blog/models-are-tools-portability-watermarks/). A passing
test is useful evidence, but it does not by itself tell me which part of the
setup made the difference.

I usually run Opus at the highest reasoning effort available. I do not know if
that is the best approach, and my impressions should be read with that setting
in mind. They are not a comparison of the models at every effort level.

## Why 5.6 Stands Out

In [One Year After Opus 4.5](/blog/one-year-after-opus-4-5/), I described
converting Bash and Python to Rust and using the compiler and end-to-end tests
to validate the work. The task is still familiar, which makes the difference
with 5.6 easier for me to notice. On these conversions, it feels much better
than 5.5.

That is a judgment from use, not a benchmark. The tests still matter, and I
cannot separate the model from every change around it. But this is the first
step since 4.5 that has felt this significant to me. I will need more time with
5.6 to see how that impression holds up.
