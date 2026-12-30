+++
title = "The Siren Call of Scripting"
date = "2028-05-06"
draft = true
description = "A quick script can be the right way to reach a machine, but AI agents make it worth reconsidering what language the rest of the system should use."
template = "blog-post.html"
[taxonomies]
categories = ["Software Engineering"]
tags = ["scripting", "python", "powershell", "rust", "swift", "ai-development"]
[extra]
editorial_track = "software-engineering"
+++

I know the appeal of a little script. Before AI agents, if I wanted to try an
idea quickly, Python or PowerShell could get me to a proof of concept without
much ceremony. Before those, I could have reached for Perl or Ruby. The
languages are ergonomic, and seeing something work quickly feels empowering.

The problem comes when the proof of concept stays. A little script gets another
option, then another responsibility, then someone depends on it. The choice that
made the first version easy is now a choice the whole system has to live with.

People have different ways of building a proof of concept, and a script can be
the right choice. I just do not think speed of writing should decide the
language by itself anymore.

## What changed with agents?

An agent can help me write Rust as well as Python. That changes the cost of
starting in a language with a compiler. I can ask for a small proof of concept
without assuming I need a scripting language to get there quickly.

I still have to understand what the program does. An agent can produce code that
compiles and still solves the wrong problem. Tests, reviewing the code, and
understanding how it will run remain my responsibility.

The compiler gives me another check along the way. Depending on the language and
its guarantees, it can catch type errors or invalid uses of values before the
program runs. I would rather have those checks available as the program grows
than discover every mistake only when a particular path runs.

## A script can be the way in

I still write Bash when I need to run something on a target computer without
building a binary for its architecture. That depends on a compatible shell and
the tools the script calls being available. It is not a promise that every Bash
script runs unchanged on every machine.

If I do not know the target environment, Python can be a portable option when
Python is available. In a locked-down environment where I cannot run a
downloaded executable but I can run PowerShell, I may need to use PowerShell.
Those are reasons to choose a language, not just reasons to get started quickly.

I like keeping that first layer small. A PowerShell script can download and
install the program that does the rest of the work, provided the environment
allows it. The script is a shim: it gets the system in place instead of becoming
the system itself.

There are times when the script really is the whole job. But if it starts
managing state, handling many cases, and growing into a long-lived tool, I want
to reconsider where the boundary belongs. An agent can add those pieces very
quickly. That makes the boundary easier to cross without noticing.

## How much control do I need?

I do not want to swing all the way to assembly either. There are small places
where writing assembly for x86, ARM, or WebAssembly may make sense, but I do not
think most of the software I work on needs to be written at that level.

At the other end, I do not want to write everything in JavaScript. I think the
jump from managing the machine closely to relying on a garbage collector whose
work can happen at unpredictable times gives up too much control for some
systems. That trade-off matters more in some applications than in others.

I am interested in the space between those ends. Rust, Swift, and Mojo are
languages I look at for combining a higher-level way to express a program with
compilation and more control over how it runs. They make different trade-offs.
Swift uses reference counting, for example, while Rust's ownership model makes
different demands on the programmer. Mojo has a Python-like syntax, but I am
more interested in its capabilities than in whether it looks like Python.

Compilation alone does not make a program deterministic. Threads, input, network
calls, and the operating system can still affect what happens and when. What I
want is to make the parts I care about more explicit and use the checks the
language offers. I also need to measure and test the behavior I depend on.

## Choose for the work that follows

In [Language Choice in the LLM Era](/blog/language-choice-in-the-llm-era/), I
looked at language choices across frontends, command-line tools, and servers.
Here the question is what happens after the quick start. Will this remain a
small command, or is it becoming a tool that someone has to maintain and
distribute?

If a target machine only gives me Bash, Python, or PowerShell, I will use what
is available. If I have a choice and expect the tool to grow, I would start by
considering a compiled language even for the proof of concept. Let the script do
the bootstrapping, and let the rest of the system have a foundation chosen for
the work it will actually do.
