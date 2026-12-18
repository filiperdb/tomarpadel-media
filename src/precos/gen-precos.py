import sys; sys.path.insert(0,'/home/claude/tomarpadel-media/kit-torneio')
from kit import core as k
N='#15406e'; ND='#0d2c4f'; LB='#5fd0f5'
END='<script>document.fonts.ready.then(()=>document.body.dataset.ok=1)</script></body>'
LC='2.ª a 6.ª, 9h00 às 18h00'; PR='2.ª a 6.ª, 18h00 às 24h00, sáb., dom. e feriados'
AULAS={
 'mensal':('Mensalidade','1 aula por semana, 60 min',[('1 pessoa',90,100),('2 pessoas',65,75),('3 pessoas',55,60),('4 pessoas',35,40)]),
 'kids':('Mensalidade Kids','1 aula por semana, 60 min. Dos 3 aos 16 anos',[('1 pessoa',80,90),('2 pessoas',45,50),('3 pessoas',35,40),('4 pessoas',30,35)]),
 'avulso':('Aula avulso','1 aula, 60 min',[('1 pessoa',35,40),('2 pessoas',17,20),('3 pessoas',13,15),('4 pessoas',10,12)]),
}
def eur(v): return (f'{v:.2f}'.replace('.',',').replace(',00','') if isinstance(v,float) else str(v))+'€'
def bg(W,H):
    return f'''<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 70% 0%,#1d5a96 0%,{N} 45%,{ND} 100%)"></div>
<svg style="position:absolute;inset:0" width="{W}" height="{H}"><g stroke="rgba(255,255,255,.05)" stroke-width="{max(2,W//540)}" fill="none">
<line x1="{-W*.1}" y1="{H*.78}" x2="{W*1.1}" y2="{H*.52}"/><line x1="{W*.62}" y1="{-H*.1}" x2="{W*.9}" y2="{H*1.1}"/></g></svg>'''
def css(f):
    return f'''.card{{background:rgba(255,255,255,.07);border:{max(1,round(1.5*f))}px solid rgba(255,255,255,.14);border-radius:{22*f}px;padding:{22*f}px {26*f}px}}
.kick{{font-weight:800;font-size:{17*f}px;letter-spacing:.14em;text-transform:uppercase;color:{LB}}}
.h{{font-weight:900;font-stretch:112%;font-size:{34*f}px;line-height:1;letter-spacing:-.02em}}
.sub{{font-weight:600;font-size:{17*f}px;opacity:.72;margin-top:{6*f}px;line-height:1.3}}
table{{width:100%;table-layout:fixed;border-collapse:collapse;margin-top:{14*f}px}}
th{{font-weight:800;font-size:{14*f}px;letter-spacing:.12em;text-transform:uppercase;color:{LB};text-align:right;padding:0 0 {8*f}px {10*f}px;white-space:nowrap}}
th:first-child{{text-align:left;padding-left:0;width:40%}}
td{{border-top:{max(1,round(1.5*f))}px solid rgba(255,255,255,.12);padding:{10*f}px 0 {10*f}px {10*f}px;text-align:right;font-weight:900;font-stretch:90%;font-size:{30*f}px;line-height:1;white-space:nowrap}}
td:first-child{{text-align:left;padding-left:0;font-weight:700;font-stretch:100%;font-size:{21*f}px}}
td small{{display:block;font-weight:600;font-size:{14*f}px;opacity:.65;margin-top:{3*f}px}}
.pill{{display:inline-block;background:{LB};color:{ND};font-weight:900;font-size:{14*f}px;letter-spacing:.1em;text-transform:uppercase;padding:{5*f}px {12*f}px;border-radius:999px}}
.mini{{text-align:center}}.mini .v{{font-weight:900;font-stretch:90%;font-size:{44*f}px;line-height:1;margin-top:{8*f}px}}
.mini .l{{font-weight:800;font-size:{14*f}px;letter-spacing:.12em;text-transform:uppercase;color:{LB}}}.mini .n{{font-weight:600;font-size:{13*f}px;opacity:.65;margin-top:{6*f}px}}'''
def campos(f):
    return f'''<div class="card"><span class="pill">Off-peak</span><div class="sub" style="margin-top:{10*f}px">{LC}</div>
<table><tr><th>90 min</th><th>Por campo</th><th>Por pessoa</th></tr>
<tr><td>Adultos</td><td>26€</td><td>6,50€</td></tr><tr><td>Jovem<small>Menores de 15 anos</small></td><td>15€</td><td>3,75€</td></tr></table></div>
<div class="card" style="margin-top:{16*f}px"><span class="pill">Peak</span><div class="sub" style="margin-top:{10*f}px">{PR}</div>
<table><tr><th>90 min</th><th>Por campo</th><th>Por pessoa</th></tr><tr><td>Adultos</td><td>30€</td><td>7,50€</td></tr></table></div>'''
def minis(f,items,cols):
    cells=''.join(f'<div class="card mini" style="padding:{18*f}px {12*f}px"><div class="l">{l}</div><div class="v">{v}</div>{f"<div class=n>{n}</div>" if n else ""}</div>' for l,v,n in items)
    return f'<div style="display:grid;grid-template-columns:repeat({cols},1fr);gap:{14*f}px;margin-top:{16*f}px">{cells}</div>'
