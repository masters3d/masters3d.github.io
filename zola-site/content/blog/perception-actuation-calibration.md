+++
title = "Perception, Actuation, Calibration"
date = "2028-04-15"
description = "Search, Drive, and Renew are human words. Robotics names the same three moves Perception, Actuation, and Calibration. Software names them Scope, Implement, and Refactor, and an agent's file tools name them Read, Write, and Edit. Each move changes something different, and the third checks the system against a standard the system did not make."
template = "blog-post.html"
[taxonomies]
categories = ["Quest Engine"]
tags = ["quest-engine", "search-drive-renew", "self-similar", "feedback-loops", "measurement", "robotics", "refactoring", "testing", "agents"]
[extra]
scheduled = true
editorial_track = "quest-engine"
series = "quest-engine"
related = ["the-fractal-pattern-inside-the-quest-engine", "action-feedback-adjustment", "adaptive-control", "iterative-integration", "objective-function-search-drive-renew"]
+++

My framework notes tie each pillar of the Quest Engine to another field, and two
of those fields are robotics. Contextual Awareness gets "Perception (sensors,
SLAM, environment mapping)". Clear Strategy gets "Actuation (kinematics, path
planning, PID control)".

Systematic Improvement breaks the pattern. It gets a
[Kaizen](/blog/kaizen-and-the-observe-orient-decide-act-return-loop/) list
instead (Genchi Genbutsu, Hansei, Kata, and five more) and no robotics word at
all.

I think the missing word is Calibration.

[Adding a Time Horizon](/blog/adding-a-time-horizon/) names the operational loop
Sense, Actuation, and Calibration, with Calibration improving how the whole
system works. Here I want to test those names against robotics and software.
Measurement calibration is only part of that broader improvement.

That gives the loop a second set of names. Search is Perception, Drive is
Actuation, and Renew is Calibration. In software the same three moves are Scope,
Implement, and Refactor. Inside a single file they are Read, Write, and Edit.

Four sets of names for three moves. Do they name one loop, or did I find four
lists that happen to come in threes?

## Three Words From Machines

In robotics, Perception is how a machine builds its picture of the world. SLAM
(simultaneous localization and mapping) is the standard example. A robot maps a
room while it works out where it is in that map.

Ruzena Bajcsy's 1988 paper [Active perception](https://doi.org/10.1109/5.5968)
treats seeing as something a machine does. She defines active perception as "a
study of Modeling and Control strategies for perception," and its control
strategies "are formulated as a search" for a sequence of steps "while one is
seeking the most information." The Quest Engine's word for the first move is
right there in a robotics paper from 1988.

By modeling she means "models of sensors, processing modules and their
interaction," down to the "optical distortions of the lens." So a perceiver
carries a model of its own eyes, and that model can be wrong. That comes back
under Calibration.

Actuation is the doing. My notes call it "the science of converting goals into
physical actions." A PID controller is the simplest version. It compares a
sensor's reading with a target and pushes the error toward zero, over and over.
That is Adaptive Control, the last step of Drive, in a machine.

Feedback trusts its sensor, though. Imagine a thermostat whose sensor reads two
degrees low. The controller holds the reading right at the setpoint, so the room
stays two degrees too warm all winter, with no error the loop can see.

