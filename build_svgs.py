"""Builds the profile panels. Run: python build_svgs.py  (writes the .svg files next to it)."""
import base64, html, os

HERE = os.path.dirname(os.path.abspath(__file__))
ICON = open(os.path.join(HERE, "brand", "falcon.svg"), "rb").read()
ICON_URI = "data:image/svg+xml;base64," + base64.b64encode(ICON).decode()

BG, CARD, LINE, FG, FG2, MUTE, BLUE, BLUE2, OK = "#05070b", "#0b0f17", "#1a2234", "#f4f7ff", "#c3cbdd", "#8b95ab", "#1582fb", "#5ab0ff", "#35e29b"
SANS = "'Segoe UI','Helvetica Neue',Helvetica,Arial,sans-serif"
MONO = "'Cascadia Code',Consolas,'SFMono-Regular',Menlo,monospace"
e = html.escape


def frame(w, h, body, label):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{e(label)}">
<title>{e(label)}</title>
<style>.s{{font-family:{SANS}}}.m{{font-family:{MONO}}}
@keyframes pulse{{0%,100%{{opacity:1}}50%{{opacity:.35}}}}.p{{animation:pulse 2s ease-in-out infinite}}
@keyframes sweep{{0%{{transform:translateX(-300px)}}100%{{transform:translateX({w + 300}px)}}}}.sw{{animation:sweep 7s linear infinite}}</style>
<defs><clipPath id="c"><rect width="{w}" height="{h}" rx="16"/></clipPath>
<radialGradient id="g" cx="85%" cy="0%" r="70%"><stop offset="0" stop-color="{BLUE}" stop-opacity=".28"/><stop offset="1" stop-color="{BLUE}" stop-opacity="0"/></radialGradient>
<linearGradient id="ln" x1="0" x2="1"><stop offset="0" stop-color="{BLUE}" stop-opacity="0"/><stop offset=".5" stop-color="{BLUE2}"/><stop offset="1" stop-color="{BLUE}" stop-opacity="0"/></linearGradient>
<pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" stroke="#ffffff" stroke-opacity=".035"/></pattern></defs>
<g clip-path="url(#c)"><rect width="{w}" height="{h}" fill="{BG}"/><rect width="{w}" height="{h}" fill="url(#grid)"/><rect width="{w}" height="{h}" fill="url(#g)"/>
{body}
</g><rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="16" fill="none" stroke="{LINE}"/></svg>
'''


def section_title(num, text, x=40, y=52):
    return (f'<text x="{x}" y="{y}" class="m" font-size="12" letter-spacing="2.5" fill="{BLUE2}">{num}</text>'
            f'<text x="{x + 34}" y="{y}" class="m" font-size="12" letter-spacing="2.5" fill="{MUTE}">{e(text.upper())}</text>')


def hero():
    w, h = 1000, 400
    b = []
    b.append(f'<image href="{ICON_URI}" x="640" y="40" width="330" height="333" opacity=".10"/>')
    b.append(f'<image href="{ICON_URI}" x="40" y="34" width="34" height="34"/>')
    b.append(f'<text x="84" y="58" class="s" font-size="19" font-weight="700" fill="{FG}">Falca<tspan fill="{BLUE}" font-size="23">X</tspan></text>')
    b.append(f'<circle cx="806" cy="51" r="4" fill="{OK}" class="p"/><text x="818" y="55" class="m" font-size="11.5" letter-spacing="1.5" fill="{MUTE}">LAHORE · UTC+5</text>')
    b.append(f'<text x="40" y="128" class="m" font-size="13" letter-spacing="3" fill="{BLUE2}">FOUNDER &amp; CEO · FALCAX</text>')
    b.append(f'<text x="38" y="196" class="s" font-size="66" font-weight="800" letter-spacing="-1.5" fill="{FG}">Abdullah Bin Omar</text>')
    b.append(f'<text x="40" y="244" class="s" font-size="28" font-weight="600" fill="{FG2}"><tspan fill="{BLUE}">Superintelligence</tspan> for business.</text>')
    b.append(f'<text x="40" y="286" class="s" font-size="17" fill="{MUTE}">AI agents, automations, websites and online stores that grow businesses</text>')
    b.append(f'<text x="40" y="310" class="s" font-size="17" fill="{MUTE}">in the US and worldwide. Full Stack AI Engineer.</text>')
    x = 40
    for label, accent in [("falcax.com", True), ("abdullah@falcax.com", False), ("Python · FastAPI · AI agents", False)]:
        tw = int(len(label) * 8.1) + 36
        b.append(f'<rect x="{x}" y="340" width="{tw}" height="34" rx="17" fill="{BLUE if accent else CARD}" stroke="{BLUE if accent else LINE}"/>'
                 f'<text x="{x + tw / 2}" y="362" text-anchor="middle" class="s" font-size="14" font-weight="600" fill="{"#ffffff" if accent else FG2}">{e(label)}</text>')
        x += tw + 10
    b.append(f'<rect class="sw" x="0" y="{h - 2}" width="300" height="2" fill="url(#ln)"/>')
    return frame(w, h, "\n".join(b), "Abdullah Bin Omar, Founder & CEO of FalcaX. Superintelligence for business.")


def card(x, y, w, h, tag, tag_live, title, lines, foot):
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{CARD}" stroke="{LINE}"/>']
    col = OK if tag_live else BLUE2
    tw = int(len(tag) * 7.6) + 22
    out.append(f'<rect x="{x + 20}" y="{y + 20}" width="{tw}" height="22" rx="11" fill="{col}" fill-opacity=".12"/>'
               f'<circle cx="{x + 31}" cy="{y + 31}" r="3" fill="{col}" class="{"p" if tag_live else ""}"/>'
               f'<text x="{x + 39}" y="{y + 35}" class="m" font-size="10.5" letter-spacing="1.2" fill="{col}">{e(tag)}</text>')
    out.append(f'<text x="{x + 20}" y="{y + 76}" class="s" font-size="22" font-weight="700" fill="{FG}">{title}</text>')
    for i, ln in enumerate(lines):
        out.append(f'<text x="{x + 20}" y="{y + 106 + i * 22}" class="s" font-size="14.5" fill="{FG2}">{e(ln)}</text>')
    out.append(f'<text x="{x + 20}" y="{y + h - 22}" class="m" font-size="12" fill="{BLUE2}">{e(foot)}</text>')
    return "\n".join(out)


def building():
    w, h = 1000, 330
    b = [section_title("01", "Now building")]
    cw = 296
    b.append(card(40, 80, cw, 220, "LIVE", True, f'Falca<tspan fill="{BLUE}">X</tspan>',
                  ["AI agents, automations, websites", "and online stores for business", "owners. Fixed prices in USD."], "falcax.com"))
    b.append(card(40 + cw + 16, 80, cw, 220, "LAUNCHING", False, f'Falca<tspan fill="{BLUE}">X</tspan> AI',
                  ["The assistant on falcax.com: answers", "clients, prices projects and saves", "leads. Client portal with login."], "Python · FastAPI · LLMs"))
    b.append(card(40 + 2 * (cw + 16), 80, cw, 220, "LIVE", True, "PestPing",
                  ["Done-for-you SMS automation for", "US pest control companies:", "reminders, reviews, text-back."], "pestping.com"))
    return frame(w, h, "\n".join(b), "Now building: FalcaX, FalcaX AI and PestPing")


def work():
    items = [("Vytal Labs", "Online store", "In progress", False), ("Coach SwazZ", "Website", "coachswazz.com", True),
             ("Accident Claims Center", "Website", "atfaultbroward.com", True), ("4th & Schwartz", "Website", "4thandschwartz.com", True),
             ("Top Tier Performance", "Website", "toptierperformancefl.com", True), ("Annie's Bakery & Cafe", "Website", "anniesbakeryandcafe.com", True)]
    w, h = 1000, 76 + 3 * 86 + 24
    b = [section_title("02", "Selected client work")]
    cw = (w - 80 - 16) // 2
    for i, (name, kind, url, live) in enumerate(items):
        x = 40 + (i % 2) * (cw + 16)
        y = 76 + (i // 2) * 86
        b.append(f'<rect x="{x}" y="{y}" width="{cw}" height="72" rx="12" fill="{CARD}" stroke="{LINE}"/>')
        b.append(f'<text x="{x + 20}" y="{y + 31}" class="s" font-size="17" font-weight="700" fill="{FG}">{e(name)}</text>')
        b.append(f'<text x="{x + 20}" y="{y + 54}" class="s" font-size="13.5" fill="{MUTE}">{e(kind)}</text>')
        col = OK if live else BLUE2
        b.append(f'<circle cx="{x + cw - 20 - int(len(url) * 7.75) - 10}" cy="{y + 36}" r="3.5" fill="{col}"/>'
                 f'<text x="{x + cw - 20}" y="{y + 40}" text-anchor="end" class="m" font-size="12.5" fill="{FG2}">{e(url)}</text>')
    return frame(w, h, "\n".join(b), "Selected client work: Vytal Labs, Coach SwazZ, Accident Claims Center, 4th & Schwartz, Top Tier Performance, Annie's Bakery & Cafe")


def stack():
    rows = [("AI", ["Claude API", "OpenAI", "Groq", "Gemini", "Tool calling"]),
            ("Backend", ["Python", "FastAPI", "Flask", "PostgreSQL", "REST APIs"]),
            ("Web", ["JavaScript", "HTML / CSS", "Wix Studio", "Shopify", "WordPress"]),
            ("Ops", ["Railway", "Vercel", "Cloudflare", "GitHub Actions", "Twilio", "Apps Script"])]
    w, h = 1000, 92 + len(rows) * 52 + 14
    b = [section_title("03", "Stack")]
    for r, (label, chips) in enumerate(rows):
        y = 80 + r * 52
        b.append(f'<text x="40" y="{y + 23}" class="m" font-size="12" letter-spacing="1.5" fill="{MUTE}">{e(label.upper())}</text>')
        x = 150
        for c in chips:
            tw = int(len(c) * 8.2) + 30
            b.append(f'<rect x="{x}" y="{y}" width="{tw}" height="34" rx="9" fill="{CARD}" stroke="{LINE}"/>'
                     f'<text x="{x + tw / 2}" y="{y + 22}" text-anchor="middle" class="s" font-size="14" font-weight="600" fill="{FG2}">{e(c)}</text>')
            x += tw + 10
    return frame(w, h, "\n".join(b), "Stack: Claude API, OpenAI, Groq, Python, FastAPI, PostgreSQL, JavaScript, Shopify, Wix, Railway, Cloudflare, Twilio")


def footer():
    w, h = 1000, 96
    b = [f'<image href="{ICON_URI}" x="40" y="30" width="36" height="36"/>',
         f'<text x="88" y="45" class="s" font-size="16" font-weight="700" fill="{FG}">Falca<tspan fill="{BLUE}">X</tspan> <tspan fill="{MUTE}" font-weight="400">· Superintelligence for business</tspan></text>',
         f'<text x="88" y="68" class="m" font-size="12" fill="{MUTE}">falcax.com  ·  abdullah@falcax.com</text>',
         f'<text x="960" y="58" text-anchor="end" class="m" font-size="12" fill="{MUTE}">© 2026 Abdullah Bin Omar</text>',
         f'<rect class="sw" x="0" y="0" width="300" height="2" fill="url(#ln)"/>']
    return frame(w, h, "\n".join(b), "FalcaX, Superintelligence for business. falcax.com")


if __name__ == "__main__":
    for name, fn in [("hero", hero), ("building", building), ("work", work), ("stack", stack), ("footer", footer)]:
        with open(os.path.join(HERE, name + ".svg"), "w") as f:
            f.write(fn())
        print("wrote", name + ".svg")
