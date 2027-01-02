import os,datetime as dt
A='file:///home/claude/tomarpadel-media/src/bk/'
FONT=f"""@font-face{{font-family:'Archivo';src:url('{A}assets/archivo.woff2');font-weight:100 900;font-stretch:62% 125%}}
@font-face{{font-family:'Instrument Serif';src:url('{A}assets/instrument-italic.woff2');font-style:italic}}
*{{margin:0;box-sizing:border-box}}body{{font-family:Archivo}}.sr{{font-family:'Instrument Serif';font-style:italic;font-weight:400}}"""
NAVY='#15406e';LB='#12ace3';LIME='#bfd84a';RED='#e0213f';PET='#3f8f9a';PL='#d7eef8';PW='#c2d5e8'
EV=[('01','SEX','Dia de Ano Novo','Clube fechado.','Fechado','#ffffff'),
('02','SÁB','Arranque do Ranking 2027','Regista os teus jogos na app e começa a subir.','Ranking',LB),
('09','SÁB','Mini Torneio Mix','21:30 às 00:00 · M4 · M5+ · M5 · 10€ por pessoa','Mini torneio',LIME),
('10','DOM','Mini Torneio Mix','09:00 às 12:00 · F5 · 10€ por pessoa','Mini torneio',LIME),
('16','SÁB','Mini Torneio Mix','21:30 às 00:00 · M3+ · M3 · M4+ · 10€ por pessoa','Mini torneio',LIME),
('17','DOM','Mini Torneio Mix','09:00 às 12:00 · M6 · F6 · 10€ por pessoa','Mini torneio',LIME),
('23 e 24','SÁB e DOM','Torneio Perfect Duo','Dia 23: Mx5 e Mx6 · Dia 24: Mx3 e Mx4 · 17,50€ por pessoa','Torneio','#6cc9d2')]
def ev_rows(fs=1.0):
    out=''
    for i,(d,w,t,sub,pill,c) in enumerate(EV):
        bb=';border-bottom:2px solid rgba(255,255,255,.22)' if i==len(EV)-1 else ''
        dsz=76 if len(d)<=2 else 54
        out+=f'''<div style="display:grid;grid-template-columns:{176*fs}px minmax(0,1fr) auto;gap:{22*fs}px;align-items:center;padding:{8*fs}px 0;border-top:2px solid rgba(255,255,255,.22){bb}">
<div><div style="font-weight:900;font-stretch:62%;font-size:{dsz*fs}px;line-height:.85;white-space:nowrap">{d}</div><div style="font-style:italic;font-weight:600;font-size:{19*fs}px;letter-spacing:.12em;margin-top:{6*fs}px">{w}</div></div>
<div><div style="font-weight:800;font-stretch:104%;font-size:{36*fs}px;line-height:1.05">{t}</div><div style="font-size:{21*fs}px;line-height:1.35;color:#c9d7e6;margin-top:{6*fs}px">{sub}</div></div>
<div style="border:2px solid {c};color:{c};border-radius:999px;padding:{7*fs}px {18*fs}px;font-weight:700;font-size:{19*fs}px;white-space:nowrap">{pill}</div></div>'''
    return out
def header(label,logo='branco',col=LIME,fs=1.0):
    return f'<div style="display:flex;align-items:center;justify-content:space-between"><img src="{A}logos/{logo}_simbolo20.png" style="height:{72*fs}px"><div style="font-style:italic;font-weight:600;font-size:{22*fs}px;letter-spacing:.12em;text-transform:uppercase;color:{col}">{label}</div></div>'
