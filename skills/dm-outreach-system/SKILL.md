---
name: dm-outreach-system
description: Designs a DM outreach system on Instagram, LinkedIn or X that books meetings: who to message, the 3-message opener, how replies turn into booked calls, how many accounts and messages a day stay inside platform limits, and the tracker that shows reply and booking rates by opener. Use when someone asks for DM outreach, Instagram DMs to brands or creators, LinkedIn DMs, a DM script, how to book demos from DMs, or why nobody replies to their DMs.
when_to_use: DM outreach, Instagram DMs, LinkedIn DMs, X DMs, DM script, DM setter, book demos from DMs, social selling, nobody replies to my DMs, creator outreach DMs
argument-hint: "[platform] [who you're messaging] [what you want them to do]"
version: 0.2.0
---

# DM outreach system

Load `../marketing-ground-rules/SKILL.md` first.

DMs work when they read like one person noticing another, and fail the moment they read like
a template. At Bulba this system ran across 30 Instagram accounts: about 10% of opens replied,
87% of replies booked a call, and 10 to 12 demos a day came from it (OBSERVED, my own numbers).
The shape below is what made that work.

## Phase 1: who gets a DM

DMs are expensive per message, so they go to tier A accounts from `signal-lead-list` or to
people already showing a sign: they post about the problem, run ads, or engaged with you.
Write the target in one line: "DTC brand founders on Instagram, posting UGC, under 50K followers".

## Phase 2: the three-message opener

Never pitch in message 1.

| Message | Job | Example shape |
|---|---|---|
| 1 | a real, specific observation and a question | "your unboxing reels outperform the studio ones by a mile. are those creators you found or customers?" |
| 2 (after any reply) | relate it to the pattern you solve | "that's the thing most brands can't scale, finding the next 20 like them" |
| 3 | offer, low friction | "we built a way to do that. want me to send 5 creators who'd fit you?" |

If message 1 gets no reply in 3 days, send one light follow-up, then stop.

## Phase 3: from reply to booked

- Answer within the hour during working hours. Speed matters more here than in email.
- Move to a calendar link only after they say yes to the offer, and send the link with a
  suggested time ("does Thursday 4pm work? here's the link if not").
- Log every conversation stage: `sent`, `replied`, `offer_sent`, `booked`, `showed`.

## Phase 4: capacity and safety

- Run a warm, real account per sender: profile photo, bio, posts, some history. New empty
  accounts get limited fast.
- Ramp slowly: start around 20 new DMs a day per account and grow only while nothing gets
  restricted. Platforms change limits without notice, so treat any warning as a stop for 48 hours.
- One person per account. Never automate sending with tools that break the platform's terms;
  the skill drafts, a person sends.

## Phase 5: read it weekly

Track by opener: reply rate (replies ÷ sent), offer rate, book rate (booked ÷ replied) and
show rate. Kill an opener after 100 sends under 4% replies. Promote the best opener's pattern,
not its exact words, or it turns into a template again.

## Output

`./campaigns/outbound/dm-system-<platform>.md`: target, 3 opener variants with message 1 to 3,
follow-up, capacity plan per account, the tracker columns and this week's read.

End with one line: the read (which opener earns replies) and one move.

## Example

_Illustrative: it shows the shape of the output, not a real result._

**Ask:** "Instagram DM system to book demos with D2C brands."

```markdown
Who: D2C brands posting 3+ reels a week with under 50k followers (run ads, no in-house editor).
Opener 1: a specific compliment on one reel + one question about their editing. No pitch.
Capacity: 25 new DMs a day per account, warm account only.
Tracker: opener · sent · replied · booked; read weekly, kill an opener under 8% reply after 100 sends.
```

## What it won't do

- Platform limits change; it stays well under them and never automates sending against the rules.
- It writes and tracks; a person sends.
