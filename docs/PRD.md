# PRD: Product Decision Lab landing page

Author: Tomasz Solis. Status: draft v0.4. Last updated: 2026-12-25.

Related: [`identity-block.md`](identity-block.md) (copy) and [`case-briefs.md`](case-briefs.md) (the "in practice" stories). Decisions are in section 3, open questions in section 11.

## 1. Purpose

One fast page that makes a recruiter or hiring manager want a call within a minute. It is also the one link people in my network can forward when they recommend me.

## 2. What the page is for

Getting the interview. Winning the role is the interview's job. So the page favours clarity and low friction over depth; depth only matters once someone decides to look closely.

Where portfolios usually lose a reviewer:

| Step | What they're asking | Where portfolios lose them |
|---|---|---|
| 1. Discovery | (they have to find it) | Nothing links to the page |
| 2. Ten-second read | "Is this person at my level?" | They have to guess the level, so they leave |
| 3. One-minute skim | "Real substance or filler?" | Too dense scares them off, too thin gets dismissed |
| 4. Reach out | "Is a 30-minute call worth it?" | No hook, no sign of real work behind it |

The work already wins step 3. The page fixes steps 1, 2 and 4, which are framing and distribution problems.

## 3. Decisions

- Positioning: Product Decision Scientist (see `identity-block.md`). Systems thinking shows in the work, not the title.
- Three headline apps, read as one flow: Measurement Maturity (can we trust the metrics?), Experiment Architect (how do we get evidence?), Decision Under Uncertainty (how do we decide with incomplete evidence?). Measure, test, decide.
- `product-referee` is a footnote. It overlaps Experiment Architect's ship/hold logic and would blur the flow.
- The page stays thin and the apps stay deep. A wrapper that looks like the main work hurts a senior candidate.
- The data note is plain and appears once, under Measure, Test, Decide. The page never names an employer.
- Product Decision Under Uncertainty is the one thing to read first.
- Host (decided 2026-07-04): GitHub Pages, deployed from the `main` branch root, at `tomasz-solis.github.io/product-decision-lab`. A custom domain can be added later.
- Repos outside the main theme stay off the page (decided 2026-07-04). The footer links to the full README index.

## 4. Audience

| Reader | Time | Wants | What the page gives them |
|---|---|---|---|
| Recruiter | ~30s | Level and fit | The thesis and a level line they can paste |
| Hiring manager | 2 to 3 min | One strong piece of work and signs of judgment | The start-here app, the three-app flow, one case brief |
| Technical interviewer | as long as needed | Code and methods | Links to repos, method docs and live apps |

## 5. Goals and non-goals

Goals:

- Level and thesis clear in ten seconds, above the fold.
- The measure, test, decide flow stated on the page.
- One anonymized case brief per headline app.
- Every app one click away, each with a static fallback for when it's asleep.
- One URL that LinkedIn, the CV and GitHub all point to.

Non-goals:

- A blog, or a copy of the README (link to it).
- Deep dives per app. Each repo does that.
- Auth, a backend or a CMS.

## 6. Success

The one number that matters is replies and interview invites per batch of outreach, tracked by hand. The other checks:

- A peer can repeat the measure, test, decide flow after one read.
- A non-technical reader can say what each app is for.
- The thesis lands in under ten seconds (test on three people).
- No broken or sleeping app during a skim.

## 7. Page structure

1. Hero: name, title, thesis line, and a "Start here" link to Product Decision Under Uncertainty.
2. Measure, Test, Decide: the three words as the headline and the page's navigation. Each has its question and its tool's published answer. This is the centerpiece.
3. One section per app (spec in section 8). Decision Under Uncertainty carries the "read this one" line.
4. Routes by role: three ruled rows, same paths as the README.
5. Reuse: one paragraph saying other people can run these tools on their own inputs.
6. Footer: GitHub, LinkedIn, the full README index, the `product-referee` footnote.

## 8. App section spec

- One plain line on the decision it improves. No feature list.
- The case brief, closed by default and labelled as illustrative.
- Two links: the live app and the written case (the fallback).
- The app's published result, set in type: a table, bars to scale or a range chart. It shows when the app is asleep and doesn't go stale when an app's look changes.
- One line of methods.
- A small "may take a moment to wake" note on the live link.
- Optional: a short walkthrough clip.

## 9. Requirements

Functional:

- One static page, no build step.
- Every live app link paired with a static fallback.
- Works on mobile. On desktop the thesis is visible without scrolling.
- Plain language on top, technical depth one click down.

Non-functional:

- Keep all three apps awake. A scheduled Playwright workflow in this repo opens each app every six hours in a real browser. A plain HTTP GET returns 200 but does not count as a visit, so the old curl workflow was removed.
- The page still works if all three apps are down.
- Headline numbers match each repo's published artifacts. Reuse those artifacts instead of retyping numbers.
- GitHub disables scheduled workflows after 60 days without repo activity, which would let all three apps sleep. Commits by the Actions bot don't reset the clock. The fix is a manual re-run or a real commit now and then.

## 10. Risks

| # | Risk | Mitigation |
|---|---|---|
| R1 | Looks like a link farm | The three-app flow is the hero, not the tiles |
| R2 | Polish looks "built for the portfolio" | Real-world detail, the data note, the case briefs |
| R3 | Three live apps that can be asleep | Keep-awake workflow and static fallbacks |
| R4 | Page heavier than the apps | Keep the page thin, depth one click down |
| R5 | Nobody finds it | LinkedIn, GitHub README and CV link here; send it to warm contacts |

## 11. Open questions

- Q4, walkthrough clips: after launch, not v1.

Q1, Q2, Q3 and Q5 are answered in section 3.

## 12. Milestones

1. ~~Lock the thesis and the three-app copy.~~ Done (`identity-block.md`).
2. ~~Write the three case briefs.~~ Done as illustrative scenarios (`case-briefs.md`).
3. ~~Take screenshots and confirm a fallback per app.~~ Done (`assets/`, all three fallback links checked).
4. ~~Build the page.~~ Done (`index.html`).
5. Keep all three apps awake and check links. The workflow is in place. Links and fallbacks were checked by hand (there is no link checker). Check the first scheduled runs after deploy.
6. Point LinkedIn, the GitHub README and the CV at the lab.
7. Test with three peers on the ten-second and "repeat the flow" checks, then revise.
8. Send it to at least ten warm contacts with a one-line ask.

## Changelog

- v0.4 (2026-12-25): page rebuilt in the shared design of the three apps (paper, ink, one orange mark). Results set in type replace the screenshots. The duplicate recruiter line is gone.
- v0.3 (2026-07-05): page built (index.html, screenshots, keep-awake workflow) and ready for GitHub Pages. Q1 to Q3 and Q5 answered and moved to section 3. Prose pass.
- v0.2 (2026-07-02): positioning set to Product Decision Scientist. Prose pass.
- v0.1 (2026-06-28): first draft. Goal set to getting the interview. Three-app flow and `product-referee` as a footnote decided. Copy and case brief docs created.