LINES='<svg width="1080" height="1350" viewBox="0 0 1080 1350" style="position:absolute;left:0;top:0"><g fill="none" stroke="#fff" stroke-opacity=".07" stroke-width="4"><rect x="620" y="-60" width="560" height="560"/><line x1="900" y1="-60" x2="900" y2="500"/><line x1="620" y1="200" x2="1180" y2="200"/></g></svg>'
def eventos_post():
    return f'''<div style="position:relative;width:1080px;height:1350px;overflow:hidden;background:{NAVY};color:#fff">{LINES}
<div style="position:absolute;left:64px;right:64px;top:56px">{header('Agenda do mês')}</div>
<div style="position:absolute;left:64px;top:166px"><div class="sr" style="font-size:76px;line-height:.9;color:{LB}">agenda de</div><div style="font-weight:900;font-stretch:62%;font-size:176px;line-height:.84;text-transform:uppercase">Janeiro</div></div>
<div style="position:absolute;left:64px;right:64px;top:400px">{ev_rows()}</div>
<div style="position:absolute;left:64px;right:64px;top:1250px;display:flex;justify-content:space-between;align-items:center"><div style="font-size:26px">Inscrições e prémios no clube.</div><img src="{A}logos/branco_horizontal.png" style="width:300px"></div></div>'''
# promo grid
def cell(d,h=92,fs=1.0):
    base=f'height:{h}px;border-radius:{14*fs}px;padding:{10*fs}px {12*fs}px;display:flex;flex-direction:column;justify-content:space-between;font-weight:800;font-size:{26*fs}px;line-height:1;'
    if d is None: return f'<div style="{base}"></div>'
    wd=dt.date(2027,1,d).weekday()
    st='background:transparent;color:#5b7591;border:2px solid #d3dde8;'
    if wd<5: st=f'background:{PL};color:#15406e;'
    if wd==2: st=f'background:{PW};color:#15406e;'
    tag=''
    def t(c,txt,ring='#0b2a4c'): return f'<div style="display:flex;align-items:center;gap:{6*fs}px"><div style="flex:none;width:{16*fs}px;height:{16*fs}px;border-radius:50%;background:{c};box-shadow:inset 0 0 0 2px {ring}"></div><div style="font-size:{12*fs}px;font-weight:800;line-height:1">{txt}</div></div>'
    if d in (9,10,16,17): tag=t(LIME,'MINI TORNEIO','#5b7591')
    if d in (23,24): st=f'background:{PET};color:#fff;';tag=t('#fff','PERFECT DUO',PET)
    if d==1: st='background:repeating-linear-gradient(135deg,#dfe7ef 0 8px,#eef3f7 8px 16px);color:#8aa0b6;border:2px solid #d3dde8;';tag=f'<div style="font-size:{12*fs}px;font-weight:800">FECHADO</div>'
    return f'<div style="{base}{st}"><div>{d}</div>{tag}</div>'
def grid(h=92,fs=1.0,gap=10):
    days=[None]*4+list(range(1,32)); days+= [None]*((7-len(days)%7)%7)
    return f'<div style="display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:{gap}px;font-style:italic;font-weight:700;font-size:{20*fs}px;letter-spacing:.1em;margin-bottom:{14*fs}px"><div>SEG</div><div>TER</div><div>QUA</div><div>QUI</div><div>SEX</div><div>SÁB</div><div>DOM</div></div><div style="display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:{gap}px">'+''.join(cell(d,h,fs) for d in days)+'</div>'
LEG=[(f'background:{PL}','Segunda a sexta · Promoção','16:30 às 18:00: 5,50€ por pessoa, 22€ por campo. Também às quartas.'),
(f'background:{PW}','Quartas · Desafio do mês','Roleta da sorte, com imperial.'),
(f'background:{LIME};border-radius:50%','Mini torneios Mix','Dias 9, 10, 16 e 17. 8 participantes, 10€ por pessoa.'),
(f'background:{PET}','Torneio Perfect Duo','23 e 24 de janeiro. 17,50€ por pessoa.'),
(f'background:repeating-linear-gradient(135deg,#dfe7ef 0 4px,#eef3f7 4px 8px);border:2px solid #d3dde8','Dia 1','Ano Novo: clube fechado.')]
def legend(fs=1.0,cols=2):
    return f'<div style="display:grid;grid-template-columns:repeat({cols},minmax(0,1fr));gap:{16*fs}px {30*fs}px">'+''.join(f'<div style="display:grid;grid-template-columns:{26*fs}px minmax(0,1fr);gap:{14*fs}px;align-items:start"><div style="width:{26*fs}px;height:{26*fs}px;border-radius:{8*fs}px;{sw};margin-top:2px"></div><div><div style="font-weight:800;font-size:{22*fs}px">{a}</div><div style="font-size:{17*fs}px;line-height:1.35;margin-top:{4*fs}px">{b}</div></div></div>' for sw,a,b in LEG)+'</div>'
