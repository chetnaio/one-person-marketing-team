# The noise filter

Crawler tools still flag all of these. None of them moves rankings or citations on its own, so
they stay out of the score and out of the fix list. Mention one under "Left out on purpose" only if
the user asks, or if it heads off an argument with an agency report.

**Old rules Google no longer uses**
- Meta keywords, sitemap `priority` and `changefreq`, `rel=next/prev`. (Trim stuffed meta keywords if you like.)
- `crawl-delay` for Google. Bing does respect it, so check it isn't set absurdly high.
- The Mobile-Friendly Test and the URL Parameters tool are both gone. FID was replaced by INP.
- AMP isn't required for anything.

**Rich results that were retired**
- Missing FAQ, HowTo or sitelinks search box markup. Don't recommend adding them; existing markup does no harm.

**Made-up thresholds**
- Word counts, text-to-HTML ratios, keyword density, "LSI keywords". Judge thin pages against the
  site's own pages and flag only genuine stuffing.
- Title over 60 characters, description too short or long. That only changes truncation.
- Several H1s, an H1 equal to the title, skipped heading levels. Fine for search; at most an accessibility note.
- Readability scores, typos and bounce rate. Useful for UX, not ranking.

**Vendor metrics**
- Domain Authority, DR and similar scores are third-party estimates.
- Lighthouse scores are lab numbers. Field Core Web Vitals are what count.
- "Toxic backlinks". Disavow only after a manual action or for a link scheme the owner built.

**Hygiene, not ranking**
- HTML validation errors, unless they break the `<head>` or structured data.
- Security headers and HTTP/2. HTTPS itself does matter.
- No self-canonical, no `x-default`. Nice to have, P4 at most.
- Every 404 in Search Console. Fix only the ones with links or visits.
- Missing `nofollow` on editorial links. Only paid, sponsored and user-generated links need a qualifier.
- Underscores or stop words in URLs. Changing URLs that already rank costs more than it gains.

**AI myths**
- "Missing AI schema", "content isn't chunked for AI", no llms.txt. Google's own AI guidance says
  none of these is needed. llms.txt can help a developer-docs site that coding agents read; report it, never score it.
- "Blocking GPTBot hides you from ChatGPT search." It doesn't; ChatGPT search uses OAI-SearchBot.
- "Blocking Google-Extended hides you from AI Overviews." It doesn't; that's the Gemini app.
- "AI-written content detected." Quality is judged, not the method. Report scaled low-value patterns instead.
- Bumping "last updated" dates without real changes, or buying listicle mentions for AI. Neither
  helps, and both can break spam policies.
