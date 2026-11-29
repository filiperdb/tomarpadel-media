A='file:///home/claude/bk/'
FONT=f"""@font-face{{font-family:'Archivo';src:url('{A}assets/archivo.woff2');font-weight:100 900;font-stretch:62% 125%}}
@font-face{{font-family:'Instrument Serif';src:url('{A}assets/instrument-italic.woff2');font-style:italic}}"""
CSS='''*{margin:0;box-sizing:border-box}
body{width:1920px;height:1080px;overflow:hidden;position:relative;font-family:Archivo;color:#fff;background:radial-gradient(110% 90% at 85% 0%,#1d5a96 0%,#15406e 45%,#0c2a4c 100%)}
.wm{position:absolute;right:-200px;top:50%;width:1300px;transform:translateY(-50%);opacity:.05}
.hd{position:absolute;left:100px;right:100px;top:70px;display:flex;justify-content:space-between;align-items:center}
.hd img{height:70px}
.kick{font-weight:800;font-size:24px;letter-spacing:.18em;text-transform:uppercase;color:#5fd0f5}
.sr{font-family:'Instrument Serif';font-style:italic;font-weight:400;color:#5fd0f5;line-height:1}
.tt{font-weight:900;font-stretch:112%;letter-spacing:-.03em;line-height:1.02;text-transform:uppercase;margin-top:18px}
.L{position:absolute;left:100px;top:260px;width:700px}
.R{position:absolute;left:900px;right:100px;top:230px}
.card{background:rgba(255,255,255,.07);border:2px solid rgba(255,255,255,.13);border-radius:28px;padding:32px 38px}
.p{font-size:34px;line-height:1.4;font-weight:500}.p b{font-weight:800}
.num{flex:0 0 64px;height:64px;border-radius:20px;background:#5fd0f5;color:#0f3157;font-weight:900;font-size:32px;display:flex;align-items:center;justify-content:center}
.row{display:flex;gap:26px;align-items:flex-start}
.chip{display:inline-block;background:#fff;color:#15406e;font-weight:800;border-radius:999px;padding:20px 50px;font-size:42px}
.lime{display:inline-block;width:36px;height:6px;background:#bfd84a;border-radius:3px;vertical-align:middle;margin-right:14px}
.ft{position:absolute;left:100px;right:100px;bottom:56px;display:flex;justify-content:space-between;font-weight:700;font-size:22px;letter-spacing:.12em;text-transform:uppercase;opacity:.6}
'''
FIT="""<script>document.fonts.ready.then(()=>{document.querySelectorAll('.L .tt').forEach(e=>{e.style.whiteSpace='nowrap';e.style.display='inline-block';let f=parseFloat(getComputedStyle(e).fontSize);const W=e.parentElement.clientWidth;while(e.getBoundingClientRect().width>W&&f>40){f-=2;e.style.fontSize=f+'px'}})})</script>"""
def page(inner,n,photo=False):
    bg=(f'<img src="{A}assets/fotos-out2026/foto-08.jpg" style="position:absolute;right:0;top:0;width:1100px;height:1080px;object-fit:cover;object-position:50% 55%"><div style="position:absolute;right:0;top:0;width:1100px;height:1080px;background:linear-gradient(90deg,#123a64 0%,rgba(18,58,100,.6) 30%,rgba(18,58,100,.1) 70%)"></div>' if photo else f'<img class="wm" src="{A}logos/branco_simbolo20.png">')
    return f'<!doctype html><meta charset=utf-8><style>{FONT}{CSS}</style><body>{bg}<div class="hd"><img src="{A}logos/branco_simbolo20.png"><div class="kick">Liga de Clubes 2027</div></div>{inner}{FIT}<div class="ft"><span>Clube TomarPadel</span><span>{n}/5</span></div></body>'
