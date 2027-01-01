# Changelog

## 0.6.8 (2027-01-01)

- `meta-ads-campaign-build` keeps location fees outside media budgets and accounts for the lower Türkiye rate from 1 January.

## 0.6.7 (2026-12-23)

- Ground rules: disclose AI-made people in ads under New York's law and California's, which starts 1 January 2027.
- `google-ads-campaign-build` reviews dynamic callouts, since Google can show one as a headline.

## 0.6.6 (2026-12-22)

- Ground rules: check Pennsylvania’s AI-ad disclosure rule before shipping synthetic creative.

## 0.6.5 (2026-12-19)

- `technical-seo-check` compares Search Console data before and after a core update, not during the rollout.

## 0.6.4 (2026-12-18)

- `technical-seo-check` flags robots.txt rules that block ad review bots (OAI-AdsBot, AdsBot-Google).

## 0.6.3 (2026-12-18)

- `google-ads-audit` checks where AI Max or PMax rewrote ads or swapped landing pages, using the Search insights report.

## 0.6.2 (2026-12-17)

- `ai-answer-monitor` reads GA4's Generative AI pages report; `google-ads-audit` checks Demand Gen spend by channel.

## 0.6.1 (2026-12-16)

- `ai-answer-monitor` and `ai-visibility-audit` pull ChatGPT Business Hub mentions and clicks; `meta-ads-audit` checks Meta Automatic events before the 7 Jan 2027 switch.

## 0.6.0 (2026-12-15)

- New skill `local-seo-grid` (Google Maps rank grid, competitor gaps, 5 fixes) and `scripts/geo_grid.py`.

## 0.5.3 (2026-12-14)

- Renamed from growth-skills to one-person-marketing-team. Old links and install commands redirect.

## 0.5.2 (2026-12-14)

- GitHub account renamed to chetnaio: install commands and links point to github.com/chetnaio.

## 0.5.1 (2026-12-14)

- Search facts now cover Google's AI clicks and CTR in Search Console (1 Dec) and the new `generativeAi` API scope (9 Dec), the planned shared AI-training opt-out, and December's spam and core updates. `ai-answer-monitor` and `ai-visibility-audit` pull Google's first-party AI numbers next to the panel.

## 0.5.0 (2026-12-14)

- Every skill now ends with a worked **Example** (what you ask, what comes back) and a **What it won't do** list, so you know the output and the edges before you install.
- **Quick mode** for `ai-visibility-audit`, `google-ads-audit`, `gtm-stack-audit`, `landing-page-audit`, `meta-ads-audit`, `technical-seo-check`: a 2 to 15 minute snapshot when you just need to know if something is broken.
- New `scripts/claim_check.py`: opens every linked source in a draft and labels each claim VERIFIED, PARTIAL, UNVERIFIED or NOT CHECKED, and lists numbers with no source. Wired into `marketing-ground-rules`.

## 0.4.0 (2026-12-12)

New pack: **pipeline-on-autopilot**, 8 skills and 3 scripts from the signal-based outbound, DM and tracking systems I built as a solo growth hire.

- `icp-signal-map`: ICP as pass/fail gates plus a ladder of dated public buying signals, points weighted by closed-won deals.
- `signal-lead-list`: accounts pulled from signals first, then gates, de-dupe, a verified-email waterfall, scores and tiers.
- `cold-email-sequence`: a 4-touch signal-led sequence and the sending plan (domains, inboxes, ramp, authentication, stop rules).
- `dm-outreach-system`: Instagram, LinkedIn or X DMs: 3-message opener, reply to booked, capacity and a weekly read.
- `community-demand-mining`: Reddit and forum demand themes with verbatim quotes, threads that rank or get cited, replies a person posts.
- `tracking-plan`: one UTM convention, a short event list, server-side money events, a tool map and a verification log.
- `attribution-reconcile`: platforms vs analytics vs billing, the causes of the gap, blended CAC and a per-channel range.
- `gtm-stack-audit`: a traced test lead with timed handoffs, leaks, tool verdicts, owners and the top three fixes.
- Scripts: `signal_score.py`, `inbox_math.py`, `utm_lint.py`.

## 0.3.1 (2026-12-12)

- `technical-seo-check` 0.3.0: rebuilt from scratch: money path first, five gates with a 100-point gate score, a per-engine AI access grid, P1 to P4 fix tiers, a noise filter.

## 0.3.0 (2026-12-12)

- `technical-seo-check` 0.2.0: now a full SEO + AI-readiness audit. Checks in the order engines work, evidence for every finding, bot-wall guard, per-bot edge probes, raw vs rendered, two separate scores with caps, fixes ranked by impact × reach ÷ effort, J-numbered jobs with owners and "done when", a fix prompt for coding agents, and a never-report list.
- `ai-visibility-audit` 0.2.0: Phase 0 per-engine readiness matrix, kept apart from measured visibility; 3+ runs for top questions.
- `aeo-page-optimizer` 0.2.0: hidden-content and snippet-control checks, answer in the first ~150 words, no chunking, honest dates.
- `marketing-ground-rules` 0.1.1: no-evidence-no-finding rule; `search-facts.md` refreshed (Search generative AI control, Google's AI guide, Cloudflare defaults, Anthropic's three bots).
- `scripts/crawl_check.py`: host variants, 14 bots with roles, `--probe` edge test vs a browser control, snippet controls, JS-shell and bot-wall detection, TTFB and HTML size.

## 0.2.0 (2026-11-21)

First release of One-Person Marketing Team: 24 skills, 7 scripts.
