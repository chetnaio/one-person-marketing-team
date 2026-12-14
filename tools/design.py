"""SVG art for the README pages: an animated hero per pack, skill cards, section headers, a Runable card."""
import html
E = html.escape
FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"

def _wrap(text, n):
    out, line = [], ""
    for w in text.split():
        if len(line) + len(w) + 1 > n: out.append(line); line = w
        else: line = (line + " " + w).strip()
    if line: out.append(line)
    return out

def _shell(w, h, c1, c2, inner, extra_css=""):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="{FONT}">
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0B0B14"/><stop offset="1" stop-color="#121226"/></linearGradient>
<linearGradient id="ac" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>
<radialGradient id="glow1" cx="0.15" cy="0.1" r="0.6"><stop offset="0" stop-color="{c1}" stop-opacity="0.45"/><stop offset="1" stop-color="{c1}" stop-opacity="0"/></radialGradient>
<radialGradient id="glow2" cx="0.9" cy="0.95" r="0.6"><stop offset="0" stop-color="{c2}" stop-opacity="0.38"/><stop offset="1" stop-color="{c2}" stop-opacity="0"/></radialGradient>
<pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M32 0H0V32" fill="none" stroke="#fff" stroke-opacity="0.04"/></pattern>
<clipPath id="r"><rect width="{w}" height="{h}" rx="24"/></clipPath>
</defs>
<style>
.shine{{animation:shine 5s ease-in-out infinite}} @keyframes shine{{0%{{transform:translateX(-400px)}}60%,100%{{transform:translateX(1700px)}}}}
.pulse{{animation:pulse 2.4s ease-in-out infinite}} @keyframes pulse{{0%,100%{{opacity:.35}}50%{{opacity:1}}}}
.blink{{animation:blink 1s steps(1) infinite}} @keyframes blink{{50%{{opacity:0}}}}
.float{{animation:float 6s ease-in-out infinite}} @keyframes float{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-8px)}}}}
{extra_css}
</style>
<g clip-path="url(#r)">
<rect width="{w}" height="{h}" fill="url(#bg)"/><rect width="{w}" height="{h}" fill="url(#grid)"/>
<rect width="{w}" height="{h}" fill="url(#glow1)"/><rect width="{w}" height="{h}" fill="url(#glow2)"/>
{inner}
<rect class="shine" x="0" y="0" width="120" height="{h}" fill="#fff" fill-opacity="0.035" transform="skewX(-20)"/>
</g>
<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="24" fill="none" stroke="#fff" stroke-opacity="0.10"/>
</svg>'''

def _left(kicker, title, tag, stats, install):
    lines = _wrap(tag, 40)
    t = f'<text class="fade" x="64" y="92" font-size="15" font-weight="700" letter-spacing="3.5" fill="url(#ac)">{E(kicker)}</text>'
    t += f'<text class="fade d1" x="62" y="168" font-size="{min(66, int(66*18/len(title)))}" font-weight="800" fill="#fff" letter-spacing="-1.5">{E(title)}</text>'
    for i, l in enumerate(lines):
        t += f'<text class="fade d2" x="64" y="{218 + i*32}" font-size="23" fill="#C9C9DA">{E(l)}</text>'
    y = 218 + len(lines) * 32 + 40
    x = 64
    for i, (num, lab) in enumerate(stats):
        t += f'<g class="fade d{3+i}"><text x="{x}" y="{y+30}" font-size="38" font-weight="800" fill="url(#ac)">{E(num)}</text><text x="{x}" y="{y+56}" font-size="14" fill="#8D8DA6" letter-spacing="1">{E(lab.upper())}</text></g>'
        x += 150
    t += f'<g class="fade d6"><rect x="64" y="{y+84}" width="{20+len(install)*9.6+44:.0f}" height="44" rx="12" fill="#ffffff" fill-opacity="0.06" stroke="#fff" stroke-opacity="0.12"/><text x="84" y="{y+112}" font-family="{MONO}" font-size="15" fill="#E8E8F2"><tspan fill="#6B6B85">$</tspan> {E(install)}</text><rect class="blink" x="{84+len(install)*9.6+8:.0f}" y="{y+96}" width="9" height="20" fill="url(#ac)"/></g>'
    return t

def _window(x, y, w, h, title):
    return (f'<g transform="translate({x},{y})"><rect width="{w}" height="{h}" rx="16" fill="#16162A" stroke="#fff" stroke-opacity="0.12"/>'
            f'<rect width="{w}" height="40" rx="16" fill="#1D1D35"/><rect y="24" width="{w}" height="16" fill="#1D1D35"/>'
            f'<circle cx="22" cy="20" r="6" fill="#FF5F57"/><circle cx="42" cy="20" r="6" fill="#FEBC2E"/><circle cx="62" cy="20" r="6" fill="#28C840"/>'
            f'<text x="{w/2}" y="25" text-anchor="middle" font-size="13" fill="#8D8DA6">{E(title)}</text>')

# ---------- per-pack illustrations (right side, x 690..1216) ----------
def art_aeo(c1, c2):
    s = _window(700, 70, 516, 380, "AI answer · best AI presentation tool?")
    s += '<g class="fade d1"><rect x="24" y="64" width="300" height="34" rx="17" fill="#2A2A48"/><text x="42" y="86" font-size="14" fill="#DCDCEA">What is the best AI slide maker for founders?</text></g>'
    s += '<g class="fade d2"><circle cx="38" cy="132" r="13" fill="url(#ac)"/><text x="38" y="137" text-anchor="middle" font-size="13" font-weight="800" fill="#fff">AI</text>'
    for i, wd in enumerate([420, 380, 400]):
        s += f'<rect x="62" y="{120+i*20}" width="{wd}" height="9" rx="4.5" fill="#fff" fill-opacity="0.13"/>'
    s += '</g>'
    rows = [("1", "Your brand", "cited · 3 sources", True), ("2", "Competitor A", "mentioned", False), ("3", "Competitor B", "mentioned", False)]
    for i, (n, name, st, you) in enumerate(rows):
        y = 200 + i * 50
        fill = 'url(#ac)' if you else '#24243E'
        s += f'<g class="fade d{3+i}"><rect x="24" y="{y}" width="468" height="40" rx="10" fill="{fill}" fill-opacity="{1 if you else 1}"/>'
        s += f'<text x="44" y="{y+26}" font-size="15" font-weight="800" fill="#fff">{n}</text><text x="72" y="{y+26}" font-size="15" font-weight="{700 if you else 500}" fill="#fff">{E(name)}</text>'
        s += f'<text x="472" y="{y+26}" text-anchor="end" font-size="13" fill="{"#fff" if you else "#8D8DA6"}">{E(st)}</text></g>'
    s += '<g class="fade d6"><text x="24" y="360" font-size="12" fill="#8D8DA6">SOURCES</text>'
    for i, src in enumerate(["g2.com", "reddit.com", "yourbrand.com"]):
        s += f'<rect x="{90+i*120}" y="346" width="108" height="22" rx="11" fill="#fff" fill-opacity="0.07"/><text x="{144+i*120}" y="361" text-anchor="middle" font-size="12" fill="#C9C9DA">{src}</text>'
    s += '</g></g>'
    s += '<g class="float"><rect x="1080" y="40" width="150" height="40" rx="20" fill="#0B0B14" stroke="url(#ac)" stroke-width="2"/><text x="1155" y="66" text-anchor="middle" font-size="14" font-weight="700" fill="#fff">✦ Cited in 4 of 5</text></g>'
    return s

def art_seo(c1, c2):
    s = _window(700, 70, 516, 380, "google.com/search?q=gamma+alternatives")
    s += '<rect x="24" y="60" width="468" height="38" rx="19" fill="#24243E"/><text x="46" y="84" font-size="14" fill="#DCDCEA">gamma alternatives</text><circle class="pulse" cx="470" cy="79" r="6" fill="url(#ac)"/>'
    s += '<g class="fade d1"><rect x="24" y="114" width="468" height="58" rx="10" fill="#fff" fill-opacity="0.05" stroke="url(#ac)"/><text x="40" y="136" font-size="11" font-weight="700" fill="url(#ac)">✦ AI OVERVIEW · cites your page</text><rect x="40" y="148" width="380" height="8" rx="4" fill="#fff" fill-opacity="0.14"/></g>'
    res = [("#1", "yourbrand.com › gamma-alternatives", True), ("#2", "competitor.com › blog", False), ("#3", "g2.com › compare", False)]
    for i, (rk, url, you) in enumerate(res):
        y = 186 + i * 58
        s += f'<g class="fade d{2+i}"><text x="40" y="{y+18}" font-size="12" fill="{"#7EE2B8" if you else "#8D8DA6"}">{E(url)}</text>'
        s += f'<rect x="40" y="{y+28}" width="{300 if you else 260}" height="11" rx="5" fill="{"url(#ac)" if you else "#fff"}" fill-opacity="{1 if you else .16}"/>'
        s += f'<rect x="40" y="{y+44}" width="400" height="7" rx="3.5" fill="#fff" fill-opacity="0.09"/><text x="472" y="{y+38}" text-anchor="end" font-size="15" font-weight="800" fill="{"#fff" if you else "#55556E"}">{rk}</text></g>'
    s += '</g>'
    # rank climb chart
    s += '<g transform="translate(1040,30)"><g class="float"><rect width="190" height="74" rx="14" fill="#0B0B14" stroke="url(#ac)" stroke-width="2"/><text x="16" y="24" font-size="12" fill="#8D8DA6">POSITION</text><polyline points="16,62 50,56 84,48 118,36 152,26 172,20" fill="none" stroke="url(#ac)" stroke-width="3" stroke-linecap="round"/><text x="174" y="24" text-anchor="end" font-size="14" font-weight="800" fill="#fff">18 → 1</text></g></g>'
    return s

def art_google(c1, c2):
    s = _window(700, 70, 516, 380, "Google Ads · Search terms")
    s += '<text x="24" y="74" font-size="12" fill="#8D8DA6">SEARCH TERM</text><text x="330" y="74" font-size="12" fill="#8D8DA6">COST</text><text x="400" y="74" font-size="12" fill="#8D8DA6">CONV.</text>'
    rows = [("ai presentation maker", "₹18,400", "41", "keep"), ("free ppt templates", "₹9,200", "0", "neg"), ("gamma alternative", "₹6,100", "19", "keep"), ("ai jobs remote", "₹4,800", "0", "neg"), ("pitch deck generator", "₹3,900", "11", "add")]
    for i, (q, c, cv, a) in enumerate(rows):
        y = 88 + i * 46
        neg = a == "neg"
        s += f'<g class="fade d{1+i}"><rect x="16" y="{y}" width="484" height="38" rx="9" fill="{"#3A1622" if neg else "#1F1F38"}"/>'
        s += f'<text x="30" y="{y+24}" font-size="14" fill="{"#FF8FA3" if neg else "#E8E8F2"}" {"text-decoration=\"line-through\"" if neg else ""}>{E(q)}</text>'
        s += f'<text x="330" y="{y+24}" font-size="14" fill="#C9C9DA">{c}</text><text x="410" y="{y+24}" font-size="14" fill="#C9C9DA">{cv}</text>'
        lab = {"neg": "− negative", "keep": "✓ winner", "add": "+ exact"}[a]
        s += f'<rect x="440" y="{y+9}" width="52" height="20" rx="10" fill="{"#FF4D6D" if neg else "url(#ac)"}" fill-opacity="{.9}"/><text x="466" y="{y+23}" text-anchor="middle" font-size="9.5" font-weight="700" fill="#fff">{lab}</text></g>'
    s += '<g class="fade d6"><rect x="16" y="326" width="484" height="40" rx="10" fill="url(#ac)" fill-opacity="0.16" stroke="url(#ac)"/><text x="32" y="351" font-size="14" font-weight="700" fill="#fff">₹14,000 / month of waste found · 2 negative lists ready</text></g></g>'
    s += '<g transform="translate(1046,26)"><g class="float"><rect x="-30" width="214" height="70" rx="14" fill="#0B0B14" stroke="url(#ac)" stroke-width="2"/><text x="-14" y="26" font-size="12" fill="#8D8DA6">CPA</text><text x="-14" y="54" font-size="24" font-weight="800" fill="#fff">₹2,300</text><text x="94" y="54" font-size="17" font-weight="800" fill="#7EE2B8">→ ₹1,480</text></g></g>'
    return s

def art_meta(c1, c2):
    s = ""
    # three phones
    for i, (x, lab, fat, col) in enumerate([(720, "H1 · UGC", 22, "#7EE2B8"), (895, "H2 · Still", 48, "#FEBC2E"), (1070, "H3 · Demo", 81, "#FF5F7E")]):
        y = 58 + (18 if i == 1 else 0)
        s += f'<g class="fade d{1+i}" transform="translate({x},{y})"><rect width="156" height="318" rx="26" fill="#16162A" stroke="#fff" stroke-opacity="0.16" stroke-width="2"/>'
        s += f'<rect x="58" y="10" width="40" height="7" rx="3.5" fill="#fff" fill-opacity="0.15"/>'
        s += f'<rect x="10" y="28" width="136" height="180" rx="12" fill="url(#ac)" fill-opacity="{0.9 - i*0.2}"/>'
        s += f'<circle cx="78" cy="104" r="22" fill="#fff" fill-opacity="0.25"/><path d="M71 92 L90 104 L71 116 Z" fill="#fff"/>'
        s += f'<text x="14" y="232" font-size="13" font-weight="700" fill="#fff">{lab}</text>'
        s += f'<text x="14" y="256" font-size="11" fill="#8D8DA6">FATIGUE</text><rect x="14" y="264" width="128" height="8" rx="4" fill="#fff" fill-opacity="0.1"/><rect x="14" y="264" width="{128*fat/100}" height="8" rx="4" fill="{col}"/>'
        s += f'<text x="142" y="256" text-anchor="end" font-size="11" font-weight="700" fill="{col}">{fat}%</text>'
        s += f'<rect x="14" y="282" width="128" height="22" rx="11" fill="#fff" fill-opacity="0.08"/><text x="78" y="297" text-anchor="middle" font-size="10.5" fill="#C9C9DA">{"scale" if fat<30 else ("watch" if fat<60 else "refresh now")}</text></g>'
    s += '<g class="fade d5"><rect x="720" y="406" width="506" height="48" rx="12" fill="#ffffff" fill-opacity="0.05" stroke="#fff" stroke-opacity="0.12"/>'
    cells = ["H1", "H2", "H3", "H4"]
    for j, h in enumerate(cells):
        for k in range(3):
            s += f'<rect class="pulse" style="animation-delay:{(j*3+k)*0.15:.2f}s" x="{736+ (j*3+k)*30}" y="420" width="22" height="20" rx="5" fill="url(#ac)"/>'
    s += '<text x="1210" y="436" text-anchor="end" font-size="13" fill="#C9C9DA">12-cell test matrix</text></g>'
    return s

def art_cro(c1, c2):
    s = _window(700, 70, 516, 380, "A/B test · signup page")
    for i, (lab, rate, w) in enumerate([("A · control", "2.80%", 250), ("B · new headline", "3.22%", 330)]):
        y = 76 + i * 70
        s += f'<g class="fade d{1+i}"><text x="24" y="{y}" font-size="14" fill="#C9C9DA">{lab}</text><text x="492" y="{y}" text-anchor="end" font-size="18" font-weight="800" fill="#fff">{rate}</text>'
        s += f'<rect x="24" y="{y+12}" width="468" height="22" rx="11" fill="#fff" fill-opacity="0.07"/><rect x="24" y="{y+12}" width="{w}" height="22" rx="11" fill="{"url(#ac)" if i else "#4A4A68"}"/></g>'
    s += '<g class="fade d3"><text x="24" y="242" font-size="12" fill="#8D8DA6">SAMPLE NEEDED</text><text x="24" y="272" font-size="26" font-weight="800" fill="#fff">25,979 / variant</text>'
    s += '<text x="290" y="242" font-size="12" fill="#8D8DA6">AT 1,200 / DAY</text><text x="290" y="272" font-size="26" font-weight="800" fill="url(#ac)">43 days</text></g>'
    s += '<g class="fade d4"><rect x="24" y="300" width="468" height="54" rx="12" fill="url(#ac)" fill-opacity="0.15" stroke="url(#ac)"/><text x="42" y="324" font-size="13" font-weight="700" fill="#fff">Read: p = 0.053, not significant yet</text><text x="42" y="343" font-size="12" fill="#C9C9DA">Keep running · don\'t call it early</text></g></g>'
    s += '<g transform="translate(1060,28)"><g class="float"><rect width="170" height="64" rx="14" fill="#0B0B14" stroke="url(#ac)" stroke-width="2"/><text x="16" y="26" font-size="12" fill="#8D8DA6">POST SCORE</text><text x="16" y="52" font-size="22" font-weight="800" fill="#fff">62 → 88</text></g></g>'
    return s

def art_gtm(c1, c2):
    s = _window(700, 70, 516, 380, "signal pipeline · this week")
    rows = [("hiring: growth marketer", "+30", 4), ("started Meta ads", "+25", 2), ("new head of marketing", "+20", 1), ("raised seed round", "+15", 3)]
    for i, (lab, pts, d) in enumerate(rows):
        y = 66 + i * 46
        s += f'<g class="fade d{1+i}"><circle cx="34" cy="{y-5}" r="5" fill="url(#ac)" class="pulse" style="animation-delay:{i*0.4:.1f}s"/><text x="50" y="{y}" font-size="15" fill="#E8E8F2">{lab}</text>'
        s += f'<text x="400" y="{y}" font-size="12" fill="#8D8DA6">{d}d ago</text><text x="492" y="{y}" text-anchor="end" font-size="16" font-weight="800" fill="url(#ac)">{pts}</text></g>'
    funnel = [("pulled", "412", 468), ("pass gates", "188", 330), ("tier A", "31", 150)]
    for i, (lab, n, w) in enumerate(funnel):
        y = 254 + i * 38
        s += f'<g class="fade d{4+i}"><rect x="24" y="{y}" width="{w}" height="28" rx="8" fill="{"url(#ac)" if i == 2 else "#fff"}" fill-opacity="{1 if i == 2 else 0.08}"/><text x="38" y="{y+19}" font-size="13" font-weight="700" fill="#fff">{n} · {lab}</text></g>'
    s += '</g>'
    s += '<g transform="translate(1040,28)"><g class="float"><rect width="190" height="64" rx="14" fill="#0B0B14" stroke="url(#ac)" stroke-width="2"/><text x="16" y="26" font-size="12" fill="#8D8DA6">SPEED TO LEAD</text><text x="16" y="52" font-size="22" font-weight="800" fill="#fff">6h → 9 min</text></g></g>'
    return s

def art_growth(c1, c2, packs):
    s = ""
    for i, (name, n, a, b, icon) in enumerate(packs):
        col, row = i % 3, i // 3
        x, y = 700 + col * 176, 76 + row * 182
        s += f'<g class="fade d{1+i}"><defs><linearGradient id="p{i}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient></defs>'
        s += f'<rect x="{x}" y="{y}" width="160" height="164" rx="18" fill="#16162A" stroke="url(#p{i})" stroke-width="2"/>'
        s += f'<rect x="{x+16}" y="{y+16}" width="44" height="44" rx="12" fill="url(#p{i})"/><text x="{x+38}" y="{y+46}" text-anchor="middle" font-size="22">{icon}</text>'
        s += f'<text x="{x+16}" y="{y+96}" font-size="17" font-weight="800" fill="#fff">{E(name)}</text><text x="{x+16}" y="{y+120}" font-size="13" fill="#8D8DA6">{n} skills</text>'
        s += f'<rect x="{x+16}" y="{y+134}" width="128" height="6" rx="3" fill="url(#p{i})" class="pulse" style="animation-delay:{i*0.3:.1f}s"/></g>'
    return s

def hero(kind, kicker, title, tag, stats, c1, c2, packs=None, install=''):
    fn = {"get-cited-by-chatgpt": art_aeo, "outrank-anyone": art_seo, "google-ads-autopilot": art_google, "meta-ads-autopilot": art_meta, "fix-my-landing-page": art_cro, "pipeline-on-autopilot": art_gtm}
    art = art_growth(c1, c2, packs) if kind == "one-person-marketing-team" else fn[kind](c1, c2)
    return _shell(1280, 520, c1, c2, _left(kicker, title, tag, stats, install) + art)

def section(label, sub, c1, c2):
    inner = (f'<rect x="0" y="0" width="6" height="96" fill="url(#ac)"/>'
             f'<text class="fade" x="36" y="50" font-size="30" font-weight="800" fill="#fff">{E(label)}</text>'
             f'<text class="fade d1" x="36" y="78" font-size="16" fill="#9C9CB5">{E(sub)}</text>'
             f'<rect x="900" y="47" width="340" height="3" rx="1.5" fill="url(#ac)" opacity="0.6"/>')
    return _shell(1280, 96, c1, c2, inner)

def card(name, icon, text, c1, c2, idx, trig):
    lines = _wrap(text, 58)[:3]
    inner = f'<g class="fade"><rect x="24" y="24" width="56" height="56" rx="16" fill="url(#ac)"/><text x="52" y="62" text-anchor="middle" font-size="27">{icon}</text></g>'
    inner += f'<text x="580" y="50" text-anchor="end" font-family="{MONO}" font-size="13" fill="#6B6B85">{idx:02d}</text>'
    inner += f'<text x="98" y="48" font-size="21" font-weight="800" fill="#fff">{E(name)}</text>'
    inner += f'<text x="98" y="72" font-family="{MONO}" font-size="12.5" fill="url(#ac)">“{E(trig)}”</text>'
    for i, l in enumerate(lines):
        inner += f'<text x="26" y="{122 + i*25}" font-size="16" fill="#C9C9DA">{E(l)}</text>'
    inner += f'<rect x="26" y="196" width="80" height="4" rx="2" fill="url(#ac)"/>'
    return _shell(604, 220, c1, c2, inner)

def runable_card(models, c1, c2):
    inner = '<text class="fade" x="48" y="70" font-size="14" font-weight="700" letter-spacing="3" fill="url(#ac)">BEST ON RUNABLE</text>'
    inner += '<text class="fade d1" x="46" y="122" font-size="40" font-weight="800" fill="#fff">Every top model. One agent that acts.</text>'
    inner += '<text class="fade d2" x="48" y="158" font-size="18" fill="#B5B5CC">Leave it on Auto: deep audits go to the strongest model, quick checks to the fastest.</text>'
    x, y = 48, 196
    for i, m in enumerate(models):
        w = 26 + 10.5 * len(m)
        if x + w > 1232: x, y = 48, y + 54
        hi = i == 0
        inner += f'<g class="fade d{min(6, 3 + i//3)}"><rect x="{x}" y="{y}" width="{w}" height="40" rx="20" fill="{"url(#ac)" if hi else "#fff"}" fill-opacity="{1 if hi else .07}" stroke="#fff" stroke-opacity="{0 if hi else .16}"/><text x="{x+w/2}" y="{y+26}" text-anchor="middle" font-size="16" font-weight="{800 if hi else 600}" fill="#fff">{E(m)}</text></g>'
        x += w + 12
    feats = [("🔌", "3,000+ plugins", "ad accounts, GSC, GA4, Sheets"), ("🌐", "Real browser", "checks AI answers + ad libraries"), ("📣", "Launches ads", "Google from $10/day, Meta from $5"), ("🎬", "Makes creative", "images, video ads, pages"), ("⏰", "Schedules", "weekly monitors, sent to you")]
    fy = y + 76
    for i, (ic, t, d) in enumerate(feats):
        fx = 48 + i * 240
        inner += f'<g class="fade d6"><rect x="{fx}" y="{fy}" width="224" height="104" rx="16" fill="#fff" fill-opacity="0.05" stroke="#fff" stroke-opacity="0.1"/><text x="{fx+18}" y="{fy+38}" font-size="24">{ic}</text><text x="{fx+18}" y="{fy+68}" font-size="16" font-weight="800" fill="#fff">{E(t)}</text><text x="{fx+18}" y="{fy+90}" font-size="12.5" fill="#9C9CB5">{E(d)}</text></g>'
    return _shell(1280, fy + 136, c1, c2, inner)
