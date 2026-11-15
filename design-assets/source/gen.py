"""Generate the Slap Android asset kit into <project>/assets."""
import json, math, os, re, shutil, sys
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

PROJECT = sys.argv[1]
DL = sys.argv[2]
OUT = os.path.join(PROJECT, "assets")
RES = os.path.join(OUT, "android", "res")
SVG = os.path.join(OUT, "svg")
PKG = "com.example.slap.ui.theme"

def w(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write(text.lstrip("\n"))

if os.path.exists(OUT):
    shutil.rmtree(OUT)

# ---------------------------------------------------------------- tokens
C = {
    "hello": "#D02A23", "hello_deep": "#A8201A", "hi": "#F3E14A", "postal": "#2B56CC",
    "chill": "#2F7A4A", "night": "#55308A", "ink": "#16161A", "ink_soft": "#4A4842",
    "ink_mute": "#6E6B63", "stock": "#FFFEF7", "stock_faded": "#EDEBE4", "shell": "#EFECE4",
    "street": "#E7E4DD", "concrete": "#D3CFC6", "concrete_deep": "#BDB8AD", "park": "#BEC5AC",
    "street_label": "#8C887F", "curl_shade": "#CFC6AF", "curl_light": "#EFE9DA",
}
COMMENTS = {
    "hello": "HELLO band, selected default mood (Hungry), BEEN stamp, closing/closed hours",
    "hello_deep": "pressed state of HELLO surfaces",
    "hi": "selection only: nav indicator, BEST MATCH, tonal Save, notes. Always ink text",
    "postal": "you only: you-dot, avatar, focus ring. Never a place",
    "chill": "Chill mood band", "night": "Night out mood band",
    "ink": "primary text, primary buttons, selected outline, Wander mood band",
    "ink_soft": "secondary text, distances, struck-through closed names",
    "ink_mute": "placeholder, closed sticker band",
    "stock": "every sticker, card, sheet, search bar, floating control",
    "stock_faded": "closed sticker body", "shell": "navigation bar",
    "street": "map road strokes", "concrete": "map ground, Been/Me backgrounds",
    "concrete_deep": "fact-strip hairlines", "park": "map green space",
    "street_label": "street names on the map", "curl_shade": "closing-soon curl, shaded end",
    "curl_light": "closing-soon curl, lit end",
}

# ---------------------------------------------------------------- fonts
fontdir = os.path.join(RES, "font")
os.makedirs(fontdir, exist_ok=True)
STATICS = {
    "archivo_display_black": (900, 68),   # display, mood words (picker)
    "archivo_mood_black": (900, 72),      # mood chips
    "archivo_headline_black": (900, 78),  # headline, title
    "archivo_regular": (400, 100),
    "archivo_semibold": (600, 100),
    "archivo_bold": (700, 100),
    "archivo_extrabold": (800, 100),
}
inst_fonts = {}
for name, (wg, wd) in STATICS.items():
    vf = TTFont(os.path.join(DL, "archivo.ttf"))
    st = instancer.instantiateVariableFont(vf, {"wght": wg, "wdth": wd}, updateFontNames=False)
    p = os.path.join(fontdir, name + ".ttf")
    st.save(p)
    inst_fonts[name] = p
shutil.copy(os.path.join(DL, "kalam.ttf"), os.path.join(fontdir, "kalam_bold.ttf"))
fonts_out = os.path.join(OUT, "fonts")
os.makedirs(fonts_out)
shutil.copy(os.path.join(DL, "archivo.ttf"), os.path.join(fonts_out, "Archivo[wdth,wght].ttf"))
shutil.copy(os.path.join(DL, "kalam.ttf"), os.path.join(fonts_out, "Kalam-Bold.ttf"))
shutil.copy(os.path.join(DL, "OFL-archivo.txt"), os.path.join(fonts_out, "OFL-Archivo.txt"))
shutil.copy(os.path.join(DL, "OFL-kalam.txt"), os.path.join(fonts_out, "OFL-Kalam.txt"))

w(os.path.join(fontdir, "archivo.xml"), """
<?xml version="1.0" encoding="utf-8"?>
<!-- Archivo at normal width: body, labels, buttons, bands. -->
<font-family xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:app="http://schemas.android.com/apk/res-auto">
    <font android:font="@font/archivo_regular" android:fontStyle="normal" android:fontWeight="400"
        app:font="@font/archivo_regular" app:fontStyle="normal" app:fontWeight="400" />
    <font android:font="@font/archivo_semibold" android:fontStyle="normal" android:fontWeight="600"
        app:font="@font/archivo_semibold" app:fontStyle="normal" app:fontWeight="600" />
    <font android:font="@font/archivo_bold" android:fontStyle="normal" android:fontWeight="700"
        app:font="@font/archivo_bold" app:fontStyle="normal" app:fontWeight="700" />
    <font android:font="@font/archivo_extrabold" android:fontStyle="normal" android:fontWeight="800"
        app:font="@font/archivo_extrabold" app:fontStyle="normal" app:fontWeight="800" />
</font-family>
""")

def text_path(fontpath, text, size, tracking_em=0.0):
    """Return (svg path d in y-down coords with baseline at y=ascent, width, height)."""
    f = TTFont(fontpath)
    upm = f["head"].unitsPerEm
    cmap = f.getBestCmap()
    gs = f.getGlyphSet()
    hmtx = f["hmtx"]
    s = size / upm
    asc = f["OS/2"].sCapHeight
    x = 0
    ds = []
    for ch in text:
        g = cmap[ord(ch)]
        pen = SVGPathPen(gs)
        tp = TransformPen(pen, (s, 0, 0, -s, x * s, asc * s))
        gs[g].draw(tp)
        ds.append(pen.getCommands())
        x += hmtx[g][0] + tracking_em * upm
    x -= tracking_em * upm
    return " ".join(ds), x * s, asc * s

# ---------------------------------------------------------------- icons
ICONS = {  # name: (source symbol id, svg body)
    "ic_search": '<circle cx="11" cy="11" r="6.5"/><path d="m16 16 4.5 4.5"/>',
    "ic_mic": '<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5.5 11a6.5 6.5 0 0 0 13 0M12 17.5V21"/>',
    "ic_explore": '<circle cx="12" cy="12" r="9"/><path d="m15.5 8.5-2 5-5 2 2-5z"/>',
    "ic_saved": '<path d="M6.5 3.5h11v17L12 16.5 6.5 20.5z"/>',
    "ic_been": '<path d="M9 3.5h6l-1 7h3.5a2 2 0 0 1 2 2v2h-15v-2a2 2 0 0 1 2-2H10zM4.5 19.5h15"/>',
    "ic_me": '<circle cx="12" cy="8.5" r="4"/><path d="M4.5 20.5c1.2-3.6 4-5.5 7.5-5.5s6.3 1.9 7.5 5.5"/>',
    "ic_walk": '<circle cx="13" cy="4.5" r="1.8"/><path d="m10 21 2.2-6.2L15 17.5V21M8 12.5l2-4 3.5-.5 2 3.5 2.5 1M12.2 14.8 13 9"/>',
    "ic_my_location": '<circle cx="12" cy="12" r="3.5"/><circle cx="12" cy="12" r="7.5"/><path d="M12 2v2.5M12 19.5V22M2 12h2.5M19.5 12H22"/>',
    "ic_back": '<path d="M20 12H4.5M10.5 6l-6 6 6 6"/>',
    "ic_share": '<circle cx="17.5" cy="5.5" r="2.5"/><circle cx="6.5" cy="12" r="2.5"/><circle cx="17.5" cy="18.5" r="2.5"/><path d="m8.7 10.7 6.6-3.9M8.7 13.3l6.6 3.9"/>',
    "ic_more": '<circle cx="12" cy="5.5" r=".9"/><circle cx="12" cy="12" r=".9"/><circle cx="12" cy="18.5" r=".9"/>',
    "ic_moon": '<path d="M19.5 14.5A8 8 0 0 1 9.5 4.5a8 8 0 1 0 10 10z"/>',
    "ic_close": '<path d="M6 6l12 12M18 6 6 18"/>',
    "ic_check": '<path d="m5 12.5 4.5 4.5L19 7.5"/>',
    "ic_bell": '<path d="M6 16.5V11a6 6 0 0 1 12 0v5.5l1.5 2h-15zM10 20.5a2 2 0 0 0 4 0"/>',
    "ic_settings": '<circle cx="12" cy="12" r="3"/><path d="M12 2.5v3M12 18.5v3M2.5 12h3M18.5 12h3M5.3 5.3l2.1 2.1M16.6 16.6l2.1 2.1M5.3 18.7l2.1-2.1M16.6 7.4l2.1-2.1"/>',
    "ic_help": '<circle cx="12" cy="12" r="9"/><path d="M9.5 9.5a2.5 2.5 0 1 1 3.5 2.3c-.7.3-1 .9-1 1.7M12 17h.01"/>',
    "ic_sign_out": '<path d="M14 4.5H6.5v15H14M10.5 12H20M16.5 8.5 20 12l-3.5 3.5"/>',
    "ic_place": '<path d="M12 21s-6.5-5.6-6.5-11a6.5 6.5 0 0 1 13 0c0 5.4-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.3"/>',
    "ic_edit": '<path d="M4.5 19.5h4l10-10-4-4-10 10zM13 7l4 4"/>',
    "ic_chevron_right": '<path d="m9.5 6 6 6-6 6"/>',
}
MIRROR = {"ic_back", "ic_chevron_right", "ic_sign_out"}

def num(v):
    return float(v)

def fmt(v):
    s = ("%.3f" % v).rstrip("0").rstrip(".")
    return s if s not in ("-0", "") else "0"

def shape_to_d(tag, attrs):
    a = dict(re.findall(r'(\w+)="([^"]*)"', attrs))
    if tag == "path":
        return a["d"]
    if tag == "circle":
        cx, cy, r = num(a["cx"]), num(a["cy"]), num(a["r"])
        return (f"M{fmt(cx - r)},{fmt(cy)}a{fmt(r)},{fmt(r)} 0 1,0 {fmt(2*r)},0"
                f"a{fmt(r)},{fmt(r)} 0 1,0 {fmt(-2*r)},0z")
    if tag == "rect":
        x, y, wd, ht = num(a.get("x", 0)), num(a.get("y", 0)), num(a["width"]), num(a["height"])
        r = num(a.get("rx", 0))
        if not r:
            return f"M{fmt(x)},{fmt(y)}h{fmt(wd)}v{fmt(ht)}h{fmt(-wd)}z"
        return (f"M{fmt(x + r)},{fmt(y)}h{fmt(wd - 2*r)}a{fmt(r)},{fmt(r)} 0 0 1 {fmt(r)},{fmt(r)}"
                f"v{fmt(ht - 2*r)}a{fmt(r)},{fmt(r)} 0 0 1 {fmt(-r)},{fmt(r)}h{fmt(-(wd - 2*r))}"
                f"a{fmt(r)},{fmt(r)} 0 0 1 {fmt(-r)},{fmt(-r)}v{fmt(-(ht - 2*r))}"
                f"a{fmt(r)},{fmt(r)} 0 0 1 {fmt(r)},{fmt(-r)}z")
    raise ValueError(tag)

for name, body in ICONS.items():
    shapes = re.findall(r"<(path|circle|rect)\s([^>]*)/>", body)
    d = " ".join(shape_to_d(t, a) for t, a in shapes)
    mirror = '\n    android:autoMirrored="true"' if name in MIRROR else ""
    w(os.path.join(RES, "drawable", name + ".xml"), f"""
<?xml version="1.0" encoding="utf-8"?>
<!-- Slap icon set: 24dp grid, 2dp stroke, round caps and joins. Tinted by theme. -->
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="24dp"
    android:height="24dp"
    android:viewportWidth="24"
    android:viewportHeight="24"
    android:tint="?attr/colorControlNormal"{mirror}>
    <path
        android:pathData="{d}"
        android:fillColor="#00000000"
        android:strokeColor="@android:color/white"
        android:strokeWidth="2"
        android:strokeLineCap="round"
        android:strokeLineJoin="round" />
</vector>
""")
    w(os.path.join(SVG, "icons", name.replace("ic_", "") + ".svg"),
      f'<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" '
      f'stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{body}</svg>\n')

# ---------------------------------------------------------------- brand geometry
def rot(pts, ang, cx, cy):
    a = math.radians(ang)
    ca, sa = math.cos(a), math.sin(a)
    return [(cx + (x - cx) * ca - (y - cy) * sa, cy + (x - cx) * sa + (y - cy) * ca) for x, y in pts]

def poly(pts):
    return "M" + " L".join(f"{fmt(x)},{fmt(y)}" for x, y in pts) + " Z"

# Launcher sticker, 108 canvas, safe zone r=33 around (54,54).
SX, SY, SW, SH, SA, CURL, BAND = 57, 58, 50, 40, -7, 12, 13
x0, y0 = SX - SW / 2, SY - SH / 2
x1, y1 = SX + SW / 2, SY + SH / 2
R = lambda pts: rot(pts, SA, SX, SY)
body_cut = R([(x0, y0), (x1, y0), (x1, y1 - CURL), (x1 - CURL, y1), (x0, y1)])
band = R([(x0, y0), (x1, y0), (x1, y0 + BAND), (x0, y0 + BAND)])
flap = R([(x1 - CURL, y1 - CURL), (x1, y1 - CURL), (x1 - CURL, y1)])
flap_grad = R([(x1, y1 - CURL), (x1 - CURL, y1)])  # crease runs between these
# marker scrawl (stands in for a handwritten place name)
scr = [(x0 + 8 + i * 4.2, y0 + (21.5 if i % 2 else 29.5)) for i in range(7)]
scr = R(scr)
scr_d = f"M{fmt(scr[0][0])},{fmt(scr[0][1])}"
for i in range(1, len(scr)):
    px, py = scr[i - 1]
    qx, qy = scr[i]
    mx, my = (px + qx) / 2, (py + qy) / 2
    scr_d += f" Q{fmt(px)},{fmt(py)} {fmt(mx)},{fmt(my)}" if i > 1 else f" L{fmt(mx)},{fmt(my)}"
scr_d += f" L{fmt(scr[-1][0])},{fmt(scr[-1][1])}"
YOU = (33, 34)

def shadow_layers(pts, svg=True):
    out = []
    for dy, grow, alpha in [(0.8 + i * 0.5, i * 0.42, round(0.052 - i * 0.0035, 4)) for i in range(10)]:
        cx = sum(p[0] for p in pts) / len(pts)
        cy = sum(p[1] for p in pts) / len(pts)
        sc = 1 + grow / 22
        q = [(cx + (x - cx) * sc, cy + (y - cy) * sc + dy) for x, y in pts]
        out.append((poly(q), alpha))
    return out

shadows = shadow_layers(body_cut)

def you_d(r):
    cx, cy = YOU
    return f"M{fmt(cx - r)},{fmt(cy)}a{fmt(r)},{fmt(r)} 0 1,0 {fmt(2*r)},0a{fmt(r)},{fmt(r)} 0 1,0 {fmt(-2*r)},0z"

BG_STREETS = [  # (d, width)
    ("M-10,72 L118,60", 11), ("M38,-10 L50,118", 10), ("M-10,30 C30,26 60,40 118,36", 6),
    ("M86,-10 L92,118", 5), ("M-10,96 L118,92", 5),
]
BG_PARK = "M58,72 L104,66 L108,108 L62,108 Z"

def bg_svg():
    s = f'<rect width="108" height="108" fill="{C["concrete"]}"/><path d="{BG_PARK}" fill="{C["park"]}"/>'
    for d, sw in BG_STREETS:
        s += f'<path d="{d}" fill="none" stroke="{C["street"]}" stroke-width="{sw}" stroke-linecap="round"/>'
    return s

def fg_svg():
    s = ""
    s += f'<path d="{you_d(9)}" fill="{C["postal"]}" fill-opacity=".18"/>'
    s += f'<path d="{you_d(4.6)}" fill="{C["stock"]}"/><path d="{you_d(3.4)}" fill="{C["postal"]}"/>'
    for d, a in shadows:
        s += f'<path d="{d}" fill="{C["ink"]}" fill-opacity="{a}"/>'
    s += f'<path d="{poly(body_cut)}" fill="{C["stock"]}"/>'
    s += f'<path d="{poly(band)}" fill="{C["hello"]}"/>'
    s += f'<path d="{scr_d}" fill="none" stroke="{C["ink"]}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'
    (gx1, gy1), (gx2, gy2) = flap_grad
    mx, my = sum(p[0] for p in flap) / 3, sum(p[1] for p in flap) / 3
    s += (f'<defs><linearGradient id="curl" gradientUnits="userSpaceOnUse" x1="{fmt(flap[0][0])}" y1="{fmt(flap[0][1])}" '
          f'x2="{fmt((gx1+gx2)/2)}" y2="{fmt((gy1+gy2)/2)}"><stop offset="0" stop-color="{C["curl_shade"]}"/>'
          f'<stop offset="1" stop-color="{C["curl_light"]}"/></linearGradient></defs>')
    s += f'<path d="{poly(flap)}" fill="url(#curl)"/>'
    return s

def mono_svg():
    s = f'<path d="{you_d(4.2)}" fill="#000"/>'
    s += f'<path d="{poly(body_cut)}" fill="#000" fill-opacity=".45"/>'
    s += f'<path d="{poly(band)}" fill="#000"/>'
    s += f'<path d="{scr_d}" fill="none" stroke="#000" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'
    s += f'<path d="{poly(flap)}" fill="#000"/>'
    return s

def svgdoc(inner, vb="0 0 108 108", size=108):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="{vb}">{inner}</svg>\n'

w(os.path.join(SVG, "brand", "launcher_background.svg"), svgdoc(bg_svg()))
w(os.path.join(SVG, "brand", "launcher_foreground.svg"), svgdoc(fg_svg()))
w(os.path.join(SVG, "brand", "launcher_monochrome.svg"), svgdoc(mono_svg()))
w(os.path.join(SVG, "brand", "launcher_full.svg"), svgdoc(bg_svg() + fg_svg()))

# Vector drawables for launcher
def vec(paths, size=108, vp=108, extra_ns=False, tint=None):
    ns = '\n    xmlns:aapt="http://schemas.android.com/aapt"' if extra_ns else ""
    t = f'\n    android:tint="{tint}"' if tint else ""
    return (f'<?xml version="1.0" encoding="utf-8"?>\n<vector xmlns:android="http://schemas.android.com/apk/res/android"{ns}\n'
            f'    android:width="{size}dp"\n    android:height="{size}dp"\n    android:viewportWidth="{vp}"\n'
            f'    android:viewportHeight="{vp}"{t}>\n{paths}</vector>\n')

def vfill(d, color, alpha=None):
    a = f'\n        android:fillAlpha="{alpha}"' if alpha is not None else ""
    return f'    <path\n        android:pathData="{d}"\n        android:fillColor="{color}"{a} />\n'

def vstroke(d, color, sw):
    return (f'    <path\n        android:pathData="{d}"\n        android:strokeColor="{color}"\n'
            f'        android:strokeWidth="{sw}"\n        android:strokeLineCap="round"\n        android:strokeLineJoin="round" />\n')

bg_v = vfill("M0,0h108v108h-108z", C["concrete"]) + vfill(BG_PARK, C["park"])
for d, sw in BG_STREETS:
    bg_v += vstroke(d, C["street"], sw)
w(os.path.join(RES, "drawable", "ic_launcher_background.xml"), vec(bg_v))

(gx1, gy1), (gx2, gy2) = flap_grad
fg_v = vfill(you_d(9), C["postal"], 0.18) + vfill(you_d(4.6), C["stock"]) + vfill(you_d(3.4), C["postal"])
for d, a in shadows:
    fg_v += vfill(d, C["ink"], a)
fg_v += vfill(poly(body_cut), C["stock"]) + vfill(poly(band), C["hello"]) + vstroke(scr_d, C["ink"], 3)
fg_v += (f'    <path android:pathData="{poly(flap)}">\n        <aapt:attr name="android:fillColor">\n'
         f'            <gradient android:type="linear" android:startX="{fmt(flap[0][0])}" android:startY="{fmt(flap[0][1])}"\n'
         f'                android:endX="{fmt((gx1+gx2)/2)}" android:endY="{fmt((gy1+gy2)/2)}"\n'
         f'                android:startColor="{C["curl_shade"]}" android:endColor="{C["curl_light"]}" />\n'
         f'        </aapt:attr>\n    </path>\n')
w(os.path.join(RES, "drawable", "ic_launcher_foreground.xml"), vec(fg_v, extra_ns=True))

mono_v = vfill(you_d(4.2), "#FF000000") + vfill(poly(body_cut), "#FF000000", 0.45) + vfill(poly(band), "#FF000000")
mono_v += vstroke(scr_d, "#FF000000", 3) + vfill(poly(flap), "#FF000000")
w(os.path.join(RES, "drawable", "ic_launcher_monochrome.xml"), vec(mono_v))

for n in ("ic_launcher", "ic_launcher_round"):
    w(os.path.join(RES, "mipmap-anydpi-v26", n + ".xml"), """
<?xml version="1.0" encoding="utf-8"?>
<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">
    <background android:drawable="@drawable/ic_launcher_background" />
    <foreground android:drawable="@drawable/ic_launcher_foreground" />
    <monochrome android:drawable="@drawable/ic_launcher_monochrome" />
</adaptive-icon>
""")

# Splash icon: the sticker alone (no map), inside the 2/3 safe circle.
splash_v = ""
for d, a in shadows:
    splash_v += vfill(d, C["ink"], a)
splash_v += vfill(poly(body_cut), C["stock"]) + vfill(poly(band), C["hello"]) + vstroke(scr_d, C["ink"], 3)
splash_v += vfill(poly(flap), C["curl_shade"])
w(os.path.join(RES, "drawable", "ic_splash.xml"), vec(splash_v))

# Notification small icon: 24dp, white silhouette. Sticker tilted, band split, curl cut out.
NX, NY, NW, NH, NC = 12, 12.4, 21, 17, 5.5
nx0, ny0, nx1, ny1 = NX - NW / 2, NY - NH / 2, NX + NW / 2, NY + NH / 2
NR = lambda pts: rot(pts, -7, NX, NY)
n_band = NR([(nx0, ny0), (nx1, ny0), (nx1, ny0 + 5.4), (nx0, ny0 + 5.4)])
n_body = NR([(nx0, ny0 + 7), (nx1, ny0 + 7), (nx1, ny1 - NC), (nx1 - NC, ny1), (nx0, ny1)])
n_flap = NR([(nx1 - NC + 1.4, ny1 - NC + 0.2), (nx1 - 0.2, ny1 - NC + 0.2), (nx1 - NC + 0.2, ny1 - 0.2 + 0.0)])
n_flap = NR([(nx1 - NC + 0.9, ny1 - NC + 0.9), (nx1 + 0.0, ny1 - NC + 0.9), (nx1 - NC + 0.9, ny1)])
notif = vfill(poly(n_band), "#FFFFFFFF") + vfill(poly(n_body), "#FFFFFFFF")
w(os.path.join(RES, "drawable", "ic_stat_slap.xml"), vec(notif, size=24, vp=24))
w(os.path.join(SVG, "brand", "notification_small.svg"),
  f'<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="#000">'
  f'<path d="{poly(n_band)}"/><path d="{poly(n_body)}"/></svg>\n')

# BEEN stamp
bd, bw, bh = text_path(inst_fonts["archivo_display_black"], "BEEN", 17, 0.02)
padx, pady, border = 8, 4.5, 3
SWd, SHd = bw + 2 * padx + 2 * border, bh + 2 * pady + 2 * border
ox, oy = padx + border, pady + border
ring = shape_to_d("rect", f'x="{border/2}" y="{border/2}" width="{SWd-border}" height="{SHd-border}" rx="{6-border/2}"')
# translate glyph path: SVGPathPen output is absolute; wrap in a group with translate
w(os.path.join(RES, "drawable", "stamp_been.xml"), f"""
<?xml version="1.0" encoding="utf-8"?>
<!-- BEEN rubber stamp. Rotate -6 to -17 deg in layout; draw with BlendMode.Multiply over stickers. -->
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="{fmt(SWd)}dp"
    android:height="{fmt(SHd)}dp"
    android:viewportWidth="{fmt(SWd)}"
    android:viewportHeight="{fmt(SHd)}">
    <path
        android:pathData="{ring}"
        android:strokeColor="{C['hello']}"
        android:strokeWidth="{border}" />
    <group android:translateX="{fmt(ox)}" android:translateY="{fmt(oy)}">
        <path
            android:pathData="{bd}"
            android:fillColor="{C['hello']}" />
    </group>
</vector>
""")
w(os.path.join(SVG, "brand", "stamp_been.svg"),
  f'<svg xmlns="http://www.w3.org/2000/svg" width="{fmt(SWd)}" height="{fmt(SHd)}" viewBox="0 0 {fmt(SWd)} {fmt(SHd)}">'
  f'<path d="{ring}" fill="none" stroke="{C["hello"]}" stroke-width="{border}"/>'
  f'<path transform="translate({fmt(ox)} {fmt(oy)})" d="{bd}" fill="{C["hello"]}"/></svg>\n')

# Wordmark (working name)
wd_, ww, wh = text_path(inst_fonts["archivo_display_black"], "SLAP", 100, -0.03)
w(os.path.join(RES, "drawable", "wordmark_slap.xml"), f"""
<?xml version="1.0" encoding="utf-8"?>
<!-- "SLAP" wordmark, Archivo 900 at 68% width, outlined. Working name: the product name is still undecided. -->
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="{fmt(ww * 0.48)}dp"
    android:height="{fmt(wh * 0.48)}dp"
    android:viewportWidth="{fmt(ww)}"
    android:viewportHeight="{fmt(wh)}"
    android:tint="?attr/colorOnSurface">
    <path
        android:pathData="{wd_}"
        android:fillColor="@android:color/white" />
</vector>
""")
w(os.path.join(SVG, "brand", "wordmark_slap.svg"),
  f'<svg xmlns="http://www.w3.org/2000/svg" width="{fmt(ww)}" height="{fmt(wh)}" viewBox="0 0 {fmt(ww)} {fmt(wh)}">'
  f'<path d="{wd_}" fill="{C["ink"]}"/></svg>\n')

json.dump({"bg": bg_svg(), "fg": fg_svg(), "wordmark": [wd_, ww, wh]},
          open(os.path.join(os.path.dirname(__file__), "brand.json"), "w"))

# ---------------------------------------------------------------- values
colors = "\n".join(f'    <!-- {COMMENTS[k]} -->\n    <color name="slap_{k}">{v}</color>' for k, v in C.items())
w(os.path.join(RES, "values", "slap_colors.xml"), f"""
<?xml version="1.0" encoding="utf-8"?>
<!-- Slap palette. One job per ink: red is HELLO and BEEN, yellow is selection, blue is you. -->
<resources>
{colors}

    <!-- Mood inks: band, selected chip fill, stamped history row. Band text is always slap_stock. -->
    <color name="slap_mood_hungry">@color/slap_hello</color>
    <color name="slap_mood_chill">@color/slap_chill</color>
    <color name="slap_mood_wander">@color/slap_ink</color>
    <color name="slap_mood_night">@color/slap_night</color>

    <color name="slap_you_halo">#2E2B56CC</color>
    <color name="slap_scrim">#7316161A</color>
    <color name="slap_tonal_container">#FFD5DDF5</color>
</resources>
""")

DIMENS = [
    ("Spacing", [("space_xs", 4), ("space_sm", 8), ("space_sticker_pad", 10), ("space_md", 12),
                 ("space_sticker_pad_lg", 14), ("space_lg", 16), ("space_xl", 20), ("space_xxl", 24),
                 ("gutter_map", 16), ("gutter_sheet", 20)]),
    ("Corners", [("radius_sticker", 3), ("radius_label", 4), ("radius_stamp", 6), ("radius_filter_chip", 8),
                 ("radius_fab", 16), ("radius_sheet", 28)]),
    ("Slap size ramp (match strength: exactly three steps)", [("slap_large", 156), ("slap_medium", 122), ("slap_small", 98),
                 ("slap_hero", 300), ("slap_curl", 26), ("pick_card_width", 312)]),
    ("Controls", [("touch_min", 48), ("button_height", 44), ("button_height_detail", 48), ("button_height_note", 40),
                  ("search_height", 52), ("avatar_size", 52), ("mood_chip_min_height", 48), ("fab_size", 56),
                  ("filter_chip_height", 32), ("tab_height", 48), ("nav_bar_height", 80),
                  ("nav_indicator_width", 64), ("nav_indicator_height", 32), ("icon_size", 24),
                  ("grab_handle_width", 32), ("grab_handle_height", 4), ("you_dot", 18), ("you_halo", 12)]),
    ("Ink rules", [("rule_thin", 2), ("rule_strike", 3), ("rule_tab_indicator", 5), ("label_chip_border", 1.5),
                   ("selected_outline", 3), ("selected_outline_offset", 2), ("focus_ring", 3)]),
    ("Layout", [("detail_map_height", 330), ("detail_body_top", 270), ("hero_overlap", 58), ("history_overlap", -4)]),
]
dm = ""
for title, items in DIMENS:
    dm += f"\n    <!-- {title} -->\n" + "\n".join(f'    <dimen name="slap_{n}">{fmt(v)}dp</dimen>' for n, v in items) + "\n"
w(os.path.join(RES, "values", "slap_dimens.xml"), f"""
<?xml version="1.0" encoding="utf-8"?>
<resources>{dm}
    <!-- Tilt budget, in degrees: the more there is to read, the less it tilts. -->
    <item name="slap_tilt_map_max" format="float" type="dimen">6</item>
    <item name="slap_tilt_card_max" format="float" type="dimen">1.5</item>
    <item name="slap_tilt_hero" format="float" type="dimen">-3</item>
    <item name="slap_tilt_mood_selected" format="float" type="dimen">-2.5</item>
</resources>
""")

w(os.path.join(RES, "values", "slap_integers.xml"), """
<?xml version="1.0" encoding="utf-8"?>
<resources>
    <!-- Peel-and-slap motion, ms -->
    <integer name="slap_motion_peel">320</integer>
    <integer name="slap_motion_stick">460</integer>
    <integer name="slap_motion_stick_delay">140</integer>
    <integer name="slap_motion_stick_stagger">70</integer>
    <integer name="slap_motion_chip_tilt">350</integer>
    <integer name="slap_motion_chip_color">200</integer>
    <integer name="slap_motion_reduced_fade">150</integer>
</resources>
""")
w(os.path.join(RES, "interpolator", "slap_overshoot.xml"), """
<?xml version="1.0" encoding="utf-8"?>
<!-- Stick: lands with a short overshoot. cubic-bezier(.34,1.56,.64,1) -->
<pathInterpolator xmlns:android="http://schemas.android.com/apk/res/android"
    android:controlX1="0.34" android:controlY1="1.56"
    android:controlX2="0.64" android:controlY2="1" />
""")
w(os.path.join(RES, "interpolator", "slap_ease_out.xml"), """
<?xml version="1.0" encoding="utf-8"?>
<!-- Peel and general exits. cubic-bezier(.16,1,.3,1) -->
<pathInterpolator xmlns:android="http://schemas.android.com/apk/res/android"
    android:controlX1="0.16" android:controlY1="1"
    android:controlX2="0.3" android:controlY2="1" />
""")

TYPE = [  # style, font, size sp, lineHeight sp or None, letterSpacing em, caps, tnum
    ("Display", "@font/archivo_display_black", 56, 50, -0.02, True, False),
    ("MoodWordLarge", "@font/archivo_display_black", 46, 46, -0.01, True, False),
    ("MoodWord", "@font/archivo_mood_black", 28, 28, -0.01, True, False),
    ("Headline", "@font/archivo_headline_black", 24, 26, -0.005, True, False),
    ("HeadlineSmall", "@font/archivo_headline_black", 22, 24, -0.005, True, False),
    ("Title", "@font/archivo_headline_black", 15, 20, 0.02, True, False),
    ("Body", "@font/archivo_regular", 16, 24, 0, False, False),
    ("BodySmall", "@font/archivo_regular", 14, 20, 0, False, False),
    ("Label", "@font/archivo_semibold", 13, 18, 0, False, True),
    ("LabelBold", "@font/archivo_bold", 13, 18, 0, False, True),
    ("NavLabel", "@font/archivo_semibold", 12, 16, 0, False, False),
    ("Button", "@font/archivo_bold", 14, 20, 0, False, False),
    ("Tab", "@font/archivo_extrabold", 14, 20, 0, False, False),
    ("Band", "@font/archivo_extrabold", 11, 14, 0.08, True, False),
    ("PlaceHero", "@font/kalam_bold", 46, 44, 0, False, False),
    ("PlaceName", "@font/kalam_bold", 31, 31, 0, False, False),
    ("PlaceSlapLarge", "@font/kalam_bold", 30, 30, 0, False, False),
    ("PlaceSlapMedium", "@font/kalam_bold", 22, 22, 0, False, False),
    ("PlaceSlapSmall", "@font/kalam_bold", 17, 17, 0, False, False),
    ("PlaceList", "@font/kalam_bold", 22, 22, 0, False, False),
]
ts = ""
for n, font, size, lh, ls, caps, tnum in TYPE:
    ts += f'\n    <style name="TextAppearance.Slap.{n}" parent="TextAppearance.Material3.BodyLarge">\n'
    ts += f'        <item name="fontFamily">{font}</item>\n        <item name="android:fontFamily">{font}</item>\n'
    ts += f'        <item name="android:textStyle">normal</item>\n'
    ts += f'        <item name="android:textSize">{size}sp</item>\n        <item name="lineHeight">{lh}sp</item>\n'
    ts += f'        <item name="android:letterSpacing">{ls}</item>\n        <item name="android:textAllCaps">{"true" if caps else "false"}</item>\n'
    if tnum:
        ts += '        <item name="android:fontFeatureSettings">tnum</item>\n'
    ts += "    </style>\n"
w(os.path.join(RES, "values", "slap_type.xml"), f"""
<?xml version="1.0" encoding="utf-8"?>
<!-- Type scale. Archivo condensed 900 for every UI heading; Kalam is for place names only. -->
<resources>{ts}</resources>
""")

w(os.path.join(RES, "values", "slap_themes.xml"), """
<?xml version="1.0" encoding="utf-8"?>
<!-- Requires com.google.android.material:material 1.12+ and androidx.core:core-splashscreen.
     Light theme only: the dark theme is an open design decision, do not invert these tokens. -->
<resources xmlns:tools="http://schemas.android.com/tools">

    <style name="Theme.Slap" parent="Theme.Material3.Light.NoActionBar">
        <item name="colorPrimary">@color/slap_ink</item>
        <item name="colorOnPrimary">@color/slap_stock</item>
        <item name="colorPrimaryContainer">@color/slap_hello</item>
        <item name="colorOnPrimaryContainer">@color/slap_stock</item>
        <item name="colorPrimaryInverse">@color/slap_hi</item>

        <item name="colorSecondary">@color/slap_ink_soft</item>
        <item name="colorOnSecondary">@color/slap_stock</item>
        <item name="colorSecondaryContainer">@color/slap_hi</item>
        <item name="colorOnSecondaryContainer">@color/slap_ink</item>

        <item name="colorTertiary">@color/slap_postal</item>
        <item name="colorOnTertiary">@color/slap_stock</item>
        <item name="colorTertiaryContainer">@color/slap_tonal_container</item>
        <item name="colorOnTertiaryContainer">@color/slap_ink</item>

        <item name="colorError">@color/slap_hello</item>
        <item name="colorOnError">@color/slap_stock</item>

        <item name="android:colorBackground">@color/slap_concrete</item>
        <item name="colorOnBackground">@color/slap_ink</item>
        <item name="colorSurface">@color/slap_stock</item>
        <item name="colorOnSurface">@color/slap_ink</item>
        <item name="colorSurfaceVariant">@color/slap_stock_faded</item>
        <item name="colorOnSurfaceVariant">@color/slap_ink_soft</item>
        <item name="colorSurfaceInverse">@color/slap_ink</item>
        <item name="colorOnSurfaceInverse">@color/slap_stock</item>
        <item name="colorSurfaceContainerLowest">@android:color/white</item>
        <item name="colorSurfaceContainerLow">@color/slap_stock</item>
        <item name="colorSurfaceContainer">@color/slap_shell</item>
        <item name="colorSurfaceContainerHigh">@color/slap_stock_faded</item>
        <item name="colorSurfaceContainerHighest">@color/slap_street</item>
        <item name="colorOutline">@color/slap_ink_mute</item>
        <item name="colorOutlineVariant">@color/slap_concrete_deep</item>
        <item name="android:colorControlNormal">@color/slap_ink</item>

        <item name="fontFamily">@font/archivo</item>
        <item name="android:fontFamily">@font/archivo</item>
        <item name="textAppearanceDisplayLarge">@style/TextAppearance.Slap.Display</item>
        <item name="textAppearanceDisplayMedium">@style/TextAppearance.Slap.MoodWordLarge</item>
        <item name="textAppearanceDisplaySmall">@style/TextAppearance.Slap.MoodWord</item>
        <item name="textAppearanceHeadlineLarge">@style/TextAppearance.Slap.Headline</item>
        <item name="textAppearanceHeadlineMedium">@style/TextAppearance.Slap.HeadlineSmall</item>
        <item name="textAppearanceHeadlineSmall">@style/TextAppearance.Slap.HeadlineSmall</item>
        <item name="textAppearanceTitleLarge">@style/TextAppearance.Slap.Title</item>
        <item name="textAppearanceTitleMedium">@style/TextAppearance.Slap.Tab</item>
        <item name="textAppearanceBodyLarge">@style/TextAppearance.Slap.Body</item>
        <item name="textAppearanceBodyMedium">@style/TextAppearance.Slap.BodySmall</item>
        <item name="textAppearanceLabelLarge">@style/TextAppearance.Slap.Button</item>
        <item name="textAppearanceLabelMedium">@style/TextAppearance.Slap.Label</item>
        <item name="textAppearanceLabelSmall">@style/TextAppearance.Slap.Band</item>

        <item name="shapeAppearanceCornerExtraSmall">@style/ShapeAppearance.Slap.Sticker</item>
        <item name="shapeAppearanceCornerLarge">@style/ShapeAppearance.Slap.Fab</item>
        <item name="shapeAppearanceCornerExtraLarge">@style/ShapeAppearance.Slap.Sheet</item>

        <item name="android:statusBarColor">@android:color/transparent</item>
        <item name="android:navigationBarColor">@android:color/transparent</item>
        <item name="android:windowLightStatusBar">true</item>
        <item name="android:windowLightNavigationBar" tools:targetApi="o_mr1">true</item>
        <item name="android:textColorHighlight">@color/slap_hi</item>
    </style>

    <style name="ShapeAppearance.Slap.Sticker" parent="">
        <item name="cornerFamily">rounded</item>
        <item name="cornerSize">@dimen/slap_radius_sticker</item>
    </style>
    <style name="ShapeAppearance.Slap.Fab" parent="">
        <item name="cornerFamily">rounded</item>
        <item name="cornerSize">@dimen/slap_radius_fab</item>
    </style>
    <style name="ShapeAppearance.Slap.Sheet" parent="">
        <item name="cornerFamily">rounded</item>
        <item name="cornerSize">@dimen/slap_radius_sheet</item>
    </style>

    <!-- Launch theme: set on the activity in the manifest, call installSplashScreen() in onCreate. -->
    <style name="Theme.Slap.Starting" parent="Theme.SplashScreen">
        <item name="windowSplashScreenBackground">@color/slap_concrete</item>
        <item name="windowSplashScreenAnimatedIcon">@drawable/ic_splash</item>
        <item name="postSplashScreenTheme">@style/Theme.Slap</item>
    </style>
</resources>
""")

# Google Maps style
mapstyle = [
    {"elementType": "geometry", "stylers": [{"color": C["concrete"]}]},
    {"elementType": "labels.icon", "stylers": [{"visibility": "off"}]},
    {"elementType": "labels.text.fill", "stylers": [{"color": C["street_label"]}]},
    {"elementType": "labels.text.stroke", "stylers": [{"color": C["concrete"]}, {"weight": 3}]},
    {"featureType": "administrative", "elementType": "geometry", "stylers": [{"visibility": "off"}]},
    {"featureType": "administrative.locality", "elementType": "labels", "stylers": [{"visibility": "off"}]},
    {"featureType": "administrative.neighborhood", "stylers": [{"visibility": "off"}]},
    {"featureType": "landscape.man_made", "elementType": "geometry", "stylers": [{"color": "#DCD9D1"}]},
    {"featureType": "poi", "stylers": [{"visibility": "off"}]},
    {"featureType": "poi.park", "stylers": [{"visibility": "on"}]},
    {"featureType": "poi.park", "elementType": "geometry", "stylers": [{"color": C["park"]}]},
    {"featureType": "poi.park", "elementType": "labels", "stylers": [{"visibility": "off"}]},
    {"featureType": "road", "elementType": "geometry", "stylers": [{"color": C["street"]}]},
    {"featureType": "road", "elementType": "geometry.stroke", "stylers": [{"visibility": "off"}]},
    {"featureType": "road", "elementType": "labels.text.fill", "stylers": [{"color": C["street_label"]}]},
    {"featureType": "road.highway", "elementType": "labels", "stylers": [{"visibility": "off"}]},
    {"featureType": "road.local", "elementType": "labels", "stylers": [{"visibility": "simplified"}]},
    {"featureType": "transit", "stylers": [{"visibility": "off"}]},
    {"featureType": "water", "elementType": "geometry", "stylers": [{"color": C["concrete_deep"]}]},
    {"featureType": "water", "elementType": "labels", "stylers": [{"visibility": "off"}]},
]
w(os.path.join(RES, "raw", "map_style.json"), json.dumps(mapstyle, indent=2) + "\n")

# ---------------------------------------------------------------- Compose
def kc(hexv):
    return "Color(0xFF" + hexv[1:].upper() + ")"

ccols = "\n".join(f"    /** {COMMENTS[k]} */\n    val {re.sub(r'_(.)', lambda m: m.group(1).upper(), k).capitalize() if False else ''.join(p.capitalize() for p in k.split('_'))} = {kc(v)}"
                  for k, v in C.items())
w(os.path.join(OUT, "android", "compose", "Color.kt"), f"""
package {PKG}

import androidx.compose.material3.lightColorScheme
import androidx.compose.ui.graphics.Color

/** Slap palette. One job per ink: red is HELLO and BEEN, yellow is selection, blue is you. */
object SlapColors {{
{ccols}

    val YouHalo = Color(0x2E2B56CC)
    val Scrim = Color(0x7316161A)
}}

/** A mood owns its band ink: chip fill when selected, every slap band in its layer, stamped history rows. */
enum class Mood(val label: String, val ink: Color) {{
    Hungry("Hungry", SlapColors.Hello),
    Chill("Chill", SlapColors.Chill),
    Wander("Wander", SlapColors.Ink),
    NightOut("Night out", SlapColors.Night),
}}

/** Material 3 roles. Light only: the dark theme is an open decision; do not derive it by inversion. */
val SlapLightColorScheme = lightColorScheme(
    primary = SlapColors.Ink,
    onPrimary = SlapColors.Stock,
    primaryContainer = SlapColors.Hello,
    onPrimaryContainer = SlapColors.Stock,
    inversePrimary = SlapColors.Hi,
    secondary = SlapColors.InkSoft,
    onSecondary = SlapColors.Stock,
    secondaryContainer = SlapColors.Hi,        // nav indicator, tonal Save button
    onSecondaryContainer = SlapColors.Ink,
    tertiary = SlapColors.Postal,              // you: avatar, location
    onTertiary = SlapColors.Stock,
    tertiaryContainer = Color(0xFFD5DDF5),
    onTertiaryContainer = SlapColors.Ink,
    error = SlapColors.Hello,
    onError = SlapColors.Stock,
    background = SlapColors.Concrete,
    onBackground = SlapColors.Ink,
    surface = SlapColors.Stock,
    onSurface = SlapColors.Ink,
    surfaceVariant = SlapColors.StockFaded,
    onSurfaceVariant = SlapColors.InkSoft,
    surfaceTint = SlapColors.Stock,            // neutralises tonal tint: depth is shadow, not hue
    inverseSurface = SlapColors.Ink,
    inverseOnSurface = SlapColors.Stock,
    outline = SlapColors.InkMute,
    outlineVariant = SlapColors.ConcreteDeep,
    scrim = SlapColors.Ink,
    surfaceBright = SlapColors.Stock,
    surfaceDim = SlapColors.Concrete,
    surfaceContainerLowest = Color.White,
    surfaceContainerLow = SlapColors.Stock,    // bottom sheets
    surfaceContainer = SlapColors.Shell,       // navigation bar
    surfaceContainerHigh = SlapColors.StockFaded,
    surfaceContainerHighest = SlapColors.Street,
)
""")

ktype = []
def tstyle(fam, size, lh, ls, weight="FontWeight.Black", tnum=False):
    f = f'fontFeatureSettings = "tnum", ' if tnum else ""
    return (f"TextStyle(fontFamily = {fam}, fontWeight = {weight}, fontSize = {size}.sp, "
            f"lineHeight = {lh}.sp, letterSpacing = {ls}.em{', ' + f.rstrip(', ') if tnum else ''})")

w(os.path.join(OUT, "android", "compose", "Type.kt"), f"""
package {PKG}

import androidx.compose.material3.Typography
import androidx.compose.runtime.Immutable
import androidx.compose.runtime.staticCompositionLocalOf
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.Font
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.em
import androidx.compose.ui.unit.sp
import com.example.slap.R

// Condensed widths are baked into static instances, so they work on every API level.
// Uppercase is applied at call sites (text.uppercase()) for Display, MoodWord, Headline, Title, Band.
val ArchivoDisplay = FontFamily(Font(R.font.archivo_display_black, FontWeight.Black))   // width 68
val ArchivoMood = FontFamily(Font(R.font.archivo_mood_black, FontWeight.Black))         // width 72
val ArchivoHeadline = FontFamily(Font(R.font.archivo_headline_black, FontWeight.Black)) // width 78
val Archivo = FontFamily(
    Font(R.font.archivo_regular, FontWeight.Normal),
    Font(R.font.archivo_semibold, FontWeight.SemiBold),
    Font(R.font.archivo_bold, FontWeight.Bold),
    Font(R.font.archivo_extrabold, FontWeight.ExtraBold),
)
/** The marker hand. Place names only: never headings, buttons, moods or body. */
val Kalam = FontFamily(Font(R.font.kalam_bold, FontWeight.Bold))

val SlapTypography = Typography(
    displayLarge = {tstyle("ArchivoDisplay", 56, 50, -0.02)},
    displayMedium = {tstyle("ArchivoDisplay", 46, 46, -0.01)},   // mood word, picker
    displaySmall = {tstyle("ArchivoMood", 28, 28, -0.01)},       // mood word, chips
    headlineLarge = {tstyle("ArchivoHeadline", 24, 26, -0.005)},
    headlineMedium = {tstyle("ArchivoHeadline", 22, 24, -0.005)},
    headlineSmall = {tstyle("ArchivoHeadline", 22, 24, -0.005)},
    titleLarge = {tstyle("ArchivoHeadline", 15, 20, 0.02)},      // section heads
    titleMedium = {tstyle("Archivo", 14, 20, 0, "FontWeight.ExtraBold")},   // tabs
    titleSmall = {tstyle("Archivo", 14, 20, 0, "FontWeight.Bold")},
    bodyLarge = {tstyle("Archivo", 16, 24, 0, "FontWeight.Normal")},
    bodyMedium = {tstyle("Archivo", 14, 20, 0, "FontWeight.Normal")},
    bodySmall = {tstyle("Archivo", 13, 18, 0, "FontWeight.Normal")},
    labelLarge = {tstyle("Archivo", 14, 20, 0, "FontWeight.Bold")},        // buttons
    labelMedium = {tstyle("Archivo", 12, 16, 0, "FontWeight.SemiBold", True)}, // nav labels, meta
    labelSmall = {tstyle("Archivo", 11, 14, 0.08, "FontWeight.ExtraBold")},   // sticker band
)

/** Styles outside the Material scale. */
@Immutable
data class SlapExtraType(
    val label: TextStyle = {tstyle("Archivo", 13, 18, 0, "FontWeight.SemiBold", True)},
    val placeHero: TextStyle = {tstyle("Kalam", 46, 44, 0, "FontWeight.Bold")},
    val placeName: TextStyle = {tstyle("Kalam", 31, 31, 0, "FontWeight.Bold")},
    val placeSlapLarge: TextStyle = {tstyle("Kalam", 30, 30, 0, "FontWeight.Bold")},
    val placeSlapMedium: TextStyle = {tstyle("Kalam", 22, 22, 0, "FontWeight.Bold")},
    val placeSlapSmall: TextStyle = {tstyle("Kalam", 17, 17, 0, "FontWeight.Bold")},
    val placeList: TextStyle = {tstyle("Kalam", 22, 22, 0, "FontWeight.Bold")},
    val stamp: TextStyle = {tstyle("ArchivoDisplay", 17, 17, 0.02)},
)

val LocalSlapType = staticCompositionLocalOf {{ SlapExtraType() }}
""")

w(os.path.join(OUT, "android", "compose", "Shape.kt"), f"""
package {PKG}

import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.Shapes
import androidx.compose.ui.geometry.Size
import androidx.compose.ui.graphics.Outline
import androidx.compose.ui.graphics.Path
import androidx.compose.ui.graphics.Shape
import androidx.compose.ui.unit.Density
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.LayoutDirection
import androidx.compose.ui.unit.dp

val SlapShapes = Shapes(
    extraSmall = RoundedCornerShape(3.dp),  // stickers, cards, label chips
    small = RoundedCornerShape(4.dp),       // mood chips, notes
    medium = RoundedCornerShape(8.dp),      // filter chips
    large = RoundedCornerShape(16.dp),      // FAB, nav indicator
    extraLarge = RoundedCornerShape(28.dp), // sheet tops
)

object SlapShape {{
    val Sticker = RoundedCornerShape(3.dp)
    val Stamp = RoundedCornerShape(6.dp)
    val SheetTop = RoundedCornerShape(topStart = 28.dp, topEnd = 28.dp)
}}

/**
 * Closing-soon sticker: the bottom-right corner is cut away. Draw the folded flap
 * (a triangle filled with SlapColors.CurlShade -> CurlLight) over the cut, and swap the
 * Sticker shadow for a drop shadow that follows this outline.
 */
class CurlCornerShape(private val curl: Dp = 26.dp, private val corner: Dp = 3.dp) : Shape {{
    override fun createOutline(size: Size, layoutDirection: LayoutDirection, density: Density): Outline {{
        val c = with(density) {{ curl.toPx() }}
        val r = with(density) {{ corner.toPx() }}
        val p = Path().apply {{
            moveTo(r, 0f)
            lineTo(size.width - r, 0f)
            quadraticTo(size.width, 0f, size.width, r)
            lineTo(size.width, size.height - c)
            lineTo(size.width - c, size.height)
            lineTo(r, size.height)
            quadraticTo(0f, size.height, 0f, size.height - r)
            lineTo(0f, r)
            quadraticTo(0f, 0f, r, 0f)
            close()
        }}
        return Outline.Generic(p)
    }}
}}
""")

w(os.path.join(OUT, "android", "compose", "Motion.kt"), f"""
package {PKG}

import androidx.compose.animation.core.CubicBezierEasing
import androidx.compose.ui.unit.dp

/** Peel-and-slap. With system animations removed, use 150 ms linear fades and drop the chip tilt. */
object SlapMotion {{
    val EaseOut = CubicBezierEasing(0.16f, 1f, 0.3f, 1f)
    val Overshoot = CubicBezierEasing(0.34f, 1.56f, 0.64f, 1f)

    // Peel: outgoing slaps rotate +18 deg, rise 40dp, scale to 0.9, fade.
    const val PeelMs = 320
    const val PeelRotation = 18f
    val PeelRise = 40.dp
    const val PeelScale = 0.9f

    // Stick: incoming slaps start at 1.25x and -8 deg with Lift shadow, largest first.
    const val StickMs = 460
    const val StickDelayMs = 140
    const val StickStaggerMs = 70
    const val StickStartScale = 1.25f
    const val StickStartRotation = -8f

    const val ChipTiltMs = 350
    const val ChipColorMs = 200
    const val ReducedFadeMs = 150
}}

/** Soft, ink-tinted, downward-only shadows. Use Modifier.dropShadow / shadow with these values. */
object SlapElevation {{
    val Sticker = 3.dp   // rest: 0 3 7 ink@26%
    val Lift = 10.dp     // hover, selected, hero: 0 10 22 ink@28%
    val Sheet = 3.dp     // upward: 0 -3 12 ink@14%
}}

/** The three-step match ramp. Never add a fourth size; never size by anything else. */
object SlapSize {{
    val Large = 156.dp
    val Medium = 122.dp
    val Small = 98.dp
    val Hero = 300.dp
    val PickCard = 312.dp
    val Curl = 26.dp
}}

/** Tilt budget, degrees. Anything with a sentence on it stays within 1.5. */
object SlapTilt {{
    const val MapMax = 6f
    const val CardMax = 1.5f
    const val Card = 0.8f
    const val Hero = -3f
    const val MoodSelected = -2.5f
}}
""")

w(os.path.join(OUT, "android", "compose", "Theme.kt"), f"""
package {PKG}

import androidx.compose.material3.MaterialTheme
import androidx.compose.runtime.Composable
import androidx.compose.runtime.CompositionLocalProvider

/** Light only for now. Dynamic Color is deliberately off: the inks carry meaning. */
@Composable
fun SlapTheme(content: @Composable () -> Unit) {{
    CompositionLocalProvider(LocalSlapType provides SlapExtraType()) {{
        MaterialTheme(
            colorScheme = SlapLightColorScheme,
            typography = SlapTypography,
            shapes = SlapShapes,
            content = content,
        )
    }}
}}

object Slap {{
    val type: SlapExtraType
        @Composable get() = LocalSlapType.current
}}
""")
print("ok")
