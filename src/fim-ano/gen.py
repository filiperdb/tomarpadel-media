import sys; sys.path.insert(0,'/home/claude/tomarpadel-media/kit-torneio')
from kit import core as k
_src=open('/home/claude/tomarpadel-media/src/torneios-app/gen.py').read()
exec([l for l in _src.split('\n') if l.startswith('PLAY=')][0] if False else 'PLAY='+_src.split('PLAY=')[1].split('\ndef badge')[0])
APPLE=open('/home/claude/print/apple_path.txt').read()
exec('def badge'+open('/home/claude/tomarpadel-media/src/torneios-app/gen.py').read().split('def badge')[1].split('def phone')[0])
N='#15406e'; ND='#0d2c4f'; LB='#5fd0f5'; BL='#1a6fb8'; CL='#eef3f7'; RD='#c8102e'
P='file:///home/claude/tomarpadel-media/src/fim-ano/'
OUT='/home/claude/tomarpadel-media/2026-12/dezembro/'
END='<script>document.fonts.ready.then(()=>document.body.dataset.ok=1)</script></body>'
BGD=f'<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 70% 0%,#1d5a96 0%,{N} 45%,{ND} 100%)"></div>'
H1='font-weight:900;font-stretch:112%;line-height:.92;letter-spacing:-.035em'
def big(txt,col,op,top):
    return f'<div style="position:absolute;left:-20px;right:-20px;top:{top}px;text-align:center;font-weight:900;font-stretch:112%;font-size:370px;line-height:1;letter-spacing:-.04em;color:transparent;-webkit-text-stroke:7px {col};opacity:{op}">{txt}</div>'
def phone(img,w,rot,extra=''):
    h=w*(0.11+664/390)+2*w*.03
    return f'''<div style="position:absolute;{extra};width:{w}px;height:{h}px;background:#0b0f16;border-radius:{w*.14}px;padding:{w*.03}px;box-shadow:0 30px 70px rgba(13,44,79,.35);transform:rotate({rot}deg)">
<div style="width:100%;height:100%;border-radius:{w*.115}px;overflow:hidden;background:#f3f6fa"><div style="height:{w*.11}px;background:#0b2a4c"></div><img src="{P}{img}.png" style="width:100%;display:block"></div>
<div style="position:absolute;top:{w*.055}px;left:50%;transform:translateX(-50%);width:{w*.28}px;height:{w*.075}px;border-radius:99px;background:#0b0f16"></div></div>'''

obrigado=f'''<!doctype html><meta charset=utf-8><style>{k.css_base(1080,1350,ND,"#fff")}</style><body>{BGD}
{big("2026","#5fd0f5",.45,880)}
<img src="{k.LOGOS}branco_horizontal.png" style="position:absolute;left:64px;top:56px;height:30px">
<div style="position:absolute;left:64px;right:64px;top:150px">
<div style="{H1};font-size:124px">Obrigado,<br>2026.</div>
<div class="is" style="font-size:72px;line-height:1.05;color:{LB};margin-top:14px">Foram vocês que fizeram este ano.</div>
<div style="font-size:28px;line-height:1.45;font-weight:600;margin-top:30px;max-width:820px;opacity:.9">Cada jogo, cada torneio e cada brinde no fim. Obrigado por fazerem do TomarPadel a vossa casa.</div></div>
{END}'''

reservar=f'''<!doctype html><meta charset=utf-8><style>{k.css_base(1080,1350,CL,N)}</style><body>
<img src="{k.LOGOS}azul_horizontal.png" style="position:absolute;left:64px;top:56px;height:30px">
<div style="position:absolute;left:64px;top:140px;width:600px">
<div style="{H1};font-size:84px;white-space:nowrap">O primeiro<br>jogo de 2027<br>já se reserva.</div>
<div class="is" style="font-size:58px;line-height:1.08;color:{BL};margin-top:14px">Na app ou em tomarpadel.pt.</div>
<div style="font-size:25px;line-height:1.45;font-weight:600;margin-top:24px">Reservas abertas para jogos a partir de 2 de janeiro.</div>
<div style="display:flex;gap:10px;margin-top:30px">{badge(1,'apple')}{badge(1,'play')}</div></div>
{phone('reservar',350,5,'right:50px;top:470px')}
{END}'''

