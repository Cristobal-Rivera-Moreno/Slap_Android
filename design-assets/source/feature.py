import sys, subprocess, os
S, A = sys.argv[1], sys.argv[2]
F = A + "/fonts"
def slap(x, y, w, r, band, bandtxt, name, ns, dist, extra=""):
    return f'''<div class="slap {extra}" style="left:{x}px;top:{y}px;width:{w}px;--r:{r}deg"><div class="band" style="background:{band}">{bandtxt}</div><div class="nm" style="font-size:{ns}px">{name}</div><div class="ds">{dist}</div></div>'''
h = f"""<!doctype html><meta charset=utf-8><style>
@font-face{{font-family:Archivo;src:url('file://{F}/Archivo[wdth,wght].ttf');font-weight:100 900;font-stretch:62% 125%}}
@font-face{{font-family:Kalam;src:url('file://{F}/Kalam-Bold.ttf');font-weight:700}}
html,body{{margin:0;width:1024px;height:500px;overflow:hidden;background:#D3CFC6;font-family:Archivo}}
svg.map{{position:absolute;inset:0}}
.slap{{position:absolute;background:#FFFEF7;border-radius:3px;box-shadow:0 3px 7px rgba(22,22,26,.26);text-align:center;transform:translate(-50%,-50%) rotate(var(--r));transform-origin:50% 0}}
.slap.big{{box-shadow:0 10px 22px rgba(22,22,26,.28)}}
.band{{color:#FFFEF7;font-weight:800;font-size:12px;letter-spacing:.08em;text-transform:uppercase;padding:6px 6px 4px;border-radius:3px 3px 0 0}}
.nm{{font-family:Kalam;font-weight:700;line-height:1;padding:10px 8px 2px;color:#16161A}}
.ds{{font-size:12px;font-weight:600;color:#4A4842;padding-bottom:9px;font-feature-settings:'tnum'}}
.you{{position:absolute;left:640px;top:300px;width:18px;height:18px;border-radius:50%;background:#2B56CC;border:3px solid #FFFEF7;box-shadow:0 0 0 12px rgba(43,86,204,.18),0 3px 7px rgba(22,22,26,.26);transform:translate(-50%,-50%)}}
.mark{{position:absolute;left:64px;top:118px;background:#FFFEF7;border-radius:4px;box-shadow:0 10px 22px rgba(22,22,26,.28);transform:rotate(-3deg);width:330px}}
.mark .hb{{background:#D02A23;color:#FFFEF7;font-weight:800;font-size:15px;letter-spacing:.12em;text-transform:uppercase;padding:10px 18px 8px;border-radius:4px 4px 0 0}}
.mark .wm{{font-weight:900;font-stretch:68%;font-size:150px;line-height:.82;letter-spacing:-.03em;padding:22px 18px 10px;color:#16161A}}
.moods{{position:absolute;left:70px;top:372px;display:flex;gap:10px}}
.moods span{{font-weight:900;font-stretch:72%;font-size:28px;text-transform:uppercase;padding:10px 14px 7px;border-radius:4px;background:#FFFEF7;box-shadow:0 3px 7px rgba(22,22,26,.26);line-height:1;color:#16161A}}
.moods .on{{background:#D02A23;color:#FFFEF7;transform:rotate(-2.5deg)}}
</style>
<svg class="map" width="1024" height="500" viewBox="0 0 1024 500">
<path d="M760 40 L960 20 L990 190 L790 210 Z" fill="#BEC5AC"/>
<circle cx="560" cy="430" r="60" fill="#DCD9D1"/>
<g fill="none" stroke="#E7E4DD" stroke-linecap="round">
<path d="M-20 250 L1040 190" stroke-width="24"/><path d="M500 -20 L560 520" stroke-width="22"/>
<path d="M860 -20 L900 520" stroke-width="16"/><path d="M-20 90 L1040 50" stroke-width="12"/>
<path d="M-20 420 C 300 400 600 470 1040 440" stroke-width="14"/><path d="M700 -20 L720 520" stroke-width="10"/>
<path d="M300 -20 L330 520" stroke-width="10"/><path d="M560 430 L1040 330M560 430 L420 520" stroke-width="8"/></g>
<g fill="#8C887F" font-family="Archivo" font-size="11" font-weight="700" letter-spacing="1.6">
<text x="590" y="222" transform="rotate(-3.3 590 222)">THE HIGH STREET</text></g></svg>
<div class="mark"><div class="hb">Hello, what's your mood?</div><div class="wm">SLAP</div></div>
<div class="moods"><span class="on">Hungry</span><span>Chill</span><span>Wander</span><span>Night out</span></div>
<div class="you"></div>
{slap(790, 280, 168, -4, '#D02A23', 'Hello, eat at', 'Taco window', 32, '3 min')}
{slap(640, 120, 128, 5, '#D02A23', 'Hello', 'Bao buns', 23, '6 min')}
{slap(940, 120, 108, -6, '#D02A23', 'Hello', 'Churros', 18, '8 min')}
{slap(950, 410, 108, 4, '#D02A23', 'Hello', 'Noodle bar', 18, '9 min')}
"""
p = S + "/r/feature.html"; open(p, "w").write(h)
os.makedirs(A + "/playstore", exist_ok=True)
subprocess.run(["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome","--headless=new","--disable-gpu","--hide-scrollbars","--allow-file-access-from-files","--force-device-scale-factor=1","--window-size=1024,500","--screenshot="+A+"/playstore/feature-graphic-1024x500.png","file://"+p],check=True,capture_output=True)
