# Gate score, AI access grid and fix tiers

The number is there to show progress between runs. The fix list is the product.

## Gate score (out of 100)

Each of the five gates is worth 20 points and gets one light:

| Light | Points | Meaning |
|---|---|---|
| 🟢 Green | 20 | Nothing above P4 in this gate |
| 🟡 Amber | 12 | P3 problems, or P2 problems on pages that don't make money |
| 🔴 Red | 4 | A P2 on money pages, or any P1 |
| ⚫ Off | 0 | A P1 that takes the whole site or a whole money template out |
| ⬜ Not run | n/a | No data to judge it. Drop it and scale the rest to 100 |

Gates: Reach · Render · Index · Page quality · Speed.

**Blocked label.** If Reach or Index is ⚫ Off, the report says **Blocked** next to the number,
whatever the total, and names the one fix that clears it. A site nobody can index isn't "60% healthy".

Say in the report that the lights are a judgement call from the evidence, not a measurement.

## AI access grid

One row per engine. Each cell is Open, Partial, Shut or Unknown.

| Engine | What decides access | robots.txt | Bot probe | Page / setting controls | Overall |
|---|---|---|---|---|---|
| Google AI Overviews and AI Mode | Googlebot, snippet controls, Search generative AI setting | | | | |
| Gemini app | Googlebot plus Google-Extended | | | | |
| ChatGPT search | OAI-SearchBot (index), ChatGPT-User (live fetch) | | | | |
| Claude | Claude-SearchBot (index), Claude-User (live fetch) | | | | |
| Perplexity | PerplexityBot, Perplexity-User | | | | |
| Copilot | bingbot, `noarchive` / `nocache` | | | | |
| Apple | Applebot | | | | |

Summarise it as "open to N of 7". Training-only bots (GPTBot, ClaudeBot, CCBot, Google-Extended for
training) go in a footnote as a policy, never as a gap. llms.txt is noted if present and never counts.

## Fix tiers

| Tier | Rule of thumb | Example |
|---|---|---|
| **P1** | Revenue or the whole site is affected right now | Sign-up button 404s · `noindex` on `/pricing` · `Disallow: /` · Googlebot gets 403 |
| **P2** | A money template, or a whole section, is weakened | Features only appear after JavaScript · canonicals point at staging |
| **P3** | Wasted crawl, mixed signals, lower click-through on a group of pages | Internal links through redirect chains · one title repeated across a template |
| **P4** | Polish | A handful of images without alt text |

Move a finding **up one tier** when it touches the homepage, a money page, a top-20 page by clicks,
or a large share of indexable pages. Move it **down one** when it touches only a few low-traffic
pages. Anything that could be deliberate (a `noindex` thank-you page, a blocked training bot) is
written as "confirm this was on purpose" and sits no higher than P3 unless it hits a money page.

**Order inside a tier**: more pages affected first, then the quicker fix first. When Search
Console is connected, use the affected pages' 28-day impressions instead of the page count. A fix
that only works after another one says so ("do after Fix 2").

**Effort words**: minutes (a setting or a line of config) · hours · days (developer work) · project
(a rebuild or a content programme).

**Owners**: **Dev** (server, headers, templates, rendering, redirects) · **Writer** (titles, copy,
links in posts, alt text) · **Growth** (listings, reviews, mentions) · **Owner** (settings in Search
Console, Bing, Cloudflare or the CMS).
