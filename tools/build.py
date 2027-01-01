"""Builds the SVG art in assets/ for the profile README.

GitHub shows README images through <img>, which can't load web fonts, so every
piece of text here is turned into outlines. The art then looks the same on
every machine, and text widths are measured instead of guessed.

Run from the repo root:
    uv run --python 3.12 --with fonttools --with uharfbuzz python tools/build.py

Numbers and copy live in the data blocks near the bottom. Edit, rerun, commit.
"""

import base64
import hashlib
import html
import io
import pathlib
import re
import urllib.request

import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

ROOT = pathlib.Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
BRAND = ROOT / "tools" / "brand"
FONT_CACHE = ROOT / "tools" / ".fonts"

FONT_URLS = {
    "grotesk": "https://raw.githubusercontent.com/google/fonts/main/ofl/spacegrotesk/SpaceGrotesk%5Bwght%5D.ttf",
    "mono": "https://raw.githubusercontent.com/google/fonts/main/ofl/jetbrainsmono/JetBrainsMono%5Bwght%5D.ttf",
}

# Palette
BG = "#0A0D14"
CARD = "#0E121B"
TILE = "#131826"
STROKE = "#1D2432"
TEXT = "#ECEFF5"
BODY = "#C3CAD8"
MUTED = "#8B94A7"
DIM = "#586174"
GOLD = "#FFB547"
EMBER = "#FF5A1F"
FLAME = "#FF3B30"
CYAN = "#00E5F2"
GREEN = "#3DDC97"


def num(v):
    s = f"{v:.1f}".rstrip("0").rstrip(".")
    return "0" if s == "-0" else s


GLYPHS = {}  # glyph outlines used by the SVG being built: id -> path data in font units


class Face:
    """One weight of a variable font, shaped with HarfBuzz and drawn as paths.

    Each glyph is defined once per SVG and placed with <use>, which keeps files small.
    """

    def __init__(self, family, weight):
        self.id = f"{family[0]}{weight // 100}"
        FONT_CACHE.mkdir(parents=True, exist_ok=True)
        path = FONT_CACHE / f"{family}.ttf"
        if not path.exists():
            urllib.request.urlretrieve(FONT_URLS[family], path)
        font = instantiateVariableFont(TTFont(path), {"wght": weight})
        data = io.BytesIO()
        font.save(data)
        self.glyphs = font.getGlyphSet()
        self.order = font.getGlyphOrder()
        self.upem = font["head"].unitsPerEm
        self.hb = hb.Font(hb.Face(hb.Blob(data.getvalue())))

    def shape(self, s, size, tracking=0.0):
        buf = hb.Buffer()
        buf.add_str(s)
        buf.guess_segment_properties()
        hb.shape(self.hb, buf, {"kern": True, "liga": True})
        scale = size / self.upem
        x, out = 0.0, []
        for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
            if info.codepoint == 0:
                raise ValueError(f"missing glyph in {s!r}")
            out.append((info.codepoint, x + pos.x_offset * scale, pos.y_offset * scale))
            x += pos.x_advance * scale + tracking
        return out, (x - tracking if out else 0.0)

    def width(self, s, size, tracking=0.0):
        return self.shape(s, size, tracking)[1]

    def glyph(self, gid):
        key = f"{self.id}_{gid}"
        if key not in GLYPHS:
            pen = SVGPathPen(self.glyphs, ntos=lambda v: str(round(v)))
            self.glyphs[self.order[gid]].draw(pen)
            GLYPHS[key] = pen.getCommands()
        return key if GLYPHS[key] else None

    def uses(self, s, size, x, y, tracking=0.0, anchor="start"):
        glyphs, w = self.shape(s, size, tracking)
        if anchor == "middle":
            x -= w / 2
        elif anchor == "end":
            x -= w
        k = f"{size / self.upem:.5f}".rstrip("0")
        out = []
        for gid, gx, gy in glyphs:
            key = self.glyph(gid)
            if key:
                out.append(f'<use href="#{key}" transform="matrix({k} 0 0 -{k} {num(x + gx)} {num(y - gy)})"/>')
        return "".join(out), w


BOLD = Face("grotesk", 700)
SEMI = Face("grotesk", 600)
REG = Face("grotesk", 400)
MONO = Face("mono", 500)
MONO_B = Face("mono", 700)


def text(face, s, size, x, y, fill, anchor="start", tracking=0.0, attrs=""):
    body, w = face.uses(s, size, x, y, tracking, anchor)
    return f'<g fill="{fill}"{attrs}>{body}</g>', w


def gradient_text(face, s, size, x, y, gradient, clip_id, tracking=0.0):
    """Text filled with one gradient across the whole word.

    A gradient set as the fill of the glyph <use>s would resolve inside each glyph's
    scaled coordinate system, so instead the glyphs clip a rect that carries it.
    """
    body, w = face.uses(s, size, x, y, tracking)
    return (
        f'<clipPath id="{clip_id}">{body}</clipPath>'
        f'<rect x="{num(x - size * 0.2)}" y="{num(y - size)}" width="{num(w + size * 0.4)}" height="{num(size * 1.3)}" '
        f'fill="url(#{gradient})" clip-path="url(#{clip_id})"/>'
    ), w


