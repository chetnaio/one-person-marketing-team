#!/usr/bin/env python3
"""Mechanical technical-SEO and AI-readiness check. Standard library only.

python3 crawl_check.py https://example.com [https://example.com/pricing ...] [--probe]

--probe also fetches each URL as a browser (control) and as each search / AI bot user agent and
compares status and word count, to spot CDN/firewall blocks that robots.txt doesn't show.
A borrowed user agent tests the firewall rule, not the real bot (real bots are checked by IP):
confirm blocks in server/CDN logs or Search Console Crawl stats.
"""
import re, sys, time, urllib.parse, urllib.request, urllib.robotparser

BROWSER = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"
# name -> (user agent, role)
BOTS = {
    "Googlebot":        ("Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)", "search: Google + AI Overviews"),
    "bingbot":          ("Mozilla/5.0 (compatible; bingbot/2.0; +http://www.bing.com/bingbot.htm)", "search: Bing + Copilot"),
    "OAI-SearchBot":    ("Mozilla/5.0 (compatible; OAI-SearchBot/1.0; +https://openai.com/searchbot)", "search: ChatGPT search"),
    "ChatGPT-User":     ("Mozilla/5.0 (compatible; ChatGPT-User/1.0; +https://openai.com/bot)", "user fetch: ChatGPT"),
    "Claude-SearchBot": ("Mozilla/5.0 (compatible; Claude-SearchBot/1.0; +claude.com)", "search: Claude"),
    "Claude-User":      ("Mozilla/5.0 (compatible; Claude-User/1.0; +claude.com)", "user fetch: Claude"),
    "PerplexityBot":    ("Mozilla/5.0 (compatible; PerplexityBot/1.0; +https://perplexity.ai/perplexitybot)", "search: Perplexity"),
    "Perplexity-User":  ("Mozilla/5.0 (compatible; Perplexity-User/1.0; +https://perplexity.ai/perplexity-user)", "user fetch: Perplexity"),
    "Applebot":         ("Mozilla/5.0 (compatible; Applebot/0.1; +http://www.apple.com/go/applebot)", "search: Apple / Siri"),
    "GPTBot":           ("Mozilla/5.0 (compatible; GPTBot/1.2; +https://openai.com/gptbot)", "training: OpenAI (choice)"),
    "ClaudeBot":        ("Mozilla/5.0 (compatible; ClaudeBot/1.0; +claude.com)", "training: Anthropic (choice)"),
    "Google-Extended":  (None, "token: Gemini app grounding/training, not AIO"),
    "Applebot-Extended":(None, "token: Apple AI training (choice)"),
    "CCBot":            ("CCBot/2.0 (https://commoncrawl.org/faq/)", "training: Common Crawl (choice)"),
}
WALL = re.compile(r"(?i)just a moment|attention required|access denied|verify you are human|cf-chl|captcha|request blocked|pardon our interruption")

def get(url, ua=BROWSER, follow=True):
    req = urllib.request.Request(url, headers={"User-Agent": ua, "Accept": "text/html,*/*"})
    opener = urllib.request.build_opener() if follow else urllib.request.build_opener(NoRedirect)
    t0 = time.time()
    try:
        with opener.open(req, timeout=20) as r:
            body = r.read(2_500_000)
            return r.status, r.geturl(), {k.lower(): v for k, v in r.headers.items()}, body.decode("utf-8", "replace"), time.time() - t0, len(body)
    except urllib.error.HTTPError as e:
        body = e.read(200_000) if hasattr(e, "read") else b""
        return e.code, url, {k.lower(): v for k, v in (e.headers or {}).items()}, body.decode("utf-8", "replace"), time.time() - t0, len(body)
    except Exception as e:
        return None, url, {}, str(e), time.time() - t0, 0

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k): return None

def words(html):
    t = re.sub(r"(?is)<(script|style|noscript|template|svg)[^>]*>.*?</\1>", " ", html)
    return len(re.findall(r"\w+", re.sub(r"<[^>]+>", " ", t)))

def walled(st, h, html):
    return st in (403, 429, 503) or "cf-mitigated" in h or bool(WALL.search(html[:20000])) or (st == 200 and len(html) < 2000)

args = [a for a in sys.argv[1:] if not a.startswith("--")]
PROBE = "--probe" in sys.argv
if not args: sys.exit(__doc__)
site = args[0].rstrip("/"); urls = [site + "/"] + args[1:]
p = urllib.parse.urlparse(site); root = f"{p.scheme}://{p.netloc}"; host = p.netloc.removeprefix("www.")

print("== Host variants (each should 301 in one hop to one host)")
for v in [f"http://{host}/", f"http://www.{host}/", f"https://{host}/", f"https://www.{host}/"]:
    st, _, h, _, _, _ = get(v, follow=False)
    print(f"  {v:40} {st} {'-> ' + h.get('location', '') if st in (301, 302, 307, 308) else ''}")

