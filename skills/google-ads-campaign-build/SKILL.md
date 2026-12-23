---
name: google-ads-campaign-build
description: Plans a new Google Ads campaign end to end (Search first, then Performance Max or Demand Gen when there is signal): goal and conversion setup, budget that can learn, structure by intent, keyword themes and match types, negatives from day one, RSA assets, extensions, bid strategy path and a 30-day review plan. Everything is built paused for a person to launch. Use when someone says set up Google Ads, launch a search campaign, start Google ads for my product, or plan a PMax campaign.
when_to_use: set up google ads, new google campaign, launch search campaign, google ads plan, start pmax, google ads structure, google ads for saas
argument-hint: "[product] [goal] [daily budget] [target CPA] [country]"
version: 0.2.1
---

# Google Ads campaign build

Load `../marketing-ground-rules/SKILL.md` and read `./brand/` if it exists.

## Phase 1. Can this learn?

- **One conversion that matters**, tracked once (signup, trial, purchase, demo). Enhanced conversions on.
- **Budget check**: daily budget ≥ ~2× target CPA, or smart bidding never gets enough conversions. If not,
  say so and propose fewer keywords, a cheaper conversion step, or a bigger budget.
- **Under ~30 conversions a month: one campaign**, not five.

## Phase 2. Structure by intent

| Campaign | What | When |
|---|---|---|
| Brand | Your name and product names, exact and phrase | Always, small budget, protects the brand |
| Non-brand high intent | "[category] tool", "[job] software", "[competitor] alternative" | The first money campaign |
| Performance Max / Demand Gen | Wider reach with assets and audience signals | Only after ~30+ conversions a month |

Ad groups = keyword themes of 5 to 15 tightly related keywords. Phrase and exact first; Broad match only
with smart bidding and conversion history.

## Phase 3. Keywords and negatives

From `seo-keyword-plan` or a fresh list: commercial and transactional intent only. Day-one negatives:
jobs, careers, free (unless you have a free plan), course, tutorial, what is, salary, login (for competitors).

## Phase 4. Ads and assets

`ad-copy-variants` for 15 headlines and 4 descriptions per ad group. Sitelinks (4+), callouts, structured
snippets, image assets and the logo. The landing page headline repeats the ad group's theme.
Dynamic callouts, which Google writes from the site, [can show as a headline](https://support.google.com/google-ads/answer/6292940).
Read them under Assets (filter "Added by: Google AI") and pause any that are off-brand or untrue. If the
wording must be exact, pin your own assets to headlines 1, 2 and 3; pinning can cost performance.

## Phase 5. Bids and review plan

Start on Maximize Conversions (or Maximize Clicks with a CPC cap for a brand-new account), move to target CPA
after ~30 conversions in 30 days, set near the actual CPA. Review on day 7 (search terms, negatives), day 14
(ad strength, landing page), day 30 (bid strategy, budget shift). No big edits in the first 7 days.

## Output

`./campaigns/google/<campaign>-build.md`: conversion and budget check · campaign table · ad groups with
keywords and match types · negatives · RSA assets per ad group · extensions · bid path · 30-day plan.
Everything is set up **paused**.

## Example

_Illustrative: it shows the shape of the output, not a real result._

**Ask:** "Plan a Search campaign for our AI website builder in India at ₹3,000 a day."

```markdown
**Structure:** 1 campaign, 3 intent ad groups (AI website builder · website for small business · competitor alternatives)
**Budget check:** ₹3,000/day at an expected ₹45 CPC ≈ 66 clicks. At 4% CVR that's ~2.6 conversions a day,
enough for Maximise Conversions after ~2 weeks. Start on Max Clicks with a ₹60 cap for week 1.
**RSA:** 15 headlines, 4 descriptions per group, all within limits (char_check.py passed).
Built paused. A person turns it on.
```

## What it won't do

- CPC and CVR start as estimates and get replaced by real numbers after week 1.
- Builds paused; it never launches or raises spend without a yes.