def wrap(face, s, size, max_w):
    lines, cur = [], ""
    for word in s.split():
        trial = f"{cur} {word}".strip()
        if cur and face.width(trial, size) > max_w:
            lines.append(cur)
            cur = word
        else:
            cur = trial
    lines.append(cur)
    for line in lines:
        if face.width(line, size) > max_w:
            raise ValueError(f"word too long for {max_w}px: {line!r}")
    return lines


def svg(w, h, body, title):
    glyphs = "".join(f'<path id="{k}" d="{d}"/>' for k, d in GLYPHS.items() if d)
    GLYPHS.clear()
    title = html.escape(title)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" '
        f'width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{title}">'
        f"<title>{title}</title><defs>{glyphs}</defs>{body}</svg>\n"
    )


def img_uri(name):
    return "data:image/" + name.rsplit(".", 1)[1] + ";base64," + base64.b64encode((BRAND / name).read_bytes()).decode()


def link_button(x_right, y, label, accent):
    """A quiet outlined link, right-aligned at x_right: the domain, then a small north-east arrow."""
    size, pad, gap, aw, h = 16, 16, 9, 8, 36
    _, tw = SEMI.shape(label, size)
    w = pad + tw + gap + aw + pad
    x = x_right - w
    t, _ = text(SEMI, label, size, x + pad, y + size * 0.35, TEXT)
    ax, ay = x + pad + tw + gap, y - aw / 2
    return (
        f'<rect x="{num(x)}" y="{num(y - h / 2)}" width="{num(w)}" height="{h}" rx="10" '
        f'fill="#FFFFFF" fill-opacity=".035" stroke="#2A3242"/>{t}'
        f'<path d="M{num(ax)} {num(ay + aw)}L{num(ax + aw)} {num(ay)}M{num(ax + 1.5)} {num(ay)}H{num(ax + aw)}V{num(ay + aw - 1.5)}" '
        f'fill="none" stroke="{accent}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>'
    ), w


def tag(x, y, label, anchor="start"):
    """A repo label the way GitHub draws one ("Private", "Public"): a thin outline, sentence case."""
    size, padx, h = 14, 10, 24
    _, tw = SEMI.shape(label, size)
    w = tw + 2 * padx
    if anchor == "end":
        x -= w
    t, _ = text(SEMI, label, size, x + padx, y + size * 0.35, MUTED)
    return (
        f'<rect x="{num(x + .5)}" y="{num(y - h / 2 + .5)}" width="{num(w - 1)}" height="{h - 1}" rx="{h / 2}" '
        f'fill="none" stroke="#3A4353"/>{t}'
    ), w


PULSE_CSS = (
    "@keyframes pulse{0%,100%{opacity:1}50%{opacity:.25}}"
    ".pulse{animation:pulse 2.4s ease-in-out infinite}"
    "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"
)


# ---------------------------------------------------------------- header


def leaf(root, tip, width, bend=0.0):
    """A feather: two quadratic curves from root to tip. bend > 0 curls it clockwise."""
    (rx, ry), (tx, ty) = root, tip
    dx, dy = tx - rx, ty - ry
    length = (dx * dx + dy * dy) ** 0.5
    nx, ny = -dy / length, dx / length
    mx, my = rx + dx * 0.45 + nx * bend, ry + dy * 0.45 + ny * bend
    a = (mx + nx * width, my + ny * width)
    b = (mx - nx * width, my - ny * width)
    return (
        f"M{num(rx)} {num(ry)}Q{num(a[0])} {num(a[1])} {num(tx)} {num(ty)}"
        f"Q{num(b[0])} {num(b[1])} {num(rx)} {num(ry)}Z"
    )


