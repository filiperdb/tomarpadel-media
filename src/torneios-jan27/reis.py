import sys; sys.path.insert(0,'/home/claude/tomarpadel-media/kit-torneio')
from kit import core as k
from PIL import Image, ImageOps
import numpy as np
P='file:///home/claude/mini27/'
GOLD='#f4c34f'
THEMES={'vinho':('#b0506f','#7a2e48','#3a1022',[(0,(30,8,20)),(0.45,(120,40,72)),(0.76,(236,176,80)),(1,(255,246,222))]),
        'roxo':('#8a64b8','#5a3d82','#24163a',[(0,(22,12,40)),(0.45,(96,64,140)),(0.76,(236,176,80)),(1,(255,246,222))]),
        'petroleo':('#3f8f9a','#1f5f6b','#0c2a31',[(0,(8,26,32)),(0.45,(34,100,112)),(0.76,(236,176,80)),(1,(255,246,222))])}
CROWN=lambda w: f'<svg viewBox="0 0 64 44" width="{w}" height="{w*44/64}"><path d="M4 14l14 12L32 4l14 22 14-12-6 26H10z" fill="{GOLD}"/><circle cx="4" cy="12" r="4" fill="{GOLD}"/><circle cx="32" cy="4" r="4" fill="{GOLD}"/><circle cx="60" cy="12" r="4" fill="{GOLD}"/></svg>'
def duo(name,stops):
    im=Image.open('misto-crop.png').convert('RGBA'); im2=im.resize((im.width*2,im.height*2),Image.LANCZOS); a=im2.split()[3]
    g=np.array(ImageOps.autocontrast(im2.convert('L'),cutoff=1)).astype(np.float32)/255; g=np.clip((g-0.5)*1.35+0.5,0,1)
    out=np.zeros(g.shape+(3,),np.float32)
    for (p0,c0),(p1,c1) in zip(stops,stops[1:]):
        m=(g>=p0)&(g<=p1); t=((g-p0)/(p1-p0))[m][:,None]; out[m]=np.array(c0)*(1-t)+np.array(c1)*t
    out+=np.random.default_rng(5).normal(0,9,g.shape)[...,None]
    o=Image.fromarray(np.clip(out,0,255).astype(np.uint8)); o.putalpha(a); o.save(f'misto-{name}.png')
def page(H,name):
    hi,mid,dk,_=THEMES[name]; st=H>1600; s=250 if st else 0
    ph_h=(1500 if H==1350 else 1660) if not st else 1560; ph_top=110 if not st else 360
    big='font-weight:900;font-stretch:118%;letter-spacing:-.05em;line-height:.8;white-space:nowrap'
    info_top=(H-250) if not st else (1920-250-200)
    cell=lambda l,v: f'<div style="flex:1;padding:0 22px;border-left:1.5px solid rgba(255,255,255,.22)"><div style="font-weight:800;font-size:17px;letter-spacing:.14em;color:{GOLD}">{l}</div><div style="font-weight:900;font-stretch:92%;font-size:38px;line-height:1.05;margin-top:6px">{v}</div></div>'
    return f'''<!doctype html><meta charset=utf-8><style>{k.css_base(1080,H,dk,"#fff")}</style><body>
<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 50% 30%,{hi} 0%,{mid} 45%,{dk} 100%)"></div>
<div style="position:absolute;left:0;right:0;top:{104+s}px;display:flex;align-items:center;justify-content:center;gap:18px">{CROWN(70)}<span style="font-weight:900;font-stretch:112%;font-size:78px;letter-spacing:.06em;color:{GOLD};line-height:1">TORNEIO</span><span class="is" style="font-size:66px;color:#fff;line-height:1">dos</span></div>
<div style="position:absolute;left:-40px;right:-40px;top:{215+s}px;text-align:center;{big};font-size:330px;color:transparent;-webkit-text-stroke:5px {GOLD};opacity:.9">REIS</div>
<img src="{P}misto-{name}.png" style="position:absolute;left:50%;transform:translateX(-50%);top:{ph_top}px;height:{ph_h}px;filter:drop-shadow(0 0 40px rgba(244,195,79,.3))">
<div style="position:absolute;left:0;right:0;bottom:0;height:{620 if not st else 760}px;background:linear-gradient(180deg,rgba(0,0,0,0),{dk}cc 50%,{dk})"></div>
<img src="{k.LOGOS}branco_horizontal.png" style="position:absolute;left:64px;top:{56+s}px;height:32px">
<div style="position:absolute;right:64px;top:{48+s}px;background:{GOLD};color:{dk};font-weight:900;font-size:24px;letter-spacing:.14em;padding:12px 22px;border-radius:999px">23 E 24 JAN</div>
<div style="position:absolute;left:0;right:0;top:{info_top-262}px;text-align:center">
 <div style="{big};font-size:146px;margin-top:6px;text-shadow:0 10px 40px rgba(0,0,0,.45)"><span class="is" style="font-weight:400;color:{GOLD};font-size:160px;letter-spacing:0">&amp;</span> RAINHAS</div></div>
<div style="position:absolute;left:64px;right:64px;top:{info_top}px">
 <div style="position:absolute;right:0;top:-62px;display:flex;align-items:center;gap:10px;background:{GOLD};color:{dk};font-weight:900;font-size:22px;letter-spacing:.1em;padding:10px 20px;border-radius:999px">CONTA PARA O RANKING 2027</div>
 <div style="display:flex;background:linear-gradient(135deg,rgba(255,255,255,.22),rgba(255,255,255,.06));border:1.5px solid rgba(255,255,255,.35);box-shadow:inset 0 1px 0 rgba(255,255,255,.5);backdrop-filter:blur(18px);-webkit-backdrop-filter:blur(18px);border-radius:26px;padding:22px 0">
  {cell('SÁB 23','Mx5 · Mx6')}{cell('DOM 24','Mx3 · Mx4')}{cell('INSCRIÇÃO','17,50€')}</div>
 <div style="display:flex;justify-content:space-between;margin-top:20px;font-size:22px;line-height:1.4">
  <div style="flex:1;text-align:center"><b style="color:{GOLD}">Oferta:</b> água 1,5L, imperial e pão com chouriço</div></div>
</div>
<script>document.fonts.ready.then(()=>document.body.dataset.ok=1)</script></body>'''
for n in sys.argv[1:]:
    duo(n,THEMES[n][3])
    k.render(page(1350,n),f'/home/claude/mini27/opt-{n}-post.jpg',1080,1350)
