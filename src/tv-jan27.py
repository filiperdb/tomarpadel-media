import sys; sys.path.insert(0,'/home/claude/tomarpadel-media/kit-torneio')
from kit import core as k
N,ND,LB='#15406e','#0d2c4f','#5fd0f5'
P='file:///home/claude/print/'
exec(open('/home/claude/print/gen_print.py').read().split("def phone(")[0].split("P='file")[1].split('\n',1)[1])
src=open('/home/claude/cal27/ano.py').read(); exec(src.split("def page(")[0])
T=eval(open('/home/claude/cal27/gen.py').read().split("T=",1)[1].split("def page")[0])
END='<script>document.fonts.ready.then(()=>document.body.dataset.ok=1)</script></body>'
W,H=1920,1080
def base(bg=N): return f'<!doctype html><meta charset=utf-8><style>{k.css_base(W,H,bg,"#fff")}</style><body>'
# 1 agenda do ano
def ano():
    rows=''.join(f'''<div style="display:flex;align-items:center;height:96px;border-top:1.5px solid rgba(255,255,255,.14)">
 <div style="width:8px;height:56px;border-radius:4px;background:{c};flex:none"></div>
 <div style="width:190px;flex:none;padding-left:22px"><div style="font-weight:900;font-stretch:95%;font-size:38px;line-height:.95;white-space:nowrap">{d}</div><div style="font-weight:800;font-size:16px;letter-spacing:.18em;color:{c};margin-top:5px">{m}</div></div>
 <div style="flex:1;min-width:0"><div style="font-weight:800;font-size:30px;line-height:1.05">{n}</div><div style="font-size:17px;color:rgba(255,255,255,.62);margin-top:5px;white-space:nowrap">{s}</div></div></div>''' for d,m,n,s,c in T)
    grid=''.join(month(m,0,22) for m in range(1,13))
    return base()+f'''<div style="position:absolute;inset:0;background:radial-gradient(ellipse 70% 60% at 90% 0%,rgba(95,208,245,.2),rgba(0,0,0,0) 70%)"></div>
<img src="{k.LOGOS}branco_horizontal.png" style="position:absolute;left:80px;top:62px;height:34px">
<div style="position:absolute;left:80px;top:130px;width:760px">
 <div style="display:flex;align-items:flex-end;gap:22px"><div style="font-weight:900;font-stretch:112%;font-size:96px;line-height:.85;letter-spacing:-.04em">Torneios</div><div style="font-weight:900;font-stretch:115%;font-size:96px;line-height:.85;letter-spacing:-.04em;color:transparent;-webkit-text-stroke:3.5px {LB}">2027</div></div>
 <div style="margin-top:34px">{rows}<div style="border-top:1.5px solid rgba(255,255,255,.14)"></div></div></div>
<div style="position:absolute;left:900px;right:70px;top:246px;display:grid;grid-template-columns:repeat(4,1fr);gap:14px">{grid}</div>'''+END
# 2 perfect duo
GOLD='#f4c34f'
def duo():
    cell=lambda l,v,f=False: f'<div style="padding:0 34px;{"" if f else "border-left:1.5px solid rgba(255,255,255,.22)"}"><div style="font-weight:800;font-size:18px;letter-spacing:.14em;color:{GOLD}">{l}</div><div style="font-weight:900;font-stretch:92%;font-size:40px;line-height:1.05;margin-top:6px;white-space:nowrap">{v}</div></div>'
    big='font-weight:900;font-stretch:118%;letter-spacing:-.05em;line-height:.8;white-space:nowrap'
    return base('#0c2a31')+f'''<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 50% 35%,#3f8f9a 0%,#1f5f6b 45%,#0c2a31 100%)"></div>
<div style="position:absolute;left:0;right:0;top:118px;text-align:center;font-weight:900;font-stretch:112%;font-size:60px;letter-spacing:.24em;padding-left:.24em;color:{GOLD}">TORNEIO</div>
<div style="position:absolute;left:0;right:0;top:196px;text-align:center;{big};font-size:270px;color:transparent;-webkit-text-stroke:5px {GOLD};opacity:.9">PERFECT</div>
<img src="file:///home/claude/mini27/misto-petroleo.png" style="position:absolute;left:50%;transform:translateX(-50%);top:150px;height:1240px;filter:drop-shadow(0 0 40px rgba(244,195,79,.3))">
<div style="position:absolute;left:0;right:0;bottom:0;height:520px;background:linear-gradient(180deg,rgba(12,42,49,0),rgba(12,42,49,.85) 55%,#0c2a31)"></div>
<img src="{k.LOGOS}branco_horizontal.png" style="position:absolute;left:80px;top:62px;height:34px">
<div style="position:absolute;right:80px;top:54px;background:{GOLD};color:#0c2a31;font-weight:900;font-size:26px;letter-spacing:.14em;padding:13px 24px;border-radius:999px">23 E 24 JAN</div>
<div style="position:absolute;left:0;right:0;top:560px;text-align:center;{big};font-size:230px;text-shadow:0 10px 40px rgba(0,0,0,.45)">DUO</div>
<div style="position:absolute;left:0;right:0;top:790px;display:flex;flex-direction:column;align-items:center">
 <div style="background:{GOLD};color:#0c2a31;font-weight:900;font-size:22px;letter-spacing:.14em;padding:11px 22px;border-radius:999px">CONTA PARA O RANKING 2027</div>
 <div style="margin-top:22px;border-radius:28px;padding:24px 6px;display:flex;background:linear-gradient(135deg,rgba(255,255,255,.2),rgba(255,255,255,.06));border:1.5px solid rgba(255,255,255,.3);box-shadow:inset 0 1px 0 rgba(255,255,255,.35);backdrop-filter:blur(14px)">{cell('SÁB 23','Mx5 · Mx6',True)}{cell('DOM 24','Mx3 · Mx4')}{cell('INSCRIÇÃO','17,50€')}</div>
 <div style="margin-top:18px;font-size:24px"><b style="color:{GOLD}">Oferta:</b> água 1,5L, imperial e pão com chouriço</div>
</div>'''+END
# 3 app
def phone(w,img):
    h=w*2532/1170
    return f'''<div style="width:{w+28}px;height:{h+28}px;background:#0b0f16;border-radius:{w*.14}px;padding:14px;position:relative;box-sizing:content-box">
<div style="width:100%;height:100%;border-radius:{w*.12}px;overflow:hidden;background:url({img}) top/100% auto no-repeat,#0b2a4c"></div>
<div style="position:absolute;top:30px;left:50%;transform:translateX(-50%);width:{w*.29}px;height:{w*.085}px;border-radius:99px;background:#0b0f16"></div></div>'''
A='file:///home/claude/tomarpadel-media/2026-12/app-video/'
def app():
    q=lambda svg,kind: f'<div style="display:flex;flex-direction:column;align-items:center;gap:12px"><div style="background:#fff;border-radius:18px;padding:12px"><img src="{P}{svg}.svg" style="width:150px;height:150px;display:block"></div>{badge(1.05,kind)}</div>'
    feat=lambda t,s: f'<div style="display:flex;gap:18px;align-items:flex-start"><div style="flex:none;width:14px;height:14px;border-radius:50%;background:{LB};margin-top:12px"></div><div><div style="font-weight:800;font-size:32px">{t}</div><div style="font-size:21px;color:rgba(255,255,255,.66);margin-top:3px">{s}</div></div></div>'
    return base()+f'''<div style="position:absolute;inset:0;background:radial-gradient(ellipse 60% 80% at 78% 50%,#1f63a3 0%,{N} 55%,{ND} 100%)"></div>
<img src="{k.LOGOS}branco_horizontal.png" style="position:absolute;left:80px;top:62px;height:34px">
<div style="position:absolute;left:80px;top:150px;width:860px">
 <div style="font-weight:900;font-stretch:112%;font-size:116px;line-height:.88;letter-spacing:-.045em">Reserva<br>na app.</div>
 <div class="is" style="font-size:56px;color:{LB};margin-top:18px">O teu campo em segundos.</div>
 <div style="display:flex;flex-direction:column;gap:16px;margin-top:32px">{feat('Campos livres à vista','Escolhe o dia e a hora e reserva logo.')}{feat('Carteira e pagamentos','Carrega saldo e paga sem complicações.')}{feat('Torneios e resultados','Inscreve-te e acompanha o Ranking 2027.')}</div>
</div>
<div style="position:absolute;left:1040px;top:170px;transform:rotate(-6deg)">{phone(350,A+'tomarpadel-app-02-reservar-dia.png')}</div>
<div style="position:absolute;left:1380px;top:95px;transform:rotate(4deg)">{phone(390,A+'tomarpadel-app-01-inicio.png')}</div>
<div style="position:absolute;left:80px;bottom:56px;display:flex;align-items:center;gap:30px">{q('qr-appstore','apple')}{q('qr-googleplay','play')}<div style="font-weight:800;font-size:26px;line-height:1.3;color:rgba(255,255,255,.8);margin-left:10px">Aponta a câmara<br>e descarrega já.</div></div>'''+END
O='/home/claude/tomarpadel-media/2027-01/tv/'
import os; os.makedirs(O,exist_ok=True)
from playwright.sync_api import sync_playwright
from PIL import Image
sel=sys.argv[1:] or ['ano','duo','app']
with sync_playwright() as p:
    b=p.chromium.launch()
    for n in sel:
        html={'ano':ano,'duo':duo,'app':app}[n]()
        open('t.html','w',encoding='utf-8').write(html)
        pg=b.new_page(viewport={'width':W,'height':H},device_scale_factor=2); pg.goto('file:///home/claude/tv27/t.html'); pg.wait_for_selector('body[data-ok]'); pg.wait_for_timeout(700)
        pg.screenshot(path='x.png'); pg.close()
        name={'ano':'torneios-2027','duo':'perfect-duo','app':'app-tomarpadel'}[n]
        Image.open('x.png').convert('RGB').save(O+f'tv-{name}-4k.jpg',quality=92)
    b.close()
