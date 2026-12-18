---
name: google-ads-audit
description: Audits a Google Ads account (Search, Performance Max, Demand Gen, Display) from an export, screenshots or a connected tool: measurement first, then search-term waste, budget vs rank, structure, bid strategy, match types, Quality Score and PMax brand leakage, returned as the 3 to 5 fixes worth the most money this week. Use when someone says audit my Google Ads, where is my Google budget going, Google Ads not converting, or before taking over a Google account.
when_to_use: google ads audit, audit my google ads, adwords audit, google ads wasted spend, google ads not converting, pmax audit, search campaign review
argument-hint: "[export path or 'connected'] [target CPA or ROAS]"
version: 0.2.2
---

# Google Ads account audit

Load `../marketing-ground-rules/SKILL.md` first.

The job: find the few things that are costing real money, prove each with a number from
the account, and hand back fixes a person can do in under an hour each. An audit that
lists 40 "best practices" is a failed audit.

## Phase 0. Get the data (ask once, all at once)

Ask in a single message for whatever is missing:

1. **The last 30 days plus the 30 before** (so every number has a "was").
2. **The goal**: target CPA or ROAS, and what a conversion actually is (a purchase, a signup, a call).
3. **The data**, best first: a connected ads tool or MCP → CSV exports → screenshots.

Exports that cover 90% of audits: Campaigns (cost, conversions, conversion value, impression share, lost IS budget and rank) · Search terms (cost, conversions) · Keywords (match type, Quality Score, cost, conversions) · Conversions setup (primary vs secondary actions) · Change history for the last 30 days.

If the data never arrives, run the **checklist-only** version (Phase 3) and label it
`MODEL KNOWLEDGE`: what to look at, not what's wrong.

## Phase 1. Is the measurement real? (always first)

A broken signal makes every other finding wrong. Check, in this order:

- **What is a conversion?** Count the primary conversion actions. Page views, "engaged
  sessions" or add-to-cart counted as primary on a lead or sales account are the most
  common reason "CPA looks great but sales are flat".
- **Double counting.** The Google Ads tag plus a GA4 import of the same event, both set as primary.
- **Enhanced conversions and consent mode** on, so modelled conversions fill consent gaps.
- **Platform vs backend.** Compare platform conversions to real orders or leads for the
  same 30 days. A gap above ~30% is a finding by itself.
- **72-hour rule.** Never judge the last 3 days; reporting backfills.

## Phase 2. Find the money (run all, report only what is material)

"Material" = at least 5% of spend, or one fix worth more than an hour of someone's time.

### Checks

1. **Search-term waste.** Terms with spend ≥ 2× target CPA and zero conversions. Group
   them into themes (jobs, free, DIY, competitor names, wrong product) and give the
   negative list, phrase or exact, at the right level (account list vs campaign).
2. **Budget vs rank.** Impression share lost to budget on a campaign at or under target
   CPA = it is starved, move money in. Lost to rank = ad or page quality, not money.
3. **Structure vs signal.** Campaigns under ~30 conversions a month split by region,
   device or product line are starving their bid strategy. Recommend consolidating
   unless a hard reason exists (different margin, can't serve the region, legal limit).
4. **Bid strategy fit.** Target CPA/ROAS set with under ~15 to 30 conversions a month;
   Maximize Clicks on an account whose conversion is a call or a lead.
5. **Match types.** Broad match only on campaigns with smart bidding and proven
   converters. Broad plus dynamic keyword insertion can write competitor names into ads.
6. **Quality Score.** Only for keywords with real spend. Split the three parts (expected
   CTR, ad relevance, landing page experience) and fix the weakest one.
7. **Performance Max.** Brand terms leaking in (check brand exclusions), and a verdict
   before 6 weeks.
8. **Demand Gen channels.** Segment by network (YouTube, Discover, Gmail, Display, Maps). A channel
   eating spend with no conversions gets cut in the ad group's [channel controls](https://support.google.com/google-ads/answer/15973205)
   or set to Low in [channel prioritization](https://support.google.com/google-ads/answer/18385152). Display left on by default is the usual leak.
9. **Where Google's AI rewrote you.** On AI Max or PMax, open [Search insights](https://support.google.com/google-ads/answer/18986070),
   tab "How searches matched ads": search, ad text and landing page side by side. Flag spend where Google
   customised the headline or picked a different URL and nothing converted. Exclude that URL, or turn off
   final URL expansion or text customisation for that campaign.

### Landing page and budget

- **Landing page match.** The winning ad's hook should be, almost word for word, the
  page's headline. Open the page on a phone. Check load time, the first screen, and
  whether the offer in the ad is visible without scrolling.
- **Honest budget math.** Minimum test budget = number of ads or cells × 2 × target CPA.
  If the account can't afford that, the finding is "test fewer things", not "test more".
  Run `python3 ../../scripts/budget_math.py --cpa <target> --cells <n> --daily <budget>`.

## Phase 3. Write it up

Write `./campaigns/audits/google-ads-audit-<YYYY-MM-DD>.md`:

```markdown
## Google Ads audit: <account> · <date range>

**The read:** <one sentence: where the money is going wrong, with the number>
**Do first:** <the single fix, and how we'll know it worked in 7 or 14 days>

### Fixes, biggest first
| # | Fix | Evidence (from the account) | Money at stake / 30 days | Effort |
|---|-----|-----------------------------|--------------------------|--------|

### Measurement check
<pass / what's broken, one line each>

### What's fine (leave it alone)
<2 to 4 lines, so nobody "optimises" what works>

### Not checked
<what data was missing, one line each>
```

Money at stake is a range with its maths in a footnote ("$1,240 spent on 31 zero-conversion
terms; assume 70% is cuttable → ~$870/month"). Never invent a benchmark CTR or CPA for the
industry; compare the account to its own past.

## Quick mode

"Quick look" or "anything on fire": check only conversion tracking (is the primary action real and
firing once), the search terms for the last 14 days, and budget-limited campaigns. Return the one fix
worth the most money this week, with the number behind it.

## Example

_Illustrative: it shows the shape of the output, not a real result._

**Ask:** "Audit my Google Ads account, last 60 days attached."

```markdown
**The read:** 38% of spend (₹1.14L of ₹3L) went to search terms with zero conversions, mostly
"free" and "template download" queries. Tracking is sound, so this is real waste.
**Do this week:**
1. Add the 41 negatives in negatives.csv (saves about ₹19k a month at current volume).
2. Split brand out of PMax: 22% of PMax conversions were brand searches.
3. Raise the budget on the "pitch deck maker" exact group: lost 31% impression share to budget at a ₹640 CPA.
```

## What it won't do

- Needs exports or account access; it reads, and every change waits for a yes in the chat.
- If conversion tracking is broken it stops there: optimising on bad data makes things worse.

## When the user edits your work

If they drop a fix or change a number, ask nothing: update the file, and if the edit
reveals a rule (for example "we never pause brand campaigns"), add it to
`./brand/ads-rules.md` so the next audit respects it.

## What's next

- A spike in cost → `cpa-spike-diagnosis`
- New creative to test → `ad-testing-matrix`
- Search-term waste in depth → `google-search-terms`
- New RSA copy → `ad-copy-variants`
