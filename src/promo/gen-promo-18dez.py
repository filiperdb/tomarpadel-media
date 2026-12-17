import sys; sys.path.insert(0,'/home/claude/tomarpadel-media/kit-torneio')
from kit import core as k
N='#15406e'; LB='#5fd0f5'; RD='#c8102e'; BG='#ffffff'
END='<script>document.fonts.ready.then(()=>document.body.dataset.ok=1)</script></body>'
BOW='''<svg viewBox="0 0 200 120" width="{w}" style="display:block"><path d="M100 62 C70 10 20 0 18 34 C16 66 70 70 100 62Z" fill="#a50d26"/><path d="M100 62 C130 10 180 0 182 34 C184 66 130 70 100 62Z" fill="#a50d26"/>
<path d="M100 62 C74 22 34 16 32 38 C30 60 74 64 100 62Z" fill="#c8102e"/><path d="M100 62 C126 22 166 16 168 38 C170 60 126 64 100 62Z" fill="#c8102e"/>
<path d="M96 64 L70 118 L84 114 L92 120 L100 66Z" fill="#c8102e"/><path d="M104 64 L130 118 L116 114 L108 120 L100 66Z" fill="#a50d26"/><circle cx="100" cy="62" r="13" fill="#e0213f"/></svg>'''
def date(s):
    return f'''<div style="border:2px solid {N};border-radius:18px;padding:10px 18px;text-align:center;line-height:1;display:inline-block"><div style="font-weight:700;font-size:{int(s*.2)}px;letter-spacing:.1em">SEX</div><div style="font-weight:900;font-stretch:80%;font-size:{int(s*.62)}px">18</div><div style="font-weight:700;font-size:{int(s*.2)}px;letter-spacing:.1em">DEZ</div></div>'''
def head(sz):
    return f'''<div style="font-weight:900;font-stretch:112%;font-size:{sz}px;line-height:.92;letter-spacing:-.04em">Prenda<br>de Natal.</div>
<div class="is" style="font-size:{int(sz*.92)}px;line-height:1;color:{RD};margin-top:4px">Só amanhã.</div>'''
def card(s):
    # s = scale of big number
    return f'''<div style="position:relative;background:{N};color:#fff;border-radius:34px;padding:{int(s*.42)}px {int(s*.5)}px {int(s*.38)}px;margin-top:{int(s*.5)}px">
<div style="position:absolute;top:0;bottom:0;right:{int(s*.42)}px;width:{int(s*.34)}px;background:{RD}"></div>
<div style="position:absolute;right:{int(s*.42)+int(s*.17)-int(s*.75)}px;top:-{int(s*.42)}px">{BOW.format(w=int(s*1.5))}</div>
<div style="position:relative;font-weight:800;font-size:{int(s*.15)}px;letter-spacing:.08em;text-transform:uppercase;color:{LB};white-space:nowrap">Jogos a partir das 16h30</div>
<div style="position:relative;display:flex;align-items:flex-end;gap:{int(s*.18)}px;margin-top:{int(s*.1)}px"><div style="font-weight:900;font-stretch:85%;font-size:{s}px;line-height:.82;letter-spacing:-.03em">3€</div>
<div style="font-weight:800;font-size:{int(s*.24)}px;line-height:1.05;padding-bottom:{int(s*.05)}px">por<br>pessoa</div></div>
<div style="position:relative;height:2px;background:rgba(255,255,255,.18);margin:{int(s*.2)}px 0 {int(s*.16)}px;width:{int(s*2.5)}px"></div>
<div style="position:relative;font-weight:800;font-size:{int(s*.3)}px;line-height:1"><span style="font-weight:900;font-stretch:85%">12€</span> <span style="font-weight:700;font-size:{int(s*.22)}px;opacity:.85">por campo</span></div>
</div>'''
def foot(fs):
    return f'''<div style="font-weight:800;font-size:{fs}px;line-height:1.3">Reserva o teu campo para sexta, 18 de dezembro, a partir das 16h30.</div>
<div style="font-weight:600;font-size:{int(fs*.78)}px;line-height:1.35;opacity:.7;margin-top:10px">Promoção válida só neste dia. A nossa prenda de Natal para vocês.</div>'''
def page(H,top,sz,s,fs,logo_top,foot_top):
    return f'''<!doctype html><meta charset=utf-8><style>{k.css_base(1080,H,BG,N)}</style><body>
<img src="{k.LOGOS}azul_horizontal.png" style="position:absolute;left:64px;top:{logo_top}px;height:30px">
<div style="position:absolute;right:64px;top:{top}px">{date(sz*1.05)}</div>
<div id="col" style="position:absolute;left:64px;right:64px;top:{top}px">{head(sz)}{card(s)}<div style="margin-top:{foot_top}px">{foot(fs)}</div></div>{END}'''
k.render(page(1350,150,114,205,33,56,46),'/home/claude/promo/promo-18dez-post.jpg')
k.render(page(1920,345,136,235,40,250,56),'/home/claude/promo/promo-18dez-story.jpg',1080,1920)
