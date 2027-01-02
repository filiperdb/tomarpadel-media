import sys; sys.path.insert(0,'/home/claude/tomarpadel-media/kit-torneio')
from kit import core as k
from PIL import Image, ImageOps
import numpy as np
N,ND,LB,BL,CL='#15406e','#0d2c4f','#5fd0f5','#1a6fb8','#eef3f7'
SRC='/home/claude/tomarpadel-media/2026-12/torneio-natal/'
P='file:///home/claude/mini27/m27/'
OUT='/home/claude/tomarpadel-media/2027-01/mini-torneios/'
STOPS=[(0,(6,22,44)),(0.48,(24,88,156)),(0.8,(95,208,245)),(1,(236,248,255))]
def duo(src,name):
    im=Image.open(src).convert('RGB')
    if '-tp' in src: im=im.crop((0,120,im.width,im.height))
    im=im.resize((im.width*2,im.height*2),Image.LANCZOS)
    g=np.array(ImageOps.autocontrast(im.convert('L'),cutoff=1)).astype(np.float32)/255; g=np.clip((g-0.5)*1.25+0.5,0,1)
    out=np.zeros(g.shape+(3,),np.float32)
    for (p0,c0),(p1,c1) in zip(STOPS,STOPS[1:]):
        m=(g>=p0)&(g<=p1); t=((g-p0)/(p1-p0))[m][:,None]; out[m]=np.array(c0)*(1-t)+np.array(c1)*t
    out+=np.random.default_rng(3).normal(0,8,g.shape)[...,None]
    Image.fromarray(np.clip(out,0,255).astype(np.uint8)).save(name+'.jpg',quality=93)
# d, weekday, photo, hora, cats, tone, bg-pos, edition
M=[('09','SÁBADO','fotos-dia2/dia2-20-tp.jpg','21:30 às 00:00','M4 · M5+ · M5','dark','50% 60%','01'),
   ('10','DOMINGO','/home/claude/rank/a/foto4af6b30d.jpg','09:00 às 12:00','F5','light','50% 50%','02'),
   ('16','SÁBADO','fotos-dia2/dia2-11-tp.jpg','21:30 às 00:00','M3+ · M3 · M4+','light','50% 50%','03'),
   ('17','DOMINGO','/home/claude/rank/a/foto0692da41.jpg','09:00 às 12:00','M6 · F6','dark','50% 40%','04')]
