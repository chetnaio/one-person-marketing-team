---
name: cpa-spike-diagnosis
description: Explains why cost per acquisition (or ROAS) suddenly got worse in Google or Meta Ads by splitting the change into its causes (clicks got pricier, fewer clicks convert, a tracking break, one ad set or term) and saying what share each one explains. Use when someone says CPA went up, ROAS dropped, costs spiked, leads got expensive, or "what happened last week".
when_to_use: cpa went up, cost per lead spiked, roas dropped, ads got expensive, why did performance drop, what changed in my account, conversions fell
argument-hint: "[platform] [before period] [after period]"
version: 0.2.0
---

# CPA spike diagnosis

Load `../marketing-ground-rules/SKILL.md` first.

## The maths that decides where to look

CPA = CPC ÷ CVR, and CPC = CPM ÷ (1000 × CTR). So a CPA change has exactly three
places to come from:

| Lever | Moved because | Usually means |
|---|---|---|
| **CPM up** | Auction got pricier | Season (Q4, Black Friday, Diwali), new competitor, narrower audience |
| **CTR down** | Ads stopped earning the click | Creative fatigue, frequency, a worse new ad |
| **CVR down** | Clicks stopped converting | Landing page change, offer ended, tracking broke, traffic mix shifted |

Compute all three for the before and after periods at account level, then for each
campaign or ad set. The share of the change each lever explains is its log-ratio share:

```
share(lever) = ln(after/before of lever) ÷ ln(after/before of CPA)
```

(CTR and CVR enter inverted.) This sums to 100%, which makes the answer clean:
"CPA rose $42 → $67. 70% of it is CVR, 20% CPM, 10% CTR." Run
`python3 ../../scripts/cpa_split.py` with the six numbers to get it.

## Order of checks (stop when the cause is found)

1. **Did tracking break?** Conversions dropped to near zero on one day, or one
   conversion action vanished, or the platform and backend disagree by much more than
   before. Check the tag, a site deploy that day, consent banner changes, and CAPI.
   If yes, stop: the "spike" isn't real. Fix the tag, don't touch the campaigns.
2. **Is it the last 3 days?** Then wait for backfill before acting.
3. **Mix shift.** Did spend move to a worse campaign, ad set, placement, device, region
   or match type? Compare each segment's share of spend before and after. A CPA rise
   with every segment flat is pure mix.
4. **One culprit.** Rank segments by contribution to the extra cost:
   `extra spend at the new CPA − what the same conversions would have cost at the old CPA`.
   Often one ad set or one broad-match theme explains most of it.
5. **Lever per culprit.** For that segment, which of CPM, CTR, CVR moved?
   - CTR down with frequency up → `creative-fatigue-check`.
   - CPM up everywhere at once → the auction; check the date against the calendar.
   - CVR down only on one landing page → the page; open it on a phone, check the last change.
   - New search terms after a match-type or broad change → search-term waste.
6. **Changes log.** Google change history / Meta activity history for the week before
   the spike. Edits that reset learning (budget jumps over ~20 to 30%, new ads in a
   small ad set, bid strategy change) are a common self-inflicted cause.

## Output

```markdown
## Why CPA moved: <account> · <before> vs <after>

**The answer:** CPA <before> → <after> (<+x%>). <Main cause> explains ~<n>%.
**Do now:** <one action>. **Check again on:** <date, ≥ 3 days later>.

| Cause | Share of the rise | Evidence |
|---|---|---|

**Not the cause:** <what was ruled out, one line each>
```

Say "explains ~70%", never "caused by" when it's a correlation. If the data is too thin
(under ~20 conversions in either period), say the change may be noise and give the
conversions count.

## Example

_Illustrative: it shows the shape of the output, not a real result._

**Ask:** "CPA went from ₹1,400 to ₹2,300 last week. Why?"

```markdown
CPA +64%. Split (shares add to 100%):
- CVR fell 4.1% → 2.9%: 71% of the rise. Started Tuesday, same day as the new checkout page.
- CPM up 12%: 22%. Seasonal, competitors bidding up.
- CTR flat: 7%.
**Move:** check the checkout page first (form error on mobile Safari?), not the ads.
```

## What it won't do

- Needs daily or weekly data for both periods; a single total can't be split.
- Shares explain the arithmetic; the cause (a page change, a tracking break) still needs checking.
