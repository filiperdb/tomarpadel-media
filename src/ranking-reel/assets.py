# Gera PNGs transparentes de texto + fotos 9:16 + moldura do telemóvel
import os,sys; sys.path.insert(0,'/home/claude/tomarpadel-media/kit-torneio')
from kit import core as k
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
os.makedirs('a',exist_ok=True)
F=k.FONTS if hasattr(k,'FONTS') else None
N='#15406e'; ND='#0d2c4f'; LB='#5fd0f5'
APPLE=open('/home/claude/print/apple_path.txt').read()
PLAY='''<svg viewBox="0 0 40 44" style="height:100%"><path d="M2 1.5 L23 22 L2 42.5 C1.2 42 0.8 41 0.8 40 L0.8 4 C0.8 3 1.2 2 2 1.5Z" fill="#00a0ff"/><path d="M2 1.5 C2.8 1 4 1 5 1.6 L29.5 15.6 L23 22Z" fill="#00d26a"/><path d="M29.5 15.6 L37 19.9 C39.2 21.2 39.2 22.8 37 24.1 L29.5 28.4 L23 22Z" fill="#ffc400"/><path d="M23 22 L29.5 28.4 L5 42.4 C4 43 2.8 43 2 42.5Z" fill="#f2364a"/></svg>'''
def badge(kind,f=1.5):
    h=50*f
    icon=f'<svg viewBox="0 0 24 24" style="height:100%"><path d="{APPLE}" fill="#fff"/></svg>' if kind=='apple' else PLAY
    t,m=('Descarregar na','App Store') if kind=='apple' else ('Disponível no','Google Play')
    return f'''<div style="display:inline-flex;align-items:center;gap:{9*f}px;height:{h}px;padding:0 {14*f}px 0 {12*f}px;background:#000;border:{1.5*f}px solid #a6a6a6;border-radius:{10*f}px;color:#fff">
<div style="height:{h*.52}px;display:flex">{icon}</div><div style="line-height:1;white-space:nowrap;text-align:left"><div style="font-weight:500;font-size:{9.5*f}px;margin-bottom:{3*f}px">{t}</div><div style="font-weight:600;font-size:{19*f}px">{m}</div></div></div>'''
base=k.css_base(1080,1920,'transparent','#fff')
def title(a,b,sa=150,sb=140):
    return f'<div style="text-align:center"><div style="font-weight:900;font-stretch:112%;font-size:{sa}px;line-height:.92;letter-spacing:-.035em;text-shadow:0 6px 30px rgba(0,0,0,.35)">{a}</div><div class="is" style="font-size:{sb}px;line-height:1.02;color:{LB};text-shadow:0 6px 30px rgba(0,0,0,.35)">{b}</div></div>'