def phoenix():
    """A symbolic phoenix: raised flame wings, a rising flame body, a fanned tail. About 330 x 400.

    Returns (defs, art). The art is a <g id="px-art">; draw it with <use> so a blurred
    copy can glow behind it and stay in step with the wing beat.
    """
    import math

    defs = (
        f'<radialGradient id="px-fire" cx="0" cy="-40" r="230" gradientUnits="userSpaceOnUse">'
        f'<stop offset="0" stop-color="#FFF4D6"/><stop offset=".28" stop-color="{GOLD}"/>'
        f'<stop offset=".62" stop-color="{EMBER}"/><stop offset="1" stop-color="{FLAME}"/></radialGradient>'
        f'<linearGradient id="px-body" x1="0" y1="-120" x2="0" y2="70" gradientUnits="userSpaceOnUse">'
        f'<stop offset="0" stop-color="#FFF8E6"/><stop offset=".45" stop-color="#FFD27A"/><stop offset="1" stop-color="{EMBER}"/></linearGradient>'
        f'<linearGradient id="px-tail" x1="0" y1="40" x2="0" y2="215" gradientUnits="userSpaceOnUse">'
        f'<stop offset="0" stop-color="{GOLD}"/><stop offset=".45" stop-color="{EMBER}"/>'
        f'<stop offset="1" stop-color="{FLAME}" stop-opacity="0"/></linearGradient>'
    )

    def wing():
        s, w = (16, -24), (74, -70)  # shoulder and wrist
        parts = []
        # Primaries: long feathers from the arm, fanning from outward to upward.
        n = 9
        for k in reversed(range(n)):
            t = k / (n - 1)
            root = (s[0] + (w[0] - s[0]) * t, s[1] + (w[1] - s[1]) * t)
            ang = math.radians(4 + 76 * t)
            length = 84 + 92 * t
            tip = (root[0] + length * math.cos(ang), root[1] - length * math.sin(ang))
            d = leaf(root, tip, 20 + 8 * t, bend=-10 - 12 * t)
            shade = ' fill-opacity=".86"' if k % 2 else ""
            parts.append(f'<path d="{d}" fill="url(#px-fire)"{shade}/>')
            rib = leaf(root, (root[0] + (tip[0] - root[0]) * 0.8, root[1] + (tip[1] - root[1]) * 0.8), 1.2, bend=-8 - 9 * t)
            parts.append(f'<path d="{rib}" fill="#FFF1CF" fill-opacity=".45"/>')
        # Coverts: a shorter, brighter row over the arm.
        m = 6
        for k in reversed(range(m)):
            t = k / (m - 1)
            root = (s[0] - 2 + (w[0] - s[0]) * t * 0.92, s[1] + 4 + (w[1] - s[1]) * t * 0.92)
            ang = math.radians(14 + 56 * t)
            length = 40 + 26 * t
            tip = (root[0] + length * math.cos(ang), root[1] - length * math.sin(ang))
            parts.append(f'<path d="{leaf(root, tip, 15, bend=-5)}" fill="url(#px-body)" fill-opacity=".94"/>')
        # The arm itself: a tapered band from shoulder to wrist.
        arm = leaf((s[0] - 8, s[1] + 8), (w[0] + 8, w[1] - 8), 14, bend=-6)
        parts.append(f'<path d="{arm}" fill="#FFE3A3"/>')
        beat = (
            f'<animateTransform attributeName="transform" type="rotate" values="0 {s[0]} {s[1]};-5 {s[0]} {s[1]};0 {s[0]} {s[1]}" '
            f'keyTimes="0;.5;1" calcMode="spline" keySplines=".45 0 .55 1;.45 0 .55 1" dur="3.6s" repeatCount="indefinite"/>'
        )
        return f"<g>{''.join(parts)}{beat}</g>"

    def tail():
        parts = []
        plumes = [(-36, 112, 14), (-24, 130, -10), (-12, 148, 10), (0, 166, -6), (12, 148, -10), (24, 130, 10), (36, 112, -14)]
        for deg, length, bend in plumes:
            ang = math.radians(90 + deg)
            root = (deg * 0.2, 38)
            tip = (root[0] - length * math.cos(ang), root[1] + length * math.sin(ang))
            parts.append(f'<path d="{leaf(root, tip, 20, bend=bend)}" fill="url(#px-tail)"/>')
        # Two thin flames curling off the outer plumes.
        parts.append(f'<path d="{leaf((-12, 56), (-92, 168), 6, bend=-18)}" fill="url(#px-tail)"/>')
        parts.append(f'<path d="{leaf((12, 56), (92, 168), 6, bend=18)}" fill="url(#px-tail)"/>')
        return "".join(parts)

    # A symbol, not a literal bird: the body is one tall flame rising between the wings.
    body = leaf((0, 72), (0, -156), 46, 0)
    core = leaf((0, 44), (0, -122), 17, 0)
    art = (
        f'<g id="px-art">{tail()}'
        f'<g transform="scale(-1 1)">{wing()}</g>{wing()}'
        f'<path d="{body}" fill="url(#px-body)"/><path d="{core}" fill="#FFF6E0" fill-opacity=".7"/></g>'
    )
    return defs, art


PHOENIX_SCALE, PHOENIX_DY = 0.66, 14


