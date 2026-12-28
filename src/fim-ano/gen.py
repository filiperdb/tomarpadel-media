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
    return f'<div style="position:absolute;left:-20px;right:-20px;top:{top}px;text-align:center;font-weight:900;font-stretch:112%;font-size:370px;line-height:1;letter-spacing:-.04em;color:transparent;-webkit-text-stroke:3px {col};opacity:{op}">{txt}</div>'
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
<div style="font-size:25px;line-height:1.45;font-weight:600;margin-top:24px">Reservas abertas para jogos a partir de 1 de janeiro.</div>
<div style="display:flex;gap:10px;margin-top:30px">{badge(1,'apple')}{badge(1,'play')}</div></div>
{phone('reservar',350,5,'right:50px;top:470px')}
{END}'''

bomano=f'''<!doctype html><meta charset=utf-8><style>{k.css_base(1080,1350,ND,"#fff")}</style><body>{BGD}
{big("2027","#5fd0f5",.45,880)}
<img src="{k.LOGOS}branco_horizontal.png" style="position:absolute;left:64px;top:56px;height:30px">
<div style="position:absolute;left:64px;right:64px;top:150px">
<div style="{H1};font-size:150px">Bom ano.</div>
<div class="is" style="font-size:72px;line-height:1.05;color:{LB};margin-top:12px">Vemo-nos em 2027, no campo.</div>
<div style="display:flex;background:#fff;color:{N};border-radius:22px;padding:26px 0;margin-top:44px;width:760px">
 <div style="flex:1;padding:0 30px"><div style="font-weight:800;font-size:15px;letter-spacing:.12em;color:{BL}">HOJE, 31</div><div style="font-weight:900;font-stretch:90%;font-size:40px;margin-top:6px">Até às 18:00</div></div>
 <div style="flex:1;padding:0 30px;border-left:1.5px solid rgba(21,64,110,.13)"><div style="font-weight:800;font-size:15px;letter-spacing:.12em;color:{BL}">1 DE JANEIRO</div><div style="font-weight:900;font-stretch:90%;font-size:40px;margin-top:6px">Encerrado</div></div>
</div></div>
{END}'''
for html,name in [(obrigado,'dez29-obrigado-2026-v2'),(reservar,'dez30-reservar-2027'),(bomano,'dez31-bom-ano-v2')]:
    k.render(html,OUT+name+'.jpg',1080,1350)
