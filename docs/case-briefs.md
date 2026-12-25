# Case briefs

The method docs show the tools. These briefs show the kind of decision each tool is for. Each headline app gets one brief, decision first and safe to publish.

The three below are illustrative scenarios, labelled that way on the landing page. They claim no real outcome.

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
3. What the tool does: the move in plain words, naming the method once.
4. What changes: how the decision moves. Directional only.
5. When to use it: one practical lesson.

## Brief 1: Product Decision Under Uncertainty (`beforeyouship`)

**Choosing between irreversible options with no clean experiment.**

A team has to pick one of several hard-to-reverse options before a fixed deadline. There is no way to run an experiment first, and the choice can't be cheaply undone.

The usual business case gives one payoff number per option, three if the author is careful. That treats everyone as indifferent to risk, and it hides how different the downsides are. The debate circles the point estimates, the least trustworthy numbers in the room.

The app sets it up as a decision under uncertainty: written, reviewable assumptions and a Monte Carlo model of all of them together, in place of a spreadsheet of midpoints. A guardrail policy sets the limits, and the page shows how far those limits would have to move to change the call. In the published run no option clears every guardrail, so the recommendation is an explicit expected-value fallback.

The discussion can then move from whose estimate is right to which assumptions the decision depends on and which guardrails make a choice safe enough. The recommendation comes with its own list of what would change it.

Stakeholders should set the guardrail thresholds before they see any result. Then a fallback reads as a finding, not a surprise.

## Brief 2: Experiment Architect (`testarchitect`)

**Knowing when an experiment is feasible, and when to ship on something other than a p-value.**

A team wants to A/B test a change. With realistic traffic and baseline rate, a properly powered test would run far past the decision date. The pressure is to run it anyway and read it early.

Running underpowered and peeking early is the classic way to ship on noise. Skipping rigor and going with gut feel is no better.

A reverse MDE check shows the real constraint first: the smallest effect the test can detect in time is bigger than any effect anyone expects, so this A/B test can't settle the question. The team can still run it as a check for large harm. The ship call then uses a Bayesian read (probability of a positive lift, and expected loss if wrong). That read doesn't add evidence. It states how much risk the team takes by shipping on a weak signal. Where randomization isn't possible at all, the app points to a causal method and lists what that method has to assume.

The decision no longer waits for a test that can't finish in time. It rests on a loss limit the team agreed in advance, and the write-up says what is still unknown.

The loss limit belongs in planning, not the readout. Agreeing on the acceptable cost of being wrong is much easier before anyone has a result they like.

## Brief 3: Measurement Maturity Framework (`MetricReady`)

**Catching that a metric isn't ready before it drives a decision.**

A product area is about to run recurring decisions (targets, planning, ship/hold calls) on metrics that look finished. The dashboards are polished and the numbers are precise.

The room wants to debate how to define the headline metric. The real risk is structural. Some metrics have no owner, the SQL lives in someone's notebook, and several key decisions have no trusted, instrumented metric behind them at all. A polished chart on an unowned, untested definition is how a wrong number reaches a board deck.

A decision-readiness audit replaces the methodology debate. It models the area as a graph of metrics, the decisions they feed, guardrails, instrumentation, owners and review rhythm. It reports how many key decisions are backed by trusted, owned, instrumented metrics, as a band and not a falsely precise score. It counts problems as orphaned metrics, missing owners and decisions with no metric.

The team can then fix the cheap structural gaps first (owners, SQL in a reviewable place, basic tests), before they surface live in a planning meeting.

The best time to run it is the start of the planning cycle, before the metrics are tied to targets.

## Where these go

One brief per headline app, in an "In practice" box on that app's card, kept visually apart from the method docs. If you record a walkthrough, narrate the brief over the live app.
