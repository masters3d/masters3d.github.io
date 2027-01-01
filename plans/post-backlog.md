# Blog Post Backlog

Candidate posts mined from [masters3d/ingenio](https://github.com/masters3d/ingenio),
the author's notes and framework repository. Each row is an idea that has source
material in ingenio but no matching post in `zola-site/content/blog/` yet.

How to add rows and how to close them is described in
[agents.md, "Post Backlog: Finding and Closing Ideas"](./agents.md#post-backlog-finding-and-closing-ideas).

**Status values**: `open` (no post yet), `draft` (post file exists with
`draft = true`; not built or listed until the author reviews it and removes the
flag), `scheduled` (reviewed; `draft = true` replaced with `scheduled = true`
under `[extra]`, and the daily deploy releases it on its date), `published` (post is live; slug in the Post column), `covered` (an existing post already makes the argument; extend it
instead of writing a new one), `dropped` (not worth a post; give the reason).

**Priority**: `P1` has a clear thesis and enough author-written source to draft
from now. `P2` needs more of the author's own view first. `P3` is thin or niche.

Most ingenio `specs/*/VISION.md` files are generated templates. The author's real
words are in the "Engineering Context" paragraph of the spec and in the
original GitHub issue body (all ingenio issues are closed but still readable).
Always read the issue, not only the spec.

## Release Schedule

Posts go out weekly, on Saturdays from 2027, in this order, which is also the
author's review order. The Quest Engine track has an additional Wednesday run
from January through March 2027. Agent posts alternate with the others through the first
half of 2027, so every agent post is out in 2027 while its 2025 sources are
still recent, and 2027 is not only about agents. Every draft keeps
`draft = true` until the author reviews it. `scripts/check_upcoming_drafts.py` fails PR validation and
deploy once a draft is within 7 days of its date, so each one must be published,
scheduled, or moved before its slot arrives. New drafts join the end of the queue.
To approve a post ahead of its slot, replace `draft = true` with
`scheduled = true` under `[extra]`: the daily deploy keeps it off the site until
its date, then releases it (`scripts/scheduled_posts.py`).
Cross-references follow the same order: inline links only point back to
posts that are already out, and forward references go in `[extra] related`,
which the template shows once both posts are published
(`scripts/check_post_links.py` enforces this).

| # | Date | ID | Title | Post |
| --- | --- | --- | --- | --- |
| 9 | 2026-10-26 | B04 | Design Review Needs Governance | `design-review-needs-governance` |
| 1 | 2026-11-01 | B26 | Ingenio: The Engine Inside Engineering | `ingenio-the-engine-inside-engineering` |
| 2 | 2026-11-15 | B03 | A Feature Needs a Life Cycle From Cradle to Grave | `feature-cradle-to-grave` |
| 3 | 2026-11-24 | U03 | One Year After Opus 4.5: Software Engineering Moves Up the Stack | `one-year-after-opus-4-5` |
| 4 | 2026-11-29 | U07 | A Year of Worklogs: What They Are For, Where They Stop | `a-year-of-worklogs` |
| 65 | 2026-12-01 | U09 | Ten Years in Software Engineering | `ten-years-in-software-engineering` |
| 5 | 2026-12-11 | B20 | PIE Theory: Being Seen Is Part of the Work | `pie-theory-being-seen-at-work` |
| 72 | 2026-12-16 | U15 | Adding a Time Horizon | `adding-a-time-horizon` |
| 73 | 2026-12-18 | U16 | An Engine Inside Each Mode | `an-engine-inside-each-mode` |
| 6 | 2026-12-21 | B21 | Locus of Control at Work | `locus-of-control-at-work` |
| 54 | 2026-12-23 | B70 | The objective function as the human-agent interface: reward signal, action space, value alignment | `objective-function-search-drive-renew` |
| 78 | 2026-12-26 | U21 | Becoming an Agent Manager | `becoming-an-agent-manager` |
| 25 | 2026-12-29 | B41 | The Fractal Pattern Inside the Quest Engine | `the-fractal-pattern-inside-the-quest-engine` |
| 76 | 2026-12-31 | U19 | Scouts, Builders, Settlers | `scouts-builders-settlers` |
| 62 | 2027-01-02 | B88 | Measuring an agent beyond task completion | `measuring-an-agent-beyond-task-completion` |
| 24 | 2027-01-06 | B40 | Kaizen and the Observe, Orient, Decide, Act Return Loop | `kaizen-and-the-observe-orient-decide-act-return-loop` |
| 7 | 2027-01-09 | B22 | Seeking Is the Reward | `seeking-is-the-reward` |
| 26 | 2027-01-13 | B42 | Anti-Patterns Show Where the Loop Broke | `anti-patterns-show-where-the-loop-broke` |
| 43 | 2027-01-16 | B83 | Agent memory in three tiers: short-term, long-term, and memory about learning | `agent-memory-short-long-and-meta` |
| 34 | 2027-01-20 | B60 | Proactive curiosity: seek context before it is handed to you (first sub-pillar of Contextual Awareness) | `proactive-curiosity` |
| 8 | 2027-01-23 | U04 | Reward Prediction Error: Dopamine Fires on the Surprise | `reward-prediction-error` |
| 36 | 2027-01-27 | B61 | Cohesive narrative: turning scattered facts into one story a team can act on | `cohesive-narrative` |
| 32 | 2027-01-30 | B31 | Software 3.0 Needs Engineering, Not Magic | `software-3-0-needs-engineering-not-magic` |
| 38 | 2027-02-03 | B62 | Shared understanding as a practice with components, behaviors and checks | `shared-understanding-as-a-practice` |
| 66 | 2027-02-06 | — | Pause, Scan, Sprint: The Beetle That Cannot See While It Runs | `pause-scan-sprint` |
| 40 | 2027-02-10 | B63 | Challenge matching: fit the task to the skill so flow is possible | `challenge-matching-and-flow` |
| 49 | 2027-02-13 | B84 | Meta-learning in four levels: learning about learning up to improving the improver | `meta-learning-four-levels` |
| 42 | 2027-02-17 | B64 | Directed intentionality: choosing on purpose what not to do | `directed-intentionality` |
| 10 | 2027-02-20 | B05 | The Sprintspective: One Loop for Looking Back and Planning Next | `sprintspective-one-loop` |
| 44 | 2027-02-24 | B65 | Adaptive control: steering a plan as feedback arrives | `adaptive-control` |
| 53 | 2027-02-27 | B85 | Safe self-modification for agents: the goal, the grade, and the undo stay out of the agent's reach (combines B87) | `safe-self-modification-for-agents` |
| 46 | 2027-03-03 | B66 | Iterative integration: small changes merged often beat big batches | `iterative-integration` |
| 11 | 2027-03-06 | B06 | Open Guides Over Closed Answers | `open-guides-over-closed-answers` |
| 48 | 2027-03-10 | B67 | Deliberate practice for engineers: targeted, feedback-rich repetition | `deliberate-practice-for-engineers` |
| 50 | 2027-03-17 | B68 | Update propagation: a lesson only counts once it reaches the docs, code and people | `update-propagation` |
| 12 | 2027-03-20 | B08 | Promotion-Driven Development | `promotion-driven-development` |
| 52 | 2027-03-24 | B69 | Measuring the three pillars: discovery, strategy and improvement metrics | `measuring-the-three-pillars` |
| 56 | 2027-03-27 | B71 | Anti-patterns in human-agent interaction and how to measure the interface | `anti-patterns-in-human-agent-interaction` |
| 74 | 2027-03-31 | U17 | Sensors, Actuators, Controllers | `sensors-actuators-controllers` |
| 13 | 2027-04-03 | B09 | Overlapping Roles in Tech | `overlapping-roles-in-tech` |
| 57 | 2027-04-10 | B86 | Testing systems that change themselves: adaptive tests and emergent behavior | `testing-systems-that-change-themselves` |
| 14 | 2027-04-17 | B10 | Types of Engineering Documentation | `types-of-engineering-documentation` |
| 58 | 2027-04-24 | B76 | Humans and agents on one team: who does what, and how roles shift | `humans-and-agents-on-one-team` |
| 15 | 2027-05-01 | B11 | The Kernel of Strategy | `kernel-of-strategy` |
| 16 | 2027-05-08 | B12 | Action, Feedback, Adjustment | `action-feedback-adjustment` |
| 17 | 2027-05-15 | B14 | Guiding Policies and Behavior Alignment | `guiding-policies-behavior-alignment` |
| 18 | 2027-05-22 | B23 | Story Is Engineering Memory | `story-is-engineering-memory` |
| 23 | 2027-05-29 | B32 | Cognitive Continuous Integration and the Broken Agent Loop | `cognitive-continuous-integration-and-the-broken-agent-loop` |
| 19 | 2027-06-05 | B24 | Build Mode, Reflect Mode, and Quality Without a Name | `build-mode-reflect-mode-quality-without-a-name` |
| 37 | 2027-06-12 | B82 | Five levels of agent capability: reactive to cognitive, and why systems engineering changes | `five-levels-of-agent-capability` |
| 20 | 2027-06-19 | B25 | Philosophy, Manifesto, Principle, North Star | `philosophy-manifesto-principle-north-star` |
| 21 | 2027-06-26 | B30 | .NET Actor Systems and Testable Concurrency | `dotnet-actor-systems-and-testable-concurrency` |
| 22 | 2027-07-03 | U02 | A Team Culture Where You Can Say "This Sucks" | `a-team-culture-where-you-can-say-this-sucks` |
| 27 | 2027-07-31 | B50 | Career Quest Engineering, the 2021 Talk | `career-quest-engineering-2021-talk` |
| 28 | 2027-08-07 | B07 | Conversation Formats Are Engineering Tools | `conversation-formats-fishbowl` |
| 29 | 2027-08-14 | B13 | Remote Work Needs Context, Not Just Tools | `remote-work-needs-context-not-just-tools` |
| 30 | 2027-08-21 | B15 | People Systems and the Hiring Pipeline | `people-systems-and-the-hiring-pipeline` |
| 31 | 2027-08-28 | B27 | Resourcefulness, Agency, and Inheritance | `resourcefulness-agency-and-inheritance` |
| 33 | 2027-09-04 | B43 | Individual Contributor Levels as Changing Scope | `individual-contributor-levels-as-changing-scope` |
| 35 | 2027-09-18 | B72 | Career levels depend on context: startup, enterprise, product, platform, and culture | `career-levels-depend-on-context` |
| 39 | 2027-10-09 | B78 | The overjustification effect: when rewards crowd out the reason you did the work | `overjustification-effect-at-work` |
| 41 | 2027-10-23 | B73 | Motivation, ability, narrative: three forces in a career and what happens when one is missing | `motivation-ability-narrative` |
| 45 | 2027-11-13 | B75 | Level zero is an apprenticeship, a two-sided contract between the new engineer and the team | `level-zero-is-an-apprenticeship` |
| 47 | 2027-11-27 | B79 | The regulation continuum: from external pressure to work that is yours | `the-regulation-continuum` |
| 51 | 2027-12-18 | B80 | The progress principle: small visible wins renew purpose | `the-progress-principle` |
| 55 | 2028-01-01 | B74 | Juggling projects at different stages: one person, many projects, many people | `juggling-projects-at-different-stages` |
| 59 | 2028-01-08 | B81 | Growth mindset as the base of mastery, by IC level | `growth-mindset-and-mastery` |
| 61 | 2028-01-15 | B77 | Career success metrics, individual and organizational, and growth strategies | `career-success-metrics-individual-and-organizational` |
| 63 | 2028-01-22 | U05 | The River Will Take You | `the-river-will-take-you` |
| 64 | 2028-01-29 | U06 | If Everything Is a Sev 2, Nothing Is | `if-everything-is-a-sev-2-nothing-is` |
| 67 | 2028-02-05 | U10 | The Books You Read | `the-books-you-read` |
| 68 | 2028-02-12 | U11 | DRIVE: Easy to Remember, Hard to Map | `drive-easy-to-remember-hard-to-map` |
| 69 | 2028-02-19 | U12 | Seven Engines, One Engineer | `seven-engines-one-engineer` |
| 70 | 2028-02-26 | U13 | Perception, Actuation, Calibration | `perception-actuation-calibration` |
| 71 | 2028-03-04 | U14 | Shared Reality and the Reality Distortion Field | `shared-reality-and-the-reality-distortion-field` |
| 81 | 2028-03-11 | U23 | An Incident Is Not a Crisis | `crisis-engineering` |
| 75 | 2028-03-18 | U18 | Trust in Depth and the Quest Engine | `trust-in-depth-and-the-quest-engine` |
| 79 | 2028-04-08 | U20 | Progressive Sequencing: Building the Next Step | `progressive-sequencing-building-the-next-step` |
| 80 | 2028-04-15 | U13 | Perception, Actuation, Calibration | `perception-actuation-calibration` |
| 77 | 2028-04-22 | U22 | Software Factories Need a Why | `software-factories-need-a-why` |
| 83 | 2028-05-06 | U25 | The Siren Call of Scripting | `the-siren-call-of-scripting` |
| 84 | 2028-05-13 | U26 | Reconnaissance, and Other Words for Search, Drive, and Renew | `reconnaissance-other-words-for-search-drive-renew` |
| 85 | 2028-05-20 | U27 | Do Not Be Afraid to Measure | `do-not-be-afraid-to-measure` |

## Engineering Systems

| ID | Idea | Source in ingenio | Priority | Status | Post |
| --- | --- | --- | --- | --- | --- |
| B01 | Quality engineering vs engineering quality: quality, security, and documentation belong to the engineer, and rewards must follow behaviors | `specs/quality_engineering_qe_vs_engineering_quality/VISION.md`, issue #25 | P1 | published | `quality-engineering-vs-engineering-quality` |
| B02 | Development vs production: running a product at scale is different work, and production feedback must flow back as its own work stream | `specs/development_vs_production/VISION.md`, issue #21 (and its COGS vs OpEx comment) | P1 | published | `development-vs-production` |
| B03 | A feature's life cycle "cradle to the grave": how features are born, spread, and retired | `specs/feature_cradle_to_the_grave_life_cycle/VISION.md`, issue #18 | P1 | published | `feature-cradle-to-grave` |
| B04 | Design review without governance is empty; working groups that approve features | `specs/design_governance/VISION.md` (#20), `specs/design_reviews_references/VISION.md` (#9) | P2 | published | `design-review-needs-governance` |
| B05 | One loop for retrospective and planning (a "sprintspective") | `specs/define_the_act_pro-spective_and_retro-spective_in_the_same_flowfeedback_loop_maybe_sprintspective/VISION.md`, issue #17 | P2 | scheduled | `sprintspective-one-loop` |
| B06 | Open guides over closed answers: answer once on a wiki instead of in one email | `specs/behavior_general_open_guides_over_specify_closed_guides/VISION.md`, issue #7 | P2 | scheduled | `open-guides-over-closed-answers` |
| B07 | Conversation types for collaboration (fishbowl and other formats) | `specs/conversation_types_for_collaborations/VISION.md`, issue #16 | P3 | scheduled | `conversation-formats-fishbowl` |
| B08 | Promotion-driven development: how promotion incentives shape what gets built | `specs/promotion_driven_development_pdd/VISION.md`, issue #11 | P2 | scheduled | `promotion-driven-development` |
| B09 | Overlapping roles in tech and the risks where they intersect | `specs/roles_overlapping_in_tech_and_the_intersection_you_should_be_beware_of/VISION.md`, issue #14 | P2 | scheduled | `overlapping-roles-in-tech` |
| B10 | Kinds of documentation and which medium fits each (team-private vs engineering docs) | `presentation/eng_meta_documenation.md`, `presentation/eng_contextual_awareness.md` | P2 | scheduled | `types-of-engineering-documentation` |
| B11 | The kernel of strategy (Rumelt, *Good Strategy / Bad Strategy*) | `specs/from_good_strategy_bad_strategy/VISION.md` (#26), `media/synergies_strategy_kernel.drawio` | P2 | scheduled | `kernel-of-strategy` |
| B12 | Action, feedback, adjustment: slow and noisy feedback loops | `specs/action_feedback_adjustment/VISION.md`, `specs/action-feedback-adjustment/VISION.md`, issue #30 | P2 | scheduled | `action-feedback-adjustment` |
| B13 | Research on remote and async work (Microsoft New Future of Work) | `specs/async_workplace_public_research_from_microsoft/VISION.md`, issue #10 | P3 | scheduled | `remote-work-needs-context-not-just-tools` |
| B14 | Guiding policies that align individual behavior with organizational goals | `specs/behavior_alignment/VISION.md`, issue #29 | P2 | scheduled | `guiding-policies-behavior-alignment` |
| B15 | People systems and the hiring pipeline | `presentation/career_progression.md`, `presentation/career_init.md` | P3 | scheduled | `people-systems-and-the-hiring-pipeline` |

## Human Systems

| ID | Idea | Source in ingenio | Priority | Status | Post |
| --- | --- | --- | --- | --- | --- |
| B20 | PIE theory (Performance, Image, Exposure): being seen, not only doing the work | `specs/PIE_theory_integration/`, `specs/pie_theory_integration_to_quest_engine_framework/VISION.md` (#32), `career.md` "PIE Theory Integration" | P1 | scheduled | `pie-theory-being-seen-at-work` |
| B21 | Locus of control at work: control, influence, accept, and widening what you control (check overlap with `burnout-is-a-control-problem`) | `specs/locus_of_control/`, issue #47, `career.md` "Locus of Control in Engineering Excellence" | P1 | scheduled | `locus-of-control-at-work` |
| B22 | Seeking is the reward: building matters more than finishing | `specs/seeking_is_the_reward/VISION.md`, issue #23 | P1 | scheduled | `seeking-is-the-reward` |
| B23 | Story as how people store information; where story fits in engineering | `specs/where_does_story_fit_into_the_engineering_process_and_the_cognitive_storage_of_information_via_story_telling/VISION.md` (#34), `media/synergies_narrative.md` | P2 | scheduled | `story-is-engineering-memory` |
| B24 | Build mode vs reflect mode; judgement and "quality without a name" | `specs/cognitive_architecture_wrt_build_mode_and_reflect_mode/VISION.md`, issue #56 | P2 | scheduled | `build-mode-reflect-mode-quality-without-a-name` |
| B25 | Philosophy, manifesto, principle, north star: how they differ (drafted in Engineering Systems) | `specs/philosophy_manifesto_principle_northstar/VISION.md`, issue #19 | P2 | scheduled | `philosophy-manifesto-principle-north-star` |
| B26 | Ingenio: the engineering background and history of the word (ingenium, engine, engineer, sugar mill), plus ingenious vs ingenuous | `specs/ingenious_vs_ingenuous/VISION.md` (#13), `README.md` | P3 | published | `ingenio-the-engine-inside-engineering` |
| B27 | Resourcefulness and agency as inherited vs learned traits | `specs/resourceful_agency_genetic_systems_relationships/VISION.md`, issue #38 (check overlap with `resourcefulness-is-its-own-quest-engine`) | P3 | scheduled | `resourcefulness-agency-and-inheritance` |

## Software Engineering

| ID | Idea | Source in ingenio | Priority | Status | Post |
| --- | --- | --- | --- | --- | --- |
| B30 | Actor systems in .NET (Coyote); pairs with the Swift actors vs Rust ownership post | `specs/dotnet_actor_system/VISION.md`, issue #15 | P2 | scheduled | `dotnet-actor-systems-and-testable-concurrency` |
| B31 | Software 3.0 as an engineering framework | `specs/software_3_0_engineering_framework/VISION.md` | P3 | scheduled | `software-3-0-needs-engineering-not-magic` |
| B32 | INGENIO-1 and "cognitive CI": an agent turning issues into specs, and what broke | `cognitive_systems/`, `experiments/`, `COGNITIVE_CI_*.md`, `RACE_CONDITION_FIX.md`, issues #36, #37, #42, #54 | P2 | scheduled | `cognitive-continuous-integration-and-the-broken-agent-loop` |

## Quest Engine (only if the post changes or defines the model)

| ID | Idea | Source in ingenio | Priority | Status | Post |
| --- | --- | --- | --- | --- | --- |
| B40 | Kaizen and the OODA loop (observe, orient, decide, act) as the roots of Systematic Improvement | `presentation/eng_systematic_improvement.md`, `pillars/systematic_improvement.md` | P2 | scheduled | `kaizen-and-the-observe-orient-decide-act-return-loop` |
| B41 | The fractal pattern: sub-pillars repeat the know, act, improve cycle | `pillars/FRAMEWORK_STRUCTURE.md`, `presentation/blog_quest_engine_intro.md` | P2 | scheduled | `the-fractal-pattern-inside-the-quest-engine` |
| B42 | Anti-patterns per pillar (information hoarding, stale docs, meeting culture, analysis paralysis, scope creep) | `pillars/contextual_awareness.md`, `pillars/clear_strategy.md`, `pillars/systematic_improvement.md` | P2 | scheduled | `anti-patterns-show-where-the-loop-broke` |
| B43 | Behaviors by individual contributor (IC) level 0 to 7+ (drafted in Engineering Systems) | `career.md` "People Systems Framework" | P3 | scheduled | `individual-contributor-levels-as-changing-scope` |

## Field Notes

| ID | Idea | Source in ingenio | Priority | Status | Post |
| --- | --- | --- | --- | --- | --- |
| B50 | Career Quest Engineering, the 2021 talk: video editor to project manager to software engineer | `presentation/career_quest_engineering.md`, `presentation/career_cheyo.md`, `presentation/presented/Career_Quest_Engineering_CheyoJimenez_2021_11.pptx`, `media/journey_cheyo.md` | P2 | scheduled | `career-quest-engineering-2021-talk` |

## Second Pass (October 2026)

A full read of ingenio's `career.md`, `pillars/`, `presentation/`,
`cognitive_systems/`, and `experiments/` for ideas the first pass missed. Most
of `cognitive_systems/` was written by the INGENIO-1 agent as a design
proposal, so posts drawn from it present those designs as proposals, not as
results.

| ID | Idea | Source in ingenio | Track | Priority | Status | Post |
| --- | --- | --- | --- | --- | --- | --- |
| B60 | Proactive curiosity: seek context before it is handed to you (first sub-pillar of Contextual Awareness) | `pillars/contextual_awareness.md` "1. Proactive Curiosity", `presentation/eng_contextual_awareness.md` | Quest Engine | P2 | scheduled | `proactive-curiosity` |
| B61 | Cohesive narrative: turning scattered facts into one story a team can act on | `pillars/contextual_awareness.md` "2. Cohesive Narrative" | Quest Engine | P2 | scheduled | `cohesive-narrative` |
| B62 | Shared understanding as a practice with components, behaviors and checks | `pillars/contextual_awareness.md` "3. Shared Understanding" | Quest Engine | P2 | scheduled | `shared-understanding-as-a-practice` |
| B63 | Challenge matching: fit the task to the skill so flow is possible | `pillars/clear_strategy.md` "1. Challenge Matching", `pillars/intrinsic_motivation.md` "Flow State Connection" | Quest Engine | P2 | scheduled | `challenge-matching-and-flow` |
| B64 | Directed intentionality: choosing on purpose what not to do | `pillars/clear_strategy.md` "2. Directed Intentionality" | Quest Engine | P2 | scheduled | `directed-intentionality` |
| B65 | Adaptive control: steering a plan as feedback arrives | `pillars/clear_strategy.md` "3. Adaptive Control" | Quest Engine | P2 | scheduled | `adaptive-control` |
| B66 | Iterative integration: small changes merged often beat big batches | `pillars/systematic_improvement.md` "1. Iterative Integration" | Quest Engine | P2 | scheduled | `iterative-integration` |
| B67 | Deliberate practice for engineers: targeted, feedback-rich repetition | `pillars/systematic_improvement.md` "2. Deliberate Practice" | Quest Engine | P2 | scheduled | `deliberate-practice-for-engineers` |
| B68 | Update propagation: a lesson only counts once it reaches the docs, code and people | `pillars/systematic_improvement.md` "3. Update Propagation" | Quest Engine | P2 | scheduled | `update-propagation` |
| B69 | Measuring the three pillars: discovery, strategy and improvement metrics | "Measuring ..." sections of `pillars/contextual_awareness.md`, `pillars/clear_strategy.md`, `pillars/systematic_improvement.md` | Quest Engine | P2 | scheduled | `measuring-the-three-pillars` |
| B70 | The objective function as the human-agent interface: reward signal, action space, value alignment | `pillars/objective_function.md`, `presentation/eng_objective_function.md` | Quest Engine | P2 | scheduled | `objective-function-search-drive-renew` |
| B71 | Anti-patterns in human-agent interaction and how to measure the interface | `pillars/objective_function.md` "Anti-Patterns in Human-Agent Interaction", "Measuring the Interface" | Software Engineering | P2 | scheduled | `anti-patterns-in-human-agent-interaction` |
| B72 | Career levels depend on context: startup, enterprise, product, platform, and culture | `career.md` "Contextual Considerations", "Future Evolution" | Engineering Systems | P2 | scheduled | `career-levels-depend-on-context` |
| B73 | Motivation, ability, narrative: three forces in a career and what happens when one is missing | `presentation/career_cheyo.md`, `media/synergies_narrative.md` | Human Systems | P2 | scheduled | `motivation-ability-narrative` |
| B74 | Juggling projects at different stages: one person, many projects, many people | `presentation/career_behaviors.md`, `media/temporal_group_*.drawio` | Human Systems | P2 | scheduled | `juggling-projects-at-different-stages` |
| B75 | Level zero is an apprenticeship, a two-sided contract between the new engineer and the team | `career.md` "Level 0: Apprentice" | Engineering Systems | P2 | scheduled | `level-zero-is-an-apprenticeship` |
| B76 | Humans and agents on one team: who does what, and how roles shift | `specs/human_cognitive_career_alignment/VISION.md`, `cognitive_systems/COGNITIVE_ENGINEERING_INTEGRATION.md` | Engineering Systems | P2 | scheduled | `humans-and-agents-on-one-team` |
| B77 | Career success metrics, individual and organizational, and growth strategies | `career.md` "Career Development Principles" | Engineering Systems | P2 | scheduled | `career-success-metrics-individual-and-organizational` |
| B78 | The overjustification effect: when rewards crowd out the reason you did the work | `pillars/intrinsic_motivation.md` "Intrinsic vs Extrinsic Motivation" | Human Systems | P2 | scheduled | `overjustification-effect-at-work` |
| B79 | The regulation continuum: from external pressure to work that is yours | `pillars/intrinsic_motivation.md` "The Regulation Continuum" | Human Systems | P2 | scheduled | `the-regulation-continuum` |
| B80 | The progress principle: small visible wins renew purpose | `pillars/intrinsic_motivation.md` "Sub-Pillar 3: Purpose", "Progress Principle" | Human Systems | P2 | scheduled | `the-progress-principle` |
| B81 | Growth mindset as the base of mastery, by IC level | `pillars/intrinsic_motivation.md` "Sub-Pillar 1: Mastery" | Human Systems | P2 | scheduled | `growth-mindset-and-mastery` |
| B82 | Five levels of agent capability: reactive to cognitive, and why systems engineering changes | `cognitive_systems/README.md`, `cognitive_systems/agents/AGENT_TEMPLATE.md`, `specs/cognitive_systems_engineering/VISION.md` | Software Engineering | P2 | scheduled | `five-levels-of-agent-capability` |
| B83 | Agent memory in three tiers: short-term, long-term, and memory about learning | `cognitive_systems/agents/cognitive/INGENIO-1.md` | Software Engineering | P2 | scheduled | `agent-memory-short-long-and-meta` |
| B84 | Meta-learning in four levels: learning about learning up to improving the improver | `cognitive_systems/meta_systems/META_LEARNING.md`, `specs/meta_cognitive_development/VISION.md` | Software Engineering | P2 | scheduled | `meta-learning-four-levels` |
| B85 | Safe self-modification for agents: the agent may change its own method while the goal, the grade, and the undo stay out of its reach; an experiment INGENIO-1 graded itself, and this blog's phrase check that agents may not loosen. Combines B87 (hypothesis-driven agent experiments) at the author's request | `cognitive_systems/meta_systems/META_LEARNING.md`, `specs/cognitive_systems_engineering/VISION.md`, `experiments/2024-12-19_pie_theory_cognitive_development/` | Software Engineering | P2 | scheduled | `safe-self-modification-for-agents` |
| B86 | Testing systems that change themselves: adaptive tests and emergent behavior | `cognitive_systems/COGNITIVE_ENGINEERING_INTEGRATION.md` | Software Engineering | P2 | scheduled | `testing-systems-that-change-themselves` |
| B87 | Hypothesis-driven agent experiments: predictions, logs, and risks like confirmation bias | `experiments/2024-12-19_pie_theory_cognitive_development/`, `cognitive_systems/experiments/EXPERIMENTATION_FRAMEWORK.md` | Software Engineering | P2 | merged into B85 | `safe-self-modification-for-agents` |
| B88 | Measuring an agent beyond task completion | `AGENTS.md` agent metrics, `cognitive_systems/agents/cognitive/INGENIO-1.md` | Software Engineering | P2 | scheduled | `measuring-an-agent-beyond-task-completion` |

## Unscheduled Ideas (Author's Own)

Ideas the author has not acted on yet. Each has a draft so the thinking is
written down, but it stays out of the Release Schedule until the author has
practiced it for a few weeks and the post can report what happened (see
"Publish what was done, not what is planned" in `plans/agents.md`). The draft
date is a placeholder far enough out to keep the draft gate quiet.

| ID | Idea | Source | Track | Status | Post |
| --- | --- | --- | --- | --- | --- |
| U01 | Wacky health ideas: a plank desk for working horizontally and the resting squat, building on the six-month move to standing in `monitor-the-body-running-the-work` | Author's notes, October 2026 | Human Systems | draft (unscheduled, placeholder date 2028-12-31) | `wacky-health-ideas-plank-desk-and-resting-squat` |
| U02 | A team culture where you can say "this sucks": negative signals as metrics, dedicated time to talk things through, and no culture is also a culture. Author's own experience, so it is in the Release Schedule (#22, off-cycle date in a stretch with no team-culture posts) | Author's notes, October 2026 | Human Systems | scheduled | `a-team-culture-where-you-can-say-this-sucks` |
| U03 | One year after Claude Opus 4.5: the Bash-and-Python-to-Rust port as evidence that the compiler is a cheaper validator than tokens, Rust as the new assembly, about 20% of time on code with the rest on deployment, validation, agent management and agent cost, AI creating more work (V1 fast, V2/V3 slow), hiring for agency and taste, and a forecast that systems engineering becomes a named discipline again. Author's own experience, so it is in the Release Schedule (#3, off-cycle on the Opus 4.5 anniversary) | Author's notes, October 2026 | Software Engineering | scheduled | `one-year-after-opus-4-5` |
| U04 | Reward prediction error (dopamine) as the teaching signal behind learning and positive reinforcement (Rescorla-Wagner, TD learning, actor-critic). Author's framing: the name holds two things, a prediction (Search) and an outcome that lands as a reward or an error (Renew); the hidden third is the action (Drive). Extends `seeking-is-the-reward` (wanting vs liking) with the prediction-error mechanism. Scheduled in the Release Schedule (#8, the open 2027-01-15 slot two weeks after its prequel) | Author's request, November 2026 | Human Systems | scheduled | `reward-prediction-error` |
| U05 | "Te va a llevar el río" and "te va a llevar el tren": childhood warnings as a model for time (the train on a schedule), upkeep (swimming upstream to stay in place), and building for the high water. Author's own experience, so it is in the Release Schedule (#63) | Author's notes, November 2026 | Human Systems | scheduled | `the-river-will-take-you` |
| U06 | If everything is a severity 2, nothing is: severity inflation when only Sev 0-2 page anyone, the missing daytime tier, the filer proposes and triage decides, tooling gaps should not become process, software engineers on infrastructure on-call and the SRE model's limits, and a 0.1-1% manual toil budget counted in nines like availability, since each nine costs more than the last (PMP: maintenance is not a project). Author approved; scheduled at the end of the queue (#64, 2029-04-15) | Author's notes, November 2026 | Engineering Systems | scheduled | `if-everything-is-a-sev-2-nothing-is` |
| U07 | A year of worklogs: from personal "plans" in November 2025 (a little over a year for the author, about a year for the team); what worklogs are for (tracking work as you do it, filing away bugs and edge cases with context for later or for another agent), what they are not (not the ADO board, features, or epics), how metadata stretched them (task/bug and PBI roles, sub-issues, sprint-scoped PBIs vs long-lived worklogs, features and epics), growing pains with teams that track everything in ADO, the no-PM reporting gap, what other teams use, and a year-two bridge instead of more stretching. Combines the U08 draft at the author's request; kept separate from `one-year-after-opus-4-5`. Author's own experience, so it is in the Release Schedule (#4, off-cycle on the one-year mark) | Author's notes, October and November 2026 | Engineering Systems | scheduled | `a-year-of-worklogs` |
| U08 | Reporting features and epics without a PM or Scrum Master | Author's notes, October 2026 | Engineering Systems | merged into U07 | `a-year-of-worklogs` |
| U09 | Ten years in software engineering (2016 to 2026): from fear of code to senior-level judgment, ownership, and helping others grow; sequel to `from-creative-tools-to-software-engineering`. Author's own experience, so it is in the Release Schedule (#65, moved up to 2026-12-01; PIE theory and locus of control moved to 2026-12-11 and 2026-12-21 to spread out December) | Author's notes | Software Engineering | scheduled | `ten-years-in-software-engineering` |
| U10 | The difference between you now and you in the future is the books you read and the people you meet (a saying credited to Charlie Jones), which answers why I read, and listening is how: not able to read a book for long hours and listening to long work documents with text to speech, a light reading history (Red Rising was the most recent fiction book as of 2026) with audiobooks as the main way into books (passive listening while watching the kids at the pool), disability, Braille, Eagleman's sound-to-vibration vest, a tongue display for the blind, Apple Watch time taps and a computer reading a binary file as reasons the channel is an implementation detail (understanding is the goal and consuming is its first part), podcasts a bit of both, reading as IO (input and output) with Jones's "read, think, and share", AI agents that read before they write and the Quest Engine's Searching, "why read?" through four non-fiction audiobooks picked up on a late-2026 vacation, and a wish for immersive reading like an Iron Man HUD briefing that keeps the world in view and goes both ways, then contact-lens displays and Neuralink (Telepathy is output only, so why not input? Blindsight aims to be), where a book going straight into the brain would still be reading. Pragmatic and anecdotal, no studies. Extends the attention-demand map in `the-media-consumption-arc` and links `mooc-era-exploration-without-action` (input without output) and `gui-as-output-voice-as-input` (the screen as output). Author's own experience, so it is in the Release Schedule (#67) | Author's notes, December 2026 | Human Systems | scheduled | `the-books-you-read` |
| U11 | Ben Meer's DRIVE (Define, Reverse Engineer, Implement, Validate, Evolve) from _How to Be Good at Life_, defined in his words and then read letter by letter against the Quest Engine. The mapping is murky: Define is mostly Search (the author guesses 80 percent), Reverse Engineer is mostly exploration and a loop of its own, Implement is only part of Drive (software implements and tests), Validate is part Drive and part Renew, and Evolve is Renew. An acronym is a friendly memory tool, but the word fixes the number and order of the steps, so it does not map the work. Also covers System Sunday as a one-person Sprintspective. A book analysis rather than a plan to practice, so it joins the end of the Release Schedule (#68) | Author's request, December 2026 | Human Systems | scheduled | `drive-easy-to-remember-hard-to-map` |
| U12 | Ben Meer's 7 Life Engines and his audit (describe each engine at its best, rate it from draining to energizing, find ripple effects, focus on one and keep the rest at maintenance levels), defined in his words and then read against the question of what an engine is. The word's senses (ingenium as talent, a contrivance, a machine that turns energy into motion, and the engineer who operates it) each fit part of the audit; burnout in the 2010s shows the drag of ripple effects and the weight-loss group the lift. A book analysis, so it follows U11 in the Release Schedule (#69) | Author's request, December 2026 | Human Systems | scheduled | `seven-engines-one-engineer` |
| U13 | The Quest Engine in general terms: Search, Drive, and Renew as Perception, Actuation, and Calibration (robotics), as Scope, Implement, and Refactor (software), and as Read, Write, and Edit (one file, named after an agent's tools). Supplies the robotics word the framework notes leave out for Systematic Improvement. Each move changes something different (the model, the world, the system); PID feedback trusts its sensor while calibration checks it against an outside standard (VIM 2.39, and the IRB 1600 study's arm that repeats to hundredths of a millimeter but lands about a millimeter off); refactoring is calibration with tests as the standard (Fowler, TDD's failing test first); and an Edit is calibration only when the file is part of the system (the agents' rules file, with the grade kept by the author). The general names leave out the objective and the motivations, so the human names stay for people. Defines the model, so it is in the Quest Engine track and is scheduled for 2028-04-15 (#80) | Author's request, December 2026 | Quest Engine | scheduled | `perception-actuation-calibration` |
| U14 | Shared reality (Echterhoff, Higgins, and Levine's 2009 definition and the 2005 audience-tuning experiments, where memory followed the message only when the writer trusted the audience) read against Steve Jobs's reality distortion field in Andy Hertzfeld's folklore.org stories (Bud Tribble's whispered "I know" about the January 1982 schedule, Saving Lives, Real Artists Ship) and Feynman's Challenger appendix (engineers' 1 in 100 against management's 1 in 100,000). A leader's field can move the parts of a team's reality made of belief (ambition, effort, what counts as done) but not the parts made of the world (work left, the calendar, physics), so keep the goal apart from the forecast, let artifacts carry the measurements, make the whisper cheap, and low-pass filter the input. Lived examples come from `a-team-culture-where-you-can-say-this-sucks` and `if-everything-is-a-sev-2-nothing-is`; no new personal story yet. A teams argument, so it is in the Engineering Systems track and joins the end of the Release Schedule (#71) | Author's request, December 2026 | Engineering Systems | scheduled | `shared-reality-and-the-reality-distortion-field` |
| U15 | Adding time horizons to the Quest Engine: operational short, tactical mid, and strategic long, with reflex and cosmic scales as examples of how the nested loops extend; human accountability for agent work and the symbolic spectrum. Defines a time-scale lens for the model and is scheduled in December (#72) | Author's request, December 2026 | Quest Engine | scheduled | `adding-a-time-horizon` |
| U16 | A complete Search, Drive, Renew loop inside each mode, with one symbol per mode, the five Ws and How at each scale, local and larger Whys, and learning that changes subsequent loops. Follows the time-horizon post in December (#73) | Author's request, December 2026 | Quest Engine | scheduled | `an-engine-inside-each-mode` |
| U17 | Sensing, acting, and controlling as overlapping functions of Search, Drive, and Renew: each mode has a dominant purpose but needs all three. Distinguishes steering during a run from improvement across runs and revisits the tiger beetle without assuming it learns a new hunting strategy. Scheduled for the Quest Engine's extra Wednesday run in March 2027 (#74) | Author's request, issue #143 | Quest Engine | scheduled | `sensors-actuators-controllers` |
| U18 | AWS's Trust in Depth compared with Search, Drive, and Renew: Scope, Know, Bound, and Observe expose gaps in enforceable permissions, agent identity, account-specific prerequisites, and independent evidence. Uses the offboarding example and distinguishes proposed checks from implemented controls. Author approved; scheduled at the end of the queue (#75, 2028-03-18) | Author's request, issue #145; Shawn Bice's AWS post, October 15, 2026 | Software Engineering | scheduled | `trust-in-depth-and-the-quest-engine` |
| U19 | Scouts, Builders (generalized into the doing mode), and Settlers (as Critiquers aligned to an ML gate) mapped to Search, Drive, and Renew. Explains why even Settlers build via the nested loop in each mode, aligns Settler critique with LSTM memory gates (input, forget, output) and ML evaluation/critic gates, and explores choosing what kind of Settler to become for legacy: Teacher, Judge, or Leader of the community. Scheduled for 2026-12-31 (#76) | Author's request, issue #153 | Quest Engine | scheduled | `scouts-builders-settlers` |
| U20 | Ben Meer's progressive sequencing idea applied to unclear blockers and testable next steps; distinguishes his goal-to-milestones method from the 1982 Xerox Star interface term progressive disclosure; restores forward progress as a systems and work-design question | Author's request, issue #155 | Engineering Systems | scheduled | `progressive-sequencing-building-the-next-step` |
| U21 | Becoming an agent manager: a year of daily work with AI agents, from one terminal to fourteen grouped into small software factories, left a manager's habits (padding estimates, asking for HTML reports, chasing ETAs, asking what would help). The half of management that supports the work carries over to agents and the half that supports people does not, which may be part of why taking all the credit feels odd. Author's own experience, so it is in the Release Schedule (#78, the open Saturday 2026-12-26 slot, which keeps its July, October, and last-month references to earlier posts accurate) | Author's request, issue #147 | Human Systems | scheduled | `becoming-an-agent-manager` |
| U22 | Software factories as a repeatable system for producing software, connected to the ingenio mill, the Quest Engine, and INGENIO-1's missing Why. Distinct from development versus production and the path from manual to self-sustaining work. Scheduled for 2028-04-22 (#77) | Author's request, December 2026 | Software Engineering | scheduled | `software-factories-need-a-why` |
| U23 | _Crisis Engineering_ (Nitze, Weaver, Dickerson) read against the severity ladder: Layer Aleph's five indicators of crisis (fundamental surprise, failed sensemaking, core function stops, visibility, rigid deadline), a crisis as the window when the human part of a system can change, a broken map versus an incident runbook, and using the window instead of only restoring service. Replaces closed PR #152. Author approved; scheduled for 2028-03-11 (#81), the first open Saturday after the posts it links inline (`the-books-you-read` 2028-02-05, `shared-reality-and-the-reality-distortion-field` 2028-03-04) | Author's request, issue #151 | Engineering Systems | scheduled | `crisis-engineering` |
| U25 | The appeal and long-term cost of scripting a proof of concept, why agents change the starting choice, small bootstrap shims, deployment constraints, and choosing control between assembly and garbage-collected languages. Draft at the end of the queue (#83), after the slot claimed by open PRs | Author's request, issue #170 | Software Engineering | draft | `the-siren-call-of-scripting` |
| U26 | Reconnaissance as another word for Search, tested against Reconnoiter, Research, Scout, Hunt, and Explore; words for Drive (Resolve, Realize, Respond, Release, Render, Reach, Run); and the author's three words for Renew (Reflect, Reminisce, Renew) read as steps: recall what happened, compare it with what was expected, change something, with twelve more re- words sorted under those steps. Latin _recognoscere_ means both to recollect and to investigate, and Aristotle calls recollection "a sort of investigation," so looking ahead and looking back share a root. Search, Drive, and Renew stay the names. Scheduled for 2028-05-13 (#84) | Author's request, December 2026 | Quest Engine | scheduled | `reconnaissance-other-words-for-search-drive-renew` |
| U27 | Fear of looking at weight, age, finances, or learning gaps can leave Drive working from an outdated picture. Search seeks useful evidence without requiring public disclosure, Drive chooses an action within our control, and Renew improves the measurement and feedback process. Grounded in the author's weight-loss comparison, with hypothetical human examples and limits on health tracking. Draft at the end of the Release Schedule (#85, 2028-05-20), avoiding IDs and dates claimed by open PRs | Author's request, issue #172 | Human Systems | draft | `do-not-be-afraid-to-measure` |

## Covered by Existing Posts

These ingenio topics already have a post. Extend the post rather than writing a
new one.

| Idea | Source in ingenio | Status | Post |
| --- | --- | --- | --- |
| Where does determination fit | issue #24 | covered | `determined-driven-consistent` |
| Engineering leverage, bicycle of the mind | issue #28 | covered | `leverage-and-the-stairs-you-build`, `bicycle-of-the-mind-fast-slow-agents` |
| High agency and bias toward action | issue #51 | covered | `quest-engine-building-high-agency-teams`, `fearless-engineering` |
| Personal lab notebook for running notes | issue #8 | covered | `why-i-love-worklogs`, `nine-years-of-copious-notes` |
| Story mapping whiteboard app | issue #12 | covered | `user-story-mapping-shared-understanding` |
| Mastery, autonomy, relatedness (self-determination theory) | `pillars/intrinsic_motivation.md` | covered | `find-your-why-intrinsic-motivation`, `search-mastery-drive-autonomy-renew-purpose` |
| Quest Engine introduction deck | `presentation/blog_quest_engine_intro.md` | covered | `quest-engine-introduction` |

## Dropped

| Idea | Source in ingenio | Reason |
| --- | --- | --- |
| Spec-generation and workflow fixes | issues #36, #37, #39, #42, #65 | Repository maintenance; folded into B32 if anywhere |
