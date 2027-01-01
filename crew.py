"""The robots and their scenes. build.py puts them together; this file only draws."""

K = "#1c1526"       # ink
CREAM = "#fff6e6"
GLASS = "#171226"   # visors and screens
MINT = "#7ff0d6"
RED, GREEN, SUN = "#ff4d4d", "#22b573", "#ffc93c"

ST = f'stroke="{K}" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round"'


def rect(x, y, w, h, fill, r=6, extra=ST):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" {extra}/>'


def dot(x, y, r, fill, extra=""):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" {extra}/>'


def path(d, fill="none", extra=ST):
    return f'<path d="{d}" fill="{fill}" {extra}/>'


def line(d, colour, w, extra=""):
    return f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'


def label(x, y, s, size=14, fill=K, anchor="start", weight=700, cls=""):
    return (f'<text x="{x}" y="{y}" class="{cls}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
            f'text-anchor="{anchor}">{s}</text>')


def limb(d, shade):
    return line(d, K, 14) + line(d, shade, 7.5)


# ---------------------------------------------------------------- the six small agents, each in a 120 x 150 box

def _body(c, s, wave, lamp=MINT):
    arm = "M90 106L112 84" if wave else "M90 106L108 122"
    return (limb("M30 106L12 122", s) + f'<g class="{"wave" if wave else ""}" style="transform-origin:90px 106px">{limb(arm, s)}</g>'
            + rect(36, 132, 18, 14, K, 5) + rect(66, 132, 18, 14, K, 5) + rect(28, 92, 64, 44, c, 13)
            + rect(42, 104, 36, 18, GLASS, 6, "") + "".join(dot(x, 113, 3.6, lamp, f'class="lamp" style="animation-delay:{i*.3}s"')
                                                          for i, x in enumerate((50, 60, 70))))


def _eyes(*xy, r=6, fill=MINT):
    return '<g class="eyes">' + "".join(dot(x, y, r, fill) for x, y in xy) + "</g>"


def reviewer(c, s):   # one big lens for an eye
    return (rect(16, 30, 84, 62, c, 12) + rect(25, 39, 66, 44, GLASS, 9, "") + _eyes((40, 60))
            + line("M96 80L112 96", K, 10) + dot(80, 60, 25, CREAM, ST) + dot(80, 60, 17, GLASS) + _eyes((80, 60), r=10)
            + dot(75, 55, 3.5, "#fff") + line("M46 30V18", K, 4) + dot(46, 15, 6, SUN, ST))


def paralegal(c, s):  # two heads, because its job is comparing
    def head(x, look):
        return (rect(x, 32, 52, 52, c, 16) + rect(x + 7, 41, 38, 30, GLASS, 9, "")
                + _eyes((x + 18 + look, 56), (x + 32 + look, 56), r=5))
    return (line("M34 82L48 96M86 82L72 96", K, 14) + line("M34 82L48 96M86 82L72 96", s, 7.5)
            + f'<g class="nod">{head(3, 3)}</g><g class="nod" style="animation-delay:.9s">{head(65, -3)}</g>')


def local(c, s):      # a taxi that knows the city
    checks = "".join(f'<rect x="{18+i*12}" y="{75+6*(i%2)}" width="12" height="6" fill="{K}"/>' for i in range(7))
    return (rect(36, 12, 48, 19, CREAM, 6) + label(60, 26, "NYC", 13, anchor="middle") + rect(14, 30, 92, 62, c, 14)
            + rect(24, 39, 72, 30, GLASS, 10, "") + _eyes((42, 54), (78, 54), r=9, fill="#fff3b8") + checks)


def fixer(c, s):      # hard hat and a spanner
    return (dot(60, 62, 32, c, ST) + rect(36, 54, 48, 24, GLASS, 11, "") + _eyes((49, 66), (71, 66), r=5.5)
            + path("M30 48A30 30 0 0 1 90 48Z", SUN) + path("M52 20H68V47H52Z", "#ffe08a") + rect(20, 45, 80, 9, SUN, 4.5))


def scout(c, s):      # a radar dish on a dome
    return (f'<g class="sway" style="transform-origin:60px 34px">{line("M60 34V18", K, 5)}'
            + path("M36 6A25 25 0 0 0 82 14Z", CREAM) + dot(64, 1, 5, RED, ST) + "</g>"
            + path("M18 92V68A42 40 0 0 1 102 68V92Z", c) + rect(28, 56, 64, 26, GLASS, 13, "") + _eyes((48, 69), (72, 69), r=7))


