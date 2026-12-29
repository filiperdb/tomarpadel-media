import sys; sys.path.insert(0,'/home/claude/tomarpadel-media/kit-torneio')
from kit import core as k
N,ND,LB='#15406e','#0d2c4f','#5fd0f5'; RED='#e0213f'; GRN='#1fa35c'
html=f'''<!doctype html><meta charset=utf-8><style>{k.css_base(1080,1920,ND,"#fff")}</style><body>
<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 70% 0%,#1d5a96 0%,{N} 45%,{ND} 100%)"></div>
<div style="position:absolute;left:-200px;top:520px;width:900px;height:900px;border-radius:50%;background:radial-gradient(circle,rgba(224,33,63,.45),rgba(224,33,63,0) 65%)"></div>
<div style="position:absolute;right:-220px;top:820px;width:900px;height:900px;border-radius:50%;background:radial-gradient(circle,rgba(31,163,92,.42),rgba(31,163,92,0) 65%)"></div>
<img src="{k.LOGOS}branco_horizontal.png" style="position:absolute;left:72px;top:250px;height:36px">
<div style="position:absolute;left:72px;right:72px;top:390px">
 <div style="display:inline-block;background:#fff;color:{N};font-weight:900;font-size:34px;letter-spacing:.14em;padding:14px 26px;border-radius:999px">HOJE · 20:45</div>
 <div style="font-weight:900;font-stretch:112%;font-size:230px;line-height:.9;letter-spacing:-.045em;margin-top:40px">Dérbi.</div>
 <div class="is" style="font-size:120px;line-height:1.05;margin-top:30px"><span style="color:#ff4d63">Benfica</span> <span style="color:#fff;font-size:90px">x</span><br><span style="color:#3fd17f">Sporting</span></div>
 <div style="font-size:44px;line-height:1.35;font-weight:600;margin-top:60px;max-width:880px">Vamos transmitir o jogo no clube. Vem ver connosco, no bar do TomarPadel.</div>
</div>
<div style="position:absolute;left:72px;right:72px;top:1420px;display:flex;background:#fff;color:{N};border-radius:32px;padding:38px 0">
 <div style="flex:1;padding:0 40px"><div style="font-weight:800;font-size:22px;letter-spacing:.12em;color:#1a6fb8">ONDE</div><div style="font-weight:900;font-stretch:90%;font-size:54px;margin-top:8px">Bar do clube</div></div>
 <div style="flex:1;padding:0 40px;border-left:2px solid rgba(21,64,110,.13)"><div style="font-weight:800;font-size:22px;letter-spacing:.12em;color:#1a6fb8">APITO INICIAL</div><div style="font-weight:900;font-stretch:90%;font-size:54px;margin-top:8px">20:45</div></div>
</div>
<script>document.fonts.ready.then(()=>document.body.dataset.ok=1)</script></body>'''
k.render(html,'/home/claude/tomarpadel-media/2026-12/dezembro/dez29-derbi-story.jpg',1080,1920)
