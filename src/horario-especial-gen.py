A='file:///home/claude/bk/'
FONT=f"""@font-face{{font-family:'Archivo';src:url('{A}assets/archivo.woff2');font-weight:100 900;font-stretch:62% 125%}}
@font-face{{font-family:'Instrument Serif';src:url('{A}assets/instrument-italic.woff2');font-style:italic}}"""
R=[('1 e 8','Dezembro','Feriados','Abertos','Horário normal','#5fd0f5'),
('24 e 31','Dezembro','Vésperas de Natal e Ano Novo','09:00 às 18:00','Fechamos mais cedo','#bfd84a'),
('25','Dezembro','Dia de Natal','Encerrado','Boas festas!','#ff4d63'),
('1','Janeiro','Dia de Ano Novo','Encerrado','Bom ano!','#ff4d63')]
def rows(fs):
    return ''.join(f'''<div style="display:grid;grid-template-columns:{290*fs}px 1fr;gap:{30*fs}px;align-items:center;padding:{44*fs}px 0;border-top:2px solid rgba(255,255,255,.18)">
<div><div style="font-weight:900;font-stretch:70%;font-size:{104*fs}px;line-height:.85;white-space:nowrap">{d}</div><div style="font-style:italic;font-weight:600;font-size:{24*fs}px;letter-spacing:.14em;text-transform:uppercase;margin-top:{10*fs}px;color:#c9d7e6">{m}</div></div>
<div><div style="font-size:{26*fs}px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#c9d7e6">{t}</div><div style="font-weight:900;font-stretch:108%;font-size:{60*fs}px;line-height:1.05;margin-top:{8*fs}px;color:{c}">{h}</div><div style="font-size:{26*fs}px;margin-top:{6*fs}px;opacity:.75">{s}</div></div></div>''' for d,m,t,h,s,c in R)+'<div style="border-top:2px solid rgba(255,255,255,.18)"></div>'
def page(W,H,top,fs,bottom):
    return f'''<!doctype html><meta charset=utf-8><style>{FONT}*{{margin:0;box-sizing:border-box}}body{{width:{W}px;height:{H}px;overflow:hidden;position:relative;font-family:Archivo;color:#fff;background:#0c2a4c}}</style><body>
<img src="{A}assets/fotos-out2026/foto-08.jpg" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;filter:blur(6px) brightness(.6);transform:scale(1.1)">
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(12,42,76,.35),rgba(12,42,76,.88) 45%,#0c2a4c 80%)"></div>
<div style="position:absolute;left:80px;right:80px;top:{top}px;display:flex;justify-content:space-between;align-items:center"><img src="{A}logos/branco_simbolo20.png" style="height:70px"><div style="font-style:italic;font-weight:600;font-size:24px;letter-spacing:.14em;text-transform:uppercase;color:#bfd84a">Dezembro · Janeiro</div></div>
<div style="position:absolute;left:80px;right:80px;top:{top+150*fs}px">
<div style="font-family:'Instrument Serif';font-style:italic;font-size:{96*fs}px;line-height:1;color:#5fd0f5">Horário</div>
<div style="font-weight:900;font-stretch:112%;font-size:{150*fs}px;line-height:1;letter-spacing:-.03em;text-transform:uppercase;margin-top:{14*fs}px">Especial</div>
<div style="margin-top:{56*fs}px">{rows(fs)}</div></div>
<div style="position:absolute;left:80px;right:80px;bottom:{bottom}px;display:flex;justify-content:space-between;align-items:center"><div style="font-weight:800;font-size:{34*fs}px">Esperamos por vocês!</div><img src="{A}logos/branco_horizontal.png" style="height:26px"></div>
</body>'''
P={'horarios-festas-story':(1080,1920,page(1080,1920,240,.92,250)),'horarios-festas-post':(1080,1350,page(1080,1350,56,.8,56))}
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch()
    for n,(w,h,html) in P.items():
        open('t.html','w').write(html);pg=b.new_page(viewport={'width':w,'height':h});pg.goto('file:///home/claude/hor/t.html');pg.wait_for_timeout(700);pg.screenshot(path=n+'.png');pg.close()
    b.close()
from PIL import Image
a=Image.open('horarios-festas-story.png').resize((540,960));c=Image.open('horarios-festas-post.png').resize((540,675))
S=Image.new('RGB',(1090,960),'white');S.paste(a,(0,0));S.paste(c,(550,0));S.save('sheet.png')
