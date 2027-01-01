"""Draws every picture in the README. Change the words below, run `python build.py`, commit assets/.

No dependencies. The robots themselves live in crew.py. It also lists any TODO left in README.md.
"""
from html import escape
from pathlib import Path

import crew
from crew import CREAM, GLASS, K, MINT, RED, SUN, dot, label, line, path, rect

HERE = Path(__file__).parent
OUT = HERE / "assets"

# key, name, ground, text on ground, robot, colour, shade, scene, tool, argument, result, caption, ships a real MCP server
CREW = [
    ("revpr", "RevPr", "#2f5bea", "#ffffff", crew.reviewer, "#ff7a66", "#d4523f", crew.scene_review,
     "review_pull_request", "url", "21 of 24", ["real bugs caught", "in testing"], False),
    ("oddclause", "OddClause", "#ffc93c", K, crew.paralegal, "#8f5cf0", "#6a3cc4", crew.scene_contracts,
     "find_contradictions", "pdfs", "45 of 47", ["planted conflicts", "found in contracts"], True),
    ("nycynapse", "NYCynapse.Ai", "#23236b", "#ffffff", crew.local, "#ffc93c", "#d99a10", crew.scene_city,
     "ask_new_york", "question", "1 billion", ["rows of city data", "behind the answers"], True),
    ("reliability", "Data Reliability Lab", "#ff8a5c", K, crew.fixer, "#14b8a6", "#0b8376", crew.scene_pipes,
     "investigate_metric", "incident", "4 checks", ["on separate snapshots", "before a fix counts"], False),
    ("earlyblip", "EarlyBlip", "#0c7a63", "#ffffff", crew.scout, "#ff8fc7", "#d45f9b", crew.scene_radar,
     "find_rising_tech", "week", "76%", ["of its top 10 tech", "picks kept growing"], False),
    ("breakstorm", "BreakStorm", "#8a3ffc", "#ffffff", crew.stagehand, "#5fc8ff", "#2b93cc", crew.scene_approve,
     "propose_config_change", "change", "20% to 86%", ["paid ad fill in a", "simulated spike"], True),
]
ANSWER = ["Builds AI agents that use tools, show their sources", "and check their answers."]
ANSWER_PHONE = ["Builds AI agents that use tools,", "show their sources and check", "their answers."]
STACK = ["Python", "LangGraph", "MCP", "RAG", "PostgreSQL", "pgvector", "FastAPI", "Docker", "LangChain", "DuckDB", "PySpark",
         "AWS", "OpenTelemetry", "Terraform", "GitHub Actions"]

THEMES = {
    "dark": dict(panel="#161022", edge="#43355e", text="#f4effa", muted="#a99cbd", hot="#ff9a52",
                 unlit="#211a2e", ink="#0b0812", line="#6b5b85"),
    "light": dict(panel="#fbf7ff", edge="#d9cdea", text=K, muted="#685a7c", hot="#c24d08",
                  unlit="#ebe4f3", ink=K, line=K),
}
SHELL, SHADE, VISOR, GLOW = "#f28b3c", "#c8641d", GLASS, MINT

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