TXT={
 't_ranking':title('Ranking','2027.',190,180),
 't_comeca':title('Começa a','2 de janeiro.'),
 't_conta':title('Cada jogo','conta.'),
 't_divisao':title('Sobe na tua','divisão.'),
 't_final':title('Os 4 melhores','vão à Final Four.',112,104),
 't_naapp':title('Tudo','na app.',170,160),
 'c_tabela':'<div style="font-weight:800;font-size:46px;text-align:center">Classificação <span class="is" style="color:#5fd0f5;font-size:52px">ao vivo</span></div>',
 'c_div':'<div style="font-weight:800;font-size:46px;text-align:center">Masculino, Feminino <span class="is" style="color:#5fd0f5;font-size:52px">e Misto</span></div>',
 'c_reg':'<div style="font-weight:800;font-size:46px;text-align:center">Regista <span class="is" style="color:#5fd0f5;font-size:52px">o resultado</span></div>',
 'c_conta':'<div style="font-weight:800;font-size:46px;text-align:center">Marca <span class="is" style="color:#5fd0f5;font-size:52px">contar para o ranking</span></div>',
 'c_foto':'<div style="font-weight:800;font-size:46px;text-align:center">Partilha <span class="is" style="color:#5fd0f5;font-size:52px">com foto</span></div>',
 'c_sobe':'<div style="font-weight:800;font-size:46px;text-align:center">E sobe <span class="is" style="color:#5fd0f5;font-size:52px">no ranking</span></div>',
 'c_foto2':'<div style="font-weight:800;font-size:46px;text-align:center">O teu jogo <span class="is" style="color:#5fd0f5;font-size:52px">em foto</span></div>',
 'c_final':'<div style="font-weight:800;font-size:46px;text-align:center">Top 4: convite para a <span class="is" style="color:#5fd0f5;font-size:52px">Final Four</span></div>',
 'c_pts':'<div style="font-weight:800;font-size:46px;text-align:center">E os pontos <span class="is" style="color:#5fd0f5;font-size:52px">sobem</span></div>',
 'c_evo':'<div style="font-weight:800;font-size:46px;text-align:center">Acompanha <span class="is" style="color:#5fd0f5;font-size:52px">a tua evolução</span></div>',
 'end':f'''<div style="text-align:center"><img src="{k.LOGOS}branco_horizontal.png" style="height:44px;margin-bottom:70px">
<div style="display:inline-flex;align-items:center;gap:14px;background:{LB};color:{ND};font-weight:900;font-size:26px;letter-spacing:.14em;padding:10px 22px;border-radius:99px;margin-bottom:30px">TEMPORADA 2 JAN A 31 OUT</div>
{title('Ranking','2027.',190,180)}
<div style="font-weight:800;font-size:54px;margin-top:40px">Começa a 2 de janeiro</div>
<div style="font-weight:600;font-size:34px;opacity:.8;margin-top:12px">Final Four a 27 de novembro</div>
<div style="display:flex;gap:18px;justify-content:center;margin-top:60px">{badge('apple')}{badge('play')}</div></div>''',
}
END='<script>document.fonts.ready.then(()=>document.body.dataset.ok=1)</script>'
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1920})
    for n,h in TXT.items():
        if n.startswith('c_'): h=f'<div style="background:rgba(13,44,79,.88);border-radius:999px;padding:16px 34px">{h}</div>'
        html=f'<!doctype html><meta charset=utf-8><style>{base} body{{background:transparent!important}} #w{{position:absolute;left:0;right:0;top:0;display:flex;justify-content:center}}</style><body><div id="w"><div id="b" style="padding:40px">{h}</div></div>{END}</body>'
        open('a/_t.html','w').write(html); pg.goto('file://'+os.path.abspath('a/_t.html')); pg.wait_for_selector('body[data-ok]'); pg.wait_for_timeout(150)
        pg.locator('#b').screenshot(path=f'a/{n}.png',omit_background=True)
    b.close()
# fotos 9:16
import glob
for n,cx in [('5ea939b7',.5),('8744c24f',.5),('320fb921',.45),('bd8f39e2',.55),('0692da41',.5),('1468f2ad',.5)]:
    im=Image.open(glob.glob('/mnt/user-data/uploads/'+n+'-*')[0]).convert('RGB'); w,h=im.size; cw=int(h*9/16)
    x0=int(min(max(cx*w-cw/2,0),w-cw)); im=im.crop((x0,0,x0+cw,h)).resize((1188,2112),Image.LANCZOS)  # 10% maior para Ken Burns
    im.save(f'a/foto{n}.jpg',quality=94)
# moldura do telemóvel (supersample 3x)
PW,SW,SH=560,536,int(536*2532/1170); PH=SH+24; R=84; s=3
im=Image.new('RGBA',(PW*s,PH*s),(0,0,0,0)); d=ImageDraw.Draw(im)
d.rounded_rectangle((0,0,PW*s-1,PH*s-1),radius=R*s,fill=(11,15,22,255))
d.rounded_rectangle((12*s,12*s,(12+SW)*s,(12+SH)*s),radius=(R-12)*s,fill=(0,0,0,0))
iw,ih=150,40; d.rounded_rectangle(((PW-iw)//2*s,30*s,((PW+iw)//2)*s,(30+ih)*s),radius=ih//2*s,fill=(11,15,22,255))
im=im.resize((PW,PH),Image.LANCZOS); im.save('a/phone.png')
m=Image.new('L',(SW*s,SH*s),0); ImageDraw.Draw(m).rounded_rectangle((0,0,SW*s-1,SH*s-1),radius=(R-12)*s,fill=255); m.resize((SW,SH),Image.LANCZOS).save('a/screenmask.png')
print(PW,PH,SW,SH)