def promos_post():
    return f'''<div style="position:relative;width:1080px;height:1350px;overflow:hidden;background:#eef3f7;color:{NAVY}">
<div style="position:absolute;left:64px;right:64px;top:56px">{header('Calendário do mês','azul',NAVY)}</div>
<div style="position:absolute;left:64px;top:166px"><div class="sr" style="font-size:64px;line-height:.95">promoções e horários de</div><div style="font-weight:900;font-stretch:62%;font-size:168px;line-height:.84;text-transform:uppercase">Janeiro</div></div>
<div style="position:absolute;left:64px;right:64px;top:412px">{grid()}</div>
<div style="position:absolute;left:64px;right:64px;top:984px">{legend()}</div></div>'''
def story(inner,bg):
    return f'<div style="position:relative;width:1080px;height:1920px;overflow:hidden;background:{bg}"><div style="position:absolute;left:0;top:275px">{inner}</div></div>'
def tv_eventos():
    return f'''<div style="position:relative;width:1920px;height:1080px;overflow:hidden;background:{NAVY};color:#fff">
<div style="position:absolute;left:90px;top:70px;width:640px">{header('Agenda do mês')}</div>
<div style="position:absolute;left:90px;top:300px"><div class="sr" style="font-size:110px;line-height:.9;color:{LB}">agenda de</div><div style="font-weight:900;font-stretch:62%;font-size:178px;line-height:.84;text-transform:uppercase">Janeiro</div>
<div style="font-size:30px;margin-top:60px;max-width:620px;line-height:1.35">Inscrições e prémios no clube.</div><img src="{A}logos/branco_horizontal.png" style="width:340px;margin-top:40px"></div>
<div style="position:absolute;left:860px;right:90px;top:110px">{ev_rows(1.12)}</div></div>'''
def tv_promos():
    return f'''<div style="position:relative;width:1920px;height:1080px;overflow:hidden;background:#eef3f7;color:{NAVY}">
<div style="position:absolute;left:80px;top:64px;width:560px">{header('Calendário do mês','azul',NAVY)}</div>
<div style="position:absolute;left:80px;top:210px;width:600px"><div class="sr" style="font-size:66px;line-height:.95">promoções e horários de</div><div style="font-weight:900;font-stretch:62%;font-size:140px;line-height:.84;text-transform:uppercase">Janeiro</div>
<div style="margin-top:44px">{legend(1.05,1)}</div></div>
<div style="position:absolute;left:760px;right:80px;top:120px">{grid(146,1.3,14)}</div></div>'''
P={'eventos-janeiro-post':(1080,1350,1,eventos_post()),'eventos-janeiro-story':(1080,1920,1,story(eventos_post(),NAVY)),
'promocoes-janeiro-post':(1080,1350,1,promos_post()),'promocoes-janeiro-story':(1080,1920,1,story(promos_post(),'#eef3f7')),
'eventos-janeiro-tv-4k':(1920,1080,2,tv_eventos()),'promocoes-janeiro-tv-4k':(1920,1080,2,tv_promos())}
from playwright.sync_api import sync_playwright
os.makedirs('out',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch()
    for n,(w,h,sc,html) in P.items():
        open('t.html','w').write(f'<!doctype html><meta charset=utf-8><style>{FONT}</style><body>{html}</body>')
        pg=b.new_page(viewport={'width':w,'height':h},device_scale_factor=sc);pg.goto('file:///home/claude/jan/t.html');pg.wait_for_timeout(500);pg.screenshot(path=f'out/{n}.png');pg.close()
    b.close()
from PIL import Image
a=Image.open('out/eventos-janeiro-post.png').resize((540,675));b2=Image.open('out/promocoes-janeiro-post.png').resize((540,675))
c=Image.open('out/eventos-janeiro-tv-4k.png').resize((640,360));d=Image.open('out/promocoes-janeiro-tv-4k.png').resize((640,360))
e=Image.open('out/eventos-janeiro-story.png').resize((380,675));f=Image.open('out/promocoes-janeiro-story.png').resize((380,675))
S=Image.new('RGB',(540*2+380*2+30,675+380),'white');S.paste(a,(0,0));S.paste(b2,(550,0));S.paste(e,(1100,0));S.paste(f,(1490,0));S.paste(c,(0,685));S.paste(d,(650,685));S.save('sheet.png')
