---
name: google-search-terms
description: Mines a Google Ads search terms report for wasted spend and new winners. Groups zero-conversion spend into themes, builds negative keyword lists at the right level and match type, promotes converting terms to keywords, and catches brand and competitor leakage in Broad match and Performance Max. Use when someone says search terms report, negative keywords, wasted spend on Google, irrelevant searches, or broad match is spending on junk.
when_to_use: search terms report, negative keywords, google wasted spend, irrelevant searches, broad match junk, add negatives, search query mining, pmax search terms
argument-hint: "[search terms export] [target CPA] [brand terms]"
version: 0.2.0
---

# Google search terms

Load `../marketing-ground-rules/SKILL.md` first.

## Data

A search terms export for the last 30 to 90 days with: search term, match type, campaign, ad group,
keyword, impressions, clicks, cost, conversions, conversion value. For Performance Max, the search
terms insights or category report. Ask for brand names and product names once.

## Steps

1. **Money first.** Sort by cost. The top 50 terms usually hold most of the spend; long-tail singles
   are noise unless they form a theme.
2. **Waste** = cost ≥ 2× target CPA with 0 conversions, or ≥ 3× with CPA far over target.
3. **Theme it.** Group waste by intent, not by word: jobs and careers · free and DIY · education and
   definitions ("what is") · wrong product or category · competitor names (decide policy) · locations you don't serve.
4. **Negatives at the right level and match type.**
   - Account-level shared list for themes that are never right ("jobs", "free download", "course").
   - Campaign level when a term is right somewhere else in the account.
   - Phrase match by default; exact match for a term that is close to a good one.
   - Never add a negative that blocks a converting term: check every negative against the converters list.
5. **Winners.** Terms with conversions at or under target that aren't keywords yet → add as exact
   (or phrase) in the best ad group, with ad copy that repeats them.
6. **Brand leakage.** Brand terms inside non-brand or PMax campaigns inflate their numbers. Recommend
   brand exclusions in PMax and a separate brand campaign.
7. **Match type read.** Share of spend by match type and its CPA. Broad match without smart bidding or
   without converting history is the usual source of waste.

## Output

`./campaigns/google/search-terms-<date>.md`: the read (waste in 30 days, in money, and the theme that
holds most of it) · themes table (theme · terms · cost · conversions · action) · negatives ready to paste,
one list per level with match type syntax (`"phrase"`, `[exact]`) · new keywords to add · brand leakage
· the converters each negative was checked against.

## Example

_Illustrative: it shows the shape of the output, not a real result._

**Ask:** "Find wasted spend in this search terms report."

```markdown
| Waste theme | Terms | Spend | Conv | Negative (match) |
| free / no-pay | 63 | ₹14,200 | 0 | free (phrase), "no sign up" (phrase) |
| jobs | 12 | ₹3,100 | 0 | jobs, salary (phrase) |
New exact-match winners: "ai pitch deck maker" (9 conv at ₹410), "investor deck generator" (4 at ₹520)
```

## What it won't do

- Google hides a share of search terms; savings are estimated on the terms you can see.
- It never adds a negative that also blocks a converting term; overlaps are flagged for a person.
