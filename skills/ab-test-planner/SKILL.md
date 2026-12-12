---
name: ab-test-planner
description: Plans and reads A/B tests with correct statistics. Computes the sample size per variant from baseline rate, the lift worth detecting, confidence and power, turns it into days at the real traffic, refuses tests the traffic can't support, and reads finished tests with a two-proportion z-test and confidence interval. Use when someone asks how long to run a test, sample size, is this result significant, did the variant win, or plans a landing page, ad or email test.
when_to_use: ab test, sample size, statistical significance, how long to run test, did variant win, split test, conversion test, p value, minimum detectable effect
argument-hint: "[baseline rate] [lift to detect] [daily visitors] | [results: visitors and conversions per variant]"
version: 0.2.0
---

# A/B test planner

Load `../marketing-ground-rules/SKILL.md` first. **Always compute with the script, never by eye:**

```
python3 ../../scripts/ab_test.py plan --baseline 0.028 --lift 0.15 --daily 1200 [--variants 2] [--alpha 0.05] [--power 0.8]
python3 ../../scripts/ab_test.py read --a 12400:347 --b 12400:399
```

## Plan

1. Baseline conversion rate from the last 4 weeks (not a benchmark).
2. **Minimum lift worth detecting** (relative). Smaller lifts need far more traffic: halving the lift
   roughly quadruples the sample.
3. Sample per variant (two-sided, normal approximation):

\[ n = \frac{\left(z_{1-\alpha/2}\sqrt{2\bar p(1-\bar p)} + z_{1-\beta}\sqrt{p_1(1-p_1)+p_2(1-p_2)}\right)^2}{(p_2-p_1)^2} \]

4. Days = n × variants ÷ daily eligible visitors. Round up to whole weeks (weekday effects).
5. **Refuse politely** when days > ~6 weeks: suggest a bigger change, a higher-traffic page,
   an upstream metric (click to signup start), or ship-and-watch.

Worked check (keep as a regression test): 2.8% → 3.22% (+15%), 95% confidence, 80% power →
~26,000 per variant (script: 25,979). At 1,200 visitors a day split two ways, that's ~43 days, so 7 full weeks: too long, refuse.

## Read

- Don't peek-and-stop. Decide the sample first; read at the end.
- Report: each rate, absolute and relative difference, 95% CI of the difference, p-value.
  "B converted 3.22% vs 2.80% (+15%) on 12,400 each; 95% CI −0.01 to +0.84 pts; p ≈ 0.053: not significant at 95%."
- Check sample ratio mismatch (traffic split far from 50/50 means a broken test).
- One primary metric. Guardrails (refunds, churn) only to veto.

## Example

_Illustrative: it shows the shape of the output, not a real result._

**Ask:** "How long do I need at 2.8% conversion with 1,200 visitors a day?"

```markdown
To detect a 15% relative lift (2.8% → 3.22%) at 95% confidence and 80% power:
~24,600 visitors a variant, ~41 days at 1,200 a day split 50/50.
**Honest no:** too long for a page that changes monthly. Test a bigger change (aim for 30%+ lift: ~11 days) or ship and watch.
```

## What it won't do

- Assumes a stable traffic mix; a campaign launch mid-test breaks the read.
- Stopping early on a "winning" day is how false winners happen. The rule is set before launch.