def board(x, y, w, pitch, words, t, key="d"):
    """A dot-matrix sign. words = [(text, colour)], lit one column at a time."""
    n, r = int(w // pitch), pitch * 0.36
    h = pitch * 9
    out = [f'<defs><pattern id="{key}" width="{pitch}" height="{pitch}" patternUnits="userSpaceOnUse" x="{x}" y="{y}">'
           f'<circle cx="{pitch/2}" cy="{pitch/2}" r="{r:.2f}" fill="{t["unlit"]}"/></pattern></defs>'
           f'<rect x="{x}" y="{y}" width="{n*pitch:.1f}" height="{h:.1f}" fill="url(#{key})"/>']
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


MONO = 'ui-monospace,SFMono-Regular,"SF Mono",Menlo,Consolas,"Liberation Mono",monospace'
SLOT = 3                       # seconds each agent gets in the hero
LOOP = SLOT * len(CREW)
p = lambda sec: f"{sec / LOOP * 100:.2f}%"

CSS = "svg{font-family:" + MONO + ";font-size:14px}" + """
.in{animation:in .3s ease-out backwards}
.pulse{animation:lamp 2.4s ease-in-out infinite}
.aside{opacity:0;animation:aside 6s step-end infinite}.ahead{animation:ahead 6s step-end infinite}
.blink{opacity:0;animation:shut 6s step-end infinite}.smile{}
@keyframes in{from{opacity:0}}
@keyframes ahead{0%{opacity:1}40%{opacity:0}70%{opacity:1}94%{opacity:0}97%{opacity:1}}
@keyframes aside{0%{opacity:0}40%{opacity:1}70%{opacity:0}}
@keyframes shut{0%{opacity:0}94%{opacity:1}97%{opacity:0}}
""" + crew.SCENE_CSS
HERO_CSS = f"""
.ask,.reply{{stroke-dasharray:7 300;opacity:0;animation:ask {LOOP}s linear infinite}}.reply{{animation-name:reply}}
.hop{{animation:hop {LOOP}s ease-out infinite}}.glow{{opacity:0;animation:glow {LOOP}s linear infinite}}
.msg{{opacity:0;animation:msg {LOOP}s step-end infinite}}.msg.first{{opacity:1}}.back{{animation-name:back}}
@keyframes ask{{0%{{opacity:1;stroke-dashoffset:7}}{p(.7)}{{opacity:1;stroke-dashoffset:-100}}{p(.71)},100%{{opacity:0;stroke-dashoffset:-100}}}}
@keyframes reply{{0%,{p(1.3)}{{opacity:0;stroke-dashoffset:-100}}{p(1.31)}{{opacity:1;stroke-dashoffset:-100}}{p(2)}{{opacity:1;stroke-dashoffset:7}}{p(2.01)},100%{{opacity:0}}}}
@keyframes hop{{0%,{p(.6)}{{transform:none}}{p(.8)}{{transform:translateY(-12px)}}{p(1)}{{transform:none}}{p(1.15)}{{transform:translateY(-6px)}}{p(1.3)},100%{{transform:none}}}}
@keyframes glow{{0%,{p(.55)}{{opacity:0}}{p(.7)},{p(2)}{{opacity:1}}{p(2.5)},100%{{opacity:0}}}}
@keyframes msg{{0%{{opacity:1}}{p(SLOT)},100%{{opacity:0}}}}
@keyframes back{{0%{{opacity:0}}{p(1.3)}{{opacity:1}}{p(SLOT)},100%{{opacity:0}}}}"""


def svg(w, h, title, desc, body, css=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t s">'
            f'<title id="t">{escape(title)}</title><desc id="s">{escape(desc)}</desc><style>{CSS}{css}</style>{body}</svg>\n')


def at(x, y, body, scale=1, cls="", style=""):
    inner = f'<g class="{cls}" style="{style}">{body}</g>' if cls else body
    return f'<g transform="translate({x} {y}) scale({scale})">{inner}</g>'


# ---------------------------------------------------------------- hero

def tile(i, x, y, w, h):
    key, name, ground, on, head, c, s = CREW[i][:7]
    size = 1 if h > 130 else .82
    return (rect(x, y, w, h, ground, 14) + f'<clipPath id="c{i}"><rect x="{x}" y="{y-20}" width="{w}" height="{h+18}" rx="14"/></clipPath>'
            f'<g clip-path="url(#c{i})">{at(x + w/2 - 60*size, y + h - 124*size, crew.agent(head, c, s), size, "hop", f"animation-delay:{i*SLOT}s")}</g>'
            + f'<rect class="glow" style="animation-delay:{i*SLOT}s" x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="none" stroke="{MINT}" stroke-width="6"/>'
            + rect(x + 8, y + h - 27, w - 16, 20, K, 6, "") + label(x + w/2, y + h - 12.5, name if len(name) < 16 else "Reliability Lab", 12.5, "#fff", "middle"))


def wire(x, y, t, phone=False):
    """The messages on the bus, one exchange per agent, in time with the packets."""
    o = []
    for i, a in enumerate(CREW):
        tool, arg, result, cap = a[8], a[9], a[10], " ".join(a[11])
        first = " first" if i == 0 else ""
        d = f'style="animation-delay:{i*SLOT}s"'
        ask = f'tools/call {tool}' if phone else f'{{"method": "tools/call", "params": {{"name": "{tool}"}}}}'
        back = f"{result} {cap}"
        gap = 26 if phone else 72
        o.append(f'<g class="msg{first}" {d}><text x="{x}" y="{y}" fill="{t["hot"]}" font-weight="700" font-size="18">\u2192</text><text x="{x+gap}" y="{y}" fill="{t["text"]}">{escape(ask)}</text></g>')
        if phone:
            o.append(f'<g class="msg back{first}" {d}><text x="{x}" y="{y+22}" fill="{t["hot"]}" font-weight="700" font-size="18">\u2190</text><text x="{x+gap}" y="{y+22}" fill="{t["text"]}" font-weight="700">{escape(result)}</text>'
                     f'<text x="{x+gap}" y="{y+42}" fill="{t["muted"]}">{escape(cap)}</text></g>')
        else:
            o.append(f'<g class="msg back{first}" {d}><text x="{x}" y="{y+25}" fill="{t["hot"]}" font-weight="700" font-size="18">\u2190</text><text x="{x+gap}" y="{y+25}" fill="{t["text"]}"><tspan font-weight="700">{escape(result)}</tspan> {escape(cap)}</text></g>')
    return "".join(o)


HERO_TITLE = "Giridhar, AI engineer"
HERO_DESC = ("An orange robot sends tool calls down a cable to six small robots, one for each project, and each sends back a result. "
             "Answer: builds AI agents that use tools, show their sources and check their answers.")


def hero(t):
    o = [board(24, 14, 832, 7.6, [("GIRIDHAR", t["text"]), ("AI ENGINEER", t["hot"])], t)]
    xs, w, h, ya, mid, yb = [372, 536, 700], 154, 146, 108, 277, 300
    routes = []
    for i in range(6):
        cx = xs[i % 3] + w / 2
        routes.append(f"M262 322H300V{mid}H{cx:.0f}|M{cx:.0f} {mid}V{ya+h if i < 3 else yb}")
    joined = [r.replace("|M", "|L").replace("|L" + r.split("|M")[1].split("V")[0], "|") for r in routes]
    o.append(line(f"M262 322H300V{mid}H{xs[2]+w/2:.0f}", t["line"], 11))
    for i, r in enumerate(routes):
        o.append(line(r.split("|")[1], t["line"], 11))
    for i, r in enumerate(joined):
        d = r.replace("|", "")
        for cls, colour in (("ask", "#ffffff"), ("reply", MINT)):
            o.append(f'<path d="{d}" pathLength="100" class="{cls}" style="animation-delay:{i*SLOT}s" fill="none" stroke="{colour}" stroke-width="5" stroke-linecap="round"/>')
    o.append(at(22, 108, robot(t, [0, 0, 0])))
    o.append(rect(286, 246, 54, 62, K, 10, f'stroke="{t["line"]}" stroke-width="3"') + label(313, 282, "MCP", 15, MINT, "middle"))
    o += [tile(i, xs[i % 3], ya if i < 3 else yb, w, h) for i in range(6)]
    y = 468
    o.append(f'<rect x="24" y="{y}" width="832" height="150" rx="14" fill="{t["panel"]}" stroke="{t["edge"]}" stroke-width="2"/>')
    o.append(wire(48, y + 36, t))
    o.append(f'<path d="M48 {y+80}H832" stroke="{t["edge"]}" stroke-width="2"/>')
    o.append(label(48, y + 110, "answer", 14, t["hot"]))
    o += [label(120, y + 110 + i * 23, s, 15, t["text"]) for i, s in enumerate(ANSWER)]
    return svg(880, 632, HERO_TITLE, HERO_DESC, "".join(o), HERO_CSS)


def hero_phone(t):
    o = [board(12, 10, 376, 7.6, [("GIRIDHAR", t["text"])], t), board(12, 80, 376, 6.2, [("AI ENGINEER", t["hot"])], t, "e")]
    w, h, top, gap = 158, 118, 338, 22
    ys = [top + r * (h + gap) for r in range(3)]
    o.append(line(f"M200 306V{ys[2]+h/2}", t["line"], 11))
    for i in range(6):
        y = ys[i // 2] + h / 2
        o.append(line(f"M200 {y}H{180 if i % 2 == 0 else 220}", t["line"], 11))
    for i in range(6):
        y = ys[i // 2] + h / 2
        d = f"M200 306V{y}H{176 if i % 2 == 0 else 224}"
        for cls, colour in (("ask", "#ffffff"), ("reply", MINT)):
            o.append(f'<path d="{d}" pathLength="100" class="{cls}" style="animation-delay:{i*SLOT}s" fill="none" stroke="{colour}" stroke-width="5" stroke-linecap="round"/>')
    o.append(at(128, 142, robot(t, [0, 0, 0], arm=False), .6))
    o += [tile(i, 12 if i % 2 == 0 else 230, ys[i // 2], w, h) for i in range(6)]
    y = ys[2] + h + 20
    o.append(f'<rect x="12" y="{y}" width="376" height="200" rx="14" fill="{t["panel"]}" stroke="{t["edge"]}" stroke-width="2"/>')
    o.append(wire(30, y + 32, t, True))
    o.append(f'<path d="M30 {y+92}H370" stroke="{t["edge"]}" stroke-width="2"/>')
    o.append(label(30, y + 118, "answer", 14, t["hot"]))
    o += [label(30, y + 140 + i * 21, s, 15, t["text"]) for i, s in enumerate(ANSWER_PHONE)]
    return svg(400, y + 212, HERO_TITLE, HERO_DESC, "".join(o), HERO_CSS)


# ---------------------------------------------------------------- one card per agent

def request(x, y, w, tool, arg):
    return (rect(x, y, w, 62, K, 14, "") + label(x + 18, y + 25, "tools/call", 13, "#b9a9d6", weight=400)
            + label(x + 18, y + 47, tool, 15, "#fff"))


def response(x, y, w, h, result, cap):
    return (rect(x, y, w, h, CREAM, 14) + label(x + 18, y + h / 2 - 8, result, 34)
            + "".join(label(x + 18, y + h / 2 + 18 + i * 20, s, 15, "#5b4c6d", weight=400) for i, s in enumerate(cap)))


def badge(x, y, on):
    return (f'<rect x="{x}" y="{y}" width="146" height="24" rx="12" fill="none" stroke="{on}" stroke-width="2"/>'
            + dot(x + 15, y + 12, 4.5, on, 'class="lamp"') + label(x + 27, y + 16.5, "has MCP server", 12.5, on))


def desc(a):
    return f"{a[1]}: a small robot at work. Tool call {a[8]}, result {a[10]} {' '.join(a[11])}."


def card(a):
    _, name, ground, on, head, c, s, scene, tool, arg, result, cap, mcp = a
    o = [rect(2, 2, 876, 256, ground, 20), label(28, 44, name, 27, on)]
    if mcp:
        o.append(badge(28 + len(name) * 16.3 + 18, 23, on))
    o += [at(22, 64, crew.agent(head, c, s, True), 1.22, "bob"), at(196, 74, scene()),
          request(574, 24, 282, tool, arg), response(574, 100, 282, 134, result, cap)]
    return svg(880, 260, name, desc(a), "".join(o))


def card_phone(a):
    _, name, ground, on, head, c, s, scene, tool, arg, result, cap, mcp = a
    o = [rect(2, 2, 396, 400, ground, 20), label(20, 40, name, 24, on)]
    if mcp:
        o.append(badge(236, 20, on))
    o += [at(8, 72, crew.agent(head, c, s, True), .9, "bob"), at(130, 70, scene(), .76),
          request(18, 214, 364, tool, arg), response(18, 284, 364, 104, result, cap)]
    return svg(400, 404, name, desc(a), "".join(o))


# ---------------------------------------------------------------- the stack, on a belt

def belt(w, phone=False):
    colours = ["#ffc93c", "#5fc8ff", "#ff7a66", "#7ff0d6", "#b88bff", "#ff8fc7"]
    crates, x = [], 0
    for i, s in enumerate(STACK):
        cw = len(s) * 9.1 + 40
        crates.append(rect(x, 0, cw, 46, colours[i % 6], 8) + line(f"M{x+9} 9V37M{x+cw-9} 9V37", K, 2.5, 'stroke-opacity=".45"')
                      + label(x + cw / 2, 28.5, s, 15, anchor="middle"))
        x += cw + 16
    run = "".join(crates)
    css = f".belt{{animation:belt {x/28:.0f}s linear infinite}}@keyframes belt{{to{{transform:translateX(-{x:.0f}px)}}}}.wheel{{animation:spin 2.6s linear infinite reverse;transform-box:fill-box;transform-origin:center}}"
    o = [f'<clipPath id="f"><rect x="3" y="3" width="{w-6}" height="194" rx="18"/></clipPath>', rect(2, 2, w - 4, 196, "#ffb3cf", 20), '<g clip-path="url(#f)">']
    n = 3 if phone else 6
    for i in range(n):
        a = CREW[i]
        o.append(at((w - 40) / n * (i + .5) + 20 - 51, 16, crew.agent(a[4], a[5], a[6], i % 2 == 1), .85, "bob", f"animation-delay:-{i*.5}s"))
    o.append(at(10, 100, f'<g class="belt">{run}<g transform="translate({x:.0f} 0)">{run}</g></g>'))
    o.append(rect(-10, 146, w + 20, 32, K, 0, ""))
    for cx in range(24, w, 48):
        o.append(at(cx, 162, f'<g class="wheel">{dot(0, 0, 11, "#d8dee9")}{line("M-7 0H7", K, 3)}</g>'))
    return svg(w, 200, "Stack", "The small robots run a conveyor belt of crates labelled " + ", ".join(STACK) + ".", "".join(o) + "</g>", css)


# ---------------------------------------------------------------- the sign-off and its buttons

CONFETTI = (".confetti{transform-box:fill-box;transform-origin:center;transform:translateY(var(--y)) rotate(var(--r));animation:fall 9s linear infinite}"
            "@keyframes fall{from{transform:translateY(0) rotate(0)}to{transform:translateY(420px) rotate(540deg)}}")


def signoff(t, phone=False):
    w, h = (400, 330) if phone else (880, 290)
    o = [f'<clipPath id="f"><rect x="3" y="3" width="{w-6}" height="{h-6}" rx="18"/></clipPath>', rect(2, 2, w - 4, h - 4, "#3b1a66", 20), '<g clip-path="url(#f)">']
    hues = [SUN, "#ff8fc7", MINT, "#5fc8ff", "#ff7a66", "#b88bff"]
    for i in range(14 if phone else 34):
        o.append(f'<rect x="{(i*97+31) % (w-30) + 12}" y="-14" width="8" height="12" rx="2" fill="{hues[i % 6]}" class="confetti" '
                 f'style="animation-delay:-{i*.83 % 9:.1f}s;--y:{(i*53+17) % (h-60) + 30}px;--r:{i*47 % 360}deg"/>')
    big = robot(THEMES["light"], [0, 0, 0], arm=False)
    if phone:
        spots = [(2 + i * 66, 244 + 8 * (i % 2), .55) for i in range(6)]
        o.append(at(22, 82, big, .5))
        bubble, tx, ty = "M160 34H380V146H160V124L138 134L160 102Z", 178, 64
        words = [("elicitation/create", 13, 400), ("Want to talk to", 19, 700), ("the real one?", 19, 700)]
    else:
        spots = [(20, 168, .95), (126, 156, .95), (232, 168, .95), (530, 168, .95), (640, 156, .95), (750, 168, .95)]
        o.append(at(345, 80, big, .8))
        bubble, tx, ty = "M556 30H846V140H556V112L528 122L556 88Z", 580, 62
        words = [("elicitation/create", 14, 400), ("Want to talk to", 23, 700), ("the real one?", 23, 700)]
    for i, (x, y, sc) in enumerate(spots):
        a = CREW[i]
        o.append(at(x, y, crew.agent(a[4], a[5], a[6], True), sc, "bob", f"animation-delay:-{i*.4}s"))
    o.append(path(bubble, CREAM))
    o += [label(tx, ty + i * (29 if not phone else 28), s, z, "#6b5f7a" if i == 0 else K, weight=wt) for i, (s, z, wt) in enumerate(words)]
    return svg(w, h, "Want to talk to the real one?", "The whole crew lines up and waves. A speech bubble asks: want to talk to the real one?", "".join(o) + "</g>", CONFETTI)


def button(word, where, fill, on):
    w = 40 + len(word) * 11 + len(where) * 8.6
    return svg(round(w + 12), 52, f"{word}: {where}", f"Button. {word}: {where}",
               rect(3, 3, round(w + 6), 46, fill, 14) + label(22, 32, word, 18, on) + label(30 + len(word) * 11, 32, where, 14, on, weight=400))


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    files = {}
    for name, t in THEMES.items():
        files[f"hero-{name}"], files[f"hero-phone-{name}"] = hero(t), hero_phone(t)
    for a in CREW:
        files[a[0]], files[a[0] + "-phone"] = card(a), card_phone(a)
    files |= {"stack": belt(880), "stack-phone": belt(400, True), "crew": signoff(THEMES["light"]), "crew-phone": signoff(THEMES["light"], True),
              "button-accept": button("accept", "message on LinkedIn", "#22b573", K), "button-decline": button("decline", "just look around", "#ffc93c", K)}
    for name, body in files.items():
        (OUT / f"{name}.svg").write_text(body, encoding="utf-8", newline="\n")
    print(len(files), "pictures,", sum(len(b) for b in files.values()) // 1024, "KB")
    for n, row in enumerate((HERE / "README.md").read_text(encoding="utf-8").splitlines(), 1):
        if "TODO" in row:
            print(f"README.md:{n} still to fill in: {row.strip()}")
