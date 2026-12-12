---
name: gtm-stack-audit
description: Maps a company's go-to-market stack end to end (forms, enrichment, CRM, routing, sequencer, analytics, ads, billing), traces one lead through it, and finds where leads leak, wait or get counted twice: slow speed to lead, unrouted forms, duplicate records, broken syncs, tools nobody uses. Ends with an owner per handoff and the three fixes worth most. Use when someone asks for a GTM stack audit, RevOps audit, why leads go cold, lead routing, speed to lead, CRM hygiene, or which tools to cut.
when_to_use: GTM stack audit, RevOps audit, tech stack review, lead routing, speed to lead, leads going cold, CRM hygiene, duplicate leads, HubSpot audit, Salesforce audit, which tools to cut, too many tools, GTM engineering
argument-hint: "[company] [list of tools or admin access]"
version: 0.2.0
---

# GTM stack audit

Load `../marketing-ground-rules/SKILL.md` first.

A stack is only as fast as its slowest handoff. Draw it, then walk a real lead through it.

## Phase 1: draw the map

List every tool that touches a lead or a dollar, with: what it does, who owns it, monthly cost,
what it sends where and how (native sync, Zapier/Make, webhook, CSV by hand). Draw it as boxes
and arrows in the output. A tool with no owner is a finding.

## Phase 2: trace one lead

Submit a real test lead through each entry point (demo form, signup, chat, a cold reply, an
event list import). For each, time-stamp:

| Step | Expected | Actual | Gap |
|---|---|---|---|
| form submitted | | 10:00 | |
| in CRM | under 1 min | | |
| enriched | under 5 min | | |
| owner assigned | under 5 min | | |
| first human touch | under 1 hour in working hours | | |

The classic study of web leads (Oldroyd, McElheran and Elkington, HBR 2011) found firms that
answered within an hour were far more likely to qualify the lead than those that waited longer.
Treat "under an hour" as the bar and measure against it.

## Phase 3: leaks and double counts

Check, with counts:
- leads with no owner, or owned by someone who left
- duplicates (same email or domain twice) and how they got there
- forms that don't reach the CRM at all
- outbound replies not logged, so the account looks untouched
- lifecycle stages that skip (lead straight to customer) and break funnel reports
- fields with the same meaning in two places that disagree (source, plan, MRR)

## Phase 4: tools

For each tool: used weekly by whom, cost, and what would break if it went. Mark `keep`,
`merge into <tool>` or `cut`. Cutting a tool is only a recommendation; a person decides.

## Phase 5: owners and fixes

Give every handoff one named owner. Rank fixes by money at stake: leads lost per month × close
rate × deal value, labelled ESTIMATED, and pick the top three.

## Output

`./campaigns/gtm-stack/audit-<date>.md`: the map, the trace table per entry point, leaks with
counts, the tool verdicts, owners and the top three fixes.

End with one line: the read (the slowest handoff and how long it takes) and one move.

## Quick mode

"Quick look": trace one real test lead from the form to the first human touch and report the
time it took, every place it waited, and the one break. About 15 minutes with access.

## Example

_Illustrative: it shows the shape of the output, not a real result._

**Ask:** "Why do our demo requests go cold?"

```markdown
Traced test lead, submitted 10:02. Enrichment 10:03 · CRM 10:04 · routing rule failed (no region) ·
sat unassigned until 16:40. Speed to lead: 6 h 38 min.
Fix 1: default route when region is empty → round robin. Owner: RevOps. Check: next 20 leads touched in < 15 min.
```

## What it won't do

- Needs read access or screenshots of each tool's settings; it doesn't change live routing itself.
- One traced lead shows the path, not every edge case. Check a week of records for the rest.
