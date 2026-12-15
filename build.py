"""Builds every SVG card on the profile. Run: python build.py
The streak card reads data/contrib.json, which fetch_contrib.py refreshes daily (GitHub Action)."""
import base64, datetime as dt, io, json, math, os, random
from fontTools.subset import Subsetter, Options
from fontTools.ttLib import TTFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "cards")
os.makedirs(OUT, exist_ok=True)

BG, CARD, LINE, FG, FG2, MUTE = "#05070b", "#0b0f17", "#1a2234", "#f4f7ff", "#c3cbdd", "#8b95ab"
RED = ["#111826", "#0c3b78", "#0f63c9", "#1582fb", "#6cbcff"]  # FalcaX blue scale
ACC = RED[4]

# ---------- font: JetBrains Mono, subset and embedded so it looks the same everywhere ----------
def font_face():
    css = []
    for w in (400, 800):
        p = os.path.join(HERE, "fonts", f"jetbrains-mono-latin-{w}-normal.woff2")
        f = TTFont(p)
        o = Options(); o.flavor = "woff2"; o.layout_features = []
        s = Subsetter(o); s.populate(text="".join(chr(c) for c in range(32, 127)) + "·—→"); s.subset(f)
        b = io.BytesIO(); f.flavor = "woff2"; f.save(b)
        css.append("@font-face{font-family:J;font-weight:%d;src:url(data:font/woff2;base64,%s) format('woff2')}"
                   % (w, base64.b64encode(b.getvalue()).decode()))
    p = os.path.join(HERE, "fonts", "space-grotesk-latin-700-normal.woff2")
    f = TTFont(p); o = Options(); o.flavor = "woff2"; o.layout_features = []
    sb = Subsetter(o); sb.populate(text="".join(chr(c) for c in range(32, 127))); sb.subset(f)
    b = io.BytesIO(); f.flavor = "woff2"; f.save(b)
    css.append("@font-face{font-family:G;font-weight:700;src:url(data:font/woff2;base64,%s) format('woff2')}" % base64.b64encode(b.getvalue()).decode())
    return "".join(css)

FONT = font_face()
BASE_CSS = FONT + ("text{font-family:J,ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}"
                   ".g{font-family:G,J,sans-serif;font-weight:700;letter-spacing:-.5px}.b{font-weight:800}.m{fill:%s}.f2{fill:%s}.fg{fill:%s}.r{fill:%s}"
                   "@keyframes in{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}"
                   "@keyframes pop{0%%{opacity:0;transform:scale(.2)}70%%{opacity:1;transform:scale(1.15)}100%%{opacity:1;transform:scale(1)}}"
                   "@keyframes blink{50%%{opacity:0}}"
                   ".in{opacity:0;animation:in .5s ease-out forwards}"
                   ".pop{opacity:0;transform-box:fill-box;transform-origin:center;animation:pop .45s ease-out forwards}"
                   ".cur{animation:blink 1s steps(1) infinite}") % (MUTE, FG2, FG, ACC)

