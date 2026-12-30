import sys; sys.path.insert(0,'/home/claude/tomarpadel-media/kit-torneio')
from kit import core as k
P='file:///home/claude/mini27/'
N,ND,GOLD='#15406e','#0a1f3d','#f4c34f'
OUT='/home/claude/tomarpadel-media/2027-01/torneios/'
import os; os.makedirs(OUT,exist_ok=True)
CROWN=f'<svg viewBox="0 0 64 44" width="86" height="60"><path d="M4 14l14 12L32 4l14 22 14-12-6 26H10z" fill="{GOLD}"/><circle cx="4" cy="12" r="4" fill="{GOLD}"/><circle cx="32" cy="4" r="4" fill="{GOLD}"/><circle cx="60" cy="12" r="4" fill="{GOLD}"/></svg>'
def card(l,v,n,w='1'):
    return f'<div style="flex:{w};background:#fff;color:{N};border-radius:22px;padding:22px 26px"><div style="font-weight:800;font-size:18px;letter-spacing:.14em;color:#b8891c">{l}</div><div style="font-weight:900;font-stretch:90%;font-size:46px;line-height:1;margin-top:8px">{v}</div><div style="font-weight:600;font-size:19px;opacity:.7;margin-top:6px">{n}</div></div>'
def prize(n,t,s):
    return f'<div style="flex:1;display:flex;align-items:center;gap:20px;border:2px solid rgba(244,195,79,.55);border-radius:22px;padding:20px 24px;background:rgba(244,195,79,.08)"><div style="font-weight:900;font-stretch:90%;font-size:64px;color:{GOLD};line-height:1">{n}<sup style="font-size:28px">º</sup></div><div><div style="font-weight:800;font-size:26px;line-height:1.15">{t}</div><div style="font-size:20px;opacity:.75;margin-top:4px">{s}</div></div></div>'
def page(H):
    s=0 if H==1350 else 250
    ph_top=70+s; ph_h=540 if H==1350 else 700
    t=ph_top+ph_h-10
    return f'''<!doctype html><meta charset=utf-8><style>{k.css_base(1080,H,ND,"#fff")}</style><body>
<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 50% 18%,#2a5fa0 0%,{N} 38%,{ND} 80%)"></div>
<div style="position:absolute;left:50%;top:{ph_top+40}px;width:900px;height:620px;margin-left:-450px;border-radius:50%;background:radial-gradient(ellipse,rgba(244,195,79,.45),rgba(244,195,79,0) 62%)"></div>
<img src="{P}misto-crop.png" style="position:absolute;left:50%;transform:translateX(-50%);top:{ph_top}px;height:{ph_h}px">
<img src="{k.LOGOS}branco_horizontal.png" style="position:absolute;left:64px;top:{56+s}px;height:32px">
<div style="position:absolute;right:64px;top:{50+s}px;color:{GOLD};font-weight:800;font-size:24px;letter-spacing:.16em">23 E 24 JANEIRO</div>
<div style="position:absolute;left:64px;right:64px;top:{t}px;text-align:center">
 <div style="display:flex;align-items:center;justify-content:center;gap:18px">{CROWN}<span class="is" style="font-size:70px;color:{GOLD}">Torneio dos</span></div>
 <div style="font-weight:900;font-stretch:112%;font-size:110px;line-height:.92;letter-spacing:-.04em;margin-top:6px;white-space:nowrap">Reis <span style="color:{GOLD}">&amp;</span> Rainhas</div>
</div>
<div style="position:absolute;left:64px;right:64px;top:{t+240}px;display:flex;gap:16px">
 {card('SÁBADO 23','Mx5 · Mx6','Categorias')}{card('DOMINGO 24','Mx3 · Mx4','Categorias')}{card('INSCRIÇÃO','17,50€','Por pessoa')}</div>
<div style="position:absolute;left:64px;right:64px;top:{t+430}px;display:flex;gap:16px">
 {prize(1,'2 cartões de 5 jogos','+ troféu')}{prize(2,'2 vouchers de 1h30','+ medalhas')}</div>
<div style="position:absolute;left:64px;right:64px;top:{t+590}px;text-align:center;font-size:24px"><b style="color:{GOLD}">Oferta:</b> água 1,5L, imperial e pão com chouriço</div>
<script>document.fonts.ready.then(()=>document.body.dataset.ok=1)</script></body>'''
k.render(page(1350),OUT+'reis-e-rainhas-post.jpg',1080,1350)
k.render(page(1920),OUT+'reis-e-rainhas-story.jpg',1080,1920)
