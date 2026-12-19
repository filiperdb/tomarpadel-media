import sys; sys.path.insert(0,'/home/claude/tomarpadel-media/kit-torneio')
from kit import core as k
N='#15406e'; ND='#0d2c4f'; LB='#5fd0f5'; RD='#e0213f'
END='<script>document.fonts.ready.then(()=>document.body.dataset.ok=1)</script></body>'
P='file:///home/claude/torneios/'
APPLE=open('/home/claude/print/apple_path.txt').read()
PLAY='''<svg viewBox="0 0 40 44" style="height:100%"><path d="M2 1.5 L23 22 L2 42.5 C1.2 42 0.8 41 0.8 40 L0.8 4 C0.8 3 1.2 2 2 1.5Z" fill="#00a0ff"/><path d="M2 1.5 C2.8 1 4 1 5 1.6 L29.5 15.6 L23 22Z" fill="#00d26a"/><path d="M29.5 15.6 L37 19.9 C39.2 21.2 39.2 22.8 37 24.1 L29.5 28.4 L23 22Z" fill="#ffc400"/><path d="M23 22 L29.5 28.4 L5 42.4 C4 43 2.8 43 2 42.5Z" fill="#f2364a"/></svg>'''
def badge(f,kind):
    h=50*f
    icon=f'<svg viewBox="0 0 24 24" style="height:100%"><path d="{APPLE}" fill="#fff"/></svg>' if kind=='apple' else PLAY
    t,m=('Descarregar na','App Store') if kind=='apple' else ('Disponível no','Google Play')
    return f'''<div style="display:inline-flex;align-items:center;gap:{9*f}px;height:{h}px;padding:0 {14*f}px 0 {12*f}px;background:#000;border:{1.5*f}px solid #a6a6a6;border-radius:{10*f}px;color:#fff">
<div style="height:{h*.52}px;display:flex">{icon}</div><div style="line-height:1;white-space:nowrap"><div style="font-weight:500;font-size:{9.5*f}px;margin-bottom:{3*f}px">{t}</div><div style="font-weight:600;font-size:{19*f}px">{m}</div></div></div>'''
def phone(img,w,rot,extra=''):
    h=w*(0.11+664/390)+2*w*.03
    return f'''<div style="position:absolute;{extra};width:{w}px;height:{h}px;background:#0b0f16;border-radius:{w*.14}px;padding:{w*.03}px;box-shadow:0 30px 70px rgba(0,10,30,.55);transform:rotate({rot}deg)">
<div style="width:100%;height:100%;border-radius:{w*.115}px;overflow:hidden;background:#f3f6fa;position:relative">
<div style="height:{w*.11}px;background:#0b2a4c"></div><img src="{P}{img}.png" style="width:100%;display:block"></div>
<div style="position:absolute;top:{w*.055}px;left:50%;transform:translateX(-50%);width:{w*.28}px;height:{w*.075}px;border-radius:99px;background:#0b0f16"></div></div>'''
def page(H,story):
    f=1.0 if not story else 1.12
    top=110 if not story else 330
    lt=56 if not story else 250
    pw=380 if not story else 420
    if not story:
        phones=phone('mini',370,6,'right:40px;top:440px')+phone('inicio',370,-5,'left:300px;top:640px')
    else:
        phones=phone('inicio',390,-5,'left:130px;top:930px')+phone('mini',390,6,'right:110px;top:880px')
    bul=lambda t:f'<div style="display:flex;gap:{12*f}px;align-items:flex-start;font-weight:700;font-size:{24*f}px;line-height:1.25;margin-top:{12*f}px"><span style="flex:none;width:{10*f}px;height:{10*f}px;border-radius:50%;background:{LB};margin-top:{10*f}px"></span><span>{t}</span></div>'
    return f'''<!doctype html><meta charset=utf-8><style>{k.css_base(1080,H,ND,"#fff")}</style><body>
<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 70% 0%,#1d5a96 0%,{N} 45%,{ND} 100%)"></div>
<img src="{k.LOGOS}branco_horizontal.png" style="position:absolute;left:64px;top:{lt}px;height:30px">
<div style="position:absolute;left:64px;right:64px;top:{top}px">
<span style="display:inline-flex;align-items:center;gap:{8*f}px;background:{RD};color:#fff;font-weight:900;font-size:{17*f}px;letter-spacing:.12em;padding:{7*f}px {14*f}px;border-radius:99px"><span style="width:{9*f}px;height:{9*f}px;border-radius:50%;background:#fff"></span>AO VIVO</span>
<div style="font-weight:900;font-stretch:112%;font-size:{104*f}px;line-height:.92;letter-spacing:-.035em;margin-top:{18*f}px">Torneios</div>
<div class="is" style="font-size:{92*f}px;line-height:1;color:{LB}">na app.</div>
<div style="max-width:{470 if not story else 900}px;margin-top:{18*f}px">{bul("Vê os torneios a decorrer logo no início")}{bul("Calendário, resultados e classificações")}{bul("Separador próprio para os mini torneios")}</div>
<div style="display:flex;gap:{10*f}px;margin-top:{26*f}px">{badge(f,'apple')}{badge(f,'play')}</div></div>
{phones}{END}'''
k.render(page(1350,False),'/home/claude/torneios/torneios-app-post.jpg',1080,1350)
k.render(page(1920,True),'/home/claude/torneios/torneios-app-story.jpg',1080,1920)