def stagehand(c, s):  # a television, since it runs live breaks
    return (line("M60 30L40 8M60 30L82 6", K, 4) + dot(40, 8, 5.5, SUN, ST) + dot(82, 6, 5.5, RED, ST)
            + rect(10, 28, 100, 64, c, 11) + rect(19, 36, 66, 48, GLASS, 10, "")
            + '<g class="eyes">' + line("M40 50V62M64 50V62", MINT, 8) + "</g>" + line("M46 73Q52 78 58 73", MINT, 4)
            + dot(97, 48, 5, CREAM, ST) + dot(97, 66, 5, CREAM, ST))


def spanner(x, y, scale=1):
    return (f'<g transform="translate({x} {y}) scale({scale})"><g class="twist">'
            + path("M-6 38V8A15 15 0 0 1 -12 -14L-5 -8H5L12 -14A15 15 0 0 1 6 8V38Q0 44 -6 38Z", "#d8dee9") + "</g></g>")


def agent(head, c, s, wave=False, lamp=MINT):
    return _body(c, s, wave, lamp) + head(c, s)


# ---------------------------------------------------------------- scenes, each 340 x 160, each on a six second loop

def bars(x, y, widths, colour, gap=14, h=6):
    return "".join(f'<rect x="{x}" y="{y+i*gap}" width="{w}" height="{h}" rx="3" fill="{colour}"/>' for i, w in enumerate(widths))


def scene_review():
    """A bug walks along a diff. The lens finds it."""
    bug = (line("M-11 -7L-17 -12M-12 0H-19M-11 7L-17 12M11 -7L17 -12M12 0H19M11 7L17 12", K, 3)
           + f'<ellipse rx="12" ry="10" fill="{RED}" {ST}/>' + line("M0 -9V9", K, 2.5) + dot(-5, -2, 2, K) + dot(5, -2, 2, K))
    gutter = "".join(label(28, 38 + i * 21, c, 15, f, "middle") for i, (c, f) in
                     enumerate([("", K), ("-", RED), ("+", GREEN), ("+", GREEN), ("", K)]))
    rows = "".join(f'<rect x="14" y="{44+i*21}" width="226" height="19" fill="{f}"/>' for i, f in enumerate(["#ffd9d6", "#cdf3dd", "#cdf3dd"]))
    code = "".join(f'<rect x="{x}" y="{30+r*21}" width="{w}" height="7" rx="3.5" fill="{f}"/>' for r, x, w, f in
                   [(0, 42, 60, "#7a6f8a"), (0, 110, 84, "#c9bfd6"), (1, 42, 120, "#e0847d"), (2, 42, 74, "#2c9c68"), (2, 124, 60, "#7cc9a3"),
                    (3, 42, 40, "#2c9c68"), (3, 90, 96, "#7cc9a3"), (4, 42, 108, "#c9bfd6")])
    lens = (line("M20 20L44 44", K, 15) + line("M20 20L44 44", SUN, 8) + dot(0, 0, 28, "#ffffff", f'fill-opacity=".28" {ST}')
            + line("M-14 -10A18 18 0 0 1 -2 -18", "#fff", 4))
    nodes = (line("M262 42L306 26M262 42L312 78M262 42L268 96", "#ffffff", 3, 'stroke-opacity=".6"')
             + "".join(dot(x, y, r, f, ST) for x, y, r, f in [(306, 26, 11, SUN), (312, 78, 11, MINT), (268, 104, 11, "#ff9ad0"), (262, 42, 14, CREAM)]))
    return (nodes + rect(12, 12, 230, 130, CREAM, 12) + rows + gutter + code
            + f'<g transform="translate(196 96)"><g class="crawl">{bug}</g></g>'
            + f'<g transform="translate(196 96)"><g class="lens">{lens}</g></g>')


