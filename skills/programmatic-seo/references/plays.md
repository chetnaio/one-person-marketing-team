# Seven ways companies turn their own data into pages

checked: 2026-12-12 · good-for: 180 days · how to re-check: before you quote any company's page count or traffic, pull it yourself (their sitemap index for counts, an SEO tool for traffic) and date it.

These are the shapes that keep showing up when you look at which SaaS sites win "[thing] for [thing]" searches. Each comes with a well-known example so you can go and look at it. No traffic numbers here on purpose: they go stale in weeks, so measure the example on the day you use it.

## The patterns

**1. Directory of what you know.** You already hold a list of things buyers search by name: companies, people, products, roles. One page per item, filled from your own records. *Look at:* Clay's company pages.

**2. Pairs.** Your product connects A to B, so every real pair becomes a page that shows what the pair does and lets the visitor start it. Strongest of the seven when the pairs are real. *Look at:* Zapier's "[app] + [app]" integration pages.

**3. Stack fit.** The same item placed in each environment it runs in: "[tool] for [framework]", "[app] on [platform]". These rank for the tool name but buyers ask assistants about the problem, so put the problem in the title and the answer block or the pages stay invisible to AI. *Look at:* Composio's app-by-framework pages.

**4. Made by users.** What customers create in your product is public and indexable by default, with a clean title each, plus a small guide layer (translated if you serve several markets) that answers buyer questions. *Look at:* Gamma's public decks.

**5. Badge loop.** The product lives on the customer's own domain and carries a default "Made with X" link back. Every customer adds a referring domain without you writing a page. When it fits the product, this outweighs any content play. *Look at:* Mintlify-hosted docs.

**6. Every market.** One template per language, region or format pair: translation pairs, voices per language, tool pages per locale. *Look at:* HeyGen's language pages.

**7. Small free tools.** One tiny tool per job the buyer does next to your product: a grader, a generator, a checker, often with a "[tool] vs [you]" page beside it. Tools get cited by assistants more often than articles on the same topic. *Look at:* HubSpot's free tools.

## Quick fit check

| Pattern | You need | Fails when |
|---|---|---|
| Directory | A list you own that buyers search by name | The page is your record with nothing a visitor can use |
| Pairs | Real integrations | Pairs exist only on paper, or A+B and B+A are two pages |
| Stack fit | Items × environments that really differ | Every page says the same thing with a new name |
| Made by users | Public creations with decent quality | Most creations are empty or private |
| Badge loop | Output that sits on the customer's domain | Customers can't keep the link, or it feels like spam |
| Every market | Real localisation, not machine-swapped words | Pages differ only in the language name |
| Small free tools | An engineer for a week per tool | The tool is a form that emails a PDF |

## For Runable (first pass, to verify)
- **Made by users** (decks, sites and reports public by default with clean titles) and **Badge loop** ("Made with Runable" on published sites) look like the strongest fits.
- **Small free tools**: a deck outline generator or an ad hook generator, each with a "[tool] vs [competitor]" page.
- Run each through `seo-keyword-plan` for demand before building.
