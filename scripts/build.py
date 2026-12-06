"""Builds the profile's SVGs (assets/header.svg, assets/desk.svg) in the colors and fonts of
sriyanbodla.vercel.app. Fonts are subset to the characters used and embedded, so GitHub shows them
exactly (an SVG shown as an image can't load outside files). Run with a Python that has fontTools:

    ~/anaconda3/bin/python scripts/build.py

Fonts: Instrument Serif and Departure Mono, both SIL Open Font License.
"""
import base64, io, os
from xml.sax.saxutils import escape

from fontTools.subset import Options, Subsetter
from fontTools.ttLib import TTFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "assets")

NIGHT, DEEP, EDGE = "#1f1f1f", "#171717", "#2d2a28"
INK, PAPER, CREAM = "#d04b3a", "#f5e1cd", "#efe3d3"
SOFT, DIM = "#c9bcae", "#8c847c"
MONO_ADV = 350 / 550                      # Departure Mono advance, in em


def font_face(family, file, text):
    font = TTFont(os.path.join(HERE, "fonts", file))
    opts = Options()
    opts.flavor = "woff2"
    opts.layout_features = ["*"]
    sub = Subsetter(options=opts)
    sub.populate(text=text + " ")
    sub.subset(font)
    buf = io.BytesIO()
    font.flavor = "woff2"
    font.save(buf)
    data = base64.b64encode(buf.getvalue()).decode()
    return f"@font-face{{font-family:'{family}';src:url(data:font/woff2;base64,{data}) format('woff2');}}"


def mono_w(text, size):
    return len(text) * size * MONO_ADV


# ------------------------------------------------------------------ header (sketchbook page)
NAME = "Sriyan Bodla"
LEAD = "Building better"
WORDS = ["healthcare", "education", "lives"]
META = ["Junior at Emerson High School", "McKinney, TX"]
PAGE_INK = "#2b2420"
SKY = [
    "M0 96H106",                                                     # ground
    "M2 96V80H10V96",                                                # low block
    "M12 96V40H22V96M15 46V90M19 46V90",                             # Aon: tall plain slab
    "M25 96L28.5 30H36.5L40 96M28 40L37 56L29 72L38.5 88M37 40L28 56L36 72L26.5 88",  # Hancock, X bracing
    "M30.5 30V13M34.5 30V15",                                        # Hancock antennas
    "M42 96V64H51V96",                                               # mid block
    "M53 96V48H58V34H62V22H72V34H76V48H78V96",                       # Willis, stepped
    "M64 22V5M70 22V8",                                              # Willis antennas
    "M80 96V54H82.5V44H85V34L86.5 20L88 34V44H90.5V54H93V96",        # Trump, setbacks to a spire
    "M95 96V72H104V96",                                              # low block
    "M6 101h10M24 101h14M48 101h8M66 101h16M90 101h10M14 105h8M40 105h12M74 105h10",  # water
    "M8 20q2.5-3 5 0q2.5-3 5 0M42 12q2-2.4 4 0q2-2.4 4 0",           # birds
    "M0 110H106",                                                    # label rule
]
FACE = ["M26 46c-.8 15 9 26.4 22.6 26.2C62 72 71.4 60.6 70.4 45.6",
        "M25.6 44.6c-4-1.8-5.6 6.6-.4 8.4M70.8 44.4c4-1.6 5.4 6.8.2 8.4",
        "M24.6 42c-6-4-2.6-13 3.8-11.4-2.6-6.8 5.6-11.4 9.8-6.2 1.2-6.6 10.4-7.6 12.4-1.6 3-5.4 11.4-3.2 10.8 3 5.8-2 10 4.4 6.6 9 5.4 1.4 5.4 8.6.6 10.4",
        "M33.2 37.4c2.4 2 5.4 1.6 7.2-.8M47.2 35c2 2.4 5.4 2.4 7.4.2",
        "M40.4 60.2c4.6 4.4 11.4 4.4 15.6-.4"]


