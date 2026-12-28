import sys,os
src=open('/home/claude/tabela/gen.py').read()
exec(src[:src.index('# ---------- quadro largo')])
from playwright.sync_api import sync_playwright
BL=25; W,H=3000,1500
f=float(sys.argv[1]) if len(sys.argv)>1 else 1.2
P='file:///home/claude/print/'
APPLE=open('/home/claude/print/apple_path.txt').read()
PLAY='''<svg viewBox="0 0 40 44" style="height:100%"><path d="M2 1.5 L23 22 L2 42.5 C1.2 42 0.8 41 0.8 40 L0.8 4 C0.8 3 1.2 2 2 1.5Z" fill="#00a0ff"/><path d="M2 1.5 C2.8 1 4 1 5 1.6 L29.5 15.6 L23 22Z" fill="#00d26a"/><path d="M29.5 15.6 L37 19.9 C39.2 21.2 39.2 22.8 37 24.1 L29.5 28.4 L23 22Z" fill="#ffc400"/><path d="M23 22 L29.5 28.4 L5 42.4 C4 43 2.8 43 2 42.5Z" fill="#f2364a"/></svg>'''
def badge(f,kind):
    h=58*f
    icon=f'<svg viewBox="0 0 24 24" style="height:100%"><path d="{APPLE}" fill="#fff"/></svg>' if kind=='apple' else PLAY
    t,m=('Descarregar na','App Store') if kind=='apple' else ('Disponível no','Google Play')
    return f'''<div style="display:inline-flex;align-items:center;gap:{10*f}px;height:{h}px;padding:0 {16*f}px 0 {13*f}px;background:#000;border:{1.5*f}px solid #a6a6a6;border-radius:{11*f}px;color:#fff">
<div style="height:{h*.52}px;display:flex">{icon}</div><div style="line-height:1;white-space:nowrap"><div style="font-weight:500;font-size:{10.5*f}px;letter-spacing:.03em;margin-bottom:{3*f}px">{t}</div><div style="font-weight:600;font-size:{22*f}px;letter-spacing:-.01em">{m}</div></div></div>'''
def phone(f,h):
    w=h*1170/2532+ 2*10*f
    return f'''<div style="width:{w}px;height:{h+20*f}px;background:#0b0f16;border-radius:{44*f}px;padding:{10*f}px;box-shadow:0 {18*f}px {40*f}px rgba(0,20,50,.35);position:relative">
<div style="width:100%;height:100%;border-radius:{35*f}px;overflow:hidden;background:url({P}scr-full.png) center {36*f}px/100% auto no-repeat,#0b2a4c"></div>
<div style="position:absolute;top:{16*f}px;left:50%;transform:translateX(-50%);width:{62*f}px;height:{18*f}px;border-radius:99px;background:#0b0f16"></div></div>'''
def appcard(f):
    q=lambda svg,kind: f'<div style="display:flex;flex-direction:column;align-items:center;gap:{12*f}px"><img src="{P}{svg}.svg" style="width:{142*f}px;height:{142*f}px">{badge(f,kind)}</div>'
    return f'''<div class="card" style="margin-top:{18*f}px;position:relative;display:flex;align-items:center;gap:{30*f}px;padding:{22*f}px {26*f}px">
<div style="flex:none">{phone(f,318*f)}</div>
<div style="flex:1;display:flex;flex-direction:column;gap:{14*f}px">
<div><div class="h" style="font-size:{34*f}px">Reserva na app.</div><div class="sub">Descarrega e marca o teu campo em segundos.</div></div>
<div style="display:flex;gap:{40*f}px">{q('qr-appstore','apple')}{q('qr-googleplay','play')}</div></div></div>'''
def campos1(f):
    def row(pill,sub,a,b): return f'<tr><td><span class="pill">{pill}</span><small style="margin-top:{6*f}px">{sub}</small></td><td>{a}</td><td>{b}</td></tr>'
    return f'''<div class="card"><table style="margin-top:0"><tr><th>90 min</th><th>Por campo</th><th>Por pessoa</th></tr>
{row('Low-cost','Adultos. 2.ª a 6.ª, 9h00 às 18h00','26€','6,50€')}
{row('Premium','Adultos. 2.ª a 6.ª, 18h00 às 24h00, sáb., dom. e feriados','30€','7,50€')}
{row('Jovem','Até aos 16 anos. Só em horário low-cost','16€','4€')}</table></div>'''
tt=f'<div style="display:flex;align-items:baseline;gap:40px"><div style="font-weight:900;font-stretch:112%;font-size:200px;line-height:1;letter-spacing:-.035em">Tabela</div><div class="is" style="font-size:186px;line-height:1;color:{LB}">de preços.</div></div>'
body=f'''<div style="position:absolute;left:{-BL-20}px;top:{-BL-20}px;width:{W+2*BL+40}px;height:{H+2*BL+40}px;background:radial-gradient(ellipse at 70% 0%,#1d5a96 0%,{N} 45%,{ND} 100%)"></div>
<img src="{P}logo-branco-horizontal.svg" style="position:absolute;right:100px;top:105px;height:78px">
<div style="position:absolute;left:100px;top:55px">{tt}</div>
<div style="position:absolute;left:100px;top:330px;width:1000px"><div class="h" style="margin-bottom:{14*f}px">Aluguer de campos</div>{campos1(f)}{minis(f,EXTRA,3)}<div style="height:{4*f}px"></div>{appcard(f)}</div>
<div style="position:absolute;left:1180px;top:330px;right:100px">
<div class="h" style="margin-bottom:{14*f}px">Aulas de padel</div>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:{16*f}px">{aula(f,'mensal')}{aula(f,'kids')}{aula(f,'avulso')}{treino(f)}</div>
<div class="card" style="margin-top:{16*f}px;display:flex;align-items:center;padding:{16*f}px {26*f}px;gap:{26*f}px">
<div style="flex:none"><div class="h" style="font-size:{26*f}px;line-height:1.05">Cancelamento</div><div class="sub" style="margin-top:{3*f}px">Reservas de campo</div></div>
<div style="flex:1;display:flex">{''.join(f'<div style="flex:1;padding-left:{22*f}px;border-left:{1.5*f}px solid rgba(21,64,110,.13)"><div style="font-weight:800;font-size:{13*f}px;letter-spacing:.1em;color:#1a6fb8;text-transform:uppercase">{a}</div><div style="font-weight:900;font-stretch:90%;font-size:{30*f}px;margin-top:{3*f}px">{b}</div></div>' for a,b in [('24h ou mais antes','Grátis'),('Entre 24h e 12h','50%'),('Menos de 12h','Valor total')])}</div></div>
<div style="margin-top:{10*f}px">{horarios(f)}</div></div>
<div style="position:absolute;left:1180px;right:100px;bottom:42px;display:flex;justify-content:space-between;align-items:flex-end">{contactos(f*1.15)}<div style="font-weight:600;font-size:{16*f}px;opacity:.6">{NOTA}</div></div>'''
css_=k.css_base(W,H,ND,'#fff')+css(f)
html=f'''<!doctype html><meta charset=utf-8><style>{css_}
html{{background:{ND}}}
html,body{{width:{W+2*BL}px!important;height:{H+2*BL+20}px!important;overflow:hidden}}
#c{{position:absolute;left:{BL}px;top:{BL}px;width:{W}px;height:{H}px}}
.card{{box-shadow:none!important}} td small{{font-size:{15*f}px}}</style><body><div id="c">{body}</div>{END}'''
open('print.html','w').write(html)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':W+2*BL,'height':H+2*BL})
    pg.goto(P+'print.html'); pg.wait_for_selector('body[data-ok]'); pg.wait_for_timeout(400)
    pg.screenshot(path='preview.png')
    sc=((W+2*BL)/5/25.4*96)/(W+2*BL)
    pg.pdf(path='tabela-precos-6x3m-escala-1-10.pdf',width=f'{(W+2*BL)/5}mm',height=f'{(H+2*BL)/5}mm',print_background=True,scale=sc,margin={'top':'0','bottom':'0','left':'0','right':'0'},page_ranges='1')
    b.close()
print('ok')