EXTRA=[('Cartão 10 jogos','65€','Sem validade'),('Livre-trânsito','85€','Mensal. Acesso 2x por dia'),('Raquete','1€','Aluguer'),('3 bolas','2€','Aluguer')]
def aula(f,key,mt=0):
    t,s,rows=AULAS[key]
    r=''.join(f'<tr><td>{a}</td><td>{eur(b)}</td><td>{eur(c)}</td></tr>' for a,b,c in rows)
    return f'''<div class="card" style="margin-top:{mt*f}px"><div class="h" style="font-size:{28*f}px">{t}</div><div class="sub">{s}</div>
<table><tr><th>Por pessoa</th><th>Low-cost</th><th>Premium</th></tr>{r}</table></div>'''
def treino(f,mt=0):
    return f'''<div class="card" style="margin-top:{mt*f}px"><div class="h" style="font-size:{28*f}px">Treino específico de pancadas</div>
<div class="sub">Direita, esquerda, direita/esquerda com vidro, vidro lateral, duplo vidro, volley de direita/esquerda, bandeja, víbora, rulo, saída de vidro, smash, lob, serviço.</div>
<table><tr><th>Por pessoa</th><th>Low-cost e premium</th></tr><tr><td>1 pessoa</td><td>30€</td></tr><tr><td>2 pessoas</td><td>15€</td></tr></table></div>'''
def horarios(f):
    return f'''<div style="font-weight:600;font-size:{15*f}px;line-height:1.5;opacity:.8"><b style="color:{LB}">Low-cost:</b> {LC}. <b style="color:{LB}">Premium:</b> {PR}.</div>'''
NOTA='Todos os preços incluem IVA à taxa legal em vigor.'
def contactos(f):
    it=['@tomarpadel','912 737 652','tomarpadel.pt','Rua D. João I, Vale Cabrito, Tomar']
    return '<div style="display:flex;gap:%dpx;font-weight:800;font-size:%dpx;letter-spacing:.06em;text-transform:uppercase;opacity:.85">%s</div>'%(28*f,15*f,''.join(f'<span>{x}</span>' for x in it))
def title(f,a,b,size=88):
    return f'<div style="font-weight:900;font-stretch:112%;font-size:{size*f}px;line-height:.9;letter-spacing:-.035em">{a}</div><div class="is" style="font-size:{size*.9*f}px;line-height:1;color:{LB}">{b}</div>'
def doc(W,H,f,body):
    return f'<!doctype html><meta charset=utf-8><style>{k.css_base(W,H,ND,"#fff")}{css(f)}</style><body>{bg(W,H)}{body}{END}'

# ---------- quadro largo 2400x1350
f=1.17; W,H=2400,1350
tt=f'<div style="display:flex;align-items:baseline;gap:24px"><div style="font-weight:900;font-stretch:112%;font-size:112px;line-height:1;letter-spacing:-.035em">Tabela</div><div class="is" style="font-size:104px;line-height:1;color:{LB}">de preços.</div></div>'
body=f'''<img src="{k.LOGOS}branco_horizontal.png" style="position:absolute;right:80px;top:96px;height:46px">
<div style="position:absolute;left:80px;top:62px">{tt}</div>
<div style="position:absolute;left:80px;top:250px;width:730px"><div class="h" style="margin-bottom:{14*f}px">Aluguer de campos</div>{campos(f)}{minis(f,EXTRA,2)}</div>
<div style="position:absolute;left:870px;top:250px;right:80px">
<div class="h" style="margin-bottom:{14*f}px">Aulas de padel</div>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:{16*f}px">{aula(f,'mensal')}{aula(f,'kids')}{aula(f,'avulso')}{treino(f)}</div>
<div style="margin-top:{16*f}px">{horarios(f)}</div></div>
<div style="position:absolute;left:80px;right:80px;bottom:50px;display:flex;justify-content:space-between;align-items:center">{contactos(f)}<div style="font-weight:600;font-size:{14*f}px;opacity:.6">{NOTA}</div></div>'''
if len(sys.argv)<2: k.render(doc(W,H,f,body),'/home/claude/tabela/tabela-precos-quadro.jpg',W,H)

# ---------- posts 1080x1350 (carrossel) e stories
def slide(H,f,top,t1,t2,content,story=False):
    lt=250 if story else 64
    note=f'<div style="margin-top:{14*f}px;font-weight:600;font-size:{13*f}px;opacity:.6">{NOTA}</div>'
    return doc(1080,H,f,f'''<img src="{k.LOGOS}branco_horizontal.png" style="position:absolute;left:64px;top:{lt}px;height:30px">
<div id="col" style="position:absolute;left:64px;right:64px;top:{top}px">{title(f,t1,t2,80)}<div style="margin-top:{24*f}px">{content}</div>{note}</div>''')
SL=[('1-campos','Aluguer','de campos.',lambda f:campos(f)+minis(f,EXTRA,2)),
    ('2-mensalidades','Mensalidades','de aulas.',lambda f:aula(f,'mensal')+aula(f,'kids',16)+f'<div style="margin-top:{14*f}px">{horarios(f)}</div>'),
    ('3-avulso','Aulas avulso','e treino.',lambda f:aula(f,'avulso')+treino(f,16)+f'<div style="margin-top:{14*f}px">{horarios(f)}</div>')]
FP=dict(zip([x[0] for x in SL],map(float,sys.argv[1].split(',')))) if len(sys.argv)>1 else {}
FS=dict(zip([x[0] for x in SL],map(float,sys.argv[2].split(',')))) if len(sys.argv)>2 else {}
for key,t1,t2,fn in SL:
    for story,H,top,F in [(False,1350,120,FP),(True,1920,330,FS)]:
        f=F.get(key,1.2); suf='story' if story else 'post'
        k.render(slide(H,f,top,t1,t2,fn(f),story),f'/home/claude/tabela/precos-{key}-{suf}.jpg',1080,H)
