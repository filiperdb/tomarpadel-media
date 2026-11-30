A='file:///home/claude/bk/'
html=f'''<!doctype html><meta charset=utf-8><style>@font-face{{font-family:'Archivo';src:url('{A}assets/archivo.woff2');font-weight:100 900;font-stretch:62% 125%}}
*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;overflow:hidden;position:relative;font-family:Archivo;color:#fff;background:radial-gradient(120% 80% at 50% 30%,#d8173a 0%,#c8102e 50%,#a30d25 100%)}}
.k{{font-weight:900;font-stretch:125%;text-transform:uppercase}}</style><body>
<div style="position:absolute;left:64px;right:64px;top:200px;display:flex;justify-content:space-between;align-items:flex-start">
<div class="k" style="font-size:22px;line-height:1.15;letter-spacing:.06em">4 · 5 · 6 Dezembro<br>2026</div>
<img src="{A}logos/branco_horizontal.png" style="height:30px;margin-top:4px">
<div class="k" style="font-size:22px;line-height:1.15;letter-spacing:.06em;text-align:right">TomarPadel 2.0<br>Tomar</div></div>
<div style="position:absolute;left:0;right:0;top:320px;text-align:center">
<div class="k" style="font-size:52px;letter-spacing:.3em">Torneio de</div>
<div class="k" style="font-size:215px;line-height:.9;letter-spacing:-.02em;margin-top:6px">Natal</div></div>
<div style="position:absolute;left:64px;top:640px;display:flex;gap:16px">
<div style="background:#fff;color:#c8102e;font-weight:900;font-stretch:115%;font-size:34px;letter-spacing:.04em;padding:10px 24px;text-transform:uppercase">Sexta e Sábado</div>
<div style="border:3px solid #fff;font-weight:900;font-stretch:115%;font-size:34px;letter-spacing:.04em;padding:7px 22px;text-transform:uppercase">Com DJ</div></div>
<div style="position:absolute;left:64px;right:64px;top:740px;height:640px;border-radius:28px;overflow:hidden;background:linear-gradient(90deg,#0f2a26,#123a3a);box-shadow:0 30px 60px rgba(0,0,0,.35)">
<img src="dj.jpg" style="position:absolute;left:-120px;top:50px;width:1320px;-webkit-mask-image:linear-gradient(180deg,transparent 0,#000 70px)"></div>
<div style="position:absolute;left:64px;right:64px;top:1420px;display:flex;justify-content:space-between;align-items:flex-end">
<div><div class="k" style="font-size:110px;line-height:.92;white-space:nowrap">Mr Charles</div><div class="k" style="font-size:44px;letter-spacing:.3em;margin-top:6px">DJ set</div></div></div>
<div style="position:absolute;left:64px;right:64px;top:1610px;display:grid;grid-template-columns:1fr 1fr;gap:20px">
<div style="background:rgba(255,255,255,.12);border:2px solid rgba(255,255,255,.35);border-radius:20px;padding:18px 26px"><div style="font-weight:700;font-size:26px;letter-spacing:.14em;text-transform:uppercase;opacity:.85">Sexta, 4 Dez</div><div class="k" style="font-size:50px;margin-top:4px">00h às 03h</div></div>
<div style="background:rgba(255,255,255,.12);border:2px solid rgba(255,255,255,.35);border-radius:20px;padding:18px 26px"><div style="font-weight:700;font-size:26px;letter-spacing:.14em;text-transform:uppercase;opacity:.85">Sábado, 5 Dez</div><div class="k" style="font-size:50px;margin-top:4px">00h às 03h</div></div></div>
</body>'''
open('t.html','w').write(html)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1080,'height':1920});pg.goto('file:///home/claude/dj/t.html');pg.wait_for_timeout(800);pg.screenshot(path='dj-torneio-natal-story.png');b.close()
from PIL import Image;Image.open('dj-torneio-natal-story.png').resize((540,960)).save('s.png')