def text_w(file, text, size):
    font = TTFont(os.path.join(HERE, "fonts", file))
    cmap, hmtx, upm = font.getBestCmap(), font["hmtx"], font["head"].unitsPerEm
    return sum(hmtx[cmap[ord(c)]][0] for c in text) * size / upm


# the site's nav doodles (hi bubble, browser window, pixel heart), drawn in ink on the page
DOODLES = [
    (712, 62, 1.7, -8, ["M5.4 5.2c9.6-1.4 19.6-1.2 29.4.4 1 5.2.8 10.6-.4 15.8-5.6.8-11.2 1-16.8.6l-5.8 5.4.6-5.8c-2.4-.2-4.8-.6-7-1.2-1-5-.9-10.2 0-15.2z",
                         "M13.2 9.8v8.2M13.4 13.8c2.2-2.2 5-1.6 5 1.2v3M23 13.4v4.6M23 9.6v.4M28.4 9.2l-.2 6M28.2 18.4v.3"], 1.4),
    (742, 296, 1.5, -6, ["M5.2 10.4c9.8-.8 19.8-.8 29.8.2.6 5.8.5 11.6-.3 17.4-9.8.6-19.6.5-29.3-.3-.6-5.8-.6-11.6-.2-17.3z",
                         "M14.4 10.2c-.4-4.2.6-6 3.2-6.2l5.2.1c2.4.3 3.2 2 2.9 6.1M5.4 17.6c9.8 2.2 19.6 2.1 29.4-.2M18.2 17.4v3.4h3.8v-3.3"], 2.2),
    (640, 52, 1.3, 0, ["M10 2c.6 5 2.2 6.8 7 7.6-4.8.8-6.4 2.6-7 7.6-.6-5-2.2-6.8-7-7.6 4.8-.8 6.4-2.6 7-7.6z"], 1.2),
    (0, 0, 1, 0, ["M738 104c-6 22-30 34-62 30", "M686 124l-11 10 14 5"], 1.6),
    (902, 282, 1.9, 5, ["M4.8 5.2c10.2-.8 20.4-.7 30.6.3.7 7 .6 14-.3 21-10 .7-20.1.6-30.1-.3-.7-7-.7-14-.2-21z",
                         "M5 11.4c10.1.5 20.2.5 30.3-.1M8.6 8.3v.3M12 8.3v.3M18.4 15.6l1 9 2.4-3 3.8-.4z"], 1.8),
]
HEART = "M10 4h8v4h4V4h8v4h4v8h-4v4h-4v4h-4v4h-4v-4h-4v-4h-4v-4H6V8h4z"


def doodle_svg():
    out = []
    for x, y, sc, rot, paths, delay in DOODLES:
        body = "".join(f'<path class="draw" style="animation-delay:{delay + .25 * i:.2f}s" pathLength="1" d="{d}"/>' for i, d in enumerate(paths))
        out.append(f'<g transform="translate({x} {y}) rotate({rot}) scale({sc})" fill="none" stroke="{INK}" '
                   f'stroke-width="{2.2 / sc * 1.3:.2f}" stroke-linecap="round" stroke-linejoin="round">{body}</g>')
    out.append(f'<g class="pop" transform="translate(826 318) rotate(-10) scale(1.15)"><path d="{HEART}" fill="{INK}"/></g>')
    return "".join(out)


