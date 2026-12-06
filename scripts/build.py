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


# ------------------------------------------------------------------ header
NAME = "Sriyan Bodla"
PREFIX = "building better "
WORDS = ["healthcare", "education", "lives"]
META = ["Junior at Emerson High School", "McKinney, TX"]


def header():
    W, H = 1200, 380
    x0, size = 72, 30
    cw = size * MONO_ADV
    wx = x0 + cw * 2 + mono_w(PREFIX, size)              # "> " then the prefix
    slot, n = 4.0, len(WORDS)
    total = slot * n
    parts = []
    for i, word in enumerate(WORDS):
        # one slot per word: type it, hold, delete it. Discrete steps = one character at a time.
        steps, times = [], []
        t0 = i * slot
        type_end, hold_end, del_end = t0 + 1.0, t0 + 3.1, t0 + 3.5
        steps.append(0); times.append(0.0)
        for k in range(1, len(word) + 1):
            steps.append(k); times.append(t0 + (type_end - t0) * k / len(word))
        for k in range(len(word) - 1, -1, -1):
            steps.append(k); times.append(hold_end + (del_end - hold_end) * (len(word) - k) / len(word))
        if times[-1] < total:
            steps.append(0); times.append(total)
        kt = ";".join(f"{t / total:.4f}" for t in times)
        widths = ";".join(f"{s * cw:.1f}" for s in steps)
        parts.append((word, kt, widths, steps, times))

    # the cursor follows the typed text across all three words
    cur_t, cur_x = [], []
    for word, _, _, steps, times in parts:
        for s, t in zip(steps, times):
            cur_t.append(t); cur_x.append(wx + s * cw)
    pairs = sorted(set(zip(cur_t, cur_x)))
    dedup = []
    for t, x in pairs:
        if dedup and abs(dedup[-1][0] - t) < 1e-6:
            dedup[-1] = (t, x)
        else:
            dedup.append((t, x))
    if dedup[0][0] > 0:
        dedup.insert(0, (0.0, wx))
    if dedup[-1][0] < total:
        dedup.append((total, dedup[-1][1]))
    ckt = ";".join(f"{t / total:.4f}" for t, _ in dedup)
    cvals = ";".join(f"{x:.1f}" for _, x in dedup)

    mono_text = "> " + PREFIX + "".join(WORDS) + " · ".join(META)
    css = (font_face("Serif", "InstrumentSerif-Regular.woff2", NAME)
           + font_face("Mono", "DepartureMono-Regular.woff2", mono_text))
    clips, words = [], []
    for i, (word, kt, widths, _, _) in enumerate(parts):
        clips.append(f'<clipPath id="w{i}"><rect x="{wx:.1f}" y="{218}" height="48" width="0">'
                     f'<animate attributeName="width" dur="{total}s" repeatCount="indefinite" calcMode="discrete" '
                     f'keyTimes="{kt}" values="{widths}"/></rect></clipPath>')
        words.append(f'<text x="{wx:.1f}" y="252" class="m" fill="{INK}" clip-path="url(#w{i})">{escape(word)}</text>')
    meta = '<tspan fill="#5a534d">  ·  </tspan>'.join(f'<tspan>{escape(m)}</tspan>' for m in META)
    underline = "M74 168 C 220 160, 380 176, 560 166 S 660 160, 686 164"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{NAME}: building better healthcare, education, lives">
<style>{css}
.s{{font-family:'Serif',Georgia,serif}} .m{{font-family:'Mono',ui-monospace,monospace;font-size:{size}px}}
.blink{{animation:b 1.05s steps(1) infinite}} @keyframes b{{50%{{opacity:0}}}}
.pen{{stroke-dasharray:700;stroke-dashoffset:700;animation:pen 1.4s .3s cubic-bezier(.6,0,.2,1) forwards}} @keyframes pen{{to{{stroke-dashoffset:0}}}}
</style>
<defs>{"".join(clips)}
<pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r="1" fill="#2a2725"/></pattern></defs>
<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="22" fill="{NIGHT}" stroke="{EDGE}"/>
<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="22" fill="url(#dots)" opacity=".55"/>
<text x="68" y="148" class="s" font-size="112" fill="{CREAM}" letter-spacing="-1">{NAME}</text>
<path class="pen" d="{underline}" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>
<text x="{x0}" y="252" class="m"><tspan fill="{INK}">&gt;</tspan><tspan fill="{SOFT}"> {escape(PREFIX)}</tspan></text>
{"".join(words)}
<rect class="blink" x="{wx:.1f}" y="226" width="{cw * .62:.1f}" height="32" fill="{INK}"><animate attributeName="x" dur="{total}s" repeatCount="indefinite" calcMode="discrete" keyTimes="{ckt}" values="{cvals}"/></rect>
<text x="{x0}" y="322" class="m" font-size="18" fill="{DIM}" style="font-size:18px">{meta}</text>
</svg>'''


# ------------------------------------------------------------------ sakura desk scene
# A little picture of the desk itself: a torii holding a terminal with four Claude tabs on screen at
# once (tab bar with a folded group underneath), petals drifting across, a pixel bonsai, and the
# prompt cards that pop into the corner and get answered.
SAKURA, SAKURA_DEEP, LACQUER, KASAGI = "#f4b6cc", "#e48aa8", "#ac3428", "#2c1e20"
PANES = ["solace", "euphoria", "outreach", "deca"]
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
    texts = "".join(PANES) + CAPTION + BAR_TEXT + "".join(c[0] + c[1] + c[2] + "".join(c[3]) for c in (CARD1, CARD2))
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
    o.append(f'<rect x="{tx0 - 34}" y="62" width="{tx1 - tx0 + 68}" height="16" rx="3" fill="{KASAGI}"/>')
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
        for k in range(5):
            lw = 60 + r() * (pw - 110)
            ly = y + 40 + k * 21
            t0, t1 = (i * .9 + k * 1.2) % 9, ((i * .9 + k * 1.2) % 9) + .7
            o.append(f'<rect x="{x + 14}" y="{ly}" height="8" rx="2" fill="{CREAM if k % 3 else INK}" opacity="{.55 if k % 3 else .8}" width="0">'
                     f'<animate attributeName="width" dur="10s" repeatCount="indefinite" '
                     f'keyTimes="0;{t0 / 10:.3f};{t1 / 10:.3f};.95;1" values="0;0;{lw:.0f};{lw:.0f};0"/></rect>')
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
