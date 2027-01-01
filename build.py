"""Draws the profile hero. Edit TRACE or ANSWER, run `python build.py`, commit assets/.

Writes four SVGs: desktop and phone, each in light and dark. No dependencies.
"""
from html import escape
from pathlib import Path

OUT = Path(__file__).parent / "assets"

# (repo, result for desktop, result for phone)
TRACE = [
    ("RevPr", "caught 21 of 24 reintroduced bugs", "caught 21 of 24 test bugs"),
    ("OddClause", "found 45 of 47 planted conflicts", "found 45 of 47 conflicts"),
    ("NYCynapse.Ai", "covers a billion rows of city data", "covers a billion rows"),
]
STALE = ("old README", "\u201cdata professional\u201d")
ANSWER = ["Builds AI agents that use tools, show", "their sources and check their answers."]
ANSWER_PHONE = ["Builds AI agents that use", "tools, show their sources", "and check their answers."]

THEMES = {
    "dark": dict(panel="#11161d", edge="#2d3743", text="#e6edf3", muted="#8d9aa7", hot="#ff9a52",
                 ok="#5cc9b1", bad="#ff7b72", unlit="#1d2530", ink="#080b0f", line="#5b6876"),
    "light": dict(panel="#f6f8fa", edge="#cfd6de", text="#1f2328", muted="#59636e", hot="#b9480a",
                  ok="#0a7562", bad="#c0302b", unlit="#e3e8ed", ink="#26190f", line="#26190f"),
}
SHELL, SHADE, VISOR, GLOW = "#f28b3c", "#c8641d", "#0c1117", "#7ff0d6"

FONT = {
    "G": "01110 10001 10000 10111 10001 10001 01110", "I": "111 010 010 010 010 010 111",
    "R": "11110 10001 10001 11110 10100 10010 10001", "D": "11110 10001 10001 10001 10001 10001 11110",
    "H": "10001 10001 10001 11111 10001 10001 10001", "A": "01110 10001 10001 11111 10001 10001 10001",
    "E": "11111 10000 10000 11110 10000 10000 11111", "N": "10001 11001 10101 10011 10001 10001 10001",
    " ": "00 00 00 00 00 00 00",
}


def columns(word):
    """Dot-matrix columns for a word, each a list of lit row numbers."""
    cols = []
    for ch in word:
        rows = FONT[ch].split()
        cols += [[r for r in range(7) if rows[r][c] == "1"] for c in range(len(rows[0]))] + [[]]
    return cols[:-1]


