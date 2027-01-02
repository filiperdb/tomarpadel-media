import sys, calendar; sys.path.insert(0,'/home/claude/tomarpadel-media/kit-torneio')
from kit import core as k
N,LB='#15406e','#5fd0f5'
MES=['JANEIRO','FEVEREIRO','MARÇO','ABRIL','MAIO','JUNHO','JULHO','AGOSTO','SETEMBRO','OUTUBRO','NOVEMBRO','DEZEMBRO']
EV={1:([23,24],'Reis e Rainhas','#3f8f9a'),3:([11,12,13,14],'Carlsberg Pro Series','#2fa35a'),5:([6,7,8,9],'6.º Aniversário','#f4c34f'),
    7:([3,4],'Summer Padel Duo','#ff8a3d'),9:([18,19],'Non-Stop 24H','#8a64b8'),10:([7,8,9,10],'Templários','#c8925a'),
    11:([27],'Final Four Ranking','#5fd0f5'),12:([10,11,12],'Torneio de Natal','#e0213f')}
def month(m,cw,ch):
    days,name,c=EV.get(m,([],'',None)); on=bool(days)
    cal=calendar.Calendar(0).monthdayscalendar(2027,m)
    while len(cal)<6: cal.append([0]*7)
    cells=''
    for w in cal:
        for i,d in enumerate(w):
            if d in days: st=f'background:{c};color:{"#15406e" if c in ("#f4c34f","#5fd0f5") else "#fff"};font-weight:900;border-radius:7px'
            elif d: st=f'color:rgba(255,255,255,{.82 if on else .5})'+(';opacity:.75' if i>4 else '')
            else: st=''
            cells+=f'<div style="height:{ch}px;display:flex;align-items:center;justify-content:center;{st}">{d or ""}</div>'
    hd=''.join(f'<div style="text-align:center;color:rgba(255,255,255,.4);font-weight:800">{x}</div>' for x in 'STQQSSD')
    box=(f'background:linear-gradient(160deg,rgba(255,255,255,.13),rgba(255,255,255,.04));border:1.5px solid {c}' if on else 'background:rgba(255,255,255,.035);border:1.5px solid rgba(255,255,255,.08)')
    tag=f'<div style="margin-top:8px;font-weight:800;font-size:15px;color:{'#ff6b80' if c=='#e0213f' else c};white-space:nowrap;overflow:hidden">{name}</div>' if on else f'<div style="margin-top:8px;font-size:15px">&nbsp;</div>'
    return f'''<div style="border-radius:18px;padding:16px 14px 12px;{box}">
<div style="font-weight:900;font-size:19px;letter-spacing:.12em;color:{"#fff" if on else "rgba(255,255,255,.55)"};margin:0 4px 8px">{MES[m-1]}</div>
<div style="display:grid;grid-template-columns:repeat(7,1fr);font-size:13px;margin-bottom:4px">{hd}</div>
<div style="display:grid;grid-template-columns:repeat(7,1fr);font-size:15px;font-weight:600;row-gap:2px">{cells}</div>{tag}</div>'''
def page(H):
    st=H>1350; top=260 if st else 56; cols=3 if st else 4
    ch=28 if st else 32
    grid=''.join(month(m,0,ch) for m in range(1,13))
    return f'''<!doctype html><meta charset=utf-8><style>{k.css_base(1080,H,N,"#fff")}</style><body>
<div style="position:absolute;inset:0;background:radial-gradient(ellipse 90% 50% at 85% 0%,rgba(95,208,245,.22),rgba(0,0,0,0) 70%)"></div>
<img src="{k.LOGOS}branco_horizontal.png" style="position:absolute;left:64px;top:{top+4}px;height:32px">
<div style="position:absolute;right:64px;top:{top-4}px;font-weight:800;font-size:20px;letter-spacing:.16em;padding:12px 20px;border-radius:999px;background:#fff;color:{N}">CALENDÁRIO</div>
<div style="position:absolute;left:{64 if st else 48}px;right:{64 if st else 48}px;top:{top+(100 if st else 86)}px">
 <div style="display:flex;align-items:flex-end;gap:22px;margin-left:{0 if st else 16}px">
  <div style="font-weight:900;font-stretch:112%;font-size:{96 if st else 76}px;line-height:.85;letter-spacing:-.04em">Torneios</div>
  <div style="font-weight:900;font-stretch:115%;font-size:{96 if st else 76}px;line-height:.85;letter-spacing:-.04em;color:transparent;-webkit-text-stroke:3.5px {LB}">2027</div>
  <div class="is" style="font-size:{34 if st else 30}px;color:{LB};margin-left:auto;padding-bottom:2px">o ano todo</div>
 </div>
 <div style="display:grid;grid-template-columns:repeat({cols},1fr);gap:{16 if st else 14}px;margin-top:{34 if st else 28}px">{grid}</div>
{"" if st else f'''<div style="margin-top:44px;display:flex;align-items:center;justify-content:center;gap:14px;font-size:24px;font-weight:700"><svg width="26" height="30" viewBox="0 0 20 24"><path d="M2 2h16v20l-8-6-8 6z" fill="none" stroke="#5fd0f5" stroke-width="2.4" stroke-linejoin="round"/></svg>Guarda este post para não perderes nenhum torneio.</div>'''}
</div>
<script>document.fonts.ready.then(()=>document.body.dataset.ok=1)</script></body>'''
O='/home/claude/tomarpadel-media/2027-01/calendarios/'
k.render(page(1350),O+'torneios-2027-ano-post.jpg',1080,1350)
k.render(page(1920),O+'torneios-2027-ano-story.jpg',1080,1920)