def e(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def svg(w, h, body, css=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none">'
            f'<style>{BASE_CSS}{css}</style>'
            f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="14" fill="{BG}" stroke="{LINE}"/>{body}</svg>')

def head(x, y, title, cmd, extra=""):
    return (f'<rect x="{x}" y="{y-10}" width="10" height="10" rx="2" fill="{ACC}"/>'
            f'<text x="{x+18}" y="{y}" font-size="16" class="g fg">{e(title)}</text>'
            f'<text x="{x+18+len(title)*9.1+12}" y="{y}" font-size="12.5" class="m">{e(cmd)}</text>{extra}')

def save(name, s):
    open(os.path.join(OUT, name), "w").write(s)
    print(name, len(s) // 1024, "KB")

# ---------- hero: founder photo that resolves out of squares, with floating skill chips ----------
def logo(name):
    return "data:image/svg+xml;base64," + base64.b64encode(open(os.path.join(HERE, "brand", "logos", name + ".svg"), "rb").read()).decode()

def hero():
    from PIL import Image
    im = Image.open(os.path.join(HERE, "brand", "founder.webp")).convert("RGB")
    im = im.crop((40, 20, 760, 920)).resize((560, 700), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, "JPEG", quality=84, optimize=True, progressive=True)
    photo = "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()
    px, py, pw, ph = 48, 40, 280, 350
    body = [f'<defs><clipPath id="cp"><rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="24"/></clipPath>'
            f'<radialGradient id="gl" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#1582fb" stop-opacity=".35"/>'
            f'<stop offset="1" stop-color="#1582fb" stop-opacity="0"/></radialGradient>'
            f'<linearGradient id="sc" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5ab0ff" stop-opacity="0"/>'
            f'<stop offset=".5" stop-color="#5ab0ff" stop-opacity=".55"/><stop offset="1" stop-color="#5ab0ff" stop-opacity="0"/></linearGradient>'
            f'<pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M32 0H0V32" stroke="#fff" stroke-opacity=".035"/></pattern></defs>',
            f'<rect x="1" y="1" width="958" height="418" rx="14" fill="url(#grid)"/>',
            f'<clipPath id="cc"><rect x="1" y="1" width="958" height="418" rx="14"/></clipPath><ellipse clip-path="url(#cc)" cx="{px + pw / 2}" cy="{py + ph / 2}" rx="250" ry="220" fill="url(#gl)" opacity=".8"/>',
            f'<rect x="{px - 8}" y="{py - 8}" width="{pw + 16}" height="{ph + 16}" rx="30" stroke="#1582fb" stroke-opacity=".45"/>',
            f'<g clip-path="url(#cp)"><image href="{photo}" x="{px}" y="{py}" width="{pw}" height="{ph}" preserveAspectRatio="xMidYMid slice"/>']
    # squares that dissolve to reveal the photo
    rnd = random.Random(3); n = 14
    cw, chh = pw / 10, ph / 12.5
    for gy in range(13):
        for gx in range(10):
            d = .2 + (gy / 13) * .9 + rnd.random() * .5
            body.append(f'<rect class="dis" style="animation-delay:{d:.2f}s" x="{px + gx * cw:.1f}" y="{py + gy * chh:.1f}" '
                        f'width="{cw + .6:.1f}" height="{chh + .6:.1f}" fill="{rnd.choice(RED[:3])}"/>')
    body.append(f'<rect class="scan" x="{px}" y="{py - 40}" width="{pw}" height="40" fill="url(#sc)"/></g>')
    chips = [("claude", "AI agents", px - 24, py + 34, 0), ("python", "Automation", px + pw - 74, py + 150, -2), ("shopify", "Websites &amp; stores", px - 30, py + ph - 62, -4)]
    for lg, t, x, y, dl in chips:
        w = 44 + len(t.replace("&amp;", "&")) * 7.7
        body.append(f'<g class="in" style="animation-delay:{1.4 + abs(dl) * .12:.2f}s"><g class="flt" style="animation-delay:{dl}s">'
                    f'<rect x="{x}" y="{y}" width="{w:.0f}" height="34" rx="17" fill="{CARD}" stroke="#2a3a5c"/>'
                    f'<image href="{logo(lg)}" x="{x + 12}" y="{y + 9}" width="16" height="16"/>'
                    f'<text x="{x + 36}" y="{y + 22}" font-size="12.5" class="b fg">{t}</text></g></g>')
    tx = 400
    lines = [
        f'<text x="{tx}" y="82" font-size="13.5" class="m">~/falcax <tspan class="r">$</tspan> whoami</text>',
        f'<text x="{tx}" y="132" font-size="42" class="g fg">Abdullah Bin Omar</text>',
        f'<rect x="{tx}" y="152" width="214" height="30" rx="15" fill="#0c2547" stroke="#1d4f91"/>'
        f'<circle cx="{tx + 16}" cy="167" r="4" fill="#35e29b"/><text x="{tx + 28}" y="172" font-size="13" class="b" fill="#9fd0ff">Founder &amp; CEO, FalcaX</text>',
        f'<text x="{tx}" y="222" font-size="15" class="f2">I build AI agents, websites and automations</text>'
        f'<text x="{tx}" y="244" font-size="15" class="f2">that keep US businesses running 24/7.</text>',
        ''.join(f'<text x="{tx + dx}" y="{288}" font-size="21" class="g fg">{v}</text>'
                f'<text x="{tx + dx}" y="{306}" font-size="11" class="m">{l}</text>'
                for dx, v, l in ((0, "24/7", "agents never sleep"), (160, "48h", "agent live on your site"), (330, "US", "businesses served"))),
        f'<line x1="{tx}" y1="330" x2="{tx + 512}" y2="330" stroke="{LINE}"/>'
        f'<text x="{tx}" y="362" font-size="13.5" class="m">$ <tspan class="fg">building superintelligence for business</tspan><tspan class="cur r"> _</tspan></text>'
        f'<text x="{tx}" y="390" font-size="12.5" class="m">Lahore, Pakistan · working with US businesses · falcax.com</text>',
    ]
    for i, l in enumerate(lines):
        body.append(f'<g class="in" style="animation-delay:{.3 + i * .2:.2f}s">{l}</g>')
    css = ("@keyframes dis{to{opacity:0}}.dis{animation:dis .35s ease-out forwards}"
           "@keyframes scan{0%{transform:translateY(0);opacity:1}100%{transform:translateY(400px);opacity:0}}"
           ".scan{animation:scan 1.8s .2s ease-in forwards}"
           "@keyframes flt{0%,100%{transform:translateY(0)}50%{transform:translateY(-7px)}}.flt{animation:flt 6s ease-in-out infinite}")
    save("hero.svg", svg(960, 420, "".join(body), css))

# ---------- streak: contribution grid from real GitHub data ----------
def streak():
    data = json.load(open(os.path.join(HERE, "data", "contrib.json")))
    days = data["days"]  # {date: [count, level]}
    today = dt.date.fromisoformat(data.get("today") or max(days))
    start = today - dt.timedelta(days=364)
    start -= dt.timedelta(days=(start.weekday() + 1) % 7)  # back to Sunday
    cell, gap, ox, oy = 10, 3, 70, 74
    body = [head(28, 38, "streak", "git log --since='1 year' --author=abdullahbinomar")]
    months, d, col = [], start, 0
    rects = []
    while d <= today:
        row = (d.weekday() + 1) % 7
        c, lvl = days.get(d.isoformat(), [0, 0])
        x, y = ox + col * (cell + gap), oy + row * (cell + gap)
        rects.append(f'<rect class="pop" style="animation-delay:{.1 + col * .028:.2f}s" x="{x}" y="{y}" '
                     f'width="{cell}" height="{cell}" rx="2" fill="{RED[lvl]}"/>')
        if d.day <= 7 and row == 0:
            months.append(f'<text x="{x}" y="{oy - 10}" font-size="10.5" class="m">{d.strftime("%b")}</text>')
        if row == 6:
            col += 1
        d += dt.timedelta(days=1)
    for r, t in ((1, "Mon"), (3, "Wed"), (5, "Fri")):
        body.append(f'<text x="28" y="{oy + r * (cell + gap) + 9}" font-size="10.5" class="m">{t}</text>')
    body += months + rects
    # stats
    year = [days[k][0] for k in days if dt.date.fromisoformat(k) > today - dt.timedelta(days=365)]
    total = sum(year)
    cur, k = 0, today
    if days.get(k.isoformat(), [0])[0] == 0:
        k -= dt.timedelta(days=1)
    while days.get(k.isoformat(), [0])[0] > 0:
        cur += 1; k -= dt.timedelta(days=1)
    best = run = 0
    for k in sorted(days):
        run = run + 1 if days[k][0] > 0 else 0
        best = max(best, run)
    sx = ox + 54 * (cell + gap) + 14
    for i, (v, l) in enumerate(((f"{total:,}", "contributions this year"), (f"{cur} days", "current streak"), (f"{best} days", "longest streak"))):
        y = 84 + i * 42
        body.append(f'<g class="in" style="animation-delay:{1.2 + i * .25:.2f}s"><text x="{sx}" y="{y}" font-size="17" class="b r">{v}</text>'
                    f'<text x="{sx}" y="{y + 15}" font-size="10.5" class="m">{l}</text></g>')
    lx = ox
    body.append(f'<text x="{lx}" y="{oy + 7 * (cell + gap) + 20}" font-size="10.5" class="m">less</text>')
    for i in range(5):
        body.append(f'<rect x="{lx + 34 + i * 14}" y="{oy + 7 * (cell + gap) + 11}" width="10" height="10" rx="2" fill="{RED[i]}"/>')
    body.append(f'<text x="{lx + 34 + 5 * 14 + 4}" y="{oy + 7 * (cell + gap) + 20}" font-size="10.5" class="m">more</text>')
    body.append(f'<text x="932" y="38" font-size="10.5" class="m" text-anchor="end">updated {today.strftime("%b %d, %Y")}</text>')
    save("streak.svg", svg(960, 206, "".join(body)))

# ---------- about: career as a git graph ----------
def about():
    commits = [
        ("49a6052", True, "shipping FalcaX Agent, an AI front desk trained on any business website"),
        ("9ae04ce", False, "launched free AI tools on falcax.com: invoice maker, website checker, reply writer"),
        ("d6945fa", False, "built FalcaX Sites: AI website generation and hosting on our own stack"),
        ("8f8a1b9", False, "shipped PestPing, SMS automation for US pest control companies"),
        ("d30e781", False, "delivered sites for US coaches, law firms, bakeries and gyms"),
        ("0ced387", False, "started FalcaX in Lahore. mission: superintelligence for business"),
    ]
    body = [head(28, 38, "about", "git log --graph --oneline")]
    x0, y0, step = 40, 76, 30
    body.append(f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y0 + step * (len(commits) - 1)}" stroke="{RED[2]}" stroke-width="2" '
                f'stroke-dasharray="400" stroke-dashoffset="400" style="animation:dash 1.6s .2s ease-out forwards"/>')
    for i, (h, headp, msg) in enumerate(commits):
        y = y0 + i * step
        node = (f'<circle cx="{x0}" cy="{y}" r="6" fill="{BG}" stroke="{ACC}" stroke-width="2.5"/>' if headp
                else f'<rect x="{x0 - 5}" y="{y - 5}" width="10" height="10" rx="2" fill="{RED[3]}"/>')
        tag = (f'<tspan class="b" fill="#ffb020">(HEAD -&gt; </tspan><tspan class="b" fill="#35e29b">main</tspan>'
               f'<tspan class="b" fill="#ffb020">) </tspan>') if headp else ""
        body.append(f'<g class="in" style="animation-delay:{.3 + i * .22:.2f}s">{node}'
                    f'<text x="{x0 + 22}" y="{y + 4.5}" font-size="13"><tspan class="r">{h}</tspan> {tag}'
                    f'<tspan class="{"fg b" if headp else "f2"}">{e(msg)}</tspan></text></g>')
    css = "@keyframes dash{to{stroke-dashoffset:0}}"
    save("about.svg", svg(960, y0 + step * len(commits) + 4, "".join(body), css))

# ---------- stack ----------
STACK = [("Py", "Python", "#3776ab"), ("Fa", "FastAPI", "#009688"), ("JS", "JavaScript", "#f7df1e"), ("TS", "TypeScript", "#3178c6"),
         ("Re", "React", "#61dafb"), ("Nx", "Next.js", "#e4e4e7"), ("No", "Node.js", "#5fa04e"), ("Cl", "Claude API", "#d97757"),
         ("Gq", "Groq", "#f55036"), ("Cf", "Cloudflare", "#f38020"), ("Rw", "Railway", "#a78bfa"), ("Ve", "Vercel", "#e4e4e7"),
         ("Wx", "Wix", "#fafafa"), ("Sh", "Shopify", "#95bf47"), ("Sq", "SQLite", "#5ab0ff"), ("Tw", "Twilio", "#f22f46")]

def stack():
    cmd = "ls ~/stack | wc -l"
    body = [head(28, 38, "stack", cmd, f'<text x="{46 + 5 * 9.1 + 12 + len(cmd) * 7.6 + 8:.0f}" y="38" font-size="12.5" class="r b">{len(STACK)}</text>')]
    per, tw, ox, oy = 8, 112, 30, 62
    for i, (ab, name, c) in enumerate(STACK):
        r, k = divmod(i, per)
        x, y = ox + k * tw, oy + r * 96
        body.append(f'<g class="pop" style="animation-delay:{.2 + i * .07:.2f}s">'
                    f'<rect x="{x + 28}" y="{y}" width="48" height="48" rx="11" fill="{CARD}" stroke="{LINE}"/>'
                    f'<rect x="{x + 28}" y="{y}" width="48" height="4" rx="2" fill="{c}"/>'
                    f'<text x="{x + 52}" y="{y + 32}" font-size="17" class="b" fill="{c}" text-anchor="middle">{ab}</text>'
                    f'<text x="{x + 52}" y="{y + 68}" font-size="11.5" class="f2" text-anchor="middle">{e(name)}</text></g>')
    save("stack.svg", svg(960, oy + 2 * 96 - 6, "".join(body)))

# ---------- project cards ----------
PROJECTS = [
    ("falcax", "Live", "AI agents, websites and automations for owner-run US businesses, with free AI tools built in.",
     [("Python", "#3776ab"), ("FastAPI", "#009688"), ("JavaScript", "#f7df1e"), ("Cloudflare", "#f38020")]),
    ("falcax-agent", "Live", "An AI front desk trained on any business website. Answers, books and captures leads 24/7.",
     [("Python", "#3776ab"), ("Claude", "#d97757"), ("Groq", "#f55036"), ("BM25", "#a1a1aa")]),
    ("pestping", "Live", "Done-for-you SMS automation for US pest control companies. Reminders, reviews, rebooking.",
     [("Python", "#3776ab"), ("Twilio", "#f22f46"), ("Railway", "#a78bfa"), ("Vercel", "#e4e4e7")]),
    ("client-sites", "Shipped", "Websites built for US coaches, law firms, bakeries and gyms. Designed, built and launched.",
     [("Wix", "#fafafa"), ("JavaScript", "#f7df1e"), ("Design", "#1582fb"), ("SEO", "#35e29b")]),
]

def wrap(t, n):
    out, cur = [], ""
    for w in t.split():
        if len(cur) + len(w) + 1 > n:
            out.append(cur); cur = w
        else:
            cur = (cur + " " + w).strip()
    return out + [cur]

def project(i, name, badge, desc, tags):
    W, H = 470, 168
    b = [f'<rect x="24" y="26" width="14" height="16" rx="2.5" stroke="{MUTE}" stroke-width="1.6"/>'
         f'<line x1="28" y1="38" x2="38" y2="38" stroke="{MUTE}" stroke-width="1.6"/>',
         f'<text x="48" y="40" font-size="17" class="g r">{name}</text>',
         f'<rect x="{60 + len(name) * 8.8:.0f}" y="25" width="{len(badge) * 7.6 + 16}" height="20" rx="10" stroke="{LINE}" stroke-width="1.2"/>'
         f'<text x="{68 + len(name) * 8.8:.0f}" y="39" font-size="11" class="m">{badge}</text>']
    for j in range(3):
        b.append(f'<rect class="sq" style="animation-delay:{j * .3:.1f}s" x="{W - 64 + j * 13}" y="30" width="9" height="9" rx="1.5" fill="{RED[4 - j]}"/>')
    for j, l in enumerate(wrap(desc, 50)):
        b.append(f'<text x="24" y="{76 + j * 20}" font-size="12.5" class="f2">{e(l)}</text>')
    x = 24
    for t, c in tags:
        b.append(f'<circle cx="{x + 5}" cy="{H - 30}" r="5" fill="{c}"/><text x="{x + 15}" y="{H - 26}" font-size="11.5" class="f2">{t}</text>')
        x += 26 + len(t) * 7.2
    css = "@keyframes sq{0%,100%{opacity:1}50%{opacity:.2}}.sq{animation:sq 1.8s ease-in-out infinite}"
    save(f"project-{name}.svg", svg(W, H, f'<g class="in" style="animation-delay:{.15 + i * .15:.2f}s">{"".join(b)}</g>', css))

def projects_head():
    save("projects.svg", svg(960, 58, head(28, 36, "projects", "gh repo list --pinned")))

def footer():
    body = [f'<text x="480" y="44" font-size="13" class="m" text-anchor="middle">$ echo "let\'s build something that runs itself"'
            f'<tspan class="cur r"> _</tspan></text>']
    for j in range(24):
        body.append(f'<rect class="pop" style="animation-delay:{j * .05:.2f}s" x="{336 + j * 12}" y="66" width="8" height="8" rx="1.5" fill="{RED[1 + j % 4]}"/>')
    save("footer.svg", svg(960, 96, "".join(body)))

if __name__ == "__main__":
    hero(); streak(); about(); stack(); projects_head()
    for i, p in enumerate(PROJECTS):
        project(i, *p)
    footer()