bomano=f'''<!doctype html><meta charset=utf-8><style>{k.css_base(1080,1350,CL,N)}</style><body>
{big("2027","#1a6fb8",.28,880)}
<img src="{k.LOGOS}azul_horizontal.png" style="position:absolute;left:64px;top:56px;height:30px">
<div style="position:absolute;left:64px;right:64px;top:150px">
<div style="{H1};font-size:150px">Bom ano.</div>
<div class="is" style="font-size:72px;line-height:1.05;color:{BL};margin-top:12px">Vemo-nos em 2027, no campo.</div>
<div style="font-size:28px;line-height:1.45;font-weight:600;margin-top:30px;max-width:820px">Obrigado por mais um ano de padel, convívio e boa companhia.</div></div>
{END}'''
if 'cancel' not in sys.argv:
  for html,name in [(obrigado,'dez29-obrigado-2026-v2'),(reservar,'dez30-reservar-2027'),(bomano,'dez31-bom-ano-v2')]:
    k.render(html,OUT+name+'.jpg',1080,1350)

def row(l,v,n):
    return f'''<div style="display:flex;align-items:center;justify-content:space-between;background:#fff;color:{N};border-radius:20px;padding:26px 34px;margin-top:16px">
<div><div style="font-weight:800;font-size:15px;letter-spacing:.12em;color:{BL}">ANTECEDÊNCIA</div><div style="font-weight:900;font-stretch:95%;font-size:40px;margin-top:4px">{l}</div></div>
<div style="text-align:right"><div style="font-weight:900;font-stretch:90%;font-size:56px;line-height:1">{v}</div><div style="font-weight:600;font-size:17px;opacity:.65;margin-top:4px">{n}</div></div></div>'''
cancel=f'''<!doctype html><meta charset=utf-8><style>{k.css_base(1080,1350,ND,"#fff")}</style><body>{BGD}
<img src="{k.LOGOS}branco_horizontal.png" style="position:absolute;left:64px;top:56px;height:30px">
<div style="position:absolute;left:64px;right:64px;top:140px">
<div style="{H1};font-size:104px">Cancelamento</div>
<div class="is" style="font-size:96px;line-height:1;color:{LB}">de reservas.</div>
<div style="font-size:26px;font-weight:700;margin-top:22px">Novas regras para os campos, a partir de 2 de janeiro.</div>
<div style="margin-top:34px">{row("24h ou mais","Grátis","Sem custos")}{row("Entre 24h e 12h","50%","Do valor da reserva")}{row("Menos de 12h","100%","Valor total da reserva")}</div>
<div style="font-size:25px;line-height:1.45;font-weight:600;margin-top:30px;opacity:.9">Não vais conseguir jogar? Cancela logo que saibas. Assim o campo fica livre para outros jogadores.</div></div>
{END}'''
if 'cancel' in sys.argv: k.render(cancel,OUT+'jan02-cancelamento.jpg',1080,1350)

import re
def story(html, shift=250, big_top=1420):
    h=html.replace('height:1350px','height:1920px')
    h=re.sub(r'top:(\d+)px', lambda m: f'top:{int(m.group(1))+shift}px' if int(m.group(1))>=50 else m.group(0), h)
    h=re.sub(r'(left:-20px;right:-20px;)top:\d+px', lambda m: f'{m.group(1)}top:{big_top}px', h)
    h=re.sub(r'(_horizontal.png" style="position:absolute;left:64px;)top:\d+px', r'\1top:250px', h)
    return h
if 'stories' in sys.argv:
    for html,name in [(obrigado,'dez29-obrigado-2026-v2-story'),(reservar,'dez30-reservar-2027-story'),(bomano,'dez31-bom-ano-v2-story'),(cancel,'jan02-cancelamento-story')]:
        k.render(story(html, 260 if 'reservar' in name else (210 if 'cancel' in name else 300)),OUT+name+'.jpg',1080,1920)
