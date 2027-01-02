import sys; sys.path.insert(0,'/home/claude/tomarpadel-media/kit-torneio')
from kit import core as k
N,ND,LB='#15406e','#0d2c4f','#5fd0f5'
T=[('23 e 24','JAN','Torneio dos Reis e Rainhas','Mx6 · Mx5 · Mx4 · Mx3','#3f8f9a'),
   ('11 a 14','MAR','Torneio Carlsberg Pro Series','M6 · M5 · M4 · M3 · F6 · F5 · F4','#2fa35a'),
   ('6 a 9','MAI','6.º Aniversário TomarPadel','by LPJsports · M6 · M5 · M4 · M3 · F6 · F5 · F4','#f4c34f'),
   ('3 e 4','JUL','Summer Padel Duo','Mx6 · Mx5 · Mx4 · Mx3','#ff8a3d'),
   ('18 e 19','SET',"Non-Stop Men's Padel 24H",'Das 20h às 20h · M6 · M5 · M4 · M3','#8a64b8'),
   ('7 a 10','OUT','Torneio Templários','5.ª edição · M6 · M5 · M4 · M3 · F6 · F5 · F4','#c8925a'),
   ('27','NOV','Final Four Ranking 2027','Final do ranking anual',LB),
   ('10 a 12','DEZ','Torneio de Natal','2.ª edição · Especial Equipas','#e0213f')]
def page(H):
    st=H>1350; top=250+10 if st else 56
    rh=134 if st else 120
    rows=''.join(f'''<div style="display:flex;align-items:center;height:{rh}px;border-top:1.5px solid rgba(255,255,255,.14)">
 <div style="width:8px;height:{rh-44}px;border-radius:4px;background:{c};flex:none"></div>
 <div style="width:{235 if st else 215}px;flex:none;padding-left:24px"><div style="font-weight:900;font-stretch:95%;font-size:{50 if st else 42}px;line-height:.95;white-space:nowrap">{d}</div><div style="font-weight:800;font-size:18px;letter-spacing:.18em;color:{c};margin-top:6px">{m}</div></div>
 <div style="flex:1;min-width:0"><div style="font-weight:800;font-size:{40 if st else 34}px;line-height:1.05;letter-spacing:-.01em">{n}</div><div style="font-size:{23 if st else 20}px;color:rgba(255,255,255,.66);margin-top:6px;white-space:nowrap">{s}</div></div>
</div>''' for d,m,n,s,c in T)
    return f'''<!doctype html><meta charset=utf-8><style>{k.css_base(1080,H,N,"#fff")}</style><body>
<div style="position:absolute;inset:0;background:radial-gradient(ellipse 90% 50% at 85% 0%,rgba(95,208,245,.22),rgba(0,0,0,0) 70%)"></div>
<img src="{k.LOGOS}branco_horizontal.png" style="position:absolute;left:64px;top:{top+4}px;height:32px">
<div style="position:absolute;right:64px;top:{top-4}px;font-weight:800;font-size:20px;letter-spacing:.16em;padding:12px 20px;border-radius:999px;background:#fff;color:{N}">CALENDÁRIO</div>
<div style="position:absolute;left:64px;right:64px;top:{top+(110 if st else 92)}px">
 <div style="display:flex;align-items:flex-end;gap:26px">
  <div style="font-weight:900;font-stretch:112%;font-size:{110 if st else 96}px;line-height:.85;letter-spacing:-.04em">Torneios</div>
  <div style="font-weight:900;font-stretch:115%;font-size:{110 if st else 96}px;line-height:.85;letter-spacing:-.04em;color:transparent;-webkit-text-stroke:4px {LB}">2027</div>
 </div>
 <div class="is" style="font-size:{40 if st else 36}px;color:{LB};margin-top:14px">Marca já na agenda.</div>
 <div style="margin-top:{40 if st else 30}px">{rows}<div style="border-top:1.5px solid rgba(255,255,255,.14)"></div></div>
</div>
<script>document.fonts.ready.then(()=>document.body.dataset.ok=1)</script></body>'''
import os; O='/home/claude/tomarpadel-media/2027-01/calendarios/'
k.render(page(1350),O+'torneios-2027-post.jpg',1080,1350)
k.render(page(1920),O+'torneios-2027-story.jpg',1080,1920)
