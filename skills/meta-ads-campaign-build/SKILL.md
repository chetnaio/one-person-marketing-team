---
name: meta-ads-campaign-build
description: Plans a new Meta (Facebook and Instagram) campaign that can exit the learning phase: objective and optimisation event, Pixel plus Conversions API, a budget the account can judge, simple structure (one prospecting ad set with broad targeting or Advantage+, one retargeting), creative as the targeting with 3+ real concepts, naming, UTMs and a 14-day review plan. Built paused. Use when someone says set up Meta ads, launch Facebook or Instagram ads, start ads for my app, or plan an Advantage+ campaign.
when_to_use: set up meta ads, launch facebook ads, instagram ads plan, new meta campaign, advantage plus setup, facebook ads for saas, meta ads structure
argument-hint: "[product] [goal] [daily budget] [target CPA] [country]"
version: 0.2.1
---

# Meta Ads campaign build

Load `../marketing-ground-rules/SKILL.md` and read `./brand/` if it exists.

## Phase 1. Signal and budget

- **Objective = the business goal** (Sales or Leads), optimising for the real event (purchase, signup,
  trial start), not link clicks. If that event fires too rarely, step up the funnel one level (for example registration instead of purchase).
- **Pixel + Conversions API** with deduplication; domain verified; aggregated events set.
- **Learning phase** needs about 50 optimisation events in 7 days per ad set. Daily budget ≈ 50 × CPA ÷ 7 per ad set
  for full learning; below that, expect "Learning limited" and keep to one ad set.
- **All-in ceiling?** [Meta location fees](https://www.facebook.com/business/help/1238737454289085) follow where impressions are delivered, not where you are based. They are billed on top of the media budget, even with a spend cap. Check the rates for the target markets (Türkiye: 2.5% from 1 Jan 2027, down from 5%) and reserve room for the fee before sizing the media budget. Use the remaining media budget for the learning check.

## Phase 2. Structure (simple wins)

| Campaign | Ad set | Targeting |
|---|---|---|
| Prospecting | 1 ad set (or Advantage+ campaign) | Broad: country, age floor, no interests. The creative selects the audience |
| Retargeting (once traffic exists) | 1 ad set | Site visitors 30 days and engagers, excluding customers |

Exclude existing customers and employees from prospecting. Advantage+ placements unless a placement is proven bad.

## Phase 3. Creative is the targeting

At least 3 genuinely different concepts (different angle or format, not recolours), from `ad-testing-matrix`.
Each concept in 9:16 and 4:5. Primary text ≤ 125 characters before "See more". One CTA.

## Phase 4. Names and tracking

Campaign `META_<goal>_<angle>_<yyyymm>` · ad `T2B_9x16_v1` (test-grid cell) · URL
`utm_source=meta&utm_medium=paid_social&utm_campaign=<campaign>&utm_content=<cell id>`.

## Phase 5. Review plan

No edits for the first 3 days (72-hour rule). Day 3: pull spend per ad. Day 7: cut ads at 2× target CPA with
no results. Day 14: read winners by hook row, then by format; brief the next batch. Scale budgets 20 to 30%
at a time to avoid resetting learning. Watch fatigue with `creative-fatigue-check`.

## Output

`./campaigns/meta/<campaign>-build.md`: signal and budget check · structure table · audiences and exclusions ·
creative list with cell IDs · names and UTMs · review plan. Everything is set up **paused**.

## Example

_Illustrative: it shows the shape of the output, not a real result._

**Ask:** "Facebook and Instagram setup for our AI video tool, ₹5,000 a day."

```markdown
1 campaign (Sales, Advantage+ placements) · 1 broad ad set (India, 22-45, no interests) ·
3 concepts × 2 formats = 6 ads · Budget check: ₹5,000/day at ~₹900 CPA ≈ 39 conversions a week,
under the ~50 to exit learning, so optimise for Add to cart for the first 2 weeks.
Names: META_SALES_IN_BROAD_2412 · UTMs on every ad · Built paused.
```

## What it won't do

- CPA is an estimate until the first week's data.
- Never launches; a person turns it on.
