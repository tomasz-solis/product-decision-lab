# Anonymized case briefs

The method docs show the tools. These briefs show the kind of decision each tool is for. Each headline app gets one brief of 250 to 400 words, decision first and safe to publish.

The three below are drafts. Replace the edit points with real, anonymized details. They are safe as they stand, but real detail makes them much stronger.

## Publishing checklist

- No company name, product name or recognizable feature.
- No sector detail that identifies the place. Say "a platform team", not "a payments team at a Series-C fintech".
- No dates, headcounts or org details that narrow it to one company.
- Outcomes stay directional ("changed the decision", "avoided a likely write-off"). No exact figures.
- Never tie a story to an employer, here or anywhere else.
- When unsure, generalize one more level. The brief is about the judgment.

## Structure

1. Situation: the decision, anonymized, in a line or two.
2. Why the usual approach fell short: the default move and why it was wrong here.
3. What I did: the move in plain words, naming the method once.
4. What changed: how the decision moved. Directional only.
5. What I'd do differently: one honest reflection.

## Brief 1: Product Decision Under Uncertainty (`beforeyouship`)

**Choosing between irreversible options with no clean experiment.**

A team had to pick one of several hard-to-reverse options before a fixed deadline. There was no way to run an experiment first, and the choice couldn't be cheaply undone.

The usual business case gives one payoff number per option, three if the author is careful. That assumes everyone trades expected value against tail risk one for one, and it hides how different the downsides are. The debate kept circling the point estimates, the least trustworthy numbers in the room.

I set it up as a decision under uncertainty: written, reviewable assumptions and a Monte Carlo model of all of them together, in place of a spreadsheet of midpoints. What moved people was a guardrail policy and a frontier showing how wrong the assumptions would have to be before the recommendation flipped. No option cleared every guardrail, so the honest answer was an explicit expected-value fallback with no clear winner.

The discussion moved from whose estimate was right to which assumptions the decision depended on and which guardrails would make a choice safe enough. The recommendation came with its own list of what would change our mind, and that is what got leadership to sign off.

Next time I'd get the guardrail thresholds from stakeholders before showing any result. Agreeing on risk appetite first would have shortened the debate and made the fallback look like a finding, not a surprise.

> Edit points: what the options were (one level abstract), the deadline pressure, the assumption that dominated, and what really changed.

## Brief 2: Experiment Architect (`testarchitect`)

**Knowing when an experiment is feasible, and when to ship on something other than a p-value.**

A team wanted to A/B test a change. With realistic traffic and baseline rate, a properly powered test would have run far past the decision date. The pressure was to run it anyway and read it early.

Running underpowered and peeking early is the classic way to ship on noise. Skipping rigor and going with gut feel was no better.

A reverse MDE check showed the real constraint first: the smallest effect the test could detect in time was bigger than any effect we'd plausibly see, so a clean A/B was the wrong tool. I narrowed the test to a guardrail question it could answer. The ship call used a Bayesian read (probability of a positive lift, and expected loss if wrong) in place of a significant/not significant verdict. Where randomization wasn't possible at all, I picked a causal fallback and didn't pretend an A/B existed.

The decision stopped depending on a test that couldn't finish in time. We shipped on a loss-aware rule the team agreed on in advance, watched the guardrails, and everyone knew what we were and weren't sure about.

Next time I'd bring the loss-aware framing into planning, not the readout. Agreeing on the acceptable cost of being wrong is much easier before anyone has a result they like.

> Edit points: the metric, the real constraint (traffic vs. effect size), the method used, and the agreed decision rule.

## Brief 3: Measurement Maturity Framework (`MetricReady`)

**Catching that a metric isn't ready before it drives a decision.**

A product area was about to run recurring decisions (targets, planning, ship/hold calls) on metrics that looked finished. The dashboards were polished and the numbers were precise.

The room wanted to debate how to define the headline metric. The real risk was structural. Some metrics had no owner, the SQL lived in someone's notebook, and several key decisions had no trusted, instrumented metric behind them at all. A polished chart on an unowned, untested definition is how a wrong number reaches a board deck.

I ran a decision-readiness audit in place of the methodology debate. It models the area as a graph of metrics, the decisions they feed, guardrails, instrumentation, owners and review rhythm. It reports how many key decisions are backed by trusted, owned, instrumented metrics, as a band and not a falsely precise score. It counts problems as orphaned metrics, missing owners and decisions with no metric.

The team stopped arguing definitions and fixed the cheap structural gaps first: owners, SQL in a reviewable place, basic tests. The gaps closed while they were still cheap, before they surfaced live in a planning meeting.

Next time I'd run the audit at the start of the planning cycle, before the metrics were tied to targets.

> Edit points: the structural gap that mattered most, the decision that would have run on a shaky metric, and what the team fixed first.

## Where these go

One brief per headline app, in an "In practice" box on that app's card, kept visually apart from the method docs. If you record a walkthrough, narrate the brief over the live app.
