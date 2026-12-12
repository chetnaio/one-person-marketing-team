---
name: tracking-plan
description: Writes the tracking plan a GTM team can trust: one UTM convention with allowed values, the 8 to 15 events that matter from first visit to paid (names, properties, where each fires, which tool owns it), how they map to GA4, ad pixels and the CRM, and a lint check for links that break the convention. Use when someone asks for a tracking plan, UTM rules, event naming, GA4 or GTM setup, pixel and CAPI events, "our attribution is a mess", or before launching paid channels.
when_to_use: tracking plan, UTM convention, UTM builder, event naming, analytics setup, GA4 events, GTM container, Google Tag Manager, Meta pixel events, CAPI, Segment tracking plan, PostHog events, attribution is a mess
argument-hint: "[site or app] [channels in use] [tools: GA4, GTM, pixel, CRM, product analytics]"
version: 0.2.0
---

# Tracking plan

Load `../marketing-ground-rules/SKILL.md` first.

Most "attribution problems" are naming problems from three months earlier. This skill fixes the
names before the data exists.

## Phase 1: list the decisions

Ask which 5 questions the team must answer every week ("which channel brings paid users",
"which ad creative brings trials that convert"). Every event and parameter below must serve at
least one of them. Anything that serves none is cut.

## Phase 2: one UTM convention

| Parameter | Rule | Allowed values (example) |
|---|---|---|
| `utm_source` | the platform, lowercase | `google`, `meta`, `linkedin`, `x`, `newsletter`, `partner-<name>` |
| `utm_medium` | the type of traffic | `cpc`, `paid-social`, `email`, `social`, `referral`, `outbound` |
| `utm_campaign` | `<yyyy-mm>_<goal>_<theme>` | `2026-12_trial_gamma-alts` |
| `utm_content` | the ad or cell name | `hook-speed_ugc_v2` |
| `utm_term` | keyword, paid search only | auto from the platform |

Rules: lowercase, hyphens inside a value, underscores between parts, no spaces, no personal
data. Save the allowed values to `./campaigns/tracking/utm-values.csv` and lint every link with
`python3 ../../scripts/utm_lint.py links.csv --values ./campaigns/tracking/utm-values.csv`.

## Phase 3: the event list

Keep it short. A typical SaaS funnel needs about a dozen:

| Event | Fires when | Key properties | Source of truth |
|---|---|---|---|
| `page_viewed` | any page | `path`, utm fields, `referrer` | analytics |
| `signup_started` | form opened | `method` | analytics |
| `signed_up` | account created | `method`, `plan`, first-touch utms | backend |
| `activated` | first real value moment (define it) | `days_since_signup` | backend |
| `trial_started` / `subscribed` | billing event | `plan`, `value`, `currency` | billing |
| `demo_booked` | calendar confirms | `source`, `owner` | calendar or CRM |

Naming: `object_verb` in past tense, snake_case. Properties are snake_case too, and the same
property means the same thing everywhere.

**Money events fire from the server** (backend or billing webhooks), not the browser, and send
an `event_id` so the ad platforms de-duplicate browser and server copies (Meta CAPI, Google
enhanced conversions).

## Phase 4: map each event to each tool

One table: event → GA4 event name and whether it's a key event → Meta standard event → Google
Ads conversion action (primary or secondary) → CRM field. Only one conversion per platform is
primary for bidding; the rest are secondary.

## Phase 5: first-touch capture

Store the first-touch utms and the landing page on the user record at signup, so the CRM can
answer "where did paid customers come from" without the analytics tool.

## Phase 6: prove it fires

For each event: trigger it, see it in the debug view of each tool, and write the date checked.
An event nobody has seen fire is marked `unverified`.

## Output

`./campaigns/tracking/tracking-plan.md` (decisions, UTM rules, events, tool map, verification
log) and `./campaigns/tracking/utm-values.csv`.

End with one line: the read (how many events are verified end to end) and one move.

## Example

_Illustrative: it shows the shape of the output, not a real result._

**Ask:** "Tracking plan before we launch paid."

```markdown
UTM rule: utm_source ∈ {google, meta, linkedin, newsletter} · utm_medium ∈ {cpc, paid_social, email} · lowercase, no spaces
| Event | Fires when | Owner | GA4 | Meta | CRM |
| sign_up | account created (server) | backend | sign_up | CompleteRegistration (pixel + CAPI, shared event_id) | lead |
| first_deck | first deck saved | app | first_deck | custom | activation |
utm_lint.py on 312 live links: 41 break the rule (list attached).
```

## What it won't do

- It writes the plan and checks links; an engineer implements the events.
- "Prove it fires" needs a test session in each tool, not just a read of the code.