def header():
    W, H = 1200, 430
    slot = 3.4
    total = slot * len(WORDS)
    size = 58
    lead_x, base = 132, 278
    word_x = lead_x + text_w("InstrumentSerif-Italic.woff2", LEAD + " ", size) + 4

    words = []
    for i, word in enumerate(WORDS):
        t0 = i * slot
        f = lambda t: f"{max(0, min(t, total)) / total:.4f}"
        keys = ["0", f(t0), f(t0 + .3), f(t0 + slot - .35), f(t0 + slot - .05), "1"]
        op = "0;0;1;1;0;0"
        dy = "14;14;0;0;-8;-8"
        words.append(
            f'<text x="{word_x:.1f}" y="{base}" class="si" font-size="{size}" fill="{INK}" opacity="0">{escape(word)}'
            f'<animate attributeName="opacity" dur="{total}s" repeatCount="indefinite" keyTimes="{";".join(keys)}" values="{op}"/>'
            f'<animateTransform attributeName="transform" type="translate" additive="sum" dur="{total}s" repeatCount="indefinite" '
            f'keyTimes="{";".join(keys)}" values="{";".join("0 " + v for v in dy.split(";"))}" calcMode="spline" '
            f'keySplines="0 0 1 1;.2 .8 .2 1;0 0 1 1;.6 0 .8 .4;0 0 1 1"/></text>')
    meta = '<tspan fill="#b9a493">  ·  </tspan>'.join(f'<tspan>{escape(m)}</tspan>' for m in META)
    css = (font_face("Serif", "InstrumentSerif-Regular.woff2", NAME)
           + font_face("SerifI", "InstrumentSerif-Italic.woff2", LEAD + "".join(WORDS))
           + font_face("Mono", "DepartureMono-Regular.woff2", " · ".join(META) + "CHICAGO"))
    cyc = 11.0
    sky = []
    for i, d in enumerate(SKY):
        a, b = (.4 + i * .42) / cyc, (.4 + i * .42 + .55) / cyc
        sky.append(f'<path pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" d="{d}">'
                   f'<animate attributeName="stroke-dashoffset" dur="{cyc}s" repeatCount="indefinite" '
                   f'keyTimes="0;{a:.4f};{b:.4f};{9.6 / cyc:.4f};1" values="1;1;0;0;1"/></path>')
    face = "".join(sky)
    # postage stamp: cream card with bites taken out of its edges
    sx, sy, sw, sh = 880, 92, 128, 150
    bites = "".join(f'<circle cx="{sx + k * 12.8:.1f}" cy="{y}" r="4.2"/>' for k in range(11) for y in (sy, sy + sh))
    bites += "".join(f'<circle cx="{x}" cy="{sy + k * 12.5:.1f}" r="4.2"/>' for k in range(13) for x in (sx, sx + sw))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{NAME}: building better healthcare, education, lives">