def scene_contracts():
    """Two pages, one clause each, and they disagree."""
    def page(x, days, tilt):
        return (f'<g transform="rotate({tilt} {x+56} 78)">' + path(f"M{x} 8H{x+88}L{x+112} 32V148H{x}Z", CREAM)
                + path(f"M{x+88} 8V32H{x+112}", "#e8dcc4") + bars(x + 14, 26, [56, 62], "#b9adc4") + bars(x + 14, 116, [82, 60], "#b9adc4")
                + rect(x + 10, 60, 92, 42, "#ffd3ea", 7, "") + f'<g class="alarm">{rect(x+10, 60, 92, 42, "none", 7, f"stroke={chr(34)}{RED}{chr(34)} stroke-width={chr(34)}3.5{chr(34)}")}</g>'
                + label(x + 56, 87, days, 17, anchor="middle") + "</g>")
    return (page(22, "30 days", -4) + page(206, "45 days", 4)
            + line("M136 82L150 70L162 92L178 70L190 92L204 80", K, 7) + line("M136 82L150 70L162 92L178 70L190 92L204 80", RED, 3.5, 'class="zap"')
            + '<g transform="translate(170 34)"><g class="pop">' + dot(0, 0, 21, RED, ST) + line("M-9 -5H9M-9 5H9M6 -12L-6 12", "#fff", 4) + "</g></g>")


def scene_city():
    """Night skyline, a train, and a pin that lands on the answer."""
    towers = [(8, 62, 34, "#5f7cff"), (44, 34, 30, "#ff7a66"), (78, 74, 40, "#3fd0b6"), (122, 48, 30, "#b07bff"),
              (232, 56, 34, "#ff9ad0"), (270, 36, 28, "#5fc8ff"), (302, 68, 32, "#ff7a66")]
    out = [dot(300, 16, 12, "#fff3b8")] + [dot(x, y, 1.8, "#fff", f'class="lamp" style="animation-delay:{i*.5}s"')
                                           for i, (x, y) in enumerate([(30, 20), (98, 12), (150, 24), (216, 14), (258, 20), (334, 30)])]
    for i, (x, y, w, f) in enumerate(towers):
        out.append(rect(x, y, w, 124 - y, f, 3))
        for n, wy in enumerate(range(y + 9, 112, 13)):
            for m, wx in enumerate(range(x + 7, x + w - 8, 10)):
                lit = (i + n * 2 + m) % 3
                out.append(f'<rect x="{wx}" y="{wy}" width="5" height="6" fill="{SUN if lit else K}"'
                           + (f' class="lamp" style="animation-delay:{(i+n+m)%5*.6:.1f}s"' if lit == 1 else "") + "/>")
    out.append(path("M166 124V58H176V40H186V18L190 4L194 18V40H204V58H214V124Z", CREAM))
    out += [f'<rect x="{x}" y="{y}" width="5" height="7" fill="{SUN}"/>' for y in range(66, 116, 14) for x in (175, 187, 199)]
    out.append('<g transform="translate(190 2)"><g class="drop">' + path("M0 30C-16 12 -17 4 -17 -2A17 17 0 0 1 17 -2C17 4 16 12 0 30Z", RED)
               + dot(0, -2, 6.5, "#fff") + "</g></g>")
    car = lambda x: (rect(x, 132, 76, 24, "#d8dee9", 6) + rect(x + 2, 148, 72, 4, "#ff8a1f", 0, "")
                     + "".join(rect(x + 8 + i * 17, 137, 11, 9, "#fff3b8", 2, "") for i in range(4)))
    out.append(f'<clipPath id="tunnel"><rect x="0" y="126" width="340" height="34" rx="6"/></clipPath>{rect(0, 126, 340, 34, "#0c1030", 6, "")}'
               f'<g clip-path="url(#tunnel)"><g class="train">{car(56)}{car(136)}{car(216)}</g></g>')
    return "".join(out)


def scene_pipes():
    """A joint leaks, the spanner turns, the needle comes back to green."""
    steel = "#8fe3d6"
    pipe = lambda d: line(d, K, 27) + line(d, steel, 20) + line(d, "#ffffff", 3, 'stroke-opacity=".55" transform="translate(-4 -4)"')
    flow = line("M0 36H92V104H206", "#0a6d61", 5, 'stroke-dasharray="2 16" class="water"')
    joint = lambda x, y, w=18, h=36: rect(x, y, w, h, SUN, 5)
    gauge = (dot(264, 92, 50, CREAM, ST) + line("M232 110A37 37 0 0 1 236 66", RED, 9) + line("M244 59A37 37 0 0 1 282 58", SUN, 9)
             + line("M291 65A37 37 0 0 1 297 108", GREEN, 9) + f'<g transform="translate(264 94)"><g class="needle">{line("M0 0L24 -14", K, 6)}</g></g>'
             + dot(264, 94, 7, K) + label(264, 128, "SUM", 13, anchor="middle"))
    drips = "".join(f'<path d="M{x} 126c-6 9 -6 14 0 14s6 -5 0 -14Z" fill="#2f6bff" stroke="{K}" stroke-width="2.5" class="drip" style="animation-delay:{d}s"/>'
                    for x, d in [(146, 0), (158, .35), (170, .7)])
    return (pipe("M-4 36H92V104H214") + flow + joint(28, 18) + joint(74, 62, 36, 18) + drips + joint(148, 86) + gauge
            + f'<g transform="translate(157 76) rotate(28)"><g class="turn">{path("M-7 -60V-22A18 18 0 0 0 -15 5L-7 -1H7L15 5A18 18 0 0 0 7 -22V-60Q0 -67 -7 -60Z", "#d8dee9")}</g></g>')