def header():
    W, H = 1200, 380
    cx, cy = 968, 192
    NAME_X = 60
    name_w = BOLD.width("Shubham Barik", 96, -2)
    out = []
    defs = f"""
<defs>
  <clipPath id="card"><rect width="{W}" height="{H}" rx="24"/></clipPath>
  <pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.1" fill="#1E2634"/></pattern>
  <radialGradient id="fade" cx=".78" cy=".5" r=".75"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
  <mask id="dotmask"><rect width="{W}" height="{H}" fill="url(#fade)"/></mask>
  <radialGradient id="glow" cx="{cx}" cy="{cy}" r="300" gradientUnits="userSpaceOnUse">
    <stop offset="0" stop-color="{EMBER}" stop-opacity=".30"/><stop offset=".45" stop-color="{FLAME}" stop-opacity=".08"/><stop offset="1" stop-color="{FLAME}" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="cyanglow" cx="1180" cy="0" r="320" gradientUnits="userSpaceOnUse">
    <stop offset="0" stop-color="{CYAN}" stop-opacity=".10"/><stop offset="1" stop-color="{CYAN}" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="name" x1="{NAME_X}" y1="0" x2="{num(NAME_X + name_w)}" y2="0" gradientUnits="userSpaceOnUse" spreadMethod="reflect">
    <stop offset="0" stop-color="{GOLD}"/><stop offset=".5" stop-color="{EMBER}"/><stop offset="1" stop-color="{FLAME}"/>
    <animateTransform attributeName="gradientTransform" type="translate" values="0 0;{num(name_w)} 0;0 0" dur="9s" repeatCount="indefinite"/>
  </linearGradient>
  <linearGradient id="arc" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{GOLD}"/><stop offset="1" stop-color="{FLAME}" stop-opacity="0"/></linearGradient>
  <filter id="blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="14"/></filter>
</defs>"""
    out.append(defs)
    out.append(
        "<style>"
        + PULSE_CSS
        + "@keyframes breathe{0%,100%{opacity:.55}50%{opacity:.95}}"
        ".breathe{animation:breathe 4s ease-in-out infinite}"
        "@keyframes blink{0%,49%{opacity:1}50%,100%{opacity:0}}"
        ".cursor{animation:blink 1s step-end infinite}"
        "@keyframes rise{0%{transform:translate(0,0);opacity:0}12%{opacity:.95}100%{transform:translate(0,-230px);opacity:0}}"
        "@keyframes riseL{0%{transform:translate(0,0);opacity:0}12%{opacity:.95}100%{transform:translate(-36px,-210px);opacity:0}}"
        "@keyframes riseR{0%{transform:translate(0,0);opacity:0}12%{opacity:.95}100%{transform:translate(36px,-210px);opacity:0}}"
        ".e0{animation:rise linear infinite}.e1{animation:riseL linear infinite}.e2{animation:riseR linear infinite}"
        "</style>"
    )
    out.append(f'<g clip-path="url(#card)">')
    out.append(f'<rect width="{W}" height="{H}" fill="{BG}"/>')
    out.append(f'<rect width="{W}" height="{H}" fill="url(#dots)" mask="url(#dotmask)"/>')
    out.append(f'<rect width="{W}" height="{H}" fill="url(#cyanglow)"/>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="300" fill="url(#glow)"/>')

    # Orbit rings around the mark.
    def spin(sec, rev=False):
        a, b = ("360", "0") if rev else ("0", "360")
        return (
            f'<animateTransform attributeName="transform" type="rotate" from="{a} {cx} {cy}" '
            f'to="{b} {cx} {cy}" dur="{sec}s" repeatCount="indefinite"/>'
        )

    out.append(
        f'<g><circle cx="{cx}" cy="{cy}" r="150" fill="none" stroke="#2A3345" stroke-width="1.2" stroke-dasharray="2 9"/>'
        f'<circle cx="{cx}" cy="{cy - 150}" r="3.5" fill="{CYAN}"/>{spin(48)}</g>'
    )
    out.append(
        f'<g><circle cx="{cx}" cy="{cy}" r="124" fill="none" stroke="url(#arc)" stroke-width="2" '
        f'stroke-dasharray="230 550" stroke-linecap="round"/>'
        f'<circle cx="{cx + 124}" cy="{cy}" r="3" fill="{GOLD}"/>{spin(26, rev=True)}</g>'
    )
    out.append(
        f'<g><circle cx="{cx}" cy="{cy}" r="172" fill="none" stroke="{CYAN}" stroke-opacity=".18" '
        f'stroke-width="1" stroke-dasharray="60 24 6 24"/>{spin(90)}</g>'
    )

    # The bird: a blurred copy breathes behind the sharp one.
    px_defs, px_art = phoenix()
    out.append(f"<defs>{px_defs}{px_art}</defs>")
    out.append(
        f'<g transform="translate({cx} {cy + PHOENIX_DY}) scale({PHOENIX_SCALE})">'
        f'<use href="#px-art" class="breathe" filter="url(#blur)"/><use href="#px-art"/></g>'
    )

    # Embers rising off the bird.
    embers = [
        (cx - 70, 300, 2.2, 6.0, 0.0, 0), (cx - 30, 320, 1.6, 7.5, 1.2, 1), (cx + 10, 300, 2.6, 5.4, 2.6, 2),
        (cx + 48, 318, 1.8, 6.8, 0.6, 0), (cx + 86, 296, 2.0, 7.2, 3.4, 2), (cx - 98, 312, 1.4, 8.0, 4.1, 1),
        (cx - 8, 330, 1.5, 6.2, 4.8, 0), (cx + 120, 320, 1.3, 7.8, 2.0, 2), (cx - 130, 300, 1.7, 6.6, 5.4, 1),
        (cx + 30, 336, 2.3, 5.8, 3.0, 1), (cx - 52, 336, 1.2, 7.0, 6.0, 0), (cx + 66, 340, 1.5, 6.4, 1.8, 2),
    ]
    for i, (x, y, r, dur, delay, kind) in enumerate(embers):
        color = GOLD if i % 3 else EMBER
        out.append(
            f'<circle class="e{kind}" cx="{x}" cy="{y}" r="{r}" fill="{color}" '
            f'style="animation-duration:{dur}s;animation-delay:-{delay}s"/>'
        )

    # Left column.
    x0 = 64
    out.append(f'<circle class="pulse" cx="{x0 + 6}" cy="74" r="5" fill="{GREEN}"/>')
    t, w = text(MONO, "phoenixshubham07", 17, x0 + 22, 80, BODY, tracking=0.6)
    out.append(t)
    t, _ = text(MONO, "· pune, india", 17, x0 + 22 + w + 12, 80, DIM, tracking=0.6)
    out.append(t)

    t, _ = gradient_text(BOLD, "Shubham Barik", 96, NAME_X, 178, "name", "nameclip", tracking=-2)
    out.append(t)
    t, _ = text(REG, "I build what people only imagine.", 31, x0, 232, TEXT)
    out.append(t)

    # Typewriter line: one phrase at a time, revealed glyph by glyph.
    prompt_y = 304
    t, pw = text(MONO_B, ">", 20, x0, prompt_y, EMBER)
    out.append(t)
    t, pw2 = text(MONO, "now shipping", 20, x0 + pw + 12, prompt_y, DIM)
    out.append(t)
    px = x0 + pw + 12 + pw2 + 14
    phrases = [
        "interactive episodes on starza.live",
        "AI video tools at supermaya.ai",
        "Kiln, a 3D engine for AI agents",
    ]
    cycle, slot = 13.5, 4.5
    type_t, hold_t, erase_t = 1.6, 2.2, 0.45
    for i, phrase in enumerate(phrases):
        glyphs, total = MONO.shape(phrase, 20)
        n = len(glyphs)
        ends = [g[1] for g in glyphs[1:]] + [total]
        start = i * slot
        times, widths = [0.0], [0.0]

        def key(t_, w_):
            t_ = round(t_ / cycle, 5)
            if t_ > times[-1]:
                times.append(t_)
                widths.append(w_)

        key(start, 0.0)
        for k in range(n):
            key(start + type_t * (k + 1) / n, ends[k] + 1)
        key(start + type_t + hold_t, total + 1)
        for k in range(n - 1, -1, -1):
            key(start + type_t + hold_t + erase_t * (n - k) / n, ends[k - 1] + 1 if k else 0.0)
        if times[-1] < 1:
            times.append(1.0)
            widths.append(0.0)
        kt = ";".join(num(t_) if t_ in (0.0, 1.0) else f"{t_:.5f}" for t_ in times)
        wv = ";".join(num(w_) for w_ in widths)
        xv = ";".join(num(px + w_ + 3) for w_ in widths)
        anim = f'dur="{cycle}s" repeatCount="indefinite" calcMode="discrete" keyTimes="{kt}"'
        out.append(
            f'<clipPath id="type{i}"><rect x="{num(px)}" y="{prompt_y - 24}" width="0" height="34">'
            f'<animate attributeName="width" values="{wv}" {anim}/></rect></clipPath>'
        )
        t, _ = text(MONO, phrase, 20, px, prompt_y, CYAN)
        out.append(f'<g clip-path="url(#type{i})">{t}</g>')
        vis = ";".join("1" if 0 < w_ else "0" for w_ in widths)
        out.append(
            f'<rect class="cursor" x="{num(px)}" y="{prompt_y - 18}" width="11" height="22" fill="{CYAN}" opacity="0">'
            f'<animate attributeName="x" values="{xv}" {anim}/>'
            f'<animate attributeName="fill-opacity" values="{vis}" {anim}/></rect>'
        )

    out.append("</g>")
    out.append(f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="23.5" fill="none" stroke="{STROKE}"/>')
    assert name_w < cx - 175 - x0, f"name too wide: {name_w}"
    return svg(W, H, "".join(out), "Shubham Barik. I build what people only imagine.")


# ---------------------------------------------------------------- numbers


def numbers(stats, note):
    W, H = 1200, 210
    out = [f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="20" fill="{CARD}" stroke="{STROKE}"/>']
    cell = W / len(stats)
    for i, (big, label, sub) in enumerate(stats):
        x = i * cell + 44
        if i:
            out.append(f'<line x1="{num(i * cell)}" y1="44" x2="{num(i * cell)}" y2="166" stroke="{STROKE}"/>')
        bw = BOLD.width(big, 62, -1)
        out.append(
            f'<linearGradient id="g{i}" x1="{num(x)}" y1="0" x2="{num(x + bw)}" y2="0" gradientUnits="userSpaceOnUse">'
            f'<stop offset="0" stop-color="{GOLD}"/><stop offset="1" stop-color="{FLAME}"/></linearGradient>'
        )
        t, _ = gradient_text(BOLD, big, 62, x - 2, 104, f"g{i}", f"numclip{i}", tracking=-1)
        out.append(t)
        t, lw = text(MONO_B, label.upper(), 14, x, 140, TEXT, tracking=1.6)
        out.append(t)
        t, sw = text(REG, sub, 17, x, 166, MUTED)
        out.append(t)
        assert max(lw, sw) < cell - 60, f"stat text too wide: {label} / {sub}"
    t, _ = text(MONO, note, 12, W - 28, H - 18, DIM, anchor="end", tracking=0.8)
    out.append(t)
    title = ", ".join(f"{b} {l} {s}" for b, l, s in stats)
    return svg(W, H, "".join(out), title)


# ---------------------------------------------------------------- experience cards


TILE_H = 106


def experience(c):
    W = 1200
    lines = wrap(REG, c["summary"], 24, W - 2 * 52)
    H = 186 + 34 * len(lines) - 8 + TILE_H + 44
    a, b = c["colors"]
    out = [
        f'<defs><clipPath id="clip"><rect width="{W}" height="{H}" rx="22"/></clipPath>'
        f'<radialGradient id="glow" cx="{W - 120}" cy="0" r="520" gradientUnits="userSpaceOnUse">'
        f'<stop offset="0" stop-color="{a}" stop-opacity=".22"/><stop offset=".5" stop-color="{b}" stop-opacity=".06"/>'
        f'<stop offset="1" stop-color="{b}" stop-opacity="0"/></radialGradient>'
        f'<linearGradient id="bar" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{a}"/>'
        f'<stop offset=".6" stop-color="{b}"/><stop offset="1" stop-color="{b}" stop-opacity="0"/></linearGradient></defs>',
        '<g clip-path="url(#clip)">',
        f'<rect width="{W}" height="{H}" fill="{CARD}"/>',
        f'<rect width="{W}" height="{H}" fill="url(#glow)"/>',
        f'<rect width="{W}" height="3" fill="url(#bar)"/>',
        "</g>",
        f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="21.5" fill="none" stroke="{STROKE}"/>',
    ]
    x0 = 52
    out.append(c["logo"](x0, 44))
    tx = x0 + c["logo_w"] + 22
    if "title" in c:
        out.append(c["title"](tx, 92))
    else:
        t, _ = text(BOLD, c["name"], 46, tx, 92, TEXT, tracking=-0.5)
        out.append(t)
    t, _ = text(MONO_B, c["role"], 15, tx, 124, a, tracking=1.6)
    out.append(t)

    right = W - 48
    for label in reversed(c["links"]):
        p, w = link_button(right, 72, label, a)
        out.append(p)
        right -= w + 10

    y = 186
    for line in lines:
        t, _ = text(REG, line, 24, x0, y, TEXT)
        out.append(t)
        y += 34

    n = len(c["tiles"])
    gap = 16
    tw = (W - 2 * x0 - gap * (n - 1)) / n
    ty = y - 8
    for i, (label, desc) in enumerate(c["tiles"]):
        x = x0 + i * (tw + gap)
        out.append(f'<rect x="{num(x)}" y="{num(ty)}" width="{num(tw)}" height="{TILE_H}" rx="14" fill="{TILE}" stroke="{STROKE}"/>')
        t, _ = text(SEMI, label, 21, x + 18, ty + 40, TEXT)
        out.append(t)
        desc_lines = wrap(REG, desc, 17.5, tw - 34)
        assert len(desc_lines) <= 2, f"tile text too long: {desc}"
        for k, line in enumerate(desc_lines):
            t, _ = text(REG, line, 17.5, x + 18, ty + 67 + k * 22, MUTED)
            out.append(t)
    assert ty + TILE_H <= H - 30, f"{c['name']} card overflows"
    return svg(W, H, "".join(out), f"{c['name']}: {c['role'].lower()}. {c['summary']}")


def supermaya_logo(x, y):
    return f'<image x="{x}" y="{y + 4}" width="92" height="59" href="{img_uri("supermaya.webp")}"/>'


def syntrox_logo(x, y):
    inner = (BRAND / "syntrox.svg").read_text().split(">", 1)[1].rsplit("</svg>", 1)[0]
    return f'<svg x="{x}" y="{y - 2}" width="70" height="70" viewBox="0 0 100 100">{inner}</svg>'


def algoclash_logo(x, y):
    """AlgoClash's own a//C mark (its favicon-black.svg), on its rounded black tile."""
    src = (BRAND / "algoclash.svg").read_text()
    inner = src.split(">", 1)[1].rsplit("</svg>", 1)[0]
    return (
        f'<svg x="{x}" y="{y - 2}" width="70" height="70" viewBox="0 0 40 40">{inner}</svg>'
        f'<rect x="{x + .5}" y="{y - 1.5}" width="69" height="69" rx="15.5" fill="none" stroke="{STROKE}"/>'
    )


def algoclash_title(x, y):
    """The algo//CLASH wordmark."""
    out, w = [], 0.0
    for face, part, fill in ((REG, "algo", TEXT), (BOLD, "//", FLAME), (BOLD, "CLASH", CYAN)):
        t, pw = text(face, part, 46, x + w, y, fill, tracking=-0.5)
        out.append(t)
        w += pw + 4
    return "".join(out)


# ---------------------------------------------------------------- project cards

STATUS = {"live": "Live demo", "public": "Public", "private": "Private"}


def project(p):
    W, H = 600, 262
    out = [
        f'<defs><clipPath id="clip"><rect width="{W}" height="{H}" rx="20"/></clipPath>'
        f'<linearGradient id="bar" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{p["color"]}"/>'
        f'<stop offset="1" stop-color="{p["color"]}" stop-opacity="0"/></linearGradient>'
        f'<radialGradient id="glow" cx="0" cy="0" r="380" gradientUnits="userSpaceOnUse">'
        f'<stop offset="0" stop-color="{p["color"]}" stop-opacity=".10"/><stop offset="1" stop-color="{p["color"]}" stop-opacity="0"/></radialGradient></defs>',
        '<g clip-path="url(#clip)">',
        f'<rect width="{W}" height="{H}" fill="{CARD}"/><rect width="{W}" height="{H}" fill="url(#glow)"/>',
        f'<rect width="{W}" height="3" fill="url(#bar)"/></g>',
        f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="19.5" fill="none" stroke="{STROKE}"/>',
    ]
    x0 = 36
    out.append(f'<circle cx="{x0 + 6}" cy="47" r="6" fill="{p["color"]}"/>')
    t, _ = text(MONO, p["lang"], 16, x0 + 22, 52, MUTED, tracking=0.6)
    out.append(t)
    tg, _ = tag(W - 32, 47, STATUS[p["status"]], anchor="end")
    out.append(tg)
    t, _ = text(BOLD, p["name"], 38, x0, 114, TEXT, tracking=-0.5)
    out.append(t)
    lines = wrap(REG, p["desc"], 21, W - 2 * x0)
    assert len(lines) <= 2, f"{p['name']} description is {len(lines)} lines"
    for k, line in enumerate(lines):
        t, _ = text(REG, line, 21, x0, 154 + k * 29, BODY)
        out.append(t)
    t, mw = text(MONO, p["stats"], 16, x0, H - 32, p["color"], tracking=0.3)
    out.append(t)
    assert mw < W - 2 * x0, f"{p['name']} stats too wide"
    return svg(W, H, "".join(out), f"{p['name']} ({p['lang']}): {p['desc']}")


def project_wide(p):
    """A full-width featured project: text and a code sample on the left, a picture on the right."""
    W, H = 1200, 420
    ix, iy, iw, ih = W - 16 - 544, 16, 544, H - 32
    out = [
        f'<defs><clipPath id="clip"><rect width="{W}" height="{H}" rx="20"/></clipPath>'
        f'<clipPath id="pic"><rect x="{ix}" y="{iy}" width="{iw}" height="{ih}" rx="14"/></clipPath>'
        f'<linearGradient id="bar" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{p["color"]}"/>'
        f'<stop offset=".5" stop-color="{p["color"]}" stop-opacity="0"/></linearGradient>'
        f'<radialGradient id="glow" cx="0" cy="0" r="520" gradientUnits="userSpaceOnUse">'
        f'<stop offset="0" stop-color="{p["color"]}" stop-opacity=".12"/><stop offset="1" stop-color="{p["color"]}" stop-opacity="0"/></radialGradient></defs>',
        '<g clip-path="url(#clip)">',
        f'<rect width="{W}" height="{H}" fill="{CARD}"/><rect width="{W}" height="{H}" fill="url(#glow)"/>',
        f'<rect width="{W}" height="3" fill="url(#bar)"/></g>',
        f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="19.5" fill="none" stroke="{STROKE}"/>',
        f'<image x="{ix}" y="{iy}" width="{iw}" height="{ih}" preserveAspectRatio="xMidYMid slice" '
        f'clip-path="url(#pic)" href="{img_uri(p["image"])}"/>',
        f'<rect x="{ix + .5}" y="{iy + .5}" width="{iw - 1}" height="{ih - 1}" rx="13.5" fill="none" stroke="#000" stroke-opacity=".25"/>',
    ]
    cap, cw = text(SEMI, p["caption"], 14, ix + 28, iy + ih - 23, TEXT)
    out.append(f'<rect x="{ix + 16}" y="{iy + ih - 44}" width="{num(cw + 24)}" height="30" rx="8" fill="#0A0D14" fill-opacity=".78"/>{cap}')

    x0, col = 44, ix - 44 - 40
    out.append(f'<circle cx="{x0 + 6}" cy="51" r="6" fill="{p["color"]}"/>')
    t, lw = text(MONO, p["lang"], 16, x0 + 22, 56, MUTED, tracking=0.6)
    out.append(t)
    tg, _ = tag(x0 + 22 + lw + 16, 51, STATUS[p["status"]])
    out.append(tg)
    t, _ = text(BOLD, p["name"], 54, x0 - 2, 128, TEXT, tracking=-1)
    out.append(t)
    lines = wrap(REG, p["desc"], 22, col)
    assert len(lines) <= 2, f"{p['name']} description is {len(lines)} lines"
    for k, line in enumerate(lines):
        t, _ = text(REG, line, 22, x0, 172 + k * 31, BODY)
        out.append(t)
    by = 172 + 31 * len(lines) + 10
    out.append(f'<rect x="{x0}" y="{by}" width="{col}" height="{26 * len(p["code"]) + 24}" rx="12" fill="#080B11" stroke="{STROKE}"/>')
    for k, line in enumerate(p["code"]):
        t, cw = text(MONO, line, 15, x0 + 18, by + 30 + k * 26, BODY)
        out.append(t)
        assert cw < col - 36, f"code line too wide: {line}"
    t, mw = text(MONO, p["stats"], 16, x0, H - 34, p["color"], tracking=0.3)
    out.append(t)
    assert mw < col, f"{p['name']} stats too wide"
    assert by + 26 * len(p["code"]) + 24 < H - 58, f"{p['name']} card overflows"
    return svg(W, H, "".join(out), f"{p['name']} ({p['lang']}): {p['desc']}")


# ---------------------------------------------------------------- data

STATS = [
    ("466", "merged PRs", "at Supermaya, since July"),
    ("1,486", "commits", "across 3 Supermaya repos"),
]
STATS_NOTE = "AS OF DEC 31, 2026"

SUPERMAYA = {
    "name": "Supermaya",
    "role": "ENGINEER · JUL 2026 → NOW",
    "colors": ("#7C8CFF", "#C063F5"),
    "logo": supermaya_logo,
    "logo_w": 92,
    "links": ["app.supermaya.ai", "starza.live"],
    "summary": "The AI drama and world studio, and Starza, where viewers play inside the episode.",
    "tiles": [
        ("Starza web", "Interactive player, AI characters, CDN video"),
        ("Starza Android", "Native Kotlin + Compose app, built solo"),
        ("Worlds", "An agent makes creators' own footage interactive"),
        ("Adaptations", "Re-renders a whole film, shot by shot, in a new look"),
    ],
}

SYNTROX = {
    "name": "Syntrox",
    "role": "FOUNDING ENGINEER · BACKEND, FINE-TUNING, FRONTEND · 2026 → NOW",
    "colors": ("#3B82F6", "#22D3EE"),
    "logo": syntrox_logo,
    "logo_w": 70,
    "links": ["syntrox.io"],
    "summary": "Runtime guardrails for AI agents: a judge checks every reply and tool call, with a kill switch.",
    "tiles": [
        ("Fine-tuning", "QLoRA judges: kappa 0.67 to 0.92"),
        ("Backend", "The judge server and its Docker stack"),
        ("Consoles", "Voice Guard and the AgentEval demo console"),
        ("3D telemetry", "Live agent traffic in React Three Fiber"),
    ],
}

ALGOCLASH = {
    "name": "AlgoClash",
    "title": algoclash_title,
    "role": "FOUNDER · 2026",
    "colors": (CYAN, FLAME),
    "logo": algoclash_logo,
    "logo_w": 70,
    "links": ["algoclash.com"],
    "summary": "My own startup: real-time 1v1 coding battles, a live judge and your rival on screen.",
    "tiles": [
        ("Match engine", "1v1 matchmaking and live rooms on Socket.io"),
        ("Code judge", "Sandboxed C++, Java and Python on Piston"),
        ("Ghost cursors", "Your rival's cursor, streamed at 18 Hz"),
        ("Tournaments", "Single-elimination brackets in Postgres"),
    ],
}

KILN = {
    "name": "Kiln", "lang": "Rust", "color": "#DEA584", "status": "private",
    "desc": "A 3D engine AI agents can drive. A model writes one line per object, and you watch the scene build live.",
    # Lines from examples/living_room.kiln, the script behind the picture.
    "code": ['sofa = sofa(color="navy") | against("north_wall")', 'lamp = lamp(style="floor") | right_of(sofa)', 'mug  = mug() | on(coffee)'],
    "stats": "8.9 MB binary · 5 ms previews · MCP server",
    "image": "kiln-living-room.webp",
    "caption": "Rendered by Kiln",
}

PROJECTS = [
    {
        "slug": "precedent", "name": "Precedent", "lang": "Python · INNOVEDAM 2026", "color": "#4B8BBE", "status": "public",
        "desc": "Organizational memory: what was decided, when, why, and who is allowed to know it.",
        "stats": "900/900 eval · 0 leaks · Postgres row-level security",
    },
    {
        "slug": "ingredio", "name": "Ingredio", "lang": "TypeScript · HACKWARTS", "color": "#2BBC8A", "status": "public",
        "desc": "An offline food label scanner. Models run on the phone and call the cloud only when unsure.",
        "stats": "Transformers.js · MiniLM · Gemini OCR",
    },
]


def main():
    ASSETS.mkdir(exist_ok=True)
    files = {
        "header.svg": header(),
        "numbers.svg": numbers(STATS, STATS_NOTE),
        "supermaya.svg": experience(SUPERMAYA),
        "syntrox.svg": experience(SYNTROX),
        "algoclash.svg": experience(ALGOCLASH),
        "project-kiln.svg": project_wide(KILN),
    }
    for p in PROJECTS:
        files[f"project-{p['slug']}.svg"] = project(p)
    for name, body in files.items():
        (ASSETS / name).write_text(body, encoding="utf-8", newline="\n")
        print(f"{name:28} {len(body) / 1024:6.1f} KB")
    stamp_readme()


def stamp_readme():
    """Point each README image at ?v=<content hash>.

    GitHub serves README images from a fixed /raw/main/ URL that browsers may cache for
    5 minutes, so an updated image can look unchanged. A new hash gives it a new URL.
    """
    readme = ROOT / "README.md"
    src = readme.read_text(encoding="utf-8")
    for path in sorted(ASSETS.glob("*.svg")):
        digest = hashlib.sha1(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()[:8]
        src = re.sub(rf'assets/{re.escape(path.name)}(\?v=[0-9a-f]+)?"', f'assets/{path.name}?v={digest}"', src)
    readme.write_text(src, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
