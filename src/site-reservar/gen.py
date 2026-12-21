import os
from playwright.sync_api import sync_playwright
R=os.path.abspath(os.path.dirname(__file__))+'/'; ROOT=os.path.abspath(R+'../../')+'/'; A=ROOT+'kit-torneio/assets/'
OUT=ROOT+'2026-12/site/'
N,BL,CL='#15406e','#1a6fb8','#eef3f7'
def page(w,h,top,shot_w,shot_top):
    return f"""<html><head><meta charset="utf-8"><style>
@font-face{{font-family:'Archivo';src:url('{A}fonts/archivo.woff2');font-weight:100 900;font-stretch:62% 125%}}
@font-face{{font-family:'IS';src:url('{A}fonts/instrument-italic.woff2')}}
*{{margin:0;padding:0;box-sizing:border-box}} body{{width:{w}px;height:{h}px;background:{CL};font-family:Archivo;color:{N};position:relative;overflow:hidden}}
.h{{font-weight:900;font-stretch:112%;font-size:92px;line-height:.92;letter-spacing:-.035em}}
.is{{font-family:IS;color:{BL};font-size:66px;line-height:1.05;margin-top:8px}}
.win{{position:absolute;left:80px;top:{shot_top}px;width:{shot_w}px;border-radius:18px;overflow:hidden;background:#fff;box-shadow:0 30px 70px rgba(13,44,79,.22)}}
.bar{{height:44px;background:#dfe7ef;display:flex;align-items:center;gap:8px;padding:0 18px}}
.bar i{{width:12px;height:12px;border-radius:50%;background:#b9c7d6}}
.url{{margin-left:18px;flex:1;height:28px;border-radius:8px;background:#fff;font-size:16px;font-weight:600;display:flex;align-items:center;padding:0 14px;color:{N}}}
</style></head><body>
<img src="{A}logos/azul_horizontal.png" style="position:absolute;left:80px;top:{top}px;height:34px">
<div style="position:absolute;left:80px;top:{top+90}px;width:920px">
 <div class="h">Também podes<br>reservar no site.</div>
 <div class="is">Escolhe o dia, a hora e o campo.</div>
 <div style="margin-top:26px;font-size:26px;font-weight:600;line-height:1.4">Entra em <b style="color:{BL}">tomarpadel.pt</b> com o mesmo email da app.<br>Reservas para jogos a partir de 1 de janeiro.</div>
</div>
<div class="win"><div class="bar"><i></i><i></i><i></i><div class="url">tomarpadel.pt/reservar</div></div>
<div style="height:{int(shot_w*1250/2560)}px;background:url('{R}print-desktop.png') top left/{shot_w}px auto no-repeat"></div></div>
</body></html>"""
def render(html,out,w,h):
    p=R+'t.html'; open(p,'w',encoding='utf-8').write(html)
    with sync_playwright() as pw:
        b=pw.chromium.launch(); pg=b.new_page(viewport={'width':w,'height':h}); pg.goto('file://'+p); pg.wait_for_timeout(500); pg.screenshot(path=out,type='jpeg',quality=93); b.close()
    os.remove(p)
render(page(1080,1350,80,1260,610),OUT+'reservar-site-post.jpg',1080,1350)
render(page(1080,1920,250,1500,860),OUT+'reservar-site-story.jpg',1080,1920)
