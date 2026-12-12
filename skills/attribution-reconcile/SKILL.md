---
name: attribution-reconcile
description: Reconciles what the ad platforms, analytics and the CRM or billing each claim for the same period, explains the gaps (double counting, view-through, windows, missing UTMs, dark social), adds a "how did you hear about us" read, and gives one blended number per channel the team can budget on. Use when the numbers don't match, Meta and Google both claim the same sales, someone asks which channel really works, wants CAC by channel, blended CAC, or asks if ads are actually driving revenue.
when_to_use: numbers don't match, attribution, which channel works, CAC by channel, blended CAC, MER, Meta and Google both claim, platform overreporting, self-reported attribution, how did you hear about us, is paid working, incrementality
argument-hint: "[period] [exports: ad platforms, GA4, CRM or billing]"
version: 0.2.0
---

# Attribution reconcile

Load `../marketing-ground-rules/SKILL.md` first.

Every tool tells the truth by its own rules. This skill puts the rules side by side and lands
on a number you can budget with.

## Phase 1: one period, one definition

Pick the period (at least 28 days, ending 7 days ago so conversions have landed) and the one
outcome that matters (paid customers or revenue). Pull:

- each ad platform's conversions and value, with its attribution setting written down
  (e.g. Meta 7-day click, 1-day view; Google data-driven)
- analytics conversions by source and medium
- the backend truth: paid customers and revenue from billing or the CRM

## Phase 2: the gap table

| Source | Says | Window and rule | Gap vs backend |
|---|---|---|---|
| Meta | 140 purchases | 7d click + 1d view | |
| Google Ads | 95 | data-driven, 30d click | |
| GA4 | 160 total | last non-direct click | |
| Billing | 180 paid | the truth | 0 |

Sum of platform claims above the backend total is double counting. Say the size plainly:
"Platforms claim 235, billing has 180: 31% more than exists."

## Phase 3: explain the gaps

Check in this order and put a number on each when you can:
1. View-through credit (turn it off in a comparison view and recount).
2. Window differences (30-day click vs 7-day click).
3. Untagged traffic: share of signups with no utms (should be under 15%; above that, fix
   `tracking-plan` first).
4. Direct and dark social: links shared in DMs, Slack and WhatsApp land as direct.
5. Self-reported: if signup asks "how did you hear about us", tally it. It catches podcasts,
   creators, word of mouth and AI answers that no pixel sees.

## Phase 4: one number per channel

Give the team a working view, labelled ESTIMATED:
- **Blended CAC** = total spend ÷ new paid customers (backend). This one can't be gamed.
- **Per channel**: backend customers with that first-touch utm, adjusted by the self-reported
  share where the two disagree. Show both, and the range.
- Where a channel's true effect can't be separated, propose a test: a geo or time holdout
  for 2 to 4 weeks, with the spend at stake.

## Output

`./campaigns/attribution/reconcile-<period>.md`: the gap table, causes with sizes, blended CAC,
the per-channel range and the one test to run.

End with one line: the read (which channel is most over-claimed) and one move.

## Example

_Illustrative: it shows the shape of the output, not a real result._

**Ask:** "Meta and Google both claim our November sales. What's real?"

```markdown
| Channel | Platform says | CRM first touch | "How did you hear" | Budget on |
| Meta | 212 | 96 | 31% of 180 answers | 110 |
| Google | 188 | 141 | 24% | 145 |
| Sum | 400 | 262 actual paid | | 262 |
Why the gap: Meta counts 1-day view; 74 sales claimed by both.
```

## What it won't do

- Blended numbers are a budgeting tool, not proof of incrementality. Only a holdout test proves that.
- Needs CRM or billing data; platform numbers alone can't be reconciled.
