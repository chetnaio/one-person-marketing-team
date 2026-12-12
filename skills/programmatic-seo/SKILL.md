---
name: programmatic-seo
description: Plans programmatic SEO, generating hundreds to thousands of genuinely useful pages from data a company already owns (integrations, pairs, use cases, templates, languages, user-made content, free tools), using seven page patterns with public examples (Zapier, Clay, Composio, Gamma, Mintlify, HeyGen, HubSpot) to study. Scores the patterns, designs the 1 to 3 that fit (URL pattern, template, unique data per page, internal links), and sets a rollout with kill rules and AI-citation checks. Use when someone says programmatic SEO, pages at scale, template pages, "[X] for [Y]" pages, integration pages, or "how did Zapier get so much traffic".
when_to_use: programmatic seo, pseo, pages at scale, template pages, integration pages, use case pages, comparison pages at scale, alternatives pages, landing pages for every
argument-hint: "[product] [the data it owns]"
version: 0.3.0
---

# Programmatic SEO

Load `../marketing-ground-rules/SKILL.md` and `references/plays.md` first.

## Rule zero

Each page must answer its query with data that changes per page. A page that is the template
with the name swapped is thin content and a liability. One play at 1,000 good pages beats
seven at 50.

## Process

1. **Inventory the data the company owns today**: integrations, customers, templates,
   use cases, user-generated content, languages, catalog, a free tool it could ship.
2. **Find the frame** in search: the pattern with a slot ("[app] to [app]", "AI [deliverable] for [role]",
   "[competitor] alternative"). Need at least 2 observed substitutions with demand.
3. **Score the 7 patterns** (references/plays.md) 0 to 3 on: have the data · demand exists ·
   answers a question · path to signup. Skip any with 0 on "answers a question". Pick the top 1 to 3.
4. **Design card per play**:

```
Play:
Entity list: [what each page is about · count · where the list lives]
URL pattern: /[type]/[slug]
Title formula: mirror the exact words people search AND ask AI
Unique data per page: 3+ fields that change per page, not just the name
Template: entity-specific intro (80–150 words) · data block · how-to/use case · examples · related · CTA
Answer block: the question as an H2 + a 40–80 word direct answer
Internal links: hub → every spoke; spoke → hub + 3–5 siblings + 1 comparison
Schema: SoftwareApplication / Product / ItemList + BreadcrumbList (no HowTo)
Index rule: noindex until unique-data threshold met; noindex at 0 impressions after 90 days
Canonical rule: A+B and B+A are one page
```

5. **Rollout**

| Week | Do | Check |
|---|---|---|
| 1 | Entity list, template, 10 pages by hand | Each answers its query without the template showing |
| 2 | 50 pages, hub, sitemap | Search Console: indexed within 14 days |
| 3–4 | Batches of ~500/week | Impressions per page; kill rule |
| 5+ | Comparison pages, answer blocks with problem phrasing | AI-citation checks |

6. **AI-citation checks**: 20 to 40 buyer questions run monthly through `ai-answer-monitor`.
   If a page ranks but isn't cited: retitle to the question wording, add an answer block,
   confirm it's indexed in Bing, get one third-party mention.

## Output

Business data inventory · scored plays table · design cards · rollout plan · question list ·
risks (thin content, duplicate pairs, index bloat) with the kill rule for each.

## Example

_Illustrative: it shows the shape of the output, not a real result._

**Ask:** "Which programmatic play fits a product whose users publish decks and sites?"

```markdown
**Play:** public gallery pages from user-published work (one page per published deck, opt-in only).
**Why it fits:** you already have the data; each page answers "<topic> presentation example".
**Gate before scale:** 50 pages live, indexed rate 60%+ in Search Console after 4 weeks, else stop.
**Thin-page guard:** every page needs 150+ words of unique text and real content beyond the template.
```

## What it won't do

- Pages at scale only work when each page has something unique. Template-only pages get filtered out.
- It plans and drafts templates; it doesn't publish thousands of pages without a person signing off.