<style>{css}
.s{{font-family:'Serif',Georgia,serif}} .si{{font-family:'SerifI','Serif',Georgia,serif;font-style:italic}} .m{{font-family:'Mono',ui-monospace,monospace}}
.open{{transform-origin:600px 215px;animation:open 1.1s cubic-bezier(.2,.8,.2,1) both}} @keyframes open{{from{{opacity:0;transform:translateY(18px) rotate(-3deg)}}}}
.draw{{stroke-dasharray:1;stroke-dashoffset:1;animation:draw .9s cubic-bezier(.6,0,.3,1) forwards}} @keyframes draw{{to{{stroke-dashoffset:0}}}}
.pop{{opacity:0;animation:pop .4s 2.3s cubic-bezier(.3,1.7,.5,1) forwards}} @keyframes pop{{to{{opacity:1}}}}
.stamp{{transform-origin:944px 167px;animation:stamp .5s .9s cubic-bezier(.3,1.6,.5,1) both}} @keyframes stamp{{from{{opacity:0;transform:scale(1.5) rotate(-12deg)}}}}
</style>
<defs>
<filter id="leather" x="0" y="0" width="100%" height="100%"><feTurbulence type="turbulence" baseFrequency=".018 .026" numOctaves="3" seed="11"/>
<feDiffuseLighting surfaceScale="5" diffuseConstant="1.05" lighting-color="#fff"><feDistantLight azimuth="225" elevation="58"/></feDiffuseLighting>
<feComposite in2="SourceGraphic" operator="arithmetic" k1="1"/></filter>
<pattern id="grid" width="30" height="30" patternUnits="userSpaceOnUse"><path d="M30 0H0V30" fill="none" stroke="#c3bfd3" stroke-width="1.4"/></pattern>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1"><stop offset=".12" stop-color="#fff"/><stop offset=".72" stop-color="#fff" stop-opacity="0"/></linearGradient>
<mask id="gridfade"><rect x="0" y="0" width="{W}" height="{H}" fill="url(#fade)"/></mask>
<pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r="1" fill="#2a2725"/></pattern>
<filter id="shadow" x="-10%" y="-10%" width="120%" height="130%"><feDropShadow dx="0" dy="14" stdDeviation="14" flood-color="#000" flood-opacity=".45"/></filter>
</defs>
<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="22" fill="{NIGHT}" stroke="{EDGE}"/>
<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="22" fill="url(#dots)" opacity=".55"/>
<g class="open"><g transform="rotate(-1.2 600 215)">
  <rect x="58" y="30" width="1084" height="368" rx="16" fill="{INK}" filter="url(#shadow)"/>
  <rect x="58" y="30" width="1084" height="368" rx="16" fill="{INK}" filter="url(#leather)"/>
  <path d="M76 384 H1124" stroke="#e8d3bf" stroke-width="3"/><path d="M78 389 H1122" stroke="#dcc5af" stroke-width="2"/>
  <rect x="74" y="44" width="1052" height="338" rx="6" fill="{PAPER}"/>
  <rect x="74" y="44" width="1052" height="338" rx="6" fill="url(#grid)" mask="url(#gridfade)"/>
  <path d="M1056 44 V420 l-13 -12 -13 12 V44 Z" fill="#b23a2b"/>
  <text x="126" y="176" class="s" font-size="112" fill="{PAGE_INK}" letter-spacing="-1">{NAME}</text>
  <text x="{lead_x}" y="{base}" class="si" font-size="{size}" fill="{PAGE_INK}">{LEAD}</text>
  {"".join(words)}
  <text x="{lead_x + 2}" y="346" class="m" font-size="17" fill="#9a5a48">{meta}</text>
  {doodle_svg()}
  <g class="stamp"><g transform="rotate(7 944 167)">
    <rect x="{sx}" y="{sy}" width="{sw}" height="{sh}" fill="#fbf7ee"/>
    <g fill="{PAPER}">{bites}</g>
    <rect x="{sx + 11}" y="{sy + 11}" width="{sw - 22}" height="{sh - 22}" fill="none" stroke="{INK}" stroke-width="2"/>
    <g transform="translate({sx + 11} {sy + 11})" fill="none" stroke="{INK}" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">{face}</g>
    <text x="{sx + sw / 2}" y="{sy + sh - 17}" class="m" font-size="12" fill="{INK}" text-anchor="middle" letter-spacing="1">CHICAGO</text>
    <rect x="{sx + 34}" y="{sy - 12}" width="60" height="22" fill="#e9b8a4" opacity=".72" transform="rotate(-17 {sx + 64} {sy - 1})"/>
  </g></g>
