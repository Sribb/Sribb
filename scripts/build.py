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
META = ["McKinney, TX", "Founder of Euphoria and Solace", "Junior at Emerson High School"]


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


# ------------------------------------------------------------------ sakura desk diagram
TABS = ["euphoria", "solace", "outreach", "deca"]
LOG = [  # (from -> to, what), shown one after another, then the log starts over
    ("solace → you", "wants to run: npm run build"),
    ("you → solace", "allow"),
    ("euphoria → you", "has a plan ready for you"),
    ("you → euphoria", "approve"),
    ("outreach → you", "which layout? side by side, stacked, grid"),
    ("you → outreach", "side by side"),
    ("deca → you", "wants to edit: ent.district.json"),
    ("you → deca", "always allow"),
]
CAPTION = "every tab is its own claude code. a hook turns each prompt into a card in the corner, answered from anywhere."


def desk():
    W, H = 1200, 600
    css_text = "".join(TABS) + "tmux · sakura-homeprompt cardallow · deny · answer$ sakura-desk log" + "".join(a + b for a, b in LOG) + CAPTION
    css = font_face("Mono", "DepartureMono-Regular.woff2", css_text)
    out = []
    bx, by, bw, bh, gap = 56, 78, 142, 52, 12
    centers = []
    for i, t in enumerate(TABS):
        x = bx + i * (bw + gap)
        cx = x + bw / 2
        centers.append(cx)
        out.append(f'<rect x="{x}" y="{by}" width="{bw}" height="{bh}" rx="11" fill="{DEEP}" stroke="#34302d"/>')
        out.append(f'<circle cx="{x + 20}" cy="{by + bh / 2}" r="5" fill="{INK}"><animate attributeName="opacity" values="1;.25;1" dur="2.4s" begin="{i * .6}s" repeatCount="indefinite"/></circle>')
        out.append(f'<text x="{x + 34}" y="{by + bh / 2 + 6}" class="m" font-size="18" fill="{CREAM}">{t}</text>')
        out.append(f'<line x1="{cx}" y1="{by + bh}" x2="{cx}" y2="300" stroke="#3a3633" stroke-width="1.5"/>')
    bus_y, left, right = 300, bx, bx + 4 * bw + 3 * gap
    mid = (left + right) / 2
    out.append(f'<line x1="{left}" y1="{bus_y}" x2="{right}" y2="{bus_y}" stroke="#5a534d" stroke-width="2.5"/>')
    out.append(f'<text x="{left}" y="{bus_y - 12}" class="m" font-size="14" fill="{DIM}">tmux · sakura-home</text>')
    out.append(f'<line x1="{mid}" y1="{bus_y}" x2="{mid}" y2="430" stroke="#3a3633" stroke-width="1.5"/>')
    cw_, ch_ = 300, 78
    out.append(f'<rect x="{mid - cw_ / 2}" y="430" width="{cw_}" height="{ch_}" rx="13" fill="#1c1513" stroke="{INK}" stroke-width="1.6"/>')
    out.append(f'<text x="{mid}" y="464" text-anchor="middle" class="m" font-size="21" fill="{PAPER}">prompt card</text>')
    out.append(f'<text x="{mid}" y="490" text-anchor="middle" class="m" font-size="14" fill="{DIM}">allow · deny · answer</text>')
    # a request travels from a tab, along the bus, down to the card, in step with the log
    step = 2.0
    total = step * len(LOG)
    for i, (who, _) in enumerate(LOG):
        if not who.endswith("→ you"):
            continue
        tab = TABS.index(who.split(" →")[0])
        cx = centers[tab]
        path = f"M{cx},{by + bh} L{cx},{bus_y} L{mid},{bus_y} L{mid},430"
        t0 = i * step
        out.append(f'<circle r="5.5" fill="{INK}" opacity="0"><animateMotion dur="{total}s" repeatCount="indefinite" path="{path}" '
                   f'keyPoints="0;0;1;1" keyTimes="0;{t0 / total:.4f};{(t0 + 1.2) / total:.4f};1" calcMode="linear"/>'
                   f'<animate attributeName="opacity" dur="{total}s" repeatCount="indefinite" calcMode="discrete" '
                   f'keyTimes="0;{t0 / total:.4f};{(t0 + 1.3) / total:.4f}" values="0;1;0"/></circle>')
    # the log panel
    px, py, pw, ph = 690, 48, 462, 480
    out.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="14" fill="#141414" stroke="#2e2a27"/>')
    out.append(f'<text x="{px + 24}" y="{py + 38}" class="m" font-size="16" fill="{DIM}">$ sakura-desk log</text>')
    for i, (who, what) in enumerate(LOG):
        y = py + 82 + i * 50
        t0 = i * step / total
        vis = f'<animate attributeName="opacity" dur="{total}s" repeatCount="indefinite" calcMode="discrete" keyTimes="0;{t0:.4f};0.97" values="0;1;0"/>'
        out.append(f'<g opacity="0">{vis}'
                   f'<text x="{px + 24}" y="{y}" class="m" font-size="15" fill="{INK}">{escape(who)}</text>'
                   f'<text x="{px + 24}" y="{y + 21}" class="m" font-size="15" fill="{CREAM}">{escape(what)}</text></g>')
    out.append(f'<text x="56" y="{H - 34}" class="m" font-size="14.5" fill="{DIM}">{escape(CAPTION)}</text>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Sakura Desk: every tab is its own Claude Code, and each prompt becomes a card you answer from anywhere">
<style>{css} .m{{font-family:'Mono',ui-monospace,monospace}}</style>
<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="22" fill="{NIGHT}" stroke="{EDGE}"/>
{"".join(out)}
</svg>'''


# ------------------------------------------------------------------ link buttons
LINKS = [("site", "sriyanbodla.vercel.app"), ("linkedin", "LinkedIn"), ("devpost", "Devpost"),
         ("euphoria", "Euphoria"), ("solace", "Solace"), ("youtube", "YouTube @euphoriainv"), ("instagram", "Instagram @euphoria.inv")]


def pill(label, primary=False):
    size, padx = 15, 18
    w = round(mono_w(label + " ↗", size) + padx * 2 + 16)
    h = 38
    css = font_face("Mono", "DepartureMono-Regular.woff2", label + " ↗")
    bg, fg, edge = (INK, "#1a0f0c", INK) if primary else (NIGHT, CREAM, "#3a3532")
    dot = "" if primary else f'<circle cx="{padx}" cy="{h / 2}" r="3.5" fill="{INK}"/>'
    tx = padx + (0 if primary else 12)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{escape(label)}">
<style>{css} .m{{font-family:'Mono',ui-monospace,monospace;font-size:{size}px}}</style>
<rect x=".75" y=".75" width="{w - 1.5}" height="{h - 1.5}" rx="{h / 2 - 1}" fill="{bg}" stroke="{edge}" stroke-width="1.5"/>{dot}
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
