import sys,json; sys.path.insert(0,'/home/claude/tomarpadel-media/kit-torneio')
from kit import core as k
D=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'dados.json'))
N='#15406e'; ND='#0d2c4f'; LB='#5fd0f5'; RD='#e0213f'
END='<script>document.fonts.ready.then(()=>document.body.dataset.ok=1)</script></body>'
rows=D['rows']; pr=D['premios']; showpts=any(r[1] for r in rows)
def pts(v,f): return f'<span style="font-weight:700;font-size:{18*f}px;opacity:.7"> {v} {D["pontos"]}</span>' if showpts else ''
def pod(i,f,h):
    n,p=rows[i]; col=['#f2c14e','#d9dee6','#d79a62'][i]
    return f'''<div style="flex:1;background:#fff;color:{N};border-radius:{22*f}px;padding:{18*f}px {14*f}px;text-align:center;height:{h*f}px;display:flex;flex-direction:column;justify-content:flex-end;position:relative">
<div style="position:absolute;top:{-26*f}px;left:50%;transform:translateX(-50%);width:{52*f}px;height:{52*f}px;border-radius:50%;background:{col};color:{ND};font-weight:900;font-size:{28*f}px;display:flex;align-items:center;justify-content:center;border:{4*f}px solid {ND}">{i+1}</div>
<div style="font-weight:900;font-size:{26*f}px;line-height:1.05">{n}</div>
<div style="font-weight:700;font-size:{17*f}px;opacity:.65;margin-top:{4*f}px">{(str(p)+' '+D['pontos']) if showpts else '&nbsp;'}</div>
<div style="margin-top:{10*f}px;font-weight:900;font-stretch:90%;font-size:{34*f}px;color:#1a6fb8">{pr[i]}€</div></div>'''
def row(i,f):
    n,p=rows[i]
    return f'''<div style="display:flex;align-items:center;gap:{14*f}px;padding:{11*f}px {16*f}px;border-radius:{14*f}px;background:rgba(255,255,255,.08)">
<div style="width:{34*f}px;font-weight:900;font-size:{22*f}px;color:{LB}">{i+1}</div><div style="flex:1;font-weight:700;font-size:{22*f}px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">{n}{pts(p,f)}</div>
<div style="font-weight:900;font-stretch:90%;font-size:{24*f}px">{pr[i]}€</div></div>'''
def head(f):
    return f'''<div style="font-weight:800;font-size:{17*f}px;letter-spacing:.14em;text-transform:uppercase;color:{LB}">Classificação final</div>
<div style="font-weight:900;font-stretch:112%;font-size:{84*f}px;line-height:.92;letter-spacing:-.035em;margin-top:{10*f}px">{D['titulo']}</div>
<div class="is" style="font-size:{80*f}px;line-height:1;color:{RD}">{D['sub']}</div>
<div style="font-weight:600;font-size:{20*f}px;opacity:.75;margin-top:{6*f}px">{D['data']}</div>'''
def page(H,f,top,cols,logo_top):
    podium=f'<div style="display:flex;gap:{14*f}px;align-items:flex-end;margin-top:{56*f}px">{pod(1,f,190)}{pod(0,f,224)}{pod(2,f,170)}</div>'
    rest=list(range(3,len(rows)))
    if cols==2:
        h=(len(rest)+1)//2
        lst=f'<div style="display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);grid-auto-flow:column;grid-template-rows:repeat({h},auto);gap:{10*f}px {14*f}px;margin-top:{26*f}px">'+''.join(row(i,f) for i in rest)+'</div>'
    else:
        lst=f'<div style="display:flex;flex-direction:column;gap:{10*f}px;margin-top:{26*f}px">'+''.join(row(i,f) for i in rest)+'</div>'
    foot=f'<div style="margin-top:{22*f}px;font-weight:700;font-size:{19*f}px;opacity:.8">{D["rodape"]}</div>'
    return f'''<!doctype html><meta charset=utf-8><style>{k.css_base(1080,H,ND,"#fff")}</style><body>
<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 70% 0%,#1d5a96 0%,{N} 45%,{ND} 100%)"></div>
<img src="{k.LOGOS}branco_horizontal.png" style="position:absolute;left:64px;top:{logo_top}px;height:30px">
<div style="position:absolute;left:64px;right:64px;top:{top}px">{head(f)}{podium}{lst}{foot}</div>{END}'''
out=sys.argv[2] if len(sys.argv)>2 else 'classificacao'
k.render(page(1350,1.2,120,2,56),f'/home/claude/class/{out}-post.jpg',1080,1350)
k.render(page(1920,1.25,330,1,250),f'/home/claude/class/{out}-story.jpg',1080,1920)