</g></g>
</svg>'''


# ------------------------------------------------------------------ sakura desk scene
# A little picture of the desk itself: a torii holding a terminal with four Claude tabs on screen at
# once (tab bar with a folded group underneath), petals drifting across, a pixel bonsai, and the
# prompt cards that pop into the corner and get answered.
SAKURA, SAKURA_DEEP, LACQUER, KASAGI = "#f4b6cc", "#e48aa8", "#ac3428", "#2c1e20"
PANES = ["solace", "euphoria", "outreach", "deca"]
PANE_LINES = [
    ["> tighten the triage card spacing", "  read  src/triage/Card.tsx", "  edit  Card.tsx  +12 -4", "  → 48 tests passed"],
    ["> add a lesson on compound interest", "  write lessons/compound.md", "  → build passed"],
    ["> draft replies for the waiting list", "  read  people.json", "  → 3 drafts ready to review"],
    ["> quiz me on promotion PIs", "  PR:247  explain public relations"],
]
CARD1 = ("Claude · solace", "Wants to run a command", "npm run build", ["Allow", "Deny", "Open chat"])
CARD2 = ("Claude · outreach", "Has a question for you", "Which layout?", ["Side by side", "Stacked", "Grid"])
CAPTION = "every tab is its own claude code, inside a living terminal. prompts pop up as cards you answer from anywhere."
BAR_TEXT = "research +2" + "1 solace2 euphoria3 outreach4 deca" + "+ claude+ shellview manytabsterminal only"


def rng(seed):
    x = seed

    def nxt():
        nonlocal x
        x = (x * 1103515245 + 12345) & 0x7FFFFFFF
        return x / 0x7FFFFFFF
    return nxt


def desk():
    W, H = 1200, 640
    texts = "".join(PANES) + "".join("".join(l) for l in PANE_LINES) + CAPTION + BAR_TEXT + "".join(c[0] + c[1] + c[2] + "".join(c[3]) for c in (CARD1, CARD2))
    css = font_face("Mono", "DepartureMono-Regular.woff2", texts)
    o = []
    # sky: dusk fading down, a few pixel stars and a moon
    o.append('<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">'
             '<stop offset="0" stop-color="#1b1622"/><stop offset=".65" stop-color="#2a1d27"/><stop offset="1" stop-color="#3a2530"/></linearGradient>'
             f'<clipPath id="frame"><rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="22"/></clipPath></defs>')
    o.append(f'<g clip-path="url(#frame)"><rect width="{W}" height="{H}" fill="url(#sky)"/>')
    r = rng(7)
    for _ in range(38):
        x, y = int(r() * W), int(r() * 300)
        o.append(f'<rect x="{x}" y="{y}" width="3" height="3" fill="{CREAM}" opacity="{.15 + r() * .45:.2f}">'
                 f'<animate attributeName="opacity" values=".1;.7;.1" dur="{3 + r() * 4:.1f}s" begin="{r() * 4:.1f}s" repeatCount="indefinite"/></rect>')
    o.append(f'<circle cx="1110" cy="300" r="30" fill="{PAPER}" opacity=".92"/><circle cx="1122" cy="293" r="26" fill="#2a1d27" opacity=".25"/>')
    # ground: a dark deck under everything
    o.append(f'<rect x="0" y="560" width="{W}" height="80" fill="#1a1316"/><rect x="0" y="560" width="{W}" height="3" fill="#3a2a30"/>')

    # pixel bonsai on the right
    s = 9
    for (x, y, w, h, c) in ((958, 532, 120, 28, "#5a3a2e"), (950, 524, 136, 10, "#7a4e3c")):
        o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>')
    trunk = [(1012, 515), (1006, 497), (1003, 479), (1012, 461), (1021, 452), (1030, 443), (994, 470), (985, 461)]
    for x, y in trunk:
        o.append(f'<rect x="{x}" y="{y}" width="{s * 2}" height="{s * 2}" fill="#4a2f28"/>')
    r = rng(21)
    for cx, cy, n in ((1036, 420, 26), (978, 440, 18), (1070, 444, 14), (1004, 400, 16)):
        for _ in range(n):
            x = cx + int((r() - .5) * 70) // s * s
            y = cy + int((r() - .5) * 44) // s * s
            col = SAKURA if r() > .35 else SAKURA_DEEP if r() > .3 else "#ffd9e6"
            o.append(f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="{col}"/>')

    # the torii and the terminal it holds
    tx0, tx1, ty0, ty1 = 92, 812, 104, 548
    L, R = tx0 - 44, tx1 + 44                                  # kasagi: the top beam, ends swept up
    o.append(f'<path d="M{L} 52 Q{L + 40} 64 {L + 90} 64 H{R - 90} Q{R - 40} 64 {R} 52 L{R - 6} 74 H{L + 6} Z" fill="{KASAGI}"/>')
    o.append(f'<path d="M{L} 52 Q{L + 40} 64 {L + 90} 64 H{R - 90} Q{R - 40} 64 {R} 52" fill="none" stroke="#5a3a3e" stroke-width="2"/>')
    o.append(f'<rect x="{(tx0 + tx1) / 2 - 26}" y="74" width="52" height="30" fill="{KASAGI}"/>')
    o.append(f'<rect x="{tx0 - 20}" y="78" width="{tx1 - tx0 + 40}" height="14" fill="{LACQUER}"/>')
    for px in (tx0 - 12, tx1 - 10):
        o.append(f'<rect x="{px}" y="92" width="22" height="468" fill="{LACQUER}"/><rect x="{px}" y="92" width="6" height="468" fill="#c94a3a"/>')
    o.append(f'<rect x="{tx0 + 10}" y="{ty0 - 8}" width="{tx1 - tx0 - 20}" height="{ty1 - ty0 + 8}" rx="4" fill="#141214"/>')

    # four panes at once (view many), each with lines typing in
    gx, gy, gw, gh = tx0 + 22, ty0 + 6, tx1 - tx0 - 44, 330
    pw, ph = (gw - 10) / 2, (gh - 10) / 2
    r = rng(3)
    for i, name in enumerate(PANES):
        x = gx + (i % 2) * (pw + 10)
        y = gy + (i // 2) * (ph + 10)
        active = i == 0
        o.append(f'<rect x="{x}" y="{y}" width="{pw}" height="{ph}" rx="5" fill="#1b181a" stroke="{SAKURA if active else "#332b2f"}" stroke-width="{1.4 if active else 1}"/>')
        o.append(f'<text x="{x + 14}" y="{y + 22}" class="m" font-size="13" fill="{SAKURA if active else DIM}">{name}</text>')
        for k, line in enumerate(PANE_LINES[i]):
            ly = y + 50 + k * 22
            lw = mono_w(line, 12.5) + 4
            t0 = (i * .7 + k * 1.3) % 8
            t1 = t0 + .25 + len(line) * .022                       # typed at a steady speed
            col = CREAM if line.startswith(">") else "#9fd3a6" if "→" in line else DIM
            cid = f"ln{i}{k}"
            o.append(f'<clipPath id="{cid}"><rect x="{x + 12}" y="{ly - 13}" height="18" width="0">'
                     f'<animate attributeName="width" dur="10s" repeatCount="indefinite" calcMode="linear" '
                     f'keyTimes="0;{t0 / 10:.3f};{t1 / 10:.3f};.95;1" values="0;0;{lw:.0f};{lw:.0f};0"/></rect></clipPath>')
            o.append(f'<text x="{x + 14}" y="{ly}" class="m" font-size="12.5" fill="{col}" xml:space="preserve" clip-path="url(#{cid})">{escape(line)}</text>')
        if active:
            o.append(f'<rect x="{x + 14}" y="{y + ph - 26}" width="9" height="15" fill="{SAKURA}"><animate attributeName="opacity" values="1;0;1" dur="1.1s" calcMode="discrete" repeatCount="indefinite"/></rect>')

    # the tab bar, the button row and the sill, like the real desk
    by = gy + gh + 14
    o.append(f'<rect x="{gx}" y="{by}" width="{gw}" height="28" fill="#241a20"/>')
    x = gx + 8
    o.append(f'<rect x="{x}" y="{by + 4}" width="{mono_w("research +2", 13) + 16:.0f}" height="20" rx="3" fill="#c8b6ff"/>')
    o.append(f'<text x="{x + 8}" y="{by + 18.5}" class="m" font-size="13" fill="#1c1419">research +2</text>')
    x += mono_w("research +2", 13) + 28
    for j, t in enumerate(["1 solace", "2 euphoria", "3 outreach", "4 deca"]):
        w = mono_w(t, 13) + 18
        if j == 0:
            o.append(f'<rect x="{x - 4}" y="{by + 2}" width="{w:.0f}" height="24" fill="#4a2f3d"/>')
        o.append(f'<text x="{x + 5}" y="{by + 18.5}" class="m" font-size="13" fill="{"#ffe3ee" if j == 0 else "#cdb8c2"}">{t}</text>')
        x += w + 8
    by2 = by + 34
    x = gx + 8
    for t, c in (("+ claude", SAKURA), ("+ shell", "#a8d8c8"), ("view many", "#96c4f0"), ("tabs", "#e0c48c")):
        label = f"[ {t} ]"
        o.append(f'<text x="{x}" y="{by2 + 12}" class="m" font-size="13" fill="{c}">{label}</text>')
        x += mono_w(label, 13) + 14
    o.append(f'<rect x="{tx0 - 20}" y="{ty1 + 2}" width="{tx1 - tx0 + 40}" height="14" fill="{LACQUER}"/>')
    o.append(f'<rect x="{tx0 + 30}" y="{ty1 + 2}" width="{mono_w(" terminal only ", 11) + 8:.0f}" height="14" fill="#78161c"/>')
    o.append(f'<text x="{tx0 + 34}" y="{ty1 + 13}" class="m" font-size="11" fill="#ffeee0"> terminal only </text>')

    # petals drifting across everything
    r = rng(11)
    for i in range(22):
        sx = -60 + r() * (W + 120)
        dur = 7 + r() * 6
        o.append(f'<rect x="-4" y="-4" width="8" height="8" rx="2" fill="{SAKURA if r() > .4 else "#ffd9e6"}" opacity=".9" transform="rotate(45)">'
                 f'<animateMotion dur="{dur:.1f}s" begin="-{r() * dur:.1f}s" repeatCount="indefinite" rotate="auto" '
                 f'path="M{sx:.0f},-20 C{sx + 80:.0f},180 {sx - 120:.0f},380 {sx - 60:.0f},{H + 20}"/></rect>')

    # prompt cards popping into the top-right corner, one answered after the other
    cx, cy, cw = 852, 34, 316
    total = 12.0
    for n, (title, sub, body, buttons) in enumerate((CARD1, CARD2)):
        t_in, t_out = (0.8, 5.4) if n == 0 else (6.8, 11.4)
        t_click = t_out - 0.9
        kt = f"0;{t_in / total:.3f};{(t_in + .35) / total:.3f};{t_out / total:.3f};{(t_out + .35) / total:.3f};1"
        question = n == 1
        ch = 150 if not question else 206
        g = [f'<g opacity="0"><animate attributeName="opacity" dur="{total}s" repeatCount="indefinite" keyTimes="{kt}" values="0;0;1;1;0;0"/>'
             f'<animateTransform attributeName="transform" type="translate" dur="{total}s" repeatCount="indefinite" keyTimes="{kt}" values="40 0;40 0;0 0;0 0;40 0;40 0"/>',
             f'<rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="14" fill="#1d1a1c" stroke="{SAKURA}" stroke-opacity=".45"/>',
             f'<text x="{cx + 18}" y="{cy + 30}" class="m" font-size="14" fill="{CREAM}">{escape(title)}</text>',
             f'<text x="{cx + 18}" y="{cy + 54}" class="m" font-size="13" fill="{SAKURA}">{escape(sub)}</text>',
             f'<text x="{cx + 18}" y="{cy + 80}" class="m" font-size="13" fill="#d9cfc6">{escape(body)}</text>']
        if not question:
            bx = cx + 18
            for k, b in enumerate(buttons):
                bw_ = mono_w(b, 12.5) + 22
                fill = SAKURA if k == 0 else "#2b2629"
                g.append(f'<rect x="{bx:.0f}" y="{cy + 100}" width="{bw_:.0f}" height="28" rx="7" fill="{fill}">'
                         + (f'<animate attributeName="fill" dur="{total}s" repeatCount="indefinite" calcMode="discrete" keyTimes="0;{t_click / total:.3f};{(t_click + .5) / total:.3f}" values="{SAKURA};#ffffff;{SAKURA}"/>' if k == 0 else "")
                         + '</rect>')
                g.append(f'<text x="{bx + 11:.0f}" y="{cy + 118.5}" class="m" font-size="12.5" fill="{"#1c1419" if k == 0 else CREAM}">{escape(b)}</text>')
                bx += bw_ + 8
        else:
            for k, b in enumerate(buttons):
                yy = cy + 98 + k * 34
                g.append(f'<rect x="{cx + 18}" y="{yy}" width="{cw - 36}" height="28" rx="7" fill="#2b2629">'
                         + (f'<animate attributeName="fill" dur="{total}s" repeatCount="indefinite" calcMode="discrete" keyTimes="0;{t_click / total:.3f};{(t_click + .5) / total:.3f}" values="#2b2629;{SAKURA};#2b2629"/>' if k == 0 else "")
                         + '</rect>')
                g.append(f'<text x="{cx + 30}" y="{yy + 18.5}" class="m" font-size="12.5" fill="{CREAM}">{escape(b)}</text>')
        g.append("</g>")
        o.append("".join(g))

    o.append(f'<rect x="0" y="{H - 52}" width="{W}" height="52" fill="#141012" opacity=".85"/>')
    o.append(f'<text x="40" y="{H - 21}" class="m" font-size="14.5" fill="{DIM}">{escape(CAPTION)}</text></g>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Sakura Desk: four Claude Code tabs on screen at once inside a torii, petals falling, and prompt cards answered from the corner">
<style>{css} .m{{font-family:'Mono',ui-monospace,monospace}}</style>
{"".join(o)}
<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="22" fill="none" stroke="{EDGE}"/>
</svg>'''


