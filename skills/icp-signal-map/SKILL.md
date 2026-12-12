---
name: icp-signal-map
description: Turns "who should we sell to" into a written ICP with firmographic gates and a ranked list of public buying signals (hiring, ad spend, funding, tech changes, launches, leadership moves), each with where to read it, how fresh it must be and how many points it earns. Use when someone asks who to target, wants an ICP, asks what signals to track, wants signal-based outbound, or says our outbound list is too broad.
when_to_use: ICP, ideal customer profile, who to target, buying signals, intent signals, signal-based outbound, trigger events, account scoring, our list is too broad, which companies are ready to buy
argument-hint: "[product] [3-10 best customers or a CRM export]"
version: 0.2.0
---

# ICP and signal map

Load `../marketing-ground-rules/SKILL.md` first. Read `./brand/buyer.md` and `./brand/proof.md` if they exist.

A list of companies that fit is a phone book. A list of companies that fit **and just did
something** is a pipeline. This skill writes both halves down so the rest of the GTM
engineering pack can build lists, score them and write to them.

## Phase 1: start from the customers who paid

1. Ask for the 10 best customers (or a CRM export of closed-won). Best means fast to close,
   kept paying, low support load. If they have fewer than 5, say the ICP is a hypothesis and
   mark every line `(hypothesis)`.
2. For each, record: industry, headcount band, region, business model, the tool they replaced,
   who signed, who used it, days from first touch to paid, and **what was happening at the
   company the month they bought**. That last column is where the signals come from.
3. Look for the pattern a salesperson would say out loud: "agencies with 10 to 50 people who
   just started running Meta ads for clients".

## Phase 2: gates, not preferences

Write the ICP as gates a row either passes or fails. Three to five gates, never more.

| Gate | Pass | Fail | Where to check |
|---|---|---|---|
| Size | 10 to 200 staff | under 10 | LinkedIn headcount |
| Motion | sells online, self-serve or demo | pure enterprise RFP | pricing page |
| ... | | | |

A company that fails one gate is out, however strong its signals look.

## Phase 3: the signal ladder

List every signal you can actually read for free or cheaply, then rank them. For each:

| Signal | Why it means "now" | Source | Fresh for | Points |
|---|---|---|---|---|
| Hiring the role your product helps (e.g. "growth marketer") | They admit the pain in public | job boards, careers page | 30 days | 30 |
| Started or scaled ads | They have budget and a channel to fix | Meta Ad Library, Google Ads Transparency Center | 14 days | 25 |
| New leader in the buying seat | New heads change tools in their first 90 days | LinkedIn job changes | 90 days | 20 |
| Raised money | Budget and a growth target | press, Crunchbase | 60 days | 15 |
| Visible tech change | Switching or adding a tool you plug into | BuiltWith, page source, changelog | 30 days | 10 |
| Talks about the problem | Posted, commented or asked about it | LinkedIn, X, Reddit, communities | 14 days | 10 |

Rules for the ladder:
- **Points come from closed-won, not taste.** Give the most points to the signal that was
  present in the most best-customer rows from Phase 1. Show that count beside each.
- **Every signal needs a source you can re-check.** "Seems to be growing" is not a signal.
- **Signals decay.** Past its fresh-for window a signal scores 0. Write the date you saw it.
- **Stacking beats strength.** Two medium signals in the same fortnight beat one strong old one.

## Phase 4: tiers and what each gets

| Tier | Rule | Gets |
|---|---|---|
| A | passes all gates and 50+ points | personal research, hand-written first line, a call or DM |
| B | passes all gates and 25 to 49 | signal-led email sequence |
| C | passes gates, under 25 | nurture, ads retargeting, wait for a signal |

`python3 ../../scripts/signal_score.py` scores a CSV against this map.

## Output

Write `./campaigns/outbound/icp-signal-map.md`:

```markdown
## ICP and signals · <product> · <date>

**ICP in one line:** <who, size, the moment they're in>
### Gates
### Signal ladder (points, source, fresh-for, seen in N of M best customers)
### Tiers
### Not our customer (and why)
```

End with one line: the read (which signal shows up most in your wins) and one move (the first
list to pull with `signal-lead-list`).

## Example

_Illustrative: it shows the shape of the output, not a real result._

**Ask:** "Who should we sell our AI video tool to?"

```markdown
Gates: D2C or agency · 10-200 people · runs paid social now · India, UK or US
| Signal | Points | Where | Fresh for | Seen in best customers |
| hiring a video editor | 30 | job boards | 30 days | 7 of 12 |
| 10+ active Meta ads | 25 | Ad Library | 14 days | 9 of 12 |
| raised in last 90 days | 15 | funding news | 90 days | 3 of 12 |
```

## What it won't do

- Built from the customers who paid; with fewer than about 10, the ladder is a hypothesis.
- Signals rot fast. Every one has a fresh-for date, and stale ones score 0.