Calibration checks the sensor. The International Vocabulary of Metrology defines
[calibration](https://jcgm.bipm.org/vim/en/2.39.html) in two steps. The first
"establishes a relation between the quantity values with measurement
uncertainties provided by measurement standards and corresponding indications."
The second "uses this information to establish a relation for obtaining a
measurement result from an indication." In plainer words, compare what the
instrument says with a standard you trust, then use the difference to read the
instrument correctly.

A note under the definition adds that calibration "should not be confused with
adjustment of a measuring system, often mistakenly called 'self-calibration'." I
read that as saying the standard has to come from outside the instrument.

The note also makes the match with Renew partial. Renew starts by comparing what
happened with what you expected and updating your understanding, which is
calibration in the strict sense. Its later steps make the change permanent and
spread it, and that goes past what the metrology word covers.

Industrial robots show the difference between repeating and being right. ABB
lists the position repeatability of its IRB 1600 arm at 0.02 to 0.05 mm,
depending on the model
([datasheet](https://search-ext.abb.com/library/Download.aspx?DocumentID=PR10282EN_R8)).
In a [2013 study](https://doi.org/10.1016/j.rcim.2012.06.004), Albert Nubiola
and Ilian Bonev measured one with a laser tracker. Before calibration, its mean
position error was 0.968 mm, and the worst was 2.158 mm. After they calibrated a
29-parameter model of the arm, the mean dropped to 0.364 mm and the worst to
0.696 mm.

So the arm could come back to within a few hundredths of a millimeter of the
same spot, and that spot was about a millimeter off on average, and up to two.
The error was in the arm's model of itself (geometric errors, the poses of its
base and tool, and the flex in four joints). Its own sensors had no way to see
it. The laser tracker was the standard from outside.

The word is already in my notes, in another sense. Under Clear Strategy there is
a "Calibration Theory" about adjusting difficulty to keep performance in the
right range, and
[Challenge Matching and Flow](/blog/challenge-matching-and-flow/) calls it
"continuous task calibration." That is fitting the work to the person, which is
Drive. In this post Calibration means the measurement kind.

## What Each Move Changes

[Why Search Maps to Mastery, Not Autonomy](/blog/search-mastery-drive-autonomy-renew-purpose/)
settled one mapping by timing (before, during, and after the act). The machine
words suggest a second test. What does each move change?

Perception changes the model. After a scan the room has not moved, but the
robot's map has. Actuation changes the world. The part gets welded. Calibration
changes the system itself, meaning its sensors, its model of itself, or the
rules that turn readings into actions.

| Quest Engine | General name | What it changes | Without it                          |
| ------------ | ------------ | --------------- | ----------------------------------- |
| Search       | Perception   | The model       | Acting on an old picture            |
| Drive        | Actuation    | The world       | A model that never touches anything |
| Renew        | Calibration  | The system      | Repeatable and wrong                |

The first two cells in the last column have posts behind them. The tiger beetle
in [Pause, Scan, Sprint](/blog/pause-scan-sprint/) cannot see while it runs, so
it runs toward where the prey was. In
[The MOOC Era Was All Exploration and No Action](/blog/mooc-era-exploration-without-action/)
I had years of courses with almost no building. The robot arm above fills the
third.

Calibration improves the other two. A calibrated camera gives Perception a truer
picture, and a calibrated arm puts Actuation where it was aimed. The
[introduction](/blog/quest-engine-introduction/) says each cycle you "renew with
better calibration," and it calls renewal "the secret sauce." I think the
machine version shows the reason. Search and Drive change what the loop knows
and what the world looks like, and Renew changes how well the loop does both
next time.

My notes already name the cycle "Prospective → Actuation → Retrospective," so
Actuation was there from the start. The other two are time words, and
[The Meta Structure](/blog/the-meta-structure/) lists before and after as
relative terms that move with the frame. Perception and Calibration name what
the move does instead of when.

A list of renamed steps can turn decorative fast.
[The Fractal Pattern Inside the Quest Engine](/blog/the-fractal-pattern-inside-the-quest-engine/)
says to "demand a functional match," and if the match fails, "the mapping is
decorative and should be dropped." The robotics names pass easily, since they
were named for their functions. The other two lists need the test more.

## Scope, Implement, Refactor

Scope is finding the edges of a change before making it (which files, which
callers, which tests, which people). The code does not change while I scope.
Only my picture of it does, so Scope passes as Perception.

The [introduction](/blog/quest-engine-introduction/) uses the word in another
frame. In its auth example, "You scope the work to match team capability" is a
Driven step, and it means sizing. Here Scope comes before the sizing. I find the
edges, then decide how much to take on.

Implement changes behavior. In
[DRIVE: Easy to Remember, Hard to Map](/blog/drive-easy-to-remember-hard-to-map/)
I counted implementing as one part of doing, next to testing and deploying. In
this triad Implement has to carry all three. The tests that run while I code are
the feedback inside the move, the way a PID loop is feedback inside Actuation.

Refactor is the interesting one. Martin Fowler
[defines refactoring](https://martinfowler.com/bliki/DefinitionOfRefactoring.html)
as "a change made to the internal structure of software to make it easier to
understand and cheaper to modify without changing its observable behavior."

Read that against the table. "Without changing its observable behavior" means
the world stays the same, so it fails the Actuation test. "Easier to understand"
improves the next Scope. "Cheaper to modify" improves the next Implement. A move
that leaves the output alone and makes the other two moves better passes as
Calibration.

Calibration also needs a standard, and refactoring has one. In chapter 4 of
[_Refactoring_](https://learning.oreilly.com/library/view/refactoring-improving-the/0201485672/ch04.html)
(1999), Fowler wrote, "If you want to refactor, the essential precondition is
having solid tests." I read the tests as the standard. A change that breaks one
was not a refactor.

Test-driven development puts the standard first. Kent Beck developed it in the
late 1990s as part of Extreme Programming, and Fowler
[sums up the cycle](https://martinfowler.com/bliki/TestDrivenDevelopment.html)
in three sentences. "Write a test for the next bit of functionality you want to
add. Write the functional code until the test passes. Refactor both new and old
code to make it well structured." It is "often summarized as Red - Green -
Refactor."

The failing test does two jobs. It scopes the change (it says what the code
should do next), and it is the standard the refactor is checked against.

This match is partial too. Refactoring changes only the code. Renew can also
change the process, the team, or the goal, and its last step, Update
Propagation, starts with "Improvements don't stay local." A refactor calibrates
one instrument.

## Read, Write, Edit

At the scale of one file, the three moves have the names of an agent's tools.
The
[Claude Code tools reference](https://code.claude.com/docs/en/tools-reference)
lists Read, Write, and Edit. Write "creates a new file or overwrites an existing
one with the full content provided." Edit "performs exact string replacement."

The reference also describes a read-before-edit check. Claude "reads the file in
the current conversation before editing it," and older models always require the
read. The agent looks before it corrects, which keeps the order of the loop.

[The Books You Read](/blog/the-books-you-read/) covered the first two as IO, a
program reading input and writing output. Edit is the third move, and the
hardest to place.

Most edits are a small Write aimed at a spot that did not match (a typo, a wrong
number, a failing line). That changes the world, so by the table it is Actuation
with tight feedback.

An Edit passes as Calibration when the file is part of the system doing the
writing. This blog has one of those. The agents that draft posts here follow a
rules file and also edit it, and in
[Safe Self-Modification for Agents](/blog/safe-self-modification-for-agents/) I
wrote, "The next agent works differently because an earlier one changed its
instructions." That edit changes the next Read and the next Write.

The standard stays outside. "The grade stays with me," as that post says. A
script fails the build when a post uses phrases I never say, and only I change
the limits it enforces. An agent that could loosen its own check "will pass
every time." I think the metrology note about "self-calibration" makes the same
point about instruments.

The general names leave out two things the human names carry. A thermostat does
not choose its own setpoint. My notes give the Objective Function a robotics
entry too, "Reward/Cost Function (defines what to optimize for)," and someone
still has to write it. That is the subject of
[The Objective Function Is the Human-Agent Interface](/blog/objective-function-search-drive-renew/).

And nobody has to persuade a robot arm to get calibrated. People need reasons to
look, to act, and to look back, so the human names come paired with Mastery,
Autonomy, and Purpose.

The names are not a vocabulary everyone has to adopt. I use Search, Drive, and
Renew because those words carry the meaning I need. Someone else might choose
Recon, Realize, and Reload. The words are yours to choose; what matters is that
each one names a move you recognize, and together they help you use the loop.
Otherwise, it is only a list of words.

_My notes give robotics words to two of the three pillars, and I would add
Calibration as the third. The loop has had film names here before.
[Set. Action. Reload.](/blog/set-action-reload/) came from a film set, and
[Knowing, Walking, Returning](/blog/knowing-walking-returning/) started with a
line from Morpheus. I think the four lists in this post name one loop, and the
machine names show that it holds with no person in it. I will keep Search,
Drive, and Renew for myself, because they carry the reasons those names need for
me. You can pick words that do the same for you. When you renew, what do you
check yourself against, and could you change it if you wanted to?_
