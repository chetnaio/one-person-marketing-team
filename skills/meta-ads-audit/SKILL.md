---
name: meta-ads-audit
description: Audits a Meta Ads account (Facebook, Instagram, Advantage+) from an export, screenshots or a connected tool: measurement and Conversions API first, then creative diversity, fragmentation and learning phase, optimisation event, audiences, placements and signal, returned as the 3 to 5 fixes worth the most money this week. Use when someone says audit my Meta ads, Facebook ads not working, Instagram ads too expensive, or before taking over a Meta account.
when_to_use: meta ads audit, facebook ads audit, instagram ads audit, meta ads not working, advantage plus audit, facebook ads too expensive
argument-hint: "[export path or 'connected'] [target CPA or ROAS]"
version: 0.2.1
---

# Meta Ads account audit

Load `../marketing-ground-rules/SKILL.md` first.

The job: find the few things that are costing real money, prove each with a number from
the account, and hand back fixes a person can do in under an hour each. An audit that
lists 40 "best practices" is a failed audit.

## Phase 0. Get the data (ask once, all at once)

Ask in a single message for whatever is missing:

1. **The last 30 days plus the 30 before** (so every number has a "was").
2. **The goal**: target CPA or ROAS, and what a conversion actually is (a purchase, a signup, a call).
3. **The data**, best first: a connected ads tool or MCP → CSV exports → screenshots.

Exports that cover 90% of audits: Campaigns and ad sets (spend, results, cost per result, frequency, reach) · Ads (spend, CTR, CPM, cost per result, start date, delivery label) · Breakdowns by placement, age and device · Events Manager (event match quality, Conversions API on or off).

If the data never arrives, run the **checklist-only** version (Phase 3) and label it
`MODEL KNOWLEDGE`: what to look at, not what's wrong.

## Phase 1. Is the measurement real? (always first)

A broken signal makes every other finding wrong. Check, in this order:

- **What is a conversion?** Count the primary conversion actions. Page views, "engaged
  sessions" or add-to-cart counted as primary on a lead or sales account are the most
  common reason "CPA looks great but sales are flat".
- **Double counting.** Pixel plus Conversions API without deduplication (the same `event_id` on both).
- **Automatic events.** Is [Automatic events](https://www.facebook.com/business/help/555177831677798) on? Meta's AI
  then adds standard events from what the pixel already sends, and pixels that had "Track events automatically
  without code" are being moved over (notices say 7 Jan 2027). If clean Purchase and Lead events already go
  through pixel and CAPI, opt out or review every auto event so a second Purchase or Lead doesn't creep into
  optimisation.
- **Attribution setting.** Note the window (7-day click, 1-day view) before comparing with any other tool.
- **Platform vs backend.** Compare platform conversions to real orders or leads for the
  same 30 days. A gap above ~30% is a finding by itself.
- **72-hour rule.** Never judge the last 3 days; reporting backfills.

## Phase 2. Find the money (run all, report only what is material)

"Material" = at least 5% of spend, or one fix worth more than an hour of someone's time.

### Checks

1. **Creative is the targeting.** Count genuinely different concepts per ad set. Four
   recolours of one idea count as one. Fewer than 3 real concepts in a scaling ad set is
   a finding. Run `creative-fatigue-check` on anything with frequency above ~3.
2. **Fragmentation.** Several ad sets with the same goal, each under ~50 results a week,
   stuck in "Learning limited". Recommend one consolidated ad set.
3. **Optimisation event.** Optimising for a cheap proxy (link clicks, landing page
   views) on a sales or lead goal gets cheap proxy people.
4. **Audience overlap and exclusions.** Existing customers and employees excluded;
   retargeting windows not overlapping prospecting.
5. **Placement and breakdown outliers.** One placement or age band with ≥ 20% of spend
   at ≥ 2× the account's cost per result.
6. **Signal.** CAPI on, event match quality "Good" or better, domain verified.

### Landing page and budget

- **Landing page match.** The winning ad's hook should be, almost word for word, the
  page's headline. Open the page on a phone. Check load time, the first screen, and
  whether the offer in the ad is visible without scrolling.
- **Honest budget math.** Minimum test budget = number of ads or cells × 2 × target CPA.
  If the account can't afford that, the finding is "test fewer things", not "test more".
  Run `python3 ../../scripts/budget_math.py --cpa <target> --cells <n> --daily <budget>`.

## Phase 3. Write it up

Write `./campaigns/audits/meta-ads-audit-<YYYY-MM-DD>.md`:

```markdown
## Meta Ads audit: <account> · <date range>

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

"Quick look": check pixel and Conversions API event match quality and dedup, how many ad sets are
stuck in learning, and frequency on the top 5 ads by spend. Return the one fix and its number.

## Example

_Illustrative: it shows the shape of the output, not a real result._

**Ask:** "Audit my Meta account from this export."

```markdown
**The read:** spend is split across 14 ad sets at ₹700/day each; 11 never left learning.
Consolidate to 2 broad ad sets and the same budget can exit learning in about a week.
Also: Purchase is sent by pixel and CAPI without a shared event_id, so purchases are double counted (ROAS overstated).
```

## What it won't do

- Reads exports or account access; changes wait for a yes.
- Meta's reported conversions are modelled; reconcile with the CRM before big budget calls (attribution-reconcile).

## When the user edits your work

If they drop a fix or change a number, ask nothing: update the file, and if the edit
reveals a rule (for example "we never pause brand campaigns"), add it to
`./brand/ads-rules.md` so the next audit respects it.

## What's next

- A spike in cost → `cpa-spike-diagnosis`
- Tired ads → `creative-fatigue-check`
- New creative to test → `ad-testing-matrix`
- Competitors' ads → `competitor-ad-recon`