def scene_radar():
    """The sweep goes round. One blip keeps growing, so the line goes up."""
    cx, cy = 84, 80
    rings = dot(cx, cy, 74, "#06382f", ST) + "".join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#2fbf8f" stroke-opacity=".55" stroke-width="2"/>' for r in (24, 48))
    rings += line(f"M{cx-72} {cy}H{cx+72}M{cx} {cy-72}V{cy+72}", "#2fbf8f", 2, 'stroke-opacity=".4"')
    sweep = f'<g class="sweep" style="transform-origin:{cx}px {cy}px"><path d="M{cx} {cy}L{cx} {cy-72}A72 72 0 0 1 {cx+51} {cy-51}Z" fill="{MINT}" fill-opacity=".38"/>{line(f"M{cx} {cy}L{cx+51} {cy-51}", MINT, 3.5)}</g>'
    blips = "".join(dot(x, y, r, f, f'class="lamp" style="animation-delay:{d}s"') for x, y, r, f, d in
                    [(52, 50, 5, SUN, 0), (118, 104, 5, "#5fc8ff", 1), (60, 118, 4, "#ff9ad0", 2), (100, 34, 4, CREAM, .5)])
    hot = f'<g transform="translate(118 60)"><circle r="9" fill="none" stroke="{RED}" stroke-width="3" class="ring"/>{dot(0, 0, 8, RED, ST)}</g>'
    chart = (rect(184, 14, 146, 132, CREAM, 12) + line("M198 128H316", "#c9bfd6", 3)
             + "".join(rect(x, 128 - h, 15, h, f, 3, f'class="grow" style="animation-delay:{i*.18:.2f}s;transform-origin:{x}px 128px"')
                       for i, (x, h, f) in enumerate([(202, 12, "#5fc8ff"), (224, 17, "#5fc8ff"), (246, 30, SUN), (268, 54, "#ff9f43"), (290, 84, RED)]))
             + label(200, 40, "week by week", 12, "#6b5f7a"))
    return line("M126 56L184 34", CREAM, 2.5, 'stroke-dasharray="3 7"') + rings + sweep + blips + hot + chart


def scene_approve():
    """Nothing changes until a person presses the button."""
    bolt = lambda x, y, d: f'<path transform="translate({x} {y})" d="M8 0L-6 20H3L-4 38L16 14H6L14 0Z" fill="{SUN}" {ST} class="lamp" style="animation-delay:{d}s"/>'
    screen = (rect(4, 12, 166, 122, CREAM, 12) + rect(14, 22, 146, 102, GLASS, 7, "") + line("M62 134L52 152M112 134L122 152M44 152H130", K, 5)
              + "".join(f'<rect x="{24+i*22}" y="{116-h}" width="15" height="{h}" rx="3" fill="{f}" class="surge" style="transform-origin:0 116px;animation-delay:{i*.06:.2f}s"/>'
                        for i, (h, f) in enumerate([(54, "#5fc8ff"), (62, MINT), (74, GREEN), (80, SUN), (70, "#ff9f43"), (78, "#ff9ad0")])))
    button = (rect(196, 82, 104, 56, "#d8dee9", 14) + '<g class="press">' + rect(206, 62, 84, 44, GREEN, 16)
              + line("M236 83L244 92L262 74", "#fff", 7) + "</g>")
    hand = ('<g transform="translate(262 6)"><g class="poke">'
            + path("M-8 54V16A8 8 0 0 1 8 16V30L30 32Q42 34 42 46V64H-8Q-26 54 -24 40A7 7 0 0 1 -12 40Z", "#f2b48c").replace("M-8 54", "M-8 50")
            + "</g></g>")
    flipped = f'<g transform="translate(0 72) scale(1 -1)">{hand}</g>'
    return bolt(182, 20, 0) + screen + button + flipped + bolt(326, 96, 1.2)


