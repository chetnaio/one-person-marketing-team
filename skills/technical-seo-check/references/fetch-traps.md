# Fetching without fooling yourself

Half the wrong findings in SEO audits are really fetch problems. Check how you got the page before
you believe what it says.

## Use the right tool for the question
- **Headers and raw HTML**: `curl`. Nothing else shows you `X-Robots-Tag`, the real status and the untouched `<head>`.
- **What a visitor sees**: a headless browser at phone width.
- **Markdown "reader" fetchers** strip the head, the headers and JSON-LD. If that's all you have,
  those checks are Not run. Name the method you used in the report.

```bash
# status, time to first byte, size, and the headers saved beside the body
curl -s -A "$UA" -D head.txt -o body.html -w 'code=%{http_code} ttfb=%{time_starttransfer} bytes=%{size_download}\n' "$URL"
# where a URL ends up and in how many hops
curl -s -L -A "$UA" -o /dev/null -w 'final=%{url_effective} code=%{http_code} hops=%{num_redirects}\n' "$URL"
```

## The bot probe
Same machine, the homepage plus one URL per money template, a second or two between requests.
Send them as a normal desktop browser (the control), then as each search crawler (Googlebot,
bingbot, Applebot) and each AI agent (OpenAI's OAI-SearchBot and ChatGPT-User, Anthropic's
Claude-SearchBot and Claude-User, Perplexity's PerplexityBot and Perplexity-User). Add GPTBot and
ClaudeBot only to document the training policy.

How to read it:
- Same status and roughly the same content as the control: **Open**.
- 403 or 503 with a `cf-mitigated` header, a challenge page, or a Cloudflare 1010/1020 error for one
  agent only: **Shut at the edge** for that agent.
- Status 402 asking the crawler to pay: the site charges bots per request. A business decision, note it.
- The control is refused too (common from cloud servers): **Unknown**. Say so and don't guess.
- Bot and browser get noticeably different content with no challenge involved: flag possible
  cloaking for a person to look at.

A spoofed user agent tests the rule, not the real crawler, which firewalls often verify by IP.
Cloudflare changed its defaults on 15 Sep 2026 so new domains block Training and Agent crawlers on
ad-supported pages, which means a site can lose AI fetchers without anyone editing robots.txt. Look
at the managed robots.txt section and AI Crawl Control when the site is behind Cloudflare.

## Spot the stack quickly
`/wp-content/` WordPress · `cdn.shopify.com` Shopify · `data-wf-site` Webflow ·
`framerusercontent.com` Framer · `static.wixstatic.com` Wix · `/_next/` or `__NEXT_DATA__` Next.js ·
`/_nuxt/` Nuxt · an empty `<div id="root">` a client-rendered app · `x-vercel-id` Vercel ·
`x-nf-request-id` Netlify · `cf-ray` Cloudflare.

## Size and speed
Googlebot stops reading an HTML file at 2 MB, and many AI fetchers give up far sooner on slow
servers. Take time to first byte three times and report the median with the region you tested from.