st, _, _, robots, _, _ = get(root + "/robots.txt")
print(f"\n== robots.txt: {st}{'  <- 5xx: Google may treat the whole site as blocked' if st and st >= 500 else ''}")
rp = urllib.robotparser.RobotFileParser(); rp.parse(robots.splitlines() if st == 200 else [])
for b, (_, role) in BOTS.items():
    print(f"  {b:18} {'allowed' if rp.can_fetch(b, site + '/') else 'BLOCKED'}   {role}")
if re.search(r"(?im)^content-signal:", robots): print("  Content-Signal lines present (Cloudflare managed robots.txt?)")
sm = re.findall(r"(?im)^sitemap:\s*(\S+)", robots)
print(f"  sitemaps listed: {sm or 'none'}")
s2, _, _, smx, _, _ = get(sm[0] if sm else root + "/sitemap.xml")
print(f"  sitemap fetch: {s2}, ~{smx.count('<loc>')} <loc> entries, lastmod: {'yes' if '<lastmod>' in smx else 'none'}")
st, _, _, _, _, _ = get(root + "/llms.txt"); print(f"  llms.txt: {st} (info only, never scored)")

for u in urls:
    st, final, h, html, tt, size = get(u)
    print(f"\n== {u} -> {st} {final if final != u else ''}  TTFB+download {tt:.2f}s  {size//1024} KB")
    if walled(st, h, html):
        print("  BLOCKED (bot wall) or body under 2 KB: page checks skipped (not a content finding)"); continue
    if not html: continue
    t = re.search(r"(?is)<title[^>]*>(.*?)</title>", html); t = re.sub(r"\s+", " ", t.group(1)).strip() if t else None
    md = re.search(r'(?is)<meta[^>]+name=["\']description["\'][^>]*content=["\'](.*?)["\']', html)
    can = re.search(r'(?is)<link[^>]+rel=["\']canonical["\'][^>]*href=["\'](.*?)["\']', html)
    rob = re.findall(r'(?is)<meta[^>]+name=["\'](robots|googlebot|bingbot)["\'][^>]*content=["\'](.*?)["\']', html)
    h1 = re.findall(r"(?is)<h1[^>]*>(.*?)</h1>", html)
    w = words(html); ld = re.findall(r'(?is)"@type"\s*:\s*"([^"]+)"', html)
    print(f"  title ({len(t or '')}): {t}")
    print(f"  meta description: {'yes' if md else 'MISSING'}   canonical: {can.group(1) if can else 'none'}")
    print(f"  robots meta: {rob or 'none'}   x-robots-tag: {h.get('x-robots-tag', 'none')}")
    snip = " ".join(v for _, v in rob) + " " + h.get("x-robots-tag", "")
    for d in ["noindex", "nosnippet", "max-snippet:0", "noarchive", "nocache"]:
        if d in snip.lower(): print(f"  ! {d} set: limits search/AI use of this page, check it is intended")
    if "data-nosnippet" in html: print("  ! data-nosnippet present: make sure it doesn't wrap the main answer")
    print(f"  h1 count: {len(h1)}   words in raw HTML (no JS): {w}")
    shell = re.search(r'(?is)<div[^>]+id=["\'](root|app|__next|__nuxt)["\'][^>]*>\s*</div>', html)
    if shell or w < 200: print("  ! little text before JS: AI fetchers that don't run JS may see an empty page. Compare with a rendered copy.")
    if "__NEXT_DATA__" in html or "<template" in html: print("  note: content in __NEXT_DATA__ or <template> isn't visible text; check it renders in HTML")
    print(f"  schema types: {sorted(set(ld)) or 'none'}{'  <- HowTo/FAQ rich results are gone; harmless but no gain' if {'HowTo', 'FAQPage'} & set(ld) else ''}")
    if size > 2_000_000: print("  ! HTML over 2 MB: Googlebot stops reading at 2 MB")
    if PROBE:
        print("  -- bot probe (status, words vs browser) --")
        base = (st, w)
        for b, (ua, role) in BOTS.items():
            if not ua: continue
            time.sleep(1.2)
            s, _, hh, bh, _, _ = get(u, ua)
            bw = words(bh) if bh else 0
            if walled(s, hh, bh): verdict = "EDGE BLOCK / challenge" + (" (pay-per-crawl)" if s == 402 or "crawler-price" in hh else "")
            elif s == base[0] and base[1] and abs(bw - base[1]) / base[1] > 0.2: verdict = "open, but content differs >20% from browser"
            elif s == 200: verdict = "open"
            else: verdict = f"status {s}"
            print(f"    {b:18} {str(s):4} {bw:6} words  {verdict}")
        print("    (control was refused too? then the probe is inconclusive, not a block)")
