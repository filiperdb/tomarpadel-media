import sys; sys.path.insert(0,'/home/claude/tomarpadel-media/kit-torneio')
from kit import core as k
P='file:///home/claude/mini27/'
PU,PD,GOLD='#a796dc','#15406e','#e8b23e'
LIL='#c4b7ec'; NAV='#15406e'
OUT='/home/claude/tomarpadel-media/2027-01/torneios/'
CROWN=lambda w: f'<svg viewBox="0 0 64 44" width="{w}" height="{w*44/64}"><path d="M4 14l14 12L32 4l14 22 14-12-6 26H10z" fill="{GOLD}"/><circle cx="4" cy="12" r="4" fill="{GOLD}"/><circle cx="32" cy="4" r="4" fill="{GOLD}"/><circle cx="60" cy="12" r="4" fill="{GOLD}"/></svg>'
def page(H):
    st=H>1350; s=250 if st else 0
    ph_h=1500 if not st else 1560; ph_top=110 if not st else 360
    big=f'font-weight:900;font-stretch:118%;letter-spacing:-.05em;line-height:.8;white-space:nowrap'
    info_top=(1350-300) if not st else (1920-250-250)
    cell=lambda l,v: f'<div style="flex:1;padding:0 22px;border-left:2px solid rgba(244,195,79,.3)"><div style="font-weight:800;font-size:17px;letter-spacing:.14em;color:{GOLD}">{l}</div><div style="font-weight:900;font-stretch:92%;font-size:38px;line-height:1.05;margin-top:6px">{v}</div></div>'
    return f'''<!doctype html><meta charset=utf-8><style>{k.css_base(1080,H,PD,"#fff")}</style><body>
<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 50% 30%,#d9cff5 0%,{LIL} 45%,{PU} 100%)"></div>
<div style="position:absolute;left:0;right:0;top:{118+s}px;display:flex;align-items:center;justify-content:center;gap:14px">{CROWN(60)}<span class="is" style="font-size:62px;color:{NAV}">Torneio dos</span></div>
<div style="position:absolute;left:-40px;right:-40px;top:{205+s}px;text-align:center;{big};font-size:330px;color:transparent;-webkit-text-stroke:5px {NAV};opacity:.85">REIS</div>
<img src="{P}misto-lilas.png" style="position:absolute;left:50%;transform:translateX(-50%);top:{ph_top}px;height:{ph_h}px;filter:drop-shadow(0 0 40px rgba(255,255,255,.45))">
<div style="position:absolute;left:0;right:0;bottom:0;height:{620 if not st else 760}px;background:linear-gradient(180deg,rgba(167,150,220,0),rgba(167,150,220,.9) 45%,{PU})"></div>
<img src="{k.LOGOS}azul_horizontal.png" style="position:absolute;left:64px;top:{56+s}px;height:32px">
<div style="position:absolute;right:64px;top:{48+s}px;color:#fff;background:{NAV};font-weight:900;font-size:24px;letter-spacing:.14em;padding:12px 22px;border-radius:999px">23 E 24 JAN</div>
<div style="position:absolute;left:0;right:0;top:{info_top-262}px;text-align:center">
 <div style="{big};font-size:146px;margin-top:6px;color:{NAV};text-shadow:0 6px 30px rgba(255,255,255,.5)"><span class="is" style="font-weight:400;color:#fff;font-size:160px;letter-spacing:0">&amp;</span> RAINHAS</div></div>
<div style="position:absolute;left:64px;right:64px;top:{info_top}px">
 <div style="position:absolute;right:0;top:-62px;display:flex;align-items:center;gap:10px;background:#fff;color:{NAV};font-weight:900;font-size:22px;letter-spacing:.1em;padding:10px 20px;border-radius:999px;box-shadow:0 6px 20px rgba(21,64,110,.18)">{CROWN(26)}CONTA PARA O RANKING 2027</div>
 <div style="display:flex;background:{NAV};border-radius:24px;padding:22px 0">
  {cell('SÁB 23','Mx5 · Mx6')}{cell('DOM 24','Mx3 · Mx4')}{cell('INSCRIÇÃO','17,50€')}</div>
 <div style="display:flex;justify-content:space-between;margin-top:20px;font-size:22px;line-height:1.4;color:{NAV};font-weight:600">
  <div><b>1.º</b> 2 cartões de 5 jogos + troféu<br><b>2.º</b> 2 vouchers de 1h30 + medalhas</div>
  <div style="text-align:right"><b>Oferta</b><br>água 1,5L, imperial e pão com chouriço</div></div>
</div>
<script>document.fonts.ready.then(()=>document.body.dataset.ok=1)</script></body>'''
k.render(page(1350),OUT+'reis-e-rainhas-post.jpg',1080,1350)
k.render(page(1920),OUT+'reis-e-rainhas-story.jpg',1080,1920)