def board(x, y, w, pitch, words, t):
    """A dot-matrix sign. words = [(text, colour)], lit one column at a time."""
    n, r = int(w // pitch), pitch * 0.36
    h = pitch * 9
    out = [f'<defs><pattern id="d" width="{pitch}" height="{pitch}" patternUnits="userSpaceOnUse" x="{x}" y="{y}">'
           f'<circle cx="{pitch/2}" cy="{pitch/2}" r="{r:.2f}" fill="{t["unlit"]}"/></pattern></defs>'
           f'<rect x="{x}" y="{y}" width="{n*pitch:.1f}" height="{h:.1f}" fill="url(#d)"/>']
    c = 1
    for word, colour in words:
        for col in columns(word):
            if col:
                dots = "".join(f'<circle cx="{x+(c+.5)*pitch:.1f}" cy="{y+(row+1.5)*pitch:.1f}" r="{r:.2f}"/>' for row in col)
                out.append(f'<g class="in" style="animation-delay:{c*.012:.2f}s" fill="{colour}">{dots}</g>')
            c += 1
        c += 5
    return "".join(out)


def face():
    """Eyes on the visor: looking ahead, looking at the trace, blinking."""
    def eyes(dx, rows):
        return "".join(f'<circle cx="{56+8*(c+dx)}" cy="{62+8*r}" r="3.1"/>'
                       for base in (3, 11) for c in range(base, base + 4) for r in rows)
    smile = "".join(f'<circle cx="{56+8*c}" cy="{62+8*r}" r="3.1"/>' for c, r in [(7, 7), (8, 8), (9, 8), (10, 7)])
    return (f'<g fill="{GLOW}"><g class="ahead">{eyes(0, range(2, 6))}</g><g class="aside">{eyes(2, range(2, 6))}</g>'
            f'<g class="blink">{eyes(0, [4])}</g><g class="smile">{smile}</g></g>')


def robot(t, lamps, arm=True):
    ink = t["ink"]
    s = f'stroke="{ink}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"'
    limb = lambda d: (f'<path d="{d}" fill="none" stroke="{ink}" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"/>'
                      f'<path d="{d}" fill="none" stroke="{SHADE}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>')
    right = "M180 196L214 232L240 214" if arm else "M180 196L206 228L196 258"
    lights = "".join(f'<circle cx="{96+24*i}" cy="222" r="7" fill="{VISOR}"/>'
                     f'<circle class="in" style="animation-delay:{d:.1f}s" cx="{96+24*i}" cy="222" r="7" fill="{GLOW}"/>'
                     for i, d in enumerate(lamps))
    return (f'<path d="M120 40V20" stroke="{t["line"]}" stroke-width="5"/><circle cx="120" cy="14" r="9" fill="{t["hot"]}" class="pulse"/>'
            + limb("M62 196L36 228L46 258") + limb(right) +
            f'<rect x="102" y="146" width="36" height="28" fill="{SHADE}" {s}/>'
            f'<rect x="16" y="76" width="22" height="44" rx="7" fill="{SHADE}" {s}/><rect x="202" y="76" width="22" height="44" rx="7" fill="{SHADE}" {s}/>'
            f'<rect x="30" y="40" width="180" height="112" rx="26" fill="{SHELL}" {s}/>'
            f'<rect x="44" y="54" width="152" height="84" rx="15" fill="{VISOR}" {s}/>' + face() +
            f'<path d="M64 168H176Q186 168 185 178L178 262Q177 272 167 272H73Q63 272 62 262L55 178Q54 168 64 168Z" fill="{SHELL}" {s}/>'
            f'<rect x="78" y="202" width="84" height="40" rx="9" fill="{VISOR}"/>{lights}'
            f'<path d="M96 186H144" stroke="{SHADE}" stroke-width="5" stroke-linecap="round"/>'
            f'<rect x="58" y="272" width="124" height="34" rx="17" fill="{VISOR}" stroke="{t["line"]}" stroke-width="4"/>'
            + "".join(f'<circle cx="{x}" cy="289" r="8" fill="{SHADE}"/>' for x in (80, 107, 133, 160)))


def text(x, y, s, colour, delay, extra="", cls=""):
    return (f'<text class="in {cls}" style="animation-delay:{delay:.1f}s" x="{x}" y="{y}" fill="{colour}" {extra}>'
            f'{escape(s)}</text>')


def css():
    return """<style>
text{font:14px ui-monospace,SFMono-Regular,"SF Mono",Menlo,Consolas,"Liberation Mono",monospace}
.b{font-weight:700}
.in{animation:in .25s ease-out backwards}
.cut{stroke-dasharray:1;animation:cut .4s ease-in backwards}
.pulse{animation:pulse 2.4s ease-in-out infinite}
.flow{animation:flow .7s linear 9;opacity:0}
.aside,.blink{opacity:0}
.ahead{animation:ahead 6s step-end 8s infinite,hide 6.6s step-end 1.2s backwards}
.aside{animation:show 6.6s step-end 1.2s}
.blink{animation:blink 6s step-end 8s infinite}
.smile{animation:in .2s 8s backwards}
@keyframes in{from{opacity:0}}
@keyframes cut{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}
@keyframes pulse{50%{opacity:.45}}
@keyframes flow{from{opacity:1;stroke-dashoffset:26}to{opacity:1;stroke-dashoffset:0}}
@keyframes hide{from{opacity:0}to{opacity:1}}
@keyframes show{from{opacity:1}to{opacity:0}}
@keyframes ahead{0%{opacity:1}94%{opacity:0}97%{opacity:1}}
@keyframes blink{0%{opacity:0}94%{opacity:1}97%{opacity:0}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>"""


TITLE = "Giridhar, AI engineer"
DESC = ("A robot runs an agent trace. Asked who Giridhar is, it reads RevPr, OddClause and NYCynapse.Ai, "
        "drops the old README as out of date, and answers: builds AI agents that use tools, show their sources and check their answers.")


def svg(w, h, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t s">'
            f'<title id="t">{TITLE}</title><desc id="s">{DESC}</desc>{css()}{body}</svg>\n')


def cable(d, t):
    return (f'<path d="{d}" fill="none" stroke="{t["line"]}" stroke-width="7" stroke-linecap="round"/>'
            f'<path class="flow" d="{d}" fill="none" stroke="{GLOW}" stroke-width="3" stroke-dasharray="6 20" stroke-linecap="round" style="animation-delay:1.4s"/>')


def strike(x, y, w, t, delay):
    return (f'<path class="cut" pathLength="1" style="animation-delay:{delay}s" d="M{x} {y}H{x+w}" stroke="{t["bad"]}" stroke-width="2"/>')


READS = [2.2, 3.4, 4.6]


def desktop(t):
    px, py, pw, ph = 312, 112, 544, 312
    a, b, c = px + 24, px + 100, px + 216
    o = [board(24, 20, 832, 7.6, [("GIRIDHAR", t["text"]), ("AI ENGINEER", t["hot"])], t)]
    o.append(cable(f"M268 {py+220}H{px}", t))
    o.append(f'<g transform="translate(24 118)">{robot(t, READS)}</g>')
    o.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="12" fill="{t["panel"]}" stroke="{t["edge"]}" stroke-width="1.5"/>')
    o.append(f'<rect x="{px-9}" y="{py+206}" width="18" height="28" rx="5" fill="{SHELL}" stroke="{t["ink"]}" stroke-width="3"/>')
    y, step = py + 36, 28
    o += [text(a, y, "ask", t["muted"], .6), text(b, y, "who is Giridhar?", t["text"], .6, cls="b")]
    y += step
    o += [text(a, y, "plan", t["muted"], 1.2), text(b, y, "read the repos, cite every claim", t["text"], 1.2)]
    y += 8
    for i, (repo, result, _) in enumerate(TRACE):
        y += step
        d = READS[i]
        o += [text(a, y, "read", t["muted"], d - .6), text(b, y, repo, t["text"], d - .6, cls="b"),
              text(c, y, result, t["text"], d), text(px + pw - 20, y, f"[{i+1}]", t["ok"], d, 'text-anchor="end"')]
    y += step
    o += [text(a, y, "read", t["muted"], 5.2), text(b, y, STALE[0], t["muted"], 5.2), text(c, y, STALE[1], t["muted"], 5.6),
          strike(b - 2, y - 5, 274, t, 6.6)]
    y += step + 8
    o += [text(a, y, "verify", t["muted"], 6.4), text(b, y, "3 claims cited.", t["ok"], 6.4),
          text(c + 12, y, "1 dropped: out of date.", t["bad"], 6.8)]
    y += 14
    o.append(f'<path class="in" style="animation-delay:7.6s" d="M{a} {y}H{px+pw-20}" stroke="{t["edge"]}" stroke-width="1.5"/>')
    y += 26
    o.append(text(a, y, "answer", t["hot"], 7.8, cls="b"))
    for i, line in enumerate(ANSWER):
        o.append(text(b, y + i * 22, line, t["text"], 7.8 + i * .3, cls="b"))
    return svg(880, 446, "".join(o))


def phone(t):
    w, px, py, pw = 400, 12, 308, 376
    a, b = px + 18, px + 82
    o = [board(12, 12, 376, 7.6, [("GIRIDHAR", t["text"])], t)]
    o.append(cable(f"M200 278V{py}", t))
    o.append(f'<g transform="translate(108 92) scale(.66)">{robot(t, READS, arm=False)}</g>')
    body, y, step = [], py + 32, 24
    body += [text(a, y, "ask", t["muted"], .6), text(b, y, "who is Giridhar?", t["text"], .6, cls="b")]
    y += step
    body += [text(a, y, "plan", t["muted"], 1.2), text(b, y, "read repos, cite claims", t["text"], 1.2)]
    y += 6
    for i, (repo, _, result) in enumerate(TRACE):
        d = READS[i]
        y += step
        body += [text(a, y, "read", t["muted"], d - .6), text(b, y, repo, t["text"], d - .6, cls="b"),
                 text(px + pw - 16, y, f"[{i+1}]", t["ok"], d, 'text-anchor="end"')]
        y += 20
        body.append(text(b, y, result, t["text"], d))
    y += step + 2
    body += [text(a, y, "read", t["muted"], 5.2), text(b, y, STALE[0], t["muted"], 5.2)]
    y += 20
    body += [text(b, y, STALE[1], t["muted"], 5.6), strike(b - 2, y - 5, 168, t, 6.6), strike(b - 2, y - 25, 88, t, 6.6)]
    y += step + 4
    body += [text(a, y, "verify", t["muted"], 6.4), text(b, y, "3 claims cited.", t["ok"], 6.4)]
    y += 20
    body.append(text(b, y, "1 dropped: out of date.", t["bad"], 6.8))
    y += 14
    body.append(f'<path class="in" style="animation-delay:7.6s" d="M{a} {y}H{px+pw-16}" stroke="{t["edge"]}" stroke-width="1.5"/>')
    y += 26
    body.append(text(a, y, "answer", t["hot"], 7.8, cls="b"))
    for i, line in enumerate(ANSWER_PHONE):
        body.append(text(b, y + i * 21, line, t["text"], 7.8 + i * .3, cls="b"))
    y += 21 * (len(ANSWER_PHONE) - 1) + 24
    o.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{y-py}" rx="12" fill="{t["panel"]}" stroke="{t["edge"]}" stroke-width="1.5"/>')
    return svg(w, y + 12, "".join(o + body))


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for name, t in THEMES.items():
        (OUT / f"hero-{name}.svg").write_text(desktop(t), encoding="utf-8")
        (OUT / f"hero-phone-{name}.svg").write_text(phone(t), encoding="utf-8")
    for f in sorted(OUT.glob("*.svg")):
        print(f.name, f.stat().st_size // 1024, "KB")
