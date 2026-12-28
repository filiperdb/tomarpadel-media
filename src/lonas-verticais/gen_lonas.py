import sys; sys.path.insert(0,'/home/claude/tomarpadel-media/kit-torneio')
from kit import core as k
from playwright.sync_api import sync_playwright
W,H,BL=1600,4000,20
P='file:///home/claude/print/'
TP='file:///home/claude/tomarpadel-media/src/treino-pancadas/'
N,ND,LB,BL_='#15406e','#0d2c4f','#5fd0f5','#1a6fb8'
exec(open('gen_print.py').read().split("def phone(")[0].split("P='file")[1].split('\n',1)[1])  # APPLE, PLAY, badge
END='<script>document.fonts.ready.then(()=>document.body.dataset.ok=1)</script></body>'
BG=f'<div style="position:absolute;left:{-BL-10}px;top:{-BL-10}px;width:{W+2*BL+20}px;height:{H+2*BL+20}px;background:radial-gradient(ellipse at 70% 0%,#1d5a96 0%,{N} 45%,{ND} 100%)"></div>'
def phone(w,img):
    h=w*2532/1170
    return f'''<div style="width:{w+40}px;height:{h+40}px;background:#0b0f16;border-radius:{w*.14}px;padding:20px;box-shadow:0 60px 120px rgba(0,10,30,.5);position:relative">
<div style="width:100%;height:100%;border-radius:{w*.12}px;overflow:hidden;background:url({img}) top/100% auto no-repeat,#0b2a4c"></div>
<div style="position:absolute;top:44px;left:50%;transform:translateX(-50%);width:{w*.29}px;height:{w*.085}px;border-radius:99px;background:#0b0f16"></div></div>'''
def step(n,t):
    return f'<div style="display:flex;align-items:center;gap:34px;padding:22px 0"><div style="flex:none;width:96px;height:96px;border-radius:50%;background:{N};color:#fff;font-weight:900;font-size:56px;display:flex;align-items:center;justify-content:center">{n}</div><div style="font-weight:800;font-size:58px;letter-spacing:-.01em">{t}</div></div>'
q=lambda svg,kind: f'<div style="display:flex;flex-direction:column;align-items:center;gap:26px"><img src="{P}{svg}.svg" style="width:400px;height:400px">{badge(2.6,kind)}</div>'
app=f'''{BG}
<img src="{P}logo-branco-vertical.svg" style="position:absolute;left:50%;transform:translateX(-50%);top:170px;width:780px">
<div style="position:absolute;left:50%;transform:translateX(-50%);top:640px">{phone(680,'file:///home/claude/tomarpadel-media/2026-12/app-video/tomarpadel-app-01-inicio.png')}</div>
<div style="position:absolute;left:60px;right:60px;top:2250px;text-align:center">
 <div style="font-weight:900;font-stretch:112%;font-size:168px;line-height:.95;letter-spacing:-.035em;white-space:nowrap">Reserva na app.</div>
 <div class="is" style="font-size:110px;line-height:1.1;color:{LB};margin-top:14px">O teu campo em segundos.</div></div>
<div style="position:absolute;left:110px;right:110px;top:2640px;background:#fff;color:{N};border-radius:56px;padding:50px 70px">
 {step(1,'Descarrega a app TomarPadel')}{step(2,'Entra com o teu email')}{step(3,'Reserva o teu campo')}
 <div style="display:flex;justify-content:space-around;margin-top:40px">{q('qr-appstore','apple')}{q('qr-googleplay','play')}</div></div>
'''
CLUBE='#0b305f'
def jogbody(img,blur):
    return f'''<div style="position:absolute;left:{-BL-10}px;top:{-BL-10}px;width:{W+2*BL+20}px;height:{H+2*BL+20}px;background:linear-gradient(90deg,#0b305f 0%,#0c2a52 50%,#0e1e36 100%)"></div>
<img src="{TP}{img}" style="position:absolute;left:50%;transform:translateX(-50%);top:600px;height:2900px;filter:blur({blur}px)">
<img src="{P}logo-branco-vertical.svg" style="position:absolute;left:50%;transform:translateX(-50%);top:1700px;width:1200px;filter:drop-shadow(0 20px 50px rgba(0,10,30,.55))">'''
jog=jogbody('jogador-fx-sem-rasto.png',4)
jognat=jogbody('jogador.png',6)
jog3=jognat.replace('top:600px;height:2900px','top:190px;height:2650px').replace('top:1700px;width:1200px','top:1180px;width:1150px')
app2=f'''{BG}
<img src="{P}logo-branco-vertical.svg" style="position:absolute;left:50%;transform:translateX(-50%);top:150px;width:560px">
<div style="position:absolute;left:0;right:0;top:585px;text-align:center">
 <div style="font-weight:900;font-stretch:112%;font-size:250px;line-height:.9;letter-spacing:-.04em">Reserva<br>na app.</div>
 <div class="is" style="font-size:120px;line-height:1.1;color:{LB};margin-top:20px">O teu campo em segundos.</div></div>
<div style="position:absolute;left:0;right:0;bottom:0;height:980px;background:#fff;color:{N};border-radius:90px 90px 0 0"></div>
<div style="position:absolute;left:0;right:0;bottom:-30px;height:60px;background:#fff"></div>
<div style="position:absolute;left:50%;top:1345px;transform:translateX(-50%) rotate(-5deg)">{phone(780,'file:///home/claude/tomarpadel-media/2026-12/app-video/tomarpadel-app-01-inicio.png')}</div>
<div style="position:absolute;left:110px;right:110px;bottom:150px;color:{N}">
 <div style="text-align:center;font-weight:900;font-stretch:112%;font-size:110px;letter-spacing:-.03em">Descarrega já.</div>
 <div style="display:flex;justify-content:space-around;margin-top:50px">{q("qr-appstore","apple")}{q("qr-googleplay","play")}</div></div>
'''

def render(body,name):
    html=f'''<!doctype html><meta charset=utf-8><style>{k.css_base(W,H,ND,'#fff')}
html{{background:{ND}}} html,body{{width:{W+2*BL}px!important;height:{H+2*BL}px!important;overflow:hidden}}
#c{{position:absolute;left:{BL}px;top:{BL}px;width:{W}px;height:{H}px}}</style><body><div id="c">{body}</div>{END}'''
    open(name+'.html','w').write(html)
    with sync_playwright() as p:
        b=p.chromium.launch(); pg=b.new_page(viewport={'width':W+2*BL,'height':H+2*BL})
        pg.goto(P+name+'.html'); pg.wait_for_selector('body[data-ok]'); pg.wait_for_timeout(500)
        pg.screenshot(path=name+'-preview.png')
        sc=((W+2*BL)/10/25.4*96)/(W+2*BL)
        pg.pdf(path=name+'-raw.pdf',width=f'{(W+2*BL)/10}mm',height=f'{(H+2*BL)/10}mm',print_background=True,scale=sc,margin={'top':'0','bottom':'0','left':'0','right':'0'},page_ranges='1')
        b.close()
for a in sys.argv[1:]:
    if a=='jog3': H=3000
    else: H=4000
    render({'app':app,'app2':app2,'jog':jog,'jognat':jognat,'jog3':jog3}[a], 'lona-'+a)
print('ok')