SCENE_CSS = """
.eyes{animation:blink 5s step-end infinite;transform-box:fill-box;transform-origin:center}
.lamp{animation:lamp 2.4s ease-in-out infinite}
.wave{animation:wave 1.2s ease-in-out infinite alternate}
.nod{animation:bob 1.8s ease-in-out infinite alternate}
.sway{animation:sway 2.6s ease-in-out infinite alternate}
.bob{animation:bob 1.5s ease-in-out infinite alternate}
.crawl{animation:crawl 6s linear infinite}.lens{animation:lens 6s ease-in-out infinite}
.alarm,.pop,.zap{animation:lamp 1.5s ease-in-out infinite}.pop{animation-name:pop}
.drop{animation:drop 6s ease-in-out infinite}.train{animation:train 6s ease-in-out infinite}
.water{animation:water 1s linear infinite}.needle{animation:needle 6s ease-in-out infinite}
.turn{animation:turn 6s ease-in-out infinite}.twist{animation:sway 1.4s ease-in-out infinite alternate}
.drip{opacity:0;animation:drip 6s ease-in infinite}
.sweep{animation:spin 4s linear infinite}.ring{transform-box:fill-box;transform-origin:center;animation:ring 2s ease-out infinite}
.grow{animation:grow 6s ease-out infinite}.surge{animation:surge 6s ease-in-out infinite}
.press{animation:press 6s ease-in-out infinite}.poke{animation:poke 6s ease-in-out infinite}
@keyframes blink{0%,100%{transform:none}95%{transform:scaleY(.15)}98%{transform:none}}
@keyframes lamp{50%{opacity:.35}}
@keyframes wave{from{transform:rotate(-14deg)}to{transform:rotate(16deg)}}
@keyframes bob{from{transform:translateY(1.5px)}to{transform:translateY(-3px)}}
@keyframes sway{from{transform:rotate(-12deg)}to{transform:rotate(14deg)}}
@keyframes crawl{0%{transform:translateX(-140px)}45%,90%{transform:none}91%{transform:scale(0)}99%{transform:translateX(-140px) scale(0)}100%{transform:translateX(-140px)}}
@keyframes lens{0%{transform:translate(-40px,-66px)}25%{transform:translate(-118px,-18px)}50%,90%{transform:none}100%{transform:translate(-40px,-66px)}}
@keyframes pop{50%{transform:scale(1.15)}}
@keyframes drop{0%,12%{transform:translateY(-60px);opacity:0}24%{transform:none;opacity:1}29%{transform:translateY(-9px)}34%,94%{transform:none;opacity:1}100%{opacity:0}}
@keyframes train{0%{transform:translateX(-310px)}35%,60%{transform:none}100%{transform:translateX(310px)}}
@keyframes water{to{stroke-dashoffset:-18}}
@keyframes needle{0%,30%{transform:rotate(-138deg)}36%{transform:rotate(-128deg)}42%{transform:rotate(-142deg)}62%,94%{transform:none}100%{transform:rotate(-138deg)}}
@keyframes turn{0%,30%{transform:none}38%{transform:rotate(-26deg)}44%{transform:none}52%{transform:rotate(-26deg)}58%,100%{transform:none}}
@keyframes drip{0%{opacity:0;transform:translateY(-14px)}6%{opacity:1}16%{opacity:0;transform:translateY(20px)}17%{opacity:0;transform:translateY(-14px)}23%{opacity:1}33%,100%{opacity:0;transform:translateY(20px)}}
@keyframes spin{to{transform:rotate(360deg)}}
@keyframes ring{from{transform:scale(1);opacity:1}to{transform:scale(3.4);opacity:0}}
@keyframes grow{0%{transform:scaleY(0)}20%,94%{transform:none}100%{transform:scaleY(0)}}
@keyframes surge{0%,38%{transform:scaleY(.23)}55%,92%{transform:none}100%{transform:scaleY(.23)}}
@keyframes press{0%,30%{transform:none}35%{transform:translateY(13px)}42%,100%{transform:none}}
@keyframes poke{0%{transform:translateY(-18px)}30%{transform:none}35%{transform:translateY(-13px)}42%{transform:none}100%{transform:translateY(-18px)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}"""
