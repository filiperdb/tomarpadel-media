import sys; sys.path.insert(0,'/home/claude/tomarpadel-media/kit-torneio')
from kit import core as k
P='file:///home/claude/mini27/'
N,ND,LB,BL,CL='#15406e','#0d2c4f','#5fd0f5','#1a6fb8','#eef3f7'
OUT='/home/claude/tomarpadel-media/2027-01/mini-torneios/'
import os; os.makedirs(OUT,exist_ok=True)
M=[('09','SÁBADO','p09','21:30 às 00:00','M4 · M5+ · M5','dark','center 60%'),
   ('10','DOMINGO','p10','09:00 às 12:00','F5','light','center 55%'),
   ('16','SÁBADO','p16','21:30 às 00:00','M3+ · M3 · M4+','light','center 70%'),
   ('17','DOMINGO','p17','09:00 às 12:00','M6 · F6','dark','center 60%')]
def mini(d,wd,ph,hr,cat,tone,pos,H):
    dark=tone=='dark'; bg=N if dark else CL; fg='#fff' if dark else N; sub='rgba(255,255,255,.75)' if dark else 'rgba(21,64,110,.7)'
    pill_bg='rgba(255,255,255,.1)' if dark else '#fff'; line='rgba(255,255,255,.18)' if dark else 'rgba(21,64,110,.15)'
    acc=LB if dark else BL; logo='branco' if dark else 'azul'
    ph_h=620 if H==1350 else 1040; top=0 if H==1350 else 0
    o=0 if H==1350 else 330
    pill=lambda t,strong=False: f'<span style="display:inline-block;padding:10px 20px;border-radius:999px;font-weight:{800 if strong else 700};font-size:24px;{"background:"+fg+";color:"+bg if strong else "background:"+pill_bg+";border:2px solid "+line}">{t}</span>'
    pr=''.join(f'<div style="display:flex;align-items:center;gap:26px;padding:20px 0;border-top:2px solid {line}"><div style="font-weight:900;font-stretch:90%;font-size:50px;color:{acc};width:70px">{n}<sup style="font-size:24px">º</sup></div><div style="font-weight:700;font-size:30px">{t}</div></div>' for n,t in [(1,'Voucher de 1h30'),(2,'Cartão Carlsberg'),(3,'Grip')])
    return f'''<!doctype html><meta charset=utf-8><style>{k.css_base(1080,H,bg,fg)}</style><body>
<div style="position:absolute;left:0;right:0;top:0;height:{ph_h}px;background:url({P}{ph}.jpg) {pos}/cover"></div>
<div style="position:absolute;left:0;right:0;top:{ph_h-320}px;height:322px;background:linear-gradient(180deg,rgba(0,0,0,0),{bg})"></div>
<div style="position:absolute;left:0;right:0;top:0;height:220px;background:linear-gradient(180deg,rgba(5,20,40,.55),rgba(0,0,0,0))"></div>
<img src="{k.LOGOS}branco_horizontal.png" style="position:absolute;left:64px;top:{56+(200 if H>1350 else 0)}px;height:32px">
<div style="position:absolute;right:64px;top:{48+(200 if H>1350 else 0)}px;background:#fff;color:{N};font-weight:800;font-size:22px;letter-spacing:.14em;padding:12px 22px;border-radius:999px">MINI TORNEIO</div>
<div style="position:absolute;left:64px;right:64px;top:{ph_h-80}px">
 <div style="display:flex;align-items:center;gap:34px">
  <div style="flex:none;width:170px;border:3px solid {fg};border-radius:24px;text-align:center;padding:14px 0;background:{bg}">
   <div style="font-weight:800;font-size:20px;letter-spacing:.14em">{wd}</div>
   <div style="font-weight:900;font-stretch:90%;font-size:92px;line-height:.95">{d}</div>
   <div style="font-weight:800;font-size:20px;letter-spacing:.14em">JAN</div></div>
  <div><div style="font-weight:900;font-stretch:112%;font-size:86px;line-height:.9;letter-spacing:-.035em">Mini Torneio <span class="is" style="font-weight:400;color:{acc};letter-spacing:0">mix</span></div>
   <div style="display:flex;flex-wrap:wrap;gap:10px;margin-top:22px">{pill(hr,True)}{pill(cat)}{pill('8 participantes')}{pill('10€ por pessoa')}</div></div>
 </div>
 <div style="font-weight:800;font-size:22px;letter-spacing:.16em;color:{acc};margin-top:{50 if H==1350 else 60}px;margin-bottom:10px">PRÉMIOS</div>
 {pr}<div style="border-top:2px solid {line}"></div>
</div>
<div style="position:absolute;left:64px;right:64px;bottom:{56+(200 if H>1350 else 0)}px;display:flex;justify-content:space-between;align-items:center">
 <div style="font-size:25px"><b>Oferta:</b> <span style="color:{sub}">uma bebida (imperial ou água 1,5L)</span></div>
 <img src="{k.LOGOS}{logo}_horizontal.png" style="height:30px"></div>
<script>document.fonts.ready.then(()=>document.body.dataset.ok=1)</script></body>'''
for d,wd,ph,hr,cat,tone,pos in M:
    k.render(mini(d,wd,ph,hr,cat,tone,pos,1350),OUT+f'mini-torneio-{d}jan-post.jpg',1080,1350)
    k.render(mini(d,wd,ph,hr,cat,tone,pos,1920),OUT+f'mini-torneio-{d}jan-story.jpg',1080,1920)
