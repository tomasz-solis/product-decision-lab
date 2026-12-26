# Product Decision Lab

An index to my public work in product data science. I work on the decision layer of product analytics: can we trust the metrics, how do we get evidence, and how do we decide when the evidence is incomplete.

Each project starts from a decision a product team has to make. It states the assumptions, puts numbers on the uncertainty, tests what can be tested, and ends with something the team can run without me.

## The idea

Most product decisions are made on incomplete evidence. Often there is no clean experiment, the metrics don't answer the real question, and the business case rests on assumptions nobody wrote down. The uncertainty stays. The useful work is making the tradeoffs clear enough to decide anyway.

Three separate tools cover three questions. Each runs its own example:

1. Can we trust our metrics enough to decide? (Measurement Maturity Framework)
2. How do we get evidence when experiments are imperfect? (Experiment Architect)
3. How do we decide when the evidence is still incomplete? (Product Decision Under Uncertainty)

Teams usually go through these in order. I start at the last one, because the decision shows which metric matters and whether a test is worth the wait. [One decision, all the way round](https://tomasz-solis.github.io/product-decision-lab/one-decision.html) takes one theoretical case through all three tools and back to the start.

## Headline projects

### Product Decision Under Uncertainty

[Repo](https://github.com/tomasz-solis/product-decision-under-uncertainty) · [Live app](https://beforeyouship.streamlit.app/)

Decision analysis for one irreversible platform investment. A Monte Carlo model compares the options with tracked assumptions, correlated risks, a guardrail policy and a policy frontier. The output is a recommendation leadership can review, plus the limits and assumptions that would change it.

### Experiment Architect

[Repo](https://github.com/tomasz-solis/experiment-architect) · [Live app](https://testarchitect.streamlit.app/)

Plans and reads product experiments: A/B sizing, reverse MDE, causal method selection, difference-in-differences and regression discontinuity with diagnostics, and frequentist and Bayesian analysis with loss-aware ship/hold calls. It answers whether a test is feasible, which causal fallback to use when it isn't, and whether the evidence is strong enough to ship.

### Measurement Maturity Framework

[Repo](https://github.com/tomasz-solis/measurement-maturity-framework) · [Live app](https://metricready.streamlit.app/)

Checks whether a product area's metrics are ready to drive decisions. It models the area as a graph of metrics, the decisions they feed, guardrails, instrumentation, owners and review rhythm. It reports how many key decisions have trusted, owned, instrumented metrics, guardrails and a review rhythm behind them, and counts orphaned metrics, missing owners and decisions with no metric.

## Other projects

- [Trackside Labs](https://github.com/tomasz-solis/trackside-labs): live Formula 1 predictions that update after every session of a race weekend. Forecasting on sparse, fast-changing data, with calibration and evaluation built in.
- [Public Signals Mislead](https://github.com/tomasz-solis/public-signals-mislead): why search interest and online sentiment should start an investigation instead of driving a decision. A signal is not the outcome it stands for.
- [Dial In](https://github.com/tomasz-solis/dial-in): prep planning for a café with uncertain demand, where stockouts hide real demand and waste is expensive.

Also here: [product-referee](https://github.com/tomasz-solis/product-referee), an agent-run pipeline for experiment decisions, and a few earlier causal inference studies listed in the map below.

## Where to start

With six minutes, read [One decision, all the way round](https://tomasz-solis.github.io/product-decision-lab/one-decision.html). Then open Product Decision Under Uncertainty, the clearest example of decision science applied to a senior product call.

By role:

| Role | Read in this order |
|---|---|
| Product Data Scientist / Decision Scientist | Experiment Architect, Product Decision Under Uncertainty, Public Signals Mislead |
| Staff / Principal Product Analyst | Product Decision Under Uncertainty, Measurement Maturity Framework, Public Signals Mislead |
| Applied ML / Decision Systems | Trackside Labs, Product Decision Under Uncertainty, Dial In |

## How I work

- Define the decision before picking the method: what will this analysis inform, and what would change our mind?
- Keep signals and outcomes apart. Search interest is not adoption, backlash is not churn, and statistical significance is not business value.
- Write the assumptions down so people can argue with them.
- Treat uncertainty as an input: which assumptions drive the call, where the downside is, what evidence would change it.
- End on a policy: ship if, hold if, test if, roll back if. It has to be explicit enough to review.

## What's public

These projects use synthetic and public data only. The methods come from my own work on product decisions. Where a project uses a public dataset, it says what the data stands in for.

## Keeping the case in step

The numbers in `one-decision.html` come from the three app repos, checked out next to this one. After a change in any of them, run this from here. It fails if a number is out of date, or if one of the page's main claims is no longer true.

```bash
uv run --project ../experiment-architect --with pyyaml python scripts/build_case.py --check
```

Without `--check` it rewrites the numbers. Push the app repos before this one.

## Repository map

```text
product-decision-lab
├── decision science
│   ├── product-decision-under-uncertainty
│   ├── public-signals-mislead
│   └── measurement-maturity-framework
├── experimentation and causal inference
│   ├── experiment-architect
│   ├── causal-guardian
│   ├── rdd-free-shipping
│   ├── ipo-lockup-did-analysis
│   └── product-referee
└── applied ML and product systems
    ├── trackside-labs
    ├── dial-in
    └── decant
```

## About me

Senior product data scientist. I work on experimentation, causal inference and decision analysis, mostly on problems with noisy signals and incomplete data where the answer is a decision rule, not a dashboard.

- GitHub: [github.com/tomasz-solis](https://github.com/tomasz-solis)
- LinkedIn: [linkedin.com/in/tomaszsolis](https://www.linkedin.com/in/tomaszsolis)
