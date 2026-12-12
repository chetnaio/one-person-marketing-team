---
name: signal-lead-list
description: Builds a scored, de-duplicated lead list from public buying signals (job posts, ad libraries, funding news, job changes, launches), finds the right person and a verified email at each company, and writes a CSV ready for a sequencer or CRM with the evidence for every score. Use when someone asks to build a lead list, find prospects, scrape companies hiring X, find companies running ads, enrich a list, or fill the pipeline.
when_to_use: build a lead list, find prospects, prospect list, companies hiring, companies running ads, enrich leads, find emails, waterfall enrichment, fill the pipeline, outbound list
argument-hint: "[icp-signal-map file or ICP in a sentence] [how many accounts]"
version: 0.1.0
---

# Signal lead list

Load `../marketing-ground-rules/SKILL.md` first. Read `./campaigns/outbound/icp-signal-map.md`;
if it is missing, run `icp-signal-map` first or write a three-line version with the user.

## Phase 1: pull accounts from signals, not databases

Start from where the signal lives, then check the gates. The reverse (pull 5,000 companies
from a database, then look for signals) wastes most of the credits.

| Signal | How to pull it |
|---|---|
| Hiring | job boards and careers pages, searched by the role title and its synonyms |
| Ads | Meta Ad Library by keyword and country; Google Ads Transparency Center by advertiser |
| Funding | funding announcements from the last 60 days |
| Job change | new titles in the buying seat in the last 90 days |
| Launch | Product Hunt, changelogs, press pages |

Record for every account: `domain`, `company`, the signal, its `signal_url` and `signal_seen`
date. No URL, no signal.

## Phase 2: gates and de-duplication

1. Normalise the domain (lowercase, no `www.`, no path) and de-dupe on it.
2. Drop current customers, open deals and anyone who asked not to be contacted. Ask for
   those lists before you start; never guess them.
3. Apply each ICP gate. Keep the failures in a separate tab with the reason, so nobody
   re-pulls them next month.

## Phase 3: find the person

- Pick the role from the ICP's "who signs" and "who feels the pain". At a company under 50
  people that is usually the founder or the head of the function.
- One primary and one backup per account. Never the whole team.
- **Waterfall the email**: try sources in order of cost and stop at the first verified hit.
  Mark the result `verified`, `catch-all` or `unknown`. Only `verified` goes into a cold
  sequence; `catch-all` gets a LinkedIn or DM touch instead.
- Respect the rules of where you are: personal emails, scraped phone numbers and EU or UK
  contacts without a legitimate-interest basis stay out.

## Phase 4: score and tier

Run `python3 ../../scripts/signal_score.py leads.csv --map ./campaigns/outbound/icp-signal-map.md`
or score by hand with the ladder. Signals past their fresh-for date score 0.

## Phase 5: one research line per Tier A row

For Tier A only, write `why_now`: one sentence a human can verify in 10 seconds, built on the
signal. "Hiring your second performance marketer, posted 4 Dec" beats "Loved your recent post!".

## Output

`./campaigns/outbound/leads-<date>.csv` with columns:

```
domain,company,tier,score,signals,signal_url,signal_seen,first_name,last_name,title,linkedin,email,email_status,why_now
```

and `./campaigns/outbound/leads-<date>.md` with counts at each step (pulled, passed gates,
found a person, verified email, tier A/B/C), the 10 strongest rows and what was dropped and why.

End with one line: the read (how many tier A accounts and the signal that produced most of them)
and one move (sequence tier B with `cold-email-sequence`, work tier A by hand today).
