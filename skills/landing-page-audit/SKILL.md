---
name: landing-page-audit
description: Audits a landing page against the ad or query that sends people to it, on a phone first. Checks message match, the first screen, offer clarity, proof, friction, speed and tracking, and returns the 3 to 5 changes most likely to lift conversion, each with a test to prove it. Use when someone says audit my landing page, why isn't this page converting, CRO review, improve signup rate, or after an ads audit flags the page.
when_to_use: landing page audit, cro, conversion rate optimization, page not converting, improve signup rate, review my landing page, above the fold, message match
argument-hint: "[URL] [the ad or query that sends traffic] [current conversion rate, optional]"
version: 0.2.0
---

# Landing page audit

Load `../marketing-ground-rules/SKILL.md` first.

## Steps

1. **Open it like the visitor**: on a phone viewport (390 px wide), from the ad or query. Screenshot the first screen.
2. **Five-second test** of the first screen: can someone say what it is, who it's for, and what to do next?
3. **Score each area 0 to 2** with evidence:

| Area | 2 = good |
|---|---|
| Message match | The headline repeats the ad's hook / query almost word for word |
| Value prop | Outcome + for whom, in under ~12 words, no jargon |
| Offer | Price or free plan or trial visible without hunting |
| CTA | One primary action, visible on the first screen, says what happens ("Start free") |
| Proof | Real, specific, near the CTA (named quote, number, logos of real customers) |
| Objections | The top 3 objections from buyer research answered on the page |
| Friction | Form fields ≤ what's needed; no forced account before value |
| Speed | Mobile LCP < 2.5 s; nothing jumps (CLS < 0.1) |
| Tracking | Conversion event fires once, on the real success step |

4. **Rank fixes** by (traffic × expected lift × confidence) ÷ effort. Top 3 to 5 only.
5. **Each fix gets a test**: the change, the metric, and how many visitors it needs
   (`ab-test-planner`). If traffic can't support a test in ~4 weeks, say "ship it and watch the trend".

## Output

Screenshot, the scorecard, the ranked fix list (fix · evidence · why it should lift · test or ship),
and rewritten first-screen copy (headline, sub, CTA) that passes the claim gate.

## Quick mode

"Quick look": the five-second test on the phone first screen plus message match against the ad,
and one rewritten headline, sub and CTA. About 3 minutes.

## Example

_Illustrative: it shows the shape of the output, not a real result._

**Ask:** "Audit this page against the ad 'Your investor deck in 2 minutes'."

```markdown
Scorecard: message match 0/2 (headline says "The future of presentations") · CTA 1/2 (below the fold on a phone) · proof 2/2
**Fix 1:** headline → "Your investor deck in 2 minutes". Test: 50/50, signup rate, ~9k visitors a variant (ab-test-planner).
**Fix 2:** move "Start free" into the first screen. Traffic too low to test both: ship and watch the 2-week trend.
```

## What it won't do

- Judges the page as a visitor sees it; heatmaps or recordings, if shared, beat its guesses on friction.
- Lift estimates are directional until tested.