P={}
P['1-capa']=page('''<div class="L" style="top:250px;width:900px"><div class="sr" style="font-size:120px">Liga de Clubes</div><div class="tt" style="font-size:330px;line-height:.95">2027</div>
<div style="margin-top:20px;font-weight:800;font-size:44px;letter-spacing:.04em">CLUBE TOMARPADEL</div>
<div class="card" style="margin-top:50px;display:inline-block"><div class="kick" style="font-size:22px">Pré-inscrições abertas</div><div style="font-weight:900;font-size:56px;margin-top:8px;line-height:1">até 31 de dezembro</div></div></div>''',1,photo=True)
P['2-pre-inscricao']=page('''<div class="L"><div class="sr" style="font-size:110px">Como fazer a</div><div class="tt" style="font-size:104px;white-space:nowrap">pré-inscrição</div>
<div class="p" style="margin-top:50px;font-size:38px">As pré-inscrições estão abertas até <b>31 de dezembro de 2026</b>.</div></div>
<div class="R" style="top:280px"><div class="p" style="font-size:38px">Entra no grupo de pré-inscrição da tua categoria:</div>
<div style="display:flex;gap:20px;margin-top:30px"><div class="chip">Masculino</div><div class="chip">Feminino</div></div>
<div class="card" style="margin-top:56px"><div class="p"><b>Não precisas de mais nada nesta fase!</b> Basta demonstrares o teu interesse e juntares-te ao grupo.</div></div>
<div class="row" style="margin-top:50px"><div class="num">✓</div><div class="p">Até <b>15 de janeiro de 2027</b> os treinadores do clube fazem a seleção e avaliação dos atletas para formar as equipas.</div></div></div>''',2)
tl=[('31 dez','Fim das pré-inscrições'),('15 jan','Seleção dos atletas'),('15 a 30 jan','Formação das equipas'),('10 fev','Prazo de pagamento da quota'),('1 mar','Início das vantagens')]
rows=''.join(f'<div style="display:flex;gap:28px;align-items:center;padding:16px 0;border-bottom:2px solid rgba(255,255,255,.1)"><div style="flex:0 0 230px;font-weight:900;font-size:40px;color:#5fd0f5">{d}</div><div class="p" style="font-size:36px">{t}</div></div>' for d,t in tl)
P['3-quota']=page(f'''<div class="L"><div class="sr" style="font-size:110px">Condições de</div><div class="tt" style="font-size:104px">participação</div>
<div class="card" style="margin-top:50px;display:flex;align-items:center;gap:36px"><div><div class="kick" style="font-size:22px">Quota única</div><div class="tt" style="font-size:120px;margin-top:6px">60€</div></div><div class="p" style="font-size:32px;border-left:2px solid rgba(255,255,255,.18);padding-left:36px">Pagamento único, com acesso a <b>vantagens exclusivas</b>.</div></div>
<div class="p" style="margin-top:30px;font-size:26px;opacity:.75">* O valor pode ser ajustado consoante o custo dos equipamentos e será usado na totalidade para a compra do equipamento da Liga de Clubes.</div></div>
<div class="R" style="top:280px"><div class="kick"><span class="lime"></span>Datas a reter</div><div style="margin-top:14px">{rows}</div></div>''',3)
V=[('Jogos a preço especial','<b>5€ por jogador</b> por jogo de 1h30, de 1 de março até ao fim da participação.'),('Equipamento oficial','Fornecido pelo clube.'),('Treino mensal de equipa','2 horas por mês.'),('Água nos jogos em casa','Oferta do clube.'),('Apoio logístico','Bolas e campos para os eventos da Liga.'),('8 t-shirts de treino extra','Para as equipas apuradas para as fases Regional e Nacional.')]
grid=''.join(f'<div class="row"><div class="num">{i+1}</div><div><div style="font-weight:800;font-size:36px;line-height:1.15">{t}</div><div class="p" style="font-size:28px;opacity:.85;margin-top:6px;line-height:1.35">{d}</div></div></div>' for i,(t,d) in enumerate(V))
P['4-vantagens']=page(f'''<div class="L" style="width:560px"><div class="sr" style="font-size:110px">As tuas</div><div class="tt" style="font-size:118px">vantagens</div></div>
<div class="R" style="left:760px;top:250px;display:grid;grid-template-columns:1fr 1fr;gap:56px 50px">{grid}</div>''',4)
K=[('Pagamento da quota até <b>10 de fevereiro de 2027</b>.','Fora do prazo, o jogador não é inscrito nem tem acesso às vantagens.'),('Equipas formadas pelos treinadores entre <b>15 e 30 de janeiro de 2027</b>.',''),('Treinos ao <b>fim de semana</b>, com dias e horários definidos pelo treinador de cada equipa.',''),('As vantagens vigoram de <b>1 de março de 2027</b> até ao fim da participação na Liga.','')]
ki=''.join(f'<div class="row" style="margin-top:{0 if i==0 else 38}px"><div class="num">{i+1}</div><div><div class="p" style="font-size:34px">{a}</div>'+(f'<div class="p" style="font-size:28px;opacity:.75;margin-top:6px">{b}</div>' if b else '')+'</div></div>' for i,(a,b) in enumerate(K))
P['5-importante']=page(f'''<div class="L"><div class="sr" style="font-size:110px">Informação</div><div class="tt" style="font-size:112px">importante</div>
<div class="card" style="margin-top:60px"><div class="kick" style="font-size:22px"><span class="lime"></span>Treinadores responsáveis</div><div style="margin-top:18px;font-weight:800;font-size:38px;line-height:1.5">Luís Coelho<br>Ricardo Santos<br>João Farinha</div></div></div>
<div class="R" style="top:270px">{ki}</div>''',5)
from playwright.sync_api import sync_playwright
import os
os.makedirs('out_tv',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1920,'height':1080},device_scale_factor=2)
    for n,h in P.items():
        open('t.html','w').write(h);pg.goto('file:///home/claude/liga/t.html');pg.wait_for_timeout(1200);pg.screenshot(path=f'out_tv/liga-{n}-tv-4k.png')
    b.close()
from PIL import Image
fs=sorted(os.listdir('out_tv'));S=Image.new('RGB',(2*960+10,3*540+20),'white')
for i,f in enumerate(fs): S.paste(Image.open('out_tv/'+f).resize((960,540)),((i%2)*970,(i//2)*550))
S.save('sheet_tv.png')
