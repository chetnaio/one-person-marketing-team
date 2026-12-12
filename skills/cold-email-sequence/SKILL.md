---
name: cold-email-sequence
description: Writes a short signal-led cold email sequence (3 to 4 touches) that a person would actually reply to, and the sending plan behind it: domains, inboxes, daily volume per inbox, authentication, unsubscribe and the stop rules that protect deliverability. Use when someone asks for cold emails, an outbound sequence, follow-ups, how many inboxes they need, why their emails land in spam, or how to send 1,000 emails a day safely.
when_to_use: cold email, outbound sequence, email sequence, follow up emails, cold outreach copy, how many inboxes, sending domains, deliverability, emails going to spam, warm up, reply rate is low
argument-hint: "[leads file or ICP] [offer] [emails per day you want]"
version: 0.2.0
---

# Cold email sequence

Load `../marketing-ground-rules/SKILL.md` first. Read `./brand/voice.md`, `./brand/proof.md`
and the leads file from `signal-lead-list` if they exist.

## Phase 1: the sending plan comes before the copy

Great copy in the spam folder has a 0% reply rate. Settle the plan first.

1. Ask the target: emails per day and the start date.
2. Run `python3 ../../scripts/inbox_math.py --per-day <n>` for domains, inboxes and the ramp.
   House rule: 30 new cold emails per inbox per day at most, 3 inboxes per domain, and a
   2 to 3 week warm-up before full volume. These are working limits, not platform rules.
3. Never send cold email from the main company domain. Use look-alike domains that redirect
   to the real site.
4. Check every sending domain: SPF, DKIM and DMARC pass, a one-click unsubscribe header,
   and plain-text-friendly HTML. Google and Yahoo require these for bulk senders and want
   spam complaints under 0.3%; aim for under 0.1%. See `references/deliverability.md`.

## Phase 2: one signal, one reason, one ask

Every email follows the same spine, under 90 words:

1. **The signal**, said plainly: "Saw you're hiring a second growth marketer."
2. **What that usually means**, from the pattern in your wins: "Usually that's when ad
   creative becomes the bottleneck."
3. **One line of proof** from `./brand/proof.md`, with a number and a name if allowed.
4. **A small ask**: a yes/no question or an offer to send something. Never "15 minutes this week?"
   in touch 1.

Rules:
- No first line about their "recent post" unless it is real and specific.
- One link at most, none in touch 1. No images, no tracking pixels for cold.
- Subject lines: 2 to 4 words, lowercase reads human ("creative bottleneck?").
- Write at a reading age a tired founder can skim on a phone.

## Phase 3: the sequence

| Touch | Day | Job |
|---|---|---|
| 1 | 0 | signal, pattern, proof, small ask |
| 2 | 3 | a new angle or a useful thing (a teardown, a number), same thread |
| 3 | 7 | case story in 3 lines |
| 4 | 14 | breakup: "should I close the loop?" |

Write 2 variants of touch 1 only, differing in one thing (the pattern line or the ask), so the
test reads cleanly. Name them `T1-A` and `T1-B`.

## Phase 4: stop rules

Pause a domain when, over its last 200 sends, bounce rate passes 3% or any spam complaint
lands. Pause the sequence when a variant has 300 sends and under 1% replies. Every reply,
including "not interested", gets a human answer within a working day.

## Output

`./campaigns/outbound/sequence-<name>.md` with the sending plan, the four touches (and T1-B),
the merge fields used, and the stop rules. Merge fields must exist in the leads CSV.

End with one line: the read (expected replies a week at the planned volume, labelled ESTIMATED)
and one move (warm the inboxes today, or send tier A by hand first).

## Example

_Illustrative: it shows the shape of the output, not a real result._

**Ask:** "Cold email sequence for agencies hiring a second paid-social buyer."

```markdown
Sending plan: 3 domains × 2 inboxes, 30 sends per inbox a day = 180/day after a 3-week warm-up. SPF, DKIM, DMARC set.
Touch 1 (day 0): "Saw you're hiring a second Meta buyer (posted 4 Dec). Most agencies at that stage
are drowning in creative requests. Worth a 10-minute look at how 3 agencies doubled output without the hire?"
Stop rules: bounce > 2% or spam complaints > 0.1% on any inbox → pause that inbox.
```

## What it won't do

- It drafts and plans; it never sends.
- Volumes and warm-up are guides; the sender's own reputation data wins.
- Follows the sender's local law (unsubscribe, sender identity, EU/UK rules).
