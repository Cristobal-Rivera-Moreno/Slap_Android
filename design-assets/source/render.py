import json, os, subprocess, sys
from PIL import Image
S, A = sys.argv[1], sys.argv[2]
B = json.load(open(os.path.join(S, "brand.json")))
CH = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
R = os.path.join(S, "r"); os.makedirs(R, exist_ok=True)
FONT = os.path.join(A, "fonts")
def shot(name, html, w, h):
    p = os.path.join(R, name + ".html"); open(p, "w").write(html)
    out = os.path.join(R, name + ".png")
    subprocess.run([CH, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
        "--default-background-color=00000000", f"--window-size={w},{h}", f"--screenshot={out}", "file://" + p],
        check=True, capture_output=True)
    return out
def page(body, w, h, extra=""):
    return f"""<!doctype html><meta charset=utf-8><style>
@font-face{{font-family:Archivo;src:url('file://{FONT}/Archivo[wdth,wght].ttf');font-weight:100 900;font-stretch:62% 125%}}
@font-face{{font-family:Kalam;src:url('file://{FONT}/Kalam-Bold.ttf');font-weight:700}}
html,body{{margin:0;width:{w}px;height:{h}px;background:transparent;overflow:hidden}}{extra}</style>{body}"""
art = B["bg"] + B["fg"]
def icon(vb, clip):
    return f'<svg width="512" height="512" viewBox="{vb}" xmlns="http://www.w3.org/2000/svg"><defs><clipPath id="m">{clip}</clipPath></defs><g clip-path="url(#m)">{art}</g></svg>'
# legacy: show central 76 units; mask inset 2/48 of size
vb = "16 16 76 76"; ins = 76*2/48
sq = icon(vb, f'<rect x="{16+ins}" y="{16+ins}" width="{76-2*ins}" height="{76-2*ins}" rx="{76*6/48}"/>')
rd = icon(vb, f'<circle cx="54" cy="54" r="{38-ins}"/>')
play = f'<svg width="512" height="512" viewBox="11 11 86 86" xmlns="http://www.w3.org/2000/svg">{art}</svg>'
srcs = {"sq": shot("sq", page(sq,512,512),512,512), "rd": shot("rd", page(rd,512,512),512,512),
        "play": shot("play", page(play,512,512),512,512)}
dens = {"mdpi":48,"hdpi":72,"xhdpi":96,"xxhdpi":144,"xxxhdpi":192}
for d, px in dens.items():
    od = os.path.join(A, "android", "res", f"mipmap-{d}"); os.makedirs(od, exist_ok=True)
    Image.open(srcs["sq"]).convert("RGBA").resize((px,px), Image.LANCZOS).save(os.path.join(od,"ic_launcher.png"), optimize=True)
    Image.open(srcs["rd"]).convert("RGBA").resize((px,px), Image.LANCZOS).save(os.path.join(od,"ic_launcher_round.png"), optimize=True)
os.makedirs(os.path.join(A,"playstore"), exist_ok=True)
Image.open(srcs["play"]).convert("RGB").save(os.path.join(A,"playstore","icon-512.png"), optimize=True)