def page(d,wd,ph,hr,cat,tone,pos,ed,H):
    dark=tone=='dark'; st=H>1350; s=250 if st else 0
    bg=N if dark else CL; fg='#fff' if dark else N; acc=LB if dark else BL
    sub='rgba(255,255,255,.72)' if dark else 'rgba(21,64,110,.68)'
    line='rgba(255,255,255,.2)' if dark else 'rgba(21,64,110,.14)'
    card=('background:linear-gradient(135deg,rgba(255,255,255,.16),rgba(255,255,255,.05));border:1.5px solid rgba(255,255,255,.28);box-shadow:inset 0 1px 0 rgba(255,255,255,.35);backdrop-filter:blur(14px)'
          if dark else 'background:#fff;border:1.5px solid rgba(21,64,110,.1)')
    logo='branco' if dark else 'azul'
    name=f'd{d}'
    if dark:
        ph_h=900 if not st else 1290
        photo=f'''<div style="position:absolute;left:0;right:0;top:0;height:{ph_h}px;background:url({P}{name}.jpg) {pos}/cover"></div>
<div style="position:absolute;left:0;right:0;top:{ph_h-380}px;height:382px;background:linear-gradient(180deg,rgba(21,64,110,0),{bg})"></div>
<div style="position:absolute;left:0;right:0;top:0;height:{240+s}px;background:linear-gradient(180deg,rgba(6,22,44,.6),rgba(0,0,0,0))"></div>'''
        lg='branco'
    else:
        ph_h=(700 if not st else 1000)
        photo=f'''<div style="position:absolute;left:40px;right:40px;top:{130+s}px;height:{ph_h-130}px;border-radius:40px;overflow:hidden;background:url({P}{name}.jpg) {pos}/cover"></div>'''
        lg='azul'
    date_top=(ph_h-330) if dark else (ph_h+15+s)
    fs=360 if dark else 300
    t_top=date_top+(300 if dark else 255)
    cell=lambda l,v,first=False: f'<div style="flex:{1.25 if "·" in v else 1};padding:0 24px;{"" if first else "border-left:1.5px solid "+line}"><div style="font-weight:800;font-size:17px;letter-spacing:.14em;color:{acc}">{l}</div><div style="font-weight:900;font-stretch:92%;font-size:36px;line-height:1.05;margin-top:6px;white-space:nowrap">{v}</div></div>'
    return f'''<!doctype html><meta charset=utf-8><style>{k.css_base(1080,H,bg,fg)}</style><body>
{photo}
<img src="{k.LOGOS}{lg}_horizontal.png" style="position:absolute;left:64px;top:{58+s}px;height:32px">
<div style="position:absolute;right:64px;top:{50+s}px;font-weight:800;font-size:20px;letter-spacing:.16em;padding:12px 20px;border-radius:999px;{'background:#fff;color:'+N if dark else 'background:'+N+';color:#fff'}">MINI TORNEIO #{ed} · 2027</div>
<div style="position:absolute;left:52px;top:{date_top}px;display:flex;align-items:flex-end;gap:22px">
 <div style="font-weight:900;font-stretch:115%;font-size:{fs}px;line-height:.78;letter-spacing:-.06em;color:transparent;-webkit-text-stroke:6px {acc}">{d}</div>
 <div style="padding-bottom:14px"><div style="font-weight:900;font-stretch:112%;font-size:64px;line-height:.9;letter-spacing:-.02em;{'color:#fff' if dark else 'color:'+N}">JAN</div><div style="font-weight:800;font-size:24px;letter-spacing:.18em;margin-top:8px;color:{acc}">{wd}</div></div>
</div>
<div style="position:absolute;left:64px;top:{t_top}px;font-weight:900;font-stretch:112%;font-size:104px;line-height:.9;letter-spacing:-.04em">Mini Torneio <span class="is" style="font-weight:400;color:{acc};letter-spacing:0">mix</span></div>
<div style="position:absolute;left:64px;right:64px;top:{t_top+(140 if dark else 128)}px;border-radius:28px;padding:26px 6px;display:flex;{card}">
 {cell('HORÁRIO',hr,True)}{cell('CATEGORIAS',cat)}{cell('INSCRIÇÃO','10€')}
</div>
<div style="position:absolute;left:64px;right:64px;top:{t_top+(310 if dark else 280)}px;display:flex;gap:30px;font-size:24px;font-weight:700">
 <span><b style="color:{acc}">1.º</b> Voucher 1h30</span><span><b style="color:{acc}">2.º</b> Cartão Carlsberg</span><span><b style="color:{acc}">3.º</b> Grip</span>
</div>
<div style="position:absolute;left:64px;right:64px;top:{t_top+(370 if dark else 328)}px;font-size:22px;color:{sub}">8 participantes · Oferta de uma bebida (imperial ou água 1,5L)</div>
<script>document.fonts.ready.then(()=>document.body.dataset.ok=1)</script></body>'''
if __name__=='__main__':
    sel=sys.argv[1:] or [m[0] for m in M]
    for m in M:
        if m[0] not in sel: continue
        duo(m[2] if m[2].startswith('/') else SRC+m[2],'d'+m[0])
        for H,suf in [(1350,'post'),(1920,'story')]:
            k.render(page(*m,H),f'/home/claude/mini27/m27/mini-{m[0]}-{suf}.jpg',1080,H)