# ------------------------------------------------------------------ link buttons
LINKS = [("site", "sriyanbodla.vercel.app"), ("linkedin", "LinkedIn"), ("devpost", "Devpost"),
         ("euphoria", "Euphoria"), ("solace", "Solace"), ("youtube", "YouTube @euphoriainv"), ("instagram", "Instagram @euphoria.inv")]


def pill(label, primary=False):
    size, padx = 15, 18
    w = round(mono_w(label + " ↗", size) + padx * 2)
    h = 38
    css = font_face("Mono", "DepartureMono-Regular.woff2", label + " ↗")
    bg, fg, edge = (INK, "#1a0f0c", INK) if primary else (NIGHT, CREAM, "#3a3532")
    tx = padx
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{escape(label)}">
<style>{css} .m{{font-family:'Mono',ui-monospace,monospace;font-size:{size}px}}</style>
<rect x=".75" y=".75" width="{w - 1.5}" height="{h - 1.5}" rx="{h / 2 - 1}" fill="{bg}" stroke="{edge}" stroke-width="1.5"/>
<text x="{tx}" y="{h / 2 + 5.5}" class="m" fill="{fg}">{escape(label)} <tspan fill="{fg if primary else INK}">↗</tspan></text>
</svg>'''


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    files = [("header.svg", header()), ("desk.svg", desk())]
    files += [(f"link-{key}.svg", pill(label, primary=key == "site")) for key, label in LINKS]
    for name, svg in files:
        assert "—" not in svg and "–" not in svg, f"dash in {name}"
        with open(os.path.join(OUT, name), "w") as fh:
            fh.write(svg)
        print(name, f"{len(svg) / 1024:.0f} KB")
