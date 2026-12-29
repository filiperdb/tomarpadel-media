import sys; sys.path.insert(0,'/home/claude/tomarpadel-media/kit-torneio')
from kit import core as k
N,ND,LB='#15406e','#0d2c4f','#5fd0f5'
P='file:///home/claude/tomarpadel-media/src/derbi/'
html=f'''<!doctype html><meta charset=utf-8><style>{k.css_base(1080,1920,ND,"#fff")}
@keyframes x{{}}</style><body>
<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 50% 0%,#1d5a96 0%,{N} 45%,{ND} 100%)"></div>
<div style="position:absolute;left:-260px;top:560px;width:980px;height:980px;border-radius:50%;background:radial-gradient(circle,rgba(224,33,63,.5),rgba(224,33,63,0) 62%)"></div>
<div style="position:absolute;right:-260px;top:560px;width:980px;height:980px;border-radius:50%;background:radial-gradient(circle,rgba(31,163,92,.48),rgba(31,163,92,0) 62%)"></div>
<img src="{k.LOGOS}branco_horizontal.png" style="position:absolute;left:50%;transform:translateX(-50%);top:250px;height:38px">
<div style="position:absolute;left:0;right:0;top:350px;text-align:center">
 <div style="display:inline-block;background:#e0213f;color:#fff;font-weight:900;font-size:34px;letter-spacing:.16em;padding:14px 30px;border-radius:999px">HOJE · 20:45</div>
 <div style="font-weight:900;font-stretch:115%;font-size:250px;line-height:.9;letter-spacing:-.045em;margin-top:34px">Dérbi.</div>
</div>
<!-- TV -->
<div style="position:absolute;left:60px;right:60px;top:760px;height:600px;background:#07090d;border-radius:34px;padding:22px;box-sizing:border-box">
 <div style="position:relative;width:100%;height:100%;border-radius:16px;overflow:hidden;background:radial-gradient(ellipse at 50% 120%,#2f8f4e 0%,#14532d 40%,#0b2a1a 70%,#061910 100%)">
  <div style="position:absolute;left:0;right:0;bottom:0;height:46%;background:repeating-linear-gradient(90deg,rgba(255,255,255,.05) 0 70px,rgba(255,255,255,0) 70px 140px)"></div>
  <div style="position:absolute;left:50%;bottom:-140px;width:420px;height:420px;margin-left:-210px;border:4px solid rgba(255,255,255,.22);border-radius:50%"></div>
  <div style="position:absolute;left:50%;top:54%;bottom:0;width:4px;margin-left:-2px;background:rgba(255,255,255,.22)"></div>
  <div style="position:absolute;left:0;right:0;top:0;height:200px;background:radial-gradient(ellipse at 15% 0%,rgba(255,255,255,.35),rgba(255,255,255,0) 55%),radial-gradient(ellipse at 85% 0%,rgba(255,255,255,.35),rgba(255,255,255,0) 55%)"></div>
  <div style="position:absolute;left:26px;top:24px;display:flex;align-items:center;gap:12px;background:#e0213f;padding:10px 20px;border-radius:8px;font-weight:900;font-size:26px;letter-spacing:.1em"><span style="width:14px;height:14px;border-radius:50%;background:#fff"></span>AO VIVO</div>
  <div style="position:absolute;right:26px;top:24px;font-weight:800;font-size:26px;letter-spacing:.1em;opacity:.85">LIGA PORTUGAL</div>
  <div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:space-around;padding:40px 30px 10px">
   <div style="position:relative;width:330px;height:330px;display:flex;align-items:center;justify-content:center"><div style="position:absolute;inset:-10px;border-radius:50%;background:radial-gradient(circle,rgba(255,255,255,.95) 0%,rgba(255,255,255,.75) 45%,rgba(255,255,255,0) 70%)"></div><img src="{P}slb-t.png" style="position:relative;height:290px;filter:drop-shadow(0 10px 16px rgba(0,0,0,.35))"></div>
   <div style="font-weight:900;font-stretch:115%;font-size:120px;letter-spacing:-.03em;text-shadow:0 8px 30px rgba(0,0,0,.6)">VS</div>
   <div style="position:relative;width:330px;height:330px;display:flex;align-items:center;justify-content:center"><div style="position:absolute;inset:-10px;border-radius:50%;background:radial-gradient(circle,rgba(255,255,255,.95) 0%,rgba(255,255,255,.75) 45%,rgba(255,255,255,0) 70%)"></div><img src="{P}scp-t.png" style="position:relative;height:290px;filter:drop-shadow(0 10px 16px rgba(0,0,0,.35))"></div>
  </div>
 </div>
</div>
<div style="position:absolute;left:50%;top:1360px;width:70px;height:60px;margin-left:-35px;background:#07090d"></div>
<div style="position:absolute;left:50%;top:1414px;width:360px;height:22px;margin-left:-180px;background:#07090d;border-radius:12px"></div>
<div style="position:absolute;left:0;right:0;top:1490px;text-align:center">
 <div class="is" style="font-size:86px;line-height:1.05"><span style="color:#ff4d63">Benfica</span> x <span style="color:#3fd17f">Sporting</span></div>
 <div style="font-size:42px;line-height:1.35;font-weight:700;margin-top:26px">Vamos transmitir no clube.<br>Vem ver connosco ao bar do TomarPadel.</div>
</div>
<script>document.fonts.ready.then(()=>document.body.dataset.ok=1)</script></body>'''
k.render(html,'/home/claude/tomarpadel-media/2026-12/dezembro/dez29-derbi-story.jpg',1080,1920)
